# Databricks notebook source
# MAGIC %md
# MAGIC # 0 · Workspace smoke test
# MAGIC Confirms the schemas, the landing volume and the dataset exist before any real work starts.
# MAGIC Run it after `scripts/setup_workspace.sql`, or deploy it with `databricks bundle run smoke_test`.

# COMMAND ----------

dbutils.widgets.text("catalog", "workspace")
dbutils.widgets.text("env", "dev")
CATALOG = dbutils.widgets.get("catalog")
ENV = dbutils.widgets.get("env")

SCHEMAS = [f"{ENV}_{layer}" for layer in ("raw", "bronze", "silver", "gold")]
LANDING = f"/Volumes/{CATALOG}/{ENV}_raw/landing"
DATASET = "journal_entries_4203.csv"

# COMMAND ----------

existing = {r[0] for r in spark.sql(f"SHOW SCHEMAS IN {CATALOG}").collect()}
missing = [s for s in SCHEMAS if s not in existing]
assert not missing, f"Missing schemas in {CATALOG}: {missing}. Run scripts/setup_workspace.sql first."

files = {f.name for f in dbutils.fs.ls(LANDING)}
assert DATASET in files, f"{DATASET} not found in {LANDING}. Upload it there (see docs/01_workspace_setup.md)."

lines = spark.read.text(f"{LANDING}/{DATASET}").count() - 1
header = spark.read.text(f"{LANDING}/{DATASET}").first()[0]
print(f"Schemas OK: {SCHEMAS}")
print(f"Dataset OK: {lines:,} data rows (published figure: 256,232)")
print(f"Header: {header[:200]}")
