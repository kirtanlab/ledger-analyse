# Databricks notebook source
# MAGIC %md
# MAGIC # 1 · Ingest and validate the ledger
# MAGIC Bronze → Silver for the **DIB General Ledger Data** (Gronewald et al., 2026, CC BY 4.0, doi:10.5281/zenodo.22014653).
# MAGIC
# MAGIC **Before you run:** create a Unity Catalog volume and upload `journal_entries_4203.csv` to it. Defaults expect `/Volumes/workspace/jet/raw/`.
# MAGIC
# MAGIC The point of this notebook is an audit point: no score means anything until you have shown the ledger is complete and it balances.

# COMMAND ----------

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("schema", "jet")
dbutils.widgets.text("csv_path", "/Volumes/workspace/jet/raw/journal_entries_4203.csv")

CATALOG = dbutils.widgets.get("catalog")
SCHEMA = dbutils.widgets.get("schema")
CSV_PATH = dbutils.widgets.get("csv_path")

from pyspark.sql import functions as F, Window as W

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SCHEMA}")


def tbl(name):
    return f"{CATALOG}.{SCHEMA}.{name}"


def save(df, name):
    df.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(tbl(name))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Bronze: everything as text, nothing lost
# MAGIC Types are not inferred here. Inference would turn account `0980` into `980` without warning.

# COMMAND ----------

header = spark.read.text(CSV_PATH).first()[0]
delimiter = max([",", ";", "\t", "|"], key=header.count)
print("Delimiter:", repr(delimiter))

raw = (
    spark.read.option("header", True).option("sep", delimiter).option("quote", '"').option("escape", '"')
    .csv(CSV_PATH)
    .select("*", F.col("_metadata.file_block_start").alias("_block"), F.monotonically_increasing_id().alias("_mid"))
)
# An unnamed index column is common in exported CSVs. Drop it if present.
raw = raw.drop(*[c for c in raw.columns if c.strip() == "" or c in ("_c0", "Unnamed: 0")])

# line_no = original file order. The paper breaks score ties by file position.
bronze = raw.withColumn("line_no", F.row_number().over(W.orderBy("_block", "_mid"))).drop("_block", "_mid")

EXPECTED = ["posting_id", "document_date", "posting_date", "entered_date", "gl_account", "gl_account_name",
            "amount", "cd_flag", "user", "tax_rate", "ref_id", "text",
            "promptly", "weekend", "nwh", "label", "marking", "top_n", "high_cash"]
missing = [c for c in EXPECTED if c not in bronze.columns]
assert not missing, f"Columns missing from the file: {missing}. Found: {bronze.columns}"

save(bronze.select("line_no", *EXPECTED), "bronze_journal_lines")
bronze = spark.table(tbl("bronze_journal_lines"))
display(bronze.orderBy("line_no").limit(10))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Silver: typed columns
# MAGIC A value that fails to parse becomes null and is counted in the checks below, so a wrong date format fails loudly.

# COMMAND ----------


def to_number(c):
    # "1234,56" -> "1234.56" when there is a comma and no dot
    return F.expr(f"""try_cast(
        CASE WHEN contains(`{c}`, ',') AND NOT contains(`{c}`, '.') THEN replace(trim(`{c}`), ',', '.')
             ELSE trim(`{c}`) END AS double)""")


def to_ts(c):
    s = F.trim(F.col(c))
    return F.coalesce(
        F.try_to_timestamp(s),  # ISO formats
        F.try_to_timestamp(s, F.lit("dd.MM.yyyy HH:mm:ss")),
        F.try_to_timestamp(s, F.lit("dd.MM.yyyy")),
    )


def to_flag(c):
    s = F.lower(F.trim(F.col(c)))
    return F.when(s.isin("true", "yes"), 1).when(s.isin("false", "no"), 0).otherwise(
        (to_number(c) != 0).cast("int"))


typed = bronze.select(
    "line_no",
    F.trim("posting_id").alias("posting_id"),
    F.to_date(to_ts("document_date")).alias("document_date"),
    F.to_date(to_ts("posting_date")).alias("posting_date"),
    to_ts("entered_date").alias("entered_at"),
    F.lpad(F.regexp_replace(F.trim("gl_account"), r"\.0$", ""), 4, "0").alias("gl_account"),
    "gl_account_name",
    to_number("amount").cast("decimal(18,2)").alias("amount"),
    F.upper(F.trim("cd_flag")).alias("cd_flag"),
    F.trim("user").alias("user"),
    to_number("tax_rate").alias("tax_rate"),
    "ref_id",
    "text",
).withColumn("fiscal_year", F.year("posting_date")) \
 .withColumn("entry_lag_days", F.datediff(F.to_date("entered_at"), "document_date"))

