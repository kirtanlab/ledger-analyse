# Databricks notebook source
# MAGIC %md
# MAGIC # 3 · Detectors and evaluation
# MAGIC Reproduces part of *Machine learning for journal entry testing: A type-aware evaluation of anomaly detectors under a review budget* (Gronewald, Scherer, Mehdiyev, arXiv 2610.06133).
# MAGIC
# MAGIC The question is an auditor's question: **if I can only review k entries, how many real problems do I find, and how many different kinds?**
# MAGIC
# MAGIC Covered: Isolation Forest, kNN, HBOS, ECOD, PCA, the supervised LightGBM reference, and a rules-only baseline. Not yet: LOF, AE, VAE, AE-emb, DeepSAD.

# COMMAND ----------

# MAGIC %pip install -q pyod==3.6.10 lightgbm==4.7.0

# COMMAND ----------

dbutils.library.restartPython()

# COMMAND ----------

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "jet")
dbutils.widgets.text("seeds", "0,1,2")
CATALOG = dbutils.widgets.get("catalog")
SCHEMA = dbutils.widgets.get("schema")
SEEDS = [int(s) for s in dbutils.widgets.get("seeds").split(",")]

import time
import mlflow
import numpy as np
import pandas as pd
from pyspark.sql import functions as F
from sklearn.metrics import average_precision_score, roc_auc_score


def tbl(name):
    return f"{CATALOG}.{SCHEMA}.{name}"


def save(df, name):
    df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(tbl(name))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Encode (`E_base`)

# COMMAND ----------

feat = spark.table(tbl("gold_line_features")).orderBy("line_no").toPandas()


def standardise(s):
    sd = s.std(ddof=0)
    return (s - s.mean()) / (sd if sd > 0 else 1.0)


contra_counts = feat["contra_account"].value_counts()
top20 = contra_counts.index[:20]
X = pd.concat([
    standardise(feat["log_amount"]).rename("log_amount"),
    standardise(feat["entry_lag"]).rename("entry_lag"),
    feat[["round_amount", "hour_sin", "hour_cos", "dow_sin", "dow_cos"]],
    pd.get_dummies(feat[["cd_flag", "tax_code", "user", "gl_account"]].astype(str)),
    # The paper does not say if this is standardised. Left as a natural log here.
    np.log(feat["contra_account"].map(contra_counts)).rename("contra_logfreq"),
    pd.get_dummies(feat["contra_account"].where(feat["contra_account"].isin(top20)), prefix="contra"),
], axis=1).astype("float64")
X = X.loc[:, X.nunique() > 1]  # constant columns carry no signal
assert not X.isna().any().any()
print(X.shape)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Metrics
# MAGIC * **P@k**: share of the first k entries that are real anomalies.
# MAGIC * **TC@k**: how many of the eight anomaly types appear at least once.
# MAGIC * **FSR@k**: fair-share type recall. The budget is shared evenly across types, so finding 250 weekend entries cannot hide missing everything else.

# COMMAND ----------

entry_meta = (
    spark.table(tbl("silver_labels")).groupBy("posting_id")
    .agg(F.min("line_no").alias("position"), F.max("label").alias("label"), F.max("marking").alias("marking"))
    .orderBy("position").toPandas()
)
y, marking = entry_meta["label"].to_numpy(), entry_meta["marking"].to_numpy()
TYPES = sorted(t for t in np.unique(marking) if t > 0)
N_T = {t: int((marking == t).sum()) for t in TYPES}

entry_idx = pd.Series(np.arange(len(entry_meta)), index=entry_meta["posting_id"])
line_entry = entry_idx.loc[feat["posting_id"]].to_numpy()


def to_entry(line_scores):
    """Entry score = maximum of its line scores."""
    out = np.full(len(entry_meta), -np.inf)
    np.maximum.at(out, line_entry, np.asarray(line_scores, dtype="float64"))
    return out


def fair_caps(k):
    """Water-filling: small types keep everything, the rest share what is left equally."""
    caps, left, todo = {}, min(k, sum(N_T.values())), sorted(TYPES, key=N_T.get)
    for i, t in enumerate(todo):
        caps[t] = min(N_T[t], left / (len(todo) - i))
        left -= caps[t]
    return caps


def evaluate(score, budgets=(25, 50, 100, 1000)):
    order = np.argsort(-score, kind="stable")  # ties: earliest in the file first
    out = {"AP": average_precision_score(y, score), "ROC_AUC": roc_auc_score(y, score)}
    for k in budgets:
        top = order[:k]
        found = {t: int((marking[top] == t).sum()) for t in TYPES}
        caps = fair_caps(k)
        out[f"P_at_{k}"] = y[top].sum() / k
        out[f"TC_at_{k}"] = sum(v > 0 for v in found.values())
        out[f"FSR_at_{k}"] = float(np.mean([min(found[t], caps[t]) / caps[t] for t in TYPES]))
        if k == 1000:
            out.update({f"recall_M{t}_at_{k}": found[t] / N_T[t] for t in TYPES})
    return out

# COMMAND ----------

# MAGIC %md
# MAGIC ## Detectors
# MAGIC Settings are the paper's and are not tuned on the labels. kNN compares every line with every other line, so it is the slow one.

# COMMAND ----------

from pyod.models.ecod import ECOD
from pyod.models.hbos import HBOS
from pyod.models.iforest import IForest
from pyod.models.pca import PCA
from sklearn.neighbors import NearestNeighbors
from sklearn.model_selection import StratifiedKFold
from lightgbm import LGBMClassifier

Xv = X.to_numpy()


