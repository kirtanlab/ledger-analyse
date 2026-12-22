# Decision log

One row per significant decision. Never delete a row: if a decision changes, add a new one that replaces it.

| # | Date | Decision | Why | Alternatives considered | Status |
|---|---|---|---|---|---|
| D001 | 2026-12-21 | Personal project, not tied to any employer | Freedom to publish and learn; keeps ownership simple | Internal employer project | Accepted |
| D002 | 2026-12-21 | Reproduce arXiv 2610.06133 as the core method | Published numbers give a fixed target to check against | Design a method from scratch | Accepted |
| D003 | 2026-12-21 | Use the DIB General Ledger Data | Public, labelled, CC BY 4.0, and the paper's own benchmark | Generate synthetic data myself | Accepted |
| D004 | 2026-12-21 | Start on Databricks Free Edition | No cost, covers pipelines, MLflow and serverless jobs | Paid Azure workspace | Accepted, review at agent stage |
| D005 | 2026-12-21 | One schema per layer with an environment prefix (`dev_raw`, `dev_bronze`, ...) | Free Edition has a single catalog; the prefix allows a prod set later | Separate catalogs per environment | Accepted |
| D006 | 2026-12-21 | Deploy with Databricks bundles, not by hand | Repeatable deployments, everything defined in Git | Manual notebook uploads | Accepted |
| D007 | 2026-12-21 | Keep prototype notebooks as reference, move code into `src/` with tests | Prototype was never run on real data; tests protect each move | Promote prototype as-is | Accepted |
| D008 | 2026-12-21 | Labels live in their own table and are never model inputs | Stops answers leaking into features | Keep labels in the main table | Accepted |
