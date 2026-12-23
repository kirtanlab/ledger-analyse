# Learning map: what each backlog item teaches

| | |
|---|---|
| **Companion to** | AITS improvement backlog, version 3 |
| **Purpose** | For each item, what you learn in Databricks, PySpark and SQL, and finance and audit, plus how to describe it in an interview |
| **Last updated** | 2026-12-23 |

---

## Before you use this in an interview

- **Only claim what you have built.** Interviewers probe. Every line below starts with "once you've built it" for a reason.
- **Use real numbers.** Lines with `[X]` need your own measured results. A modest true number beats an impressive guess.
- **Keep work details confidential.** Describe skills and outcomes in general terms, such as "a Big Four audit analytics team" or "a tool that scores journal entries." Never give client names, internal tool internals or engagement data.
- **The personal project is safe to show in full.** It uses public synthetic data, so you can share the repo and demo it. Where a column says you can practise in the personal project, that's your public proof.

---

## Skill tracks at a glance

| Track | Items | What it makes you |
|---|---|---|
| **A · Data quality and reconciliation** | 2, 8, 11, 6 | A data engineer who understands audit evidence |
| **B · Financial logic** | 13, 15, 12 | Someone who can turn accounting rules into tested code |
| **C · Analytics and ML** | 1, 4, 5, 10, 16 | A data engineer who can do applied ML at scale |
| **D · Agents and AI** | 14, 3 | An engineer who builds reliable AI on governed data |
| **E · Apps and reporting** | 9, 7 | Someone who closes the loop to business users |

**Suggested learning order:** 2 → 8 → 14 → 4 → 13 → 1 → 11 → 5 → 15 → 3 → 12 → 16 → 10. It follows the backlog phases, and each item reuses skills from the one before.

---

## Track A · Data quality and reconciliation

### Item 2 · Automated data validation

| Area | What you learn |
|---|---|
| **Databricks** | Lakeflow Declarative Pipelines and expectations (warn, drop or fail a run); Delta table constraints (`NOT NULL`, `CHECK`); Unity Catalog volumes; data quality metrics in the pipeline event log |
| **PySpark and SQL** | Null and type profiling with `try_cast`; duplicate detection with window functions (`row_number` over a key); balance checks with `groupBy` and conditional sums; date validation |
| **Finance and audit** | Double-entry bookkeeping and journal entry structure; posting, document and entry dates; **completeness and accuracy of information produced by the entity (IPE)**, a core audit requirement |
| **Personal project** | ✅ Yes, on the DIB ledger |
| **Certification link** | Directly covers Databricks Data Engineer Associate topics: declarative pipelines, expectations and Unity Catalog |

**Once you've built it:** "I built a validation gate in Databricks that checks every general ledger extract before risk scoring: completeness, balance, duplicates and date validity, using pipeline expectations. It catches data issues that previously caused reruns, about [X] per [period]."

### Item 8 · Automated reconciliation, including multi-source

| Area | What you learn |
|---|---|
| **Databricks** | Lakeflow Jobs with task dependencies; Delta time travel to reproduce the exact data behind a result; parameterized jobs per engagement |
| **PySpark and SQL** | Full outer joins to find records on one side only; aggregation at different grains; tolerance thresholds; multi-source joins across billing, GL, payment and operational data; broadcast joins for small reference tables |
| **Finance and audit** | **General ledger vs trial balance**; roll-forward logic (opening balance + activity = closing balance); cut-off; the completeness assertion; why reconciliation is evidence |
| **Personal project** | ✅ Partly: you can reconcile the ledger to a trial balance you derive, and plant breaks to find |
| **Certification link** | Jobs, orchestration and Delta features |

**Once you've built it:** "I built standardized GL-to-trial-balance and multi-source reconciliations as parameterized Databricks jobs, reproducible through Delta time travel. They replaced [X] hours of manual reconciliation per engagement."

### Item 11 · Batch entry handling

| Area | What you learn |
|---|---|
| **Databricks** | Handling skewed data, where one batch holds thousands of lines; adaptive query execution |
| **PySpark and SQL** | Window functions over large groups; grouping related lines by reference fields; graph-style grouping (connected components) when lines link indirectly; allocation logic |
| **Finance and audit** | Batch, recurring and allocation journals; contra accounts; why debit–credit pairing matters for risk tests |
| **Personal project** | ⚠️ Partly: the DIB ledger has only 2–4 lines per entry, so you'd need to create synthetic batches |

**Once you've built it:** "I solved debit–credit pairing for complex batch journals, which made account-combination risk tests reliable for entries with hundreds of lines."

### Item 6 · Automated workpaper generation