# Answers live in their own table, so they cannot slip into the features.
labels = bronze.select(
    "line_no",
    F.trim("posting_id").alias("posting_id"),
    to_flag("label").alias("label"),
    to_number("marking").cast("int").alias("marking"),
    F.col("promptly").alias("ds_promptly"),
    to_flag("weekend").alias("ds_weekend"),
    to_flag("nwh").alias("ds_nwh"),
    to_flag("top_n").alias("ds_top_n"),
    to_flag("high_cash").alias("ds_high_cash"),
)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Completeness and integrity checks
# MAGIC * **hard**: the data is unusable, so the notebook stops.
# MAGIC * **published**: compares with the figures in the dataset article. A miss usually means a truncated upload or another version.

# COMMAND ----------

checks = []


def check(name, kind, actual, expected, ok):
    checks.append((name, kind, str(actual), str(expected), bool(ok)))


must_parse = ["posting_id", "document_date", "posting_date", "entered_at", "gl_account", "amount", "cd_flag", "user"]
nulls = typed.select([F.sum(F.col(c).isNull().cast("int")).alias(c) for c in must_parse]).first().asDict()
for c, n in nulls.items():
    check(f"{c}: missing or unparseable", "hard", n, 0, n == 0)

bad_side = typed.filter(~F.col("cd_flag").isin("D", "C")).count()
check("cd_flag outside D/C", "hard", bad_side, 0, bad_side == 0)

signed = F.when(F.col("cd_flag") == "D", F.col("amount")).otherwise(-F.col("amount"))
entries = typed.groupBy("posting_id").agg(F.sum(signed).alias("net"), F.count("*").alias("n_lines"))
e = entries.agg(
    F.count("*").alias("n"),
    F.sum((F.abs("net") > 0.01).cast("int")).alias("unbalanced"),
    F.sum((~F.col("n_lines").between(2, 4)).cast("int")).alias("odd_size"),
).first()
check("entries where debits != credits", "hard", e["unbalanced"], 0, e["unbalanced"] == 0)
check("entries without 2-4 lines", "published", e["odd_size"], 0, e["odd_size"] == 0)

n_lines = typed.count()
check("posting lines", "published", n_lines, 256232, n_lines == 256232)
check("journal entries", "published", e["n"], 102429, e["n"] == 102429)

lab = labels.groupBy("posting_id").agg(
    F.max("label").alias("y"), F.countDistinct("marking").alias("k"), F.max("marking").alias("m"))
l = lab.agg(F.sum("y").alias("anom"),
            F.sum((F.col("k") > 1).cast("int")).alias("mixed"),
            F.sum((F.col("y") != (F.col("m") > 0).cast("int")).cast("int")).alias("clash")).first()
check("anomalous entries", "published", l["anom"], 850, l["anom"] == 850)
check("entries with more than one marking", "published", l["mixed"], 0, l["mixed"] == 0)
check("label disagrees with marking", "published", l["clash"], 0, l["clash"] == 0)

neg_lag = typed.filter("entry_lag_days < 0").count()
check("lines entered before the document date", "published", neg_lag, 0, neg_lag == 0)

checks_df = spark.createDataFrame(checks, "check_name string, kind string, actual string, expected string, passed boolean")
save(checks_df, "silver_checks")
display(checks_df)

hard_fails = [c[0] for c in checks if c[1] == "hard" and not c[4]]
assert not hard_fails, f"Hard checks failed, silver not written: {hard_fails}"
soft_fails = [c[0] for c in checks if c[1] == "published" and not c[4]]
print("WARNING, differs from the published figures:" if soft_fails else "All checks passed.", soft_fails or "")

# COMMAND ----------

save(typed, "silver_journal_lines")
save(labels, "silver_labels")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Trial balance
# MAGIC This one is **derived from the ledger itself**, so it proves arithmetic, not completeness. On a real audit you would tie it to a trial balance obtained independently, and test posting IDs for gaps.

# COMMAND ----------

lines = spark.table(tbl("silver_journal_lines"))
tb = lines.groupBy("fiscal_year", "gl_account").agg(
    F.first("gl_account_name", ignorenulls=True).alias("gl_account_name"),
    F.sum(F.when(F.col("cd_flag") == "D", F.col("amount")).otherwise(0)).alias("debits"),
    F.sum(F.when(F.col("cd_flag") == "C", F.col("amount")).otherwise(0)).alias("credits"),
    F.count("*").alias("n_lines"),
).withColumn("net", F.col("debits") - F.col("credits"))
save(tb, "silver_trial_balance")
display(spark.table(tbl("silver_trial_balance")).orderBy("fiscal_year", "gl_account"))
