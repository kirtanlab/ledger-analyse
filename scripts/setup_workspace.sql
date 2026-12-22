-- Run once in the Databricks SQL editor (or a notebook cell with %sql).
-- Creates the dev schemas and the landing volume. Change dev_ to prod_ when you add a prod environment.

USE CATALOG workspace;

CREATE SCHEMA IF NOT EXISTS dev_raw    COMMENT 'Landing zone: files exactly as downloaded';
CREATE SCHEMA IF NOT EXISTS dev_bronze COMMENT 'Raw ledger as text, nothing dropped';
CREATE SCHEMA IF NOT EXISTS dev_silver COMMENT 'Typed and validated ledger, labels kept separate';
CREATE SCHEMA IF NOT EXISTS dev_gold   COMMENT 'Rule hits, features, scores and review queue';

CREATE VOLUME IF NOT EXISTS dev_raw.landing COMMENT 'Upload journal_entries_4203.csv here';

SHOW SCHEMAS LIKE 'dev_*';