| Area | What you learn |
|---|---|
| **Databricks** | Writing outputs to volumes; scheduled jobs producing documents |
| **PySpark and Python** | Generating Excel and Word files from Python (`openpyxl`, `python-docx`); templating; optionally Copilot for Office integration |
| **Finance and audit** | **Audit documentation standards**: what a workpaper must show, tick marks, CAATs documentation, reviewer sign-off |
| **Personal project** | ✅ Yes: generate a testing workpaper from your benchmark results |

**Once you've built it:** "I replaced a manual workpaper step with an automated, template-driven process, cutting [X] hours per engagement while keeping documentation consistent."

---

## Track B · Financial logic

### Item 13 · Recalculation templates

| Area | What you learn |
|---|---|
| **Databricks** | Reusable, parameterized templates; testing financial logic in CI |
| **PySpark and SQL** | Generating schedules with `sequence` and `explode`; decimal precision and rounding (never floats for money); vectorized calculations instead of slow row-by-row functions |
| **Finance and audit** | **Day-count conventions** (actual/365, 30/360); amortization schedules; effective interest method (IFRS 9); lease schedules (IFRS 16); pricing and fee terms; why recalculation proves arithmetic but not existence |
| **Personal project** | ⚠️ Needs synthetic loan or contract data, which is easy to generate |

**Once you've built it:** "I built tested recalculation templates for interest, amortization, revenue and fees, including day-count conventions and the effective interest method, replacing engagement-by-engagement workflows."

### Item 15 · Unrecorded liabilities search

| Area | What you learn |
|---|---|
| **Databricks** | Combining several subledgers in one governed model |
| **PySpark and SQL** | Date-range joins (payment date vs service period); fuzzy matching of vendor names; cut-off logic |
| **Finance and audit** | **Accruals and cut-off**; the completeness assertion for liabilities; the subsequent disbursements test; the accounts payable cycle |
| **Personal project** | ⚠️ Needs synthetic AP and payment data |

**Once you've built it:** "I automated the search for unrecorded liabilities by matching post-year-end payments to service periods. It covers [X]% of subsequent payments instead of a sample."

### Item 12 · Expectation-based tests

| Area | What you learn |
|---|---|
| **Databricks** | MLflow for tracking models; scheduled forecasting |
| **PySpark and Python** | Regression and forecasting; building expectations from independent drivers; precision thresholds |
| **Finance and audit** | **Substantive analytical procedures**: forming an independent expectation, setting a threshold, investigating differences; fraud risk and management override |
| **Personal project** | ⚠️ Partly: two fiscal years allow simple expectations, but richer data helps |

**Once you've built it:** "I built expectation-based tests that compare recorded amounts with independent predictions, catching errors that look normal to anomaly detection."

---

## Track C · Analytics and ML

### Item 1 · Automated data mapping

| Area | What you learn |
|---|---|
| **Databricks** | Vector Search for similarity; MLflow; storing mappings as governed reference tables |
| **PySpark and Python** | String similarity (`levenshtein`, `soundex`); text embeddings; combining match signals into a confidence score; human-in-the-loop feedback |
| **Finance and audit** | **Chart of accounts structure**; account classes; mapping accounts to financial statement lines |
| **Personal project** | ✅ Partly: map the DIB accounts to a standard chart of accounts |

**Once you've built it:** "I built mapping suggestions from prior-year configurations using string similarity and embeddings. Analysts accept [X]% without changes, cutting setup time."

### Item 4 · Prior-year comparison

| Area | What you learn |
|---|---|
| **Databricks** | Keeping history: Delta time travel and slowly changing dimensions (SCD Type 2) |
| **PySpark and SQL** | Year-on-year joins; z-scores and significance tests; seasonality |
| **Finance and audit** | **Risk assessment and analytical review**; seasonality; how year-end patterns repeat |
| **Personal project** | ✅ Yes: the DIB ledger has two fiscal years |

**Once you've built it:** "I built year-over-year risk comparisons with statistical tests, so recurring patterns are recognized and real changes stand out."

### Item 5 · Automated exception grouping

| Area | What you learn |
|---|---|
| **Databricks** | Spark MLlib; pandas UDFs for Python models at scale |
| **PySpark and Python** | Feature vectors; clustering (k-means, DBSCAN); choosing and validating the number of groups |
| **Finance and audit** | **Populations, stratification and sampling** in audit; reviewing similar items together |
| **Personal project** | ✅ Yes: cluster your flagged entries |

**Once you've built it:** "I grouped risk flags with clustering, so reviewers handle similar exceptions together, cutting review time by [X]."

### Item 16 · Related-party matching

