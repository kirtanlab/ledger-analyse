# Databricks notebook source
# MAGIC %md
# MAGIC # 2 · Journal entry tests and features
# MAGIC Implements the four rules (J1–J4) as your own code, proves them against the dataset's flags, then builds the model features.

# COMMAND ----------

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "jet")
CATALOG = dbutils.widgets.get("catalog")
SCHEMA = dbutils.widgets.get("schema")

import math
from pyspark.sql import functions as F, Window as W


def tbl(name):
    return f"{CATALOG}.{SCHEMA}.{name}"


def save(df, name):
    df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(tbl(name))


lines = spark.table(tbl("silver_journal_lines"))

TOP_N_PER_YEAR = 1000          # J1
CASH_ACCOUNT = "1000"          # J2: assumed, the article does not label the cash account
CASH_LIMIT = 1500              # J2, EUR
LATE_DAYS = 10                 # J3
WORK_HOURS = (8, 16)           # J4: regular entries are generated with hour 8 to 16

# COMMAND ----------

# MAGIC %md
# MAGIC ## Rules, one row per journal entry

# COMMAND ----------

entries = lines.groupBy("posting_id").agg(
    F.min("line_no").alias("position"),
    F.first("fiscal_year").alias("fiscal_year"),
    F.first("user").alias("user"),
    F.max("entered_at").alias("entered_at"),
    F.max("entry_lag_days").alias("entry_lag_days"),
    F.max("amount").alias("entry_amount"),
    F.max(F.when(F.col("gl_account") == CASH_ACCOUNT, F.col("amount"))).alias("cash_amount"),
    F.array_sort(F.collect_set("gl_account")).alias("accounts"),
)

rank_in_year = F.row_number().over(W.partitionBy("fiscal_year").orderBy(F.desc("entry_amount"), "position"))
rules = (
    entries
    .withColumn("j1_top_amount", (rank_in_year <= TOP_N_PER_YEAR).cast("int"))
    .withColumn("j2_high_cash", (F.coalesce("cash_amount", F.lit(0)) > CASH_LIMIT).cast("int"))
    .withColumn("j3_delayed", (F.col("entry_lag_days") >= LATE_DAYS).cast("int"))
    .withColumn("j4_weekend", (F.dayofweek("entered_at").isin(1, 7)).cast("int"))
    .withColumn("j4_off_hours", (~F.hour("entered_at").between(*WORK_HOURS)).cast("int"))
    .withColumn("j4_unusual_time", F.greatest("j4_weekend", "j4_off_hours"))
    .withColumn("rules_hit", F.expr("j1_top_amount + j2_high_cash + j3_delayed + j4_unusual_time"))
    .withColumn("reasons", F.concat_ws("; ",
        F.when(F.col("j1_top_amount") == 1, F.format_string("among the top %d amounts of the year", F.lit(TOP_N_PER_YEAR))),
        F.when(F.col("j2_high_cash") == 1, F.lit(f"cash posting above EUR {CASH_LIMIT:,}")),
        F.when(F.col("j3_delayed") == 1, F.format_string("entered %d days after the document date", "entry_lag_days")),
        F.when(F.col("j4_weekend") == 1, F.lit("entered on a weekend")),
        F.when(F.col("j4_off_hours") == 1, F.format_string("entered at %02d:%02d", F.hour("entered_at"), F.minute("entered_at"))),
    ))
)
save(rules, "gold_rule_hits")
rules = spark.table(tbl("gold_rule_hits"))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Do my rules match the authors'?
# MAGIC * `agreement`: share of entries where my rule equals the dataset's own flag.
# MAGIC * `paper_*`: figures from Table S9 of the paper (arXiv 2610.06133).
# MAGIC
# MAGIC **If a row is off, fix the rule here before touching any model.** Likely suspects are J2's cash account and whether J1 ranks lines or entries.

# COMMAND ----------

