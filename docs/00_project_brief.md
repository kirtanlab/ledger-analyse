# Project brief

| | |
|---|---|
| **Project** | Ledger Risk Agent |
| **Owner** | Kirtan |
| **Status** | Draft |
| **Last updated** | 2026-12-21 |

> Items marked **Confirm** are my best reading so far. Settle each one before design starts.

## 1. One-line summary

A Databricks pipeline and AI agent that ranks every journal entry by risk, so a reviewer with limited time finds more real problems, of more kinds, than standard rule-based tests.

## 2. The problem

Journal entry testing is a required part of every financial statement audit. It is usually done with fixed rules, such as "large amounts", "posted on a weekend" or "entered late".

These rules have two weaknesses:

1. **Too many flags.** On the benchmark ledger, the four standard rules select thousands of entries, and fewer than 1 in 20 is a real anomaly for two of them.
2. **Blind spots.** Some anomaly types match no rule at all, so rules can never find them.

Machine learning can rank entries instead of just filtering them, but published results show no single method wins, and every unsupervised method misses certain anomaly types almost entirely.

## 3. Who it is for

**Primary user:** the person reviewing flagged journal entries, an auditor or audit data analyst.

**What they need:** a short, ranked list of entries worth investigating, each with a reason they can understand and check.

**Decision it supports:** *Which entries do I investigate within my review budget?*

**Confirm:** primary user and decision.

## 4. Goals

1. **Reproduce** the published benchmark results on the public ledger, in Databricks.
2. **Improve** coverage of the anomaly types that published methods miss, for example by combining rules with machine learning.
3. **Package** the method as an agent with validation, explanation, documentation and human sign-off.
4. **Learn** production-grade practice: Unity Catalog, pipelines, MLflow, bundles, CI and agents.

## 5. Scope

### Version 1 includes
- Ingesting and validating the DIB General Ledger Data
- The four standard rules (top amounts, high cash, late entry, unusual time)
- Unsupervised detectors and a supervised reference, evaluated with the paper's metrics
- An agent with five tools: validate, run rules, score, explain, draft workpaper
- A review dashboard where a person accepts or dismisses each flag

### Version 1 excludes
- Any real company, employer or client data
- Invoice or document reading
- Other audit tasks: reconciliations, vouching, financial statement tie-outs
- Multi-client production use

## 6. Success measures

| Measure | Target | Source |
|---|---|---|
| Data completeness | Line, entry and anomaly counts match the published figures exactly | Dataset article |
| Rule reconciliation | My rule populations match the paper's, or every gap is explained | Paper, Table S9 |
| Reproduction | kNN precision in the first 1,000 entries close to the published 0.215 | Paper, Table S8 |
| Improvement | More anomaly types found within 1,000 reviews than the best published unsupervised method | Paper's type-coverage metric |
| Agent behaviour | Takes the correct path in all evaluation scenarios, including bad data | My evaluation set |
| Usability | Someone with audit experience can review the top 100 flags without my help | Mock review |

**Confirm:** what "close to" means. A suggested starting point is within ±0.03.

## 7. Data

| | |
|---|---|
| **Dataset** | DIB General Ledger Data, `journal_entries_4203.csv` |
| **Source** | https://doi.org/10.5281/zenodo.22014653 |
| **Licence** | CC BY 4.0, credit required |
| **Size** | 256,232 posting lines, 102,429 journal entries, 2 fiscal years |
| **Labels** | 850 anomalous entries across 8 anomaly types |

Labels are used only for evaluation, never as model inputs.

## 8. Constraints

- Built on personal time, devices and accounts.
- Public synthetic data only.
- Databricks Free Edition first. It is serverless-only with usage quotas and limited model serving, so some agent features may need a paid workspace later.

## 9. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| The paper leaves some details open | Results differ from the paper | Log every assumption in the decision log and test alternatives |
| kNN compares every entry with every other | Too slow on large ledgers | Fit on a sample, then score everything |
| Free Edition lacks an agent feature | Agent stage blocked | Check early, keep the agent code portable |
| Building alone | Blind spots in my own work | Ask someone with audit experience to review |

## 10. Timeline

| Stage | Weeks | Ends with |
|---|---|---|
| Blueprint | 1–2 | Setup done, design note written |
| Build | 3–8 | Pipeline, rules, scoring and agent working on the benchmark |
| Prove | 9–12 | Validation report, mock review, demo |

At roughly 6–8 hours a week. **Confirm:** weekly hours.

## 11. Open questions

- [ ] Confirm primary user and decision (section 3)
- [ ] Confirm the reproduction margin (section 6)
- [ ] Confirm weekly hours (section 10)
- [ ] Check which agent features Free Edition supports
- [ ] Find someone with audit experience for the mock review
