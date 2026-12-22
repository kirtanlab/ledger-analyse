# Ledger Risk Agent

**Journal entry testing with machine learning and an AI agent, built on Databricks.**

Auditors test journal entries to find errors and fraud, but rule-based tests flag far more entries than anyone can review. This project asks a practical question: *if a reviewer can only look at a fixed number of entries, how do we make sure they are the right ones?*

It reproduces published research on a public synthetic ledger, then wraps the method in an agent that validates the data, runs the tests, ranks every entry and explains each flag in plain English, with a person signing off at the end.

> Personal learning project. Synthetic, public data only. Not affiliated with or endorsed by any firm.

## Status

| Stage | State |
|---|---|
| Prototype notebooks | Done, tested on a mock ledger |
| Project setup | **In progress** |
| Data pipeline | Not started |
| Rules and scoring | Not started |
| Agent and review app | Not started |

## Documentation

| Document | Purpose |
|---|---|
| [Project brief](docs/00_project_brief.md) | What we are building, for whom, and how we judge success |
| [Workspace setup](docs/01_workspace_setup.md) | Step-by-step setup of tools, workspace and data |
| [Decision log](docs/decision_log.md) | Every significant choice, with the reason |
| [Progress log](docs/progress_log.md) | What was done, when, and what was learned |

## Repository layout

```
ledger-risk-agent/
├── databricks.yml            Bundle config: what gets deployed, to which environment
├── resources/                Job and pipeline definitions
├── src/
│   ├── ledger_risk/          Python package: rules, scoring and agent tools (tested)
│   └── notebooks/            Notebooks deployed to Databricks
├── notebooks/prototype/      First proof of concept, kept for reference
├── scripts/                  One-off setup scripts
├── tests/                    Automated tests, run on every pull request
└── docs/                     Project documentation
```

## Quick start

1. Follow [docs/01_workspace_setup.md](docs/01_workspace_setup.md).
2. Install locally and run the tests:
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -e ".[dev]"
   pytest
   ```
3. Deploy and run the smoke test:
   ```bash
   databricks bundle validate
   databricks bundle deploy -t dev
   databricks bundle run smoke_test -t dev
   ```

## Data and research credits

- **Dataset:** Gronewald, J., Stephan, S., Rombach, A., & Fettke, P. (2026). *DIB General Ledger Data*. Zenodo. https://doi.org/10.5281/zenodo.22014653. CC BY 4.0.
- **Method and benchmark:** Gronewald, J., Scherer, M., & Mehdiyev, N. *Machine learning for journal entry testing: A type-aware evaluation of anomaly detectors under a review budget.* arXiv:2610.06133.

The dataset is not stored in this repository.