truth = spark.table(tbl("silver_labels")).groupBy("posting_id").agg(
    F.max("label").alias("label"),
    F.max("ds_top_n").alias("ds_j1"),
    F.max("ds_high_cash").alias("ds_j2"),
    F.greatest(F.max("ds_weekend"), F.max("ds_nwh")).alias("ds_j4"),
)
j = rules.join(truth, "posting_id")

PAPER = {"j1_top_amount": (2000, 196), "j2_high_cash": (402, 190), "j3_delayed": (8207, 310), "j4_unusual_time": (16493, 415)}
DS = {"j1_top_amount": "ds_j1", "j2_high_cash": "ds_j2", "j3_delayed": None, "j4_unusual_time": "ds_j4"}
rows = []
for rule, (p_n, p_hit) in PAPER.items():
    agree = F.avg((F.col(rule) == F.col(DS[rule])).cast("double")) if DS[rule] else F.lit(None).cast("double")
    r = j.agg(F.sum(rule).alias("n"), F.sum(F.col(rule) * F.col("label")).alias("hit"), agree.alias("a")).first()
    rows.append((rule, int(r["n"]), p_n, int(r["hit"]), p_hit, r["hit"] / r["n"] if r["n"] else None, p_hit / p_n, r["a"]))
recon = spark.createDataFrame(rows, "rule string, entries long, paper_entries long, anomalies long, paper_anomalies long, precision double, paper_precision double, agreement double")
save(recon, "gold_rule_reconciliation")
display(recon)

# COMMAND ----------

# J3: the dataset's `promptly` codes are not documented, so compare them with my lag buckets by eye.
bucket = F.when(F.col("entry_lag_days") < 10, "0-9 days").when(F.col("entry_lag_days") < 30, "10-29 days").otherwise("30+ days")
display(
    lines.withColumn("my_bucket", bucket)
    .join(spark.table(tbl("silver_labels")).select("line_no", "ds_promptly"), "line_no")
    .groupBy("my_bucket", "ds_promptly").count().orderBy("my_bucket", "ds_promptly")
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Features, one row per posting line
# MAGIC Follows the paper's `E_base` encoding. Labels, markings, rule flags, IDs and free text are deliberately left out.
# MAGIC
# MAGIC Contra account = account of the largest line on the opposite side of the entry. The paper gives no tie rule, so ties go to the earliest line.

# COMMAND ----------


def biggest(side):
    s = F.when(F.col("cd_flag") == side, F.struct("amount", (-F.col("line_no")).alias("neg"), "gl_account"))
    return F.max(s)["gl_account"]


contra = lines.groupBy("posting_id").agg(biggest("D").alias("top_debit"), biggest("C").alias("top_credit"))
hour = F.hour("entered_at") + F.minute("entered_at") / 60
dow = F.weekday("entered_at")  # Monday = 0

features = (
    lines.join(contra, "posting_id")
    .withColumn("contra_account", F.when(F.col("cd_flag") == "D", F.col("top_credit")).otherwise(F.col("top_debit")))
    .select(
        "line_no", "posting_id", "gl_account", "contra_account", "cd_flag", "user",
        F.coalesce(F.col("tax_rate").cast("string"), F.lit("none")).alias("tax_code"),
        F.log1p(F.abs(F.col("amount").cast("double"))).alias("log_amount"),
        F.col("entry_lag_days").cast("double").alias("entry_lag"),
        (F.col("amount") % 10 == 0).cast("double").alias("round_amount"),
        F.sin(2 * math.pi * hour / 24).alias("hour_sin"), F.cos(2 * math.pi * hour / 24).alias("hour_cos"),
        F.sin(2 * math.pi * dow / 7).alias("dow_sin"), F.cos(2 * math.pi * dow / 7).alias("dow_cos"),
    )
)
save(features, "gold_line_features")
features = spark.table(tbl("gold_line_features"))
assert features.count() == lines.count(), "The contra join changed the row count"
assert features.filter("contra_account IS NULL").count() == 0, "Some lines have no opposite side"
display(features.limit(10))