| Area | What you learn |
|---|---|
| **Databricks** | Entity resolution at scale |
| **PySpark and Python** | Fuzzy matching on names, addresses and bank accounts; blocking to avoid comparing everything with everything; graph analysis to find indirect links |
| **Finance and audit** | **Related-party disclosures (IAS 24)**; master data controls; fraud schemes involving related entities |
| **Personal project** | ⚠️ Needs synthetic master data |

**Once you've built it:** "I built entity-resolution matching between vendor master data and known related parties, using fuzzy and graph-based matching, surfacing likely undisclosed relationships for follow-up."

### Item 10 · Feedback-based analytics

| Area | What you learn |
|---|---|
| **Databricks** | Lakehouse Monitoring; model drift; collecting decisions as training labels |
| **PySpark and Python** | Analysing reviewer decisions; active learning; measuring false-positive rates over time |
| **Finance and audit** | **False-positive management**; methodology governance (why changes need approval) |
| **Personal project** | ✅ Partly: simulate reviewer decisions with the benchmark labels |

**Once you've built it:** "I used reviewer decisions to identify recurring legitimate exceptions and proposed rule changes for methodology approval, reducing unnecessary investigation."

---

## Track D · Agents and AI

### Item 14 · Issue investigation and data requests

| Area | What you learn |
|---|---|
| **Databricks** | Databricks agent framework or Agent Bricks; Unity Catalog functions as agent tools; MLflow tracing and agent evaluation; AI Gateway; Genie spaces |
| **PySpark and Python** | Designing tools with clear inputs, outputs and errors; the reason–act loop; guardrails (read-only access, step limits); evaluation scenarios |
| **Finance and audit** | **Root causes of reconciliation breaks:** cut-off, mapping errors, duplicates, currency, missing periods |
| **Personal project** | ✅ Yes: plant problems in the ledger and let the agent find them |

**Once you've built it:** "I built an AI agent that investigates failed data checks using read-only, tested query tools. It finds the root cause and drafts the data request, and a person approves it. Analysts confirmed [X]% of its findings."

### Item 3 · Better risk explanations

| Area | What you learn |
|---|---|
| **Databricks** | Structured LLM outputs; groundedness evaluation in MLflow |
| **PySpark and Python** | Extracting score drivers (feature contributions, such as SHAP); constraining an LLM to supplied facts; measuring hallucination |
| **Finance and audit** | **Fraud risk indicators**; why auditors must be able to explain a selection |
| **Personal project** | ✅ Yes: explain why your kNN flagged each entry |

**Once you've built it:** "I built plain-language explanations of risk flags, grounded only in the model's own score drivers, with an evaluation that checks every explanation against the facts."

---

## Track E · Apps and reporting

### Item 9 · Enhanced dashboards

| Area | What you learn |
|---|---|
| **Databricks** | Databricks SQL warehouses; AI/BI dashboards; Power BI connected to Databricks |
| **Modelling** | Star schemas for reporting; DAX measures, building on your Power BI certification |
| **Finance and audit** | Reporting by account, period, entity and risk category |
| **Personal project** | ✅ Yes: a dashboard over your benchmark results |

**Once you've built it:** "I built risk reporting on Databricks for audit teams, sliced by account, period, entity and risk category."

### Item 7 · Interactive exception investigation

| Area | What you learn |
|---|---|
| **Databricks** | Databricks Apps; writing user decisions back to Delta |
| **Python** | A simple web app (Streamlit or Dash); audit trail of who decided what and when |
| **Finance and audit** | **Exception tracking and audit evidence**; reviewer accountability |
| **Personal project** | ✅ Yes: the review queue for your benchmark |

**Once you've built it:** "I built a review app where auditors investigate flagged transactions, with every decision written back to Delta as audit evidence."

---

## Skills you learn across every item

| Skill | Where it shows up |
|---|---|
| **Unity Catalog governance:** permissions, lineage, volumes | Every item |
| **CI/CD with Databricks bundles and GitHub Actions** | Every item |
| **Testing PySpark code** with pytest and small fixed datasets | Every item |
| **Performance:** partitioning, liquid clustering, broadcast joins, data skew | Items 8, 11, 16 |
| **MLflow:** experiments, tracing, evaluation | Items 1, 3, 5, 10, 12, 14 |
| **Explaining audit concepts to engineers, and engineering to auditors** | Every item, and often the most valued in interviews |

---

## The strongest interview story

Pick **items 2, 8 and 14 together.** They form one story:

> "Risk-scoring tools are only as good as their input data. I built a data readiness gate on Databricks: validation and reconciliation as tested pipelines, then an AI agent that investigates failures and drafts the fix request for a person to approve. It shows I know where AI belongs, and where plain, repeatable code is the right answer."

It covers data engineering, audit knowledge and AI, and you can demonstrate it end to end from your personal project.