def knn_scores(_seed):
    nn = NearestNeighbors(n_neighbors=5, algorithm="brute").fit(Xv.astype("float32"))
    return nn.kneighbors()[0][:, -1]  # no argument = a line is never its own neighbour


def supervised(seed):
    """Cross-fitted, split by entry, so no entry is scored by a model that saw it. A ceiling, not a fair rival."""
    out = np.zeros(len(Xv))
    y_line = y[line_entry]
    for tr, te in StratifiedKFold(5, shuffle=True, random_state=seed).split(y, y):
        tr_l, te_l = np.isin(line_entry, tr), np.isin(line_entry, te)
        w = (y_line[tr_l] == 0).sum() / (y_line[tr_l] == 1).sum()
        m = LGBMClassifier(scale_pos_weight=w, random_state=seed, verbose=-1).fit(Xv[tr_l], y_line[tr_l])
        out[te_l] = m.predict_proba(Xv[te_l])[:, 1]
    return out


DETECTORS = {  # name: (function, depends on seed?)
    "IF": (lambda s: IForest(n_estimators=200, max_samples=256, random_state=s).fit(Xv).decision_scores_, True),
    "HBOS": (lambda s: HBOS(n_bins=10, alpha=0.1, tol=0.5).fit(Xv).decision_scores_, False),
    "ECOD": (lambda s: ECOD().fit(Xv).decision_scores_, False),
    "PCA": (lambda s: PCA(n_components=0.9).fit(Xv).decision_scores_, False),
    "kNN": (knn_scores, False),
    "LightGBM_ref": (supervised, True),
}

# COMMAND ----------

results, entry_scores = [], {}


def record(name, seed, score, seconds):
    m = evaluate(score)
    with mlflow.start_run(run_name=f"{name}_seed{seed}"):
        mlflow.log_params({"detector": name, "seed": seed, "n_features": Xv.shape[1]})
        mlflow.log_metrics({k: float(v) for k, v in m.items()} | {"seconds": seconds})
    results.append({"detector": name, "seed": seed, "seconds": seconds, **m})
    entry_scores.setdefault(name, score)
    print(f"{name:13s} seed {seed}  P@100 {m['P_at_100']:.3f}  P@1000 {m['P_at_1000']:.3f}  {seconds:.0f}s")


# Baseline: most rules hit first, larger amount breaks ties.
r = spark.table(tbl("gold_rule_hits")).select("posting_id", "rules_hit", F.col("entry_amount").cast("double").alias("amt")).toPandas()
r = r.set_index("posting_id").loc[entry_meta["posting_id"]]
record("Rules", 0, (r["rules_hit"] + r["amt"] / (r["amt"].max() * 1.001)).to_numpy(dtype="float64"), 0.0)

for name, (fn, seeded) in DETECTORS.items():
    for seed in (SEEDS if seeded else SEEDS[:1]):
        t0 = time.time()
        record(name, seed, to_entry(fn(seed)), time.time() - t0)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Mine versus the paper
# MAGIC Paper values: Table S8. Expect small gaps from seeds, library versions and the details the paper leaves open. A large gap means something differs, so check the rule reconciliation in notebook 2 first.

# COMMAND ----------

paper = pd.DataFrame(
    [("IF", .08, .067, .05, .83), ("kNN", .17, .215, .12, .87), ("HBOS", .04, .067, .05, .85), ("ECOD", .04, .083, .06, .88),
     ("PCA", .03, .101, .05, .85), ("LightGBM_ref", .83, .672, .74, .96)],
    columns=["detector", "paper_P_at_100", "paper_P_at_1000", "paper_AP", "paper_ROC_AUC"])
res = pd.DataFrame(results)
save(spark.createDataFrame(res), "gold_detector_results")

mean = res.drop(columns="seed").groupby("detector", as_index=False).mean()
cols = ["detector", "P_at_100", "paper_P_at_100", "P_at_1000", "paper_P_at_1000", "AP", "paper_AP",
        "ROC_AUC", "paper_ROC_AUC", "TC_at_1000", "FSR_at_1000", "seconds"]
comparison = mean.merge(paper, on="detector", how="left")[cols].sort_values("P_at_1000", ascending=False)
display(spark.createDataFrame(comparison))

# COMMAND ----------

# Which anomaly types does each detector miss? (share found within 1,000 reviews)
display(spark.createDataFrame(mean[["detector"] + [f"recall_M{t}_at_1000" for t in TYPES]]))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Review queue
# MAGIC The auditor's work list: the top 1,000 entries by kNN, the paper's strongest unsupervised detector at this budget. No labels in this table.

# COMMAND ----------

q = pd.DataFrame({"posting_id": entry_meta["posting_id"], "position": entry_meta["position"], "score": entry_scores["kNN"]})
q = q.sort_values(["score", "position"], ascending=[False, True]).head(1000).reset_index(drop=True)
q["review_rank"] = np.arange(1, len(q) + 1)
queue = (
    spark.createDataFrame(q[["review_rank", "posting_id", "score"]])
    .join(spark.table(tbl("gold_rule_hits")).select("posting_id", "fiscal_year", "user", "entered_at", "entry_amount", "accounts", "reasons"), "posting_id")
    .withColumn("reasons", F.when(F.col("reasons") == "", F.lit("no rule hit: unusual combination of fields")).otherwise(F.col("reasons")))
    .withColumn("reviewer_decision", F.lit(None).cast("string"))
    .withColumn("reviewer_note", F.lit(None).cast("string"))
)
save(queue, "gold_review_queue")
display(spark.table(tbl("gold_review_queue")).orderBy("review_rank"))
