# Prototype notebooks

The first proof that the idea works, kept for reference. **Not production code.**

| Notebook | What it showed |
|---|---|
| `01_ingest_and_validate.py` | The ledger loads, balances and matches the published counts |
| `02_rules_and_features.py` | The four journal entry rules can be reconciled with the paper |
| `03_detectors_and_evaluation.py` | Detectors can be scored with the paper's review-budget metrics |

Tested only on a mock ledger with the published schema, never on the real dataset. They use one schema called `jet` and do not follow the project layout in `docs/01_workspace_setup.md`.

Code moves from here into `src/` one piece at a time, with tests written first, so each move provably keeps the results unchanged.
