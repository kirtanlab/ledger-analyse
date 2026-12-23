# AITS improvement backlog

| | |
|---|---|
| **Source** | Suggestions gathered from colleagues, a review of AITS capabilities and limitations, and an AITS–Alteryx comparison of 28 audit cases from colleagues and online sources |
| **Status** | Draft for discussion |
| **Version** | 3 |
| **Last updated** | 2026-12-23 |

**Current effort** and **Owner** are placeholders until the team confirms them. Effort splits are rough estimates of build effort, not measured figures.

## What changed in version 3

- Added the **AITS–Alteryx comparison of 28 audit cases** (section 9), with a Databricks role for each
- Added two items: **15** unrecorded liabilities search and **16** related-party matching
- Widened **13** recalculation to a template family: interest, revenue, fees and amortization
- Widened **8** reconciliation to include multi-source reconciliation
- Added a **recommended platform** for every item: AITS, Alteryx, Databricks or auditor judgment
- Added a platform guide: when to use Alteryx and when to use Databricks

## What changed in version 2

- Grouped the work into a three-phase solution, the **AITS Assurance Layer**
- Added four items: **11** batch entry handling, **12** expectation-based tests, **13** automated recalculation and **14** issue investigation and data requests
- Moved **5** exception grouping from P3 to P2, as part of triage
- Put **7** and **9** on hold until overlap with MindBridge is checked
- Added the build approach for each item: plain code, workflow or agent
- Added effort split and platform for each item
- Added AITS core capabilities and known limitations, each linked to the items that address it

---

## 1. Solution overview: the AITS Assurance Layer

AITS and MindBridge already do the scoring. This backlog does not replace them. It strengthens the steps **before** scoring (is the data complete and correct?) and **after** scoring (can auditors work through the results quickly?).

| Phase | Name | Purpose | Items |
|---|---|---|---|
| **1** | **Data readiness gate** | Check every extract before AITS runs, investigate failures and produce a readiness report | 2, 8, 14, 1, 11 |
| **2** | **Explain and triage** | Make results easier to interpret and review, and automate the most common evidence searches | 6, 3, 4, 5, 15 |
| **3** | **Learn and extend** | Learn from reviewer decisions, and add tests anomaly detection cannot do | 10, 13, 12, 16 |
| **On hold** | | Confirm the need first | 9, 7 |

**Guiding principle:** agents run the process, code does the maths, people sign off.

**Division of labour:** AITS finds what is unusual, custom logic in Alteryx or Databricks computes what is specific, and auditors decide what is true.

### Platform guide

| Use Alteryx for | Use Databricks for |
|---|---|
| One-off, engagement-specific logic | Standardized procedures repeated across many engagements |
| Analysts who build visually without code | Large volumes, version control, governed data and an audit trail |
| Existing workflows that work well | Anything agents call as tools, and the Data Studio Genie platform |

Databricks is where repeated Alteryx logic becomes standardized, governed and agent-ready. It is not positioned as an Alteryx replacement.

## 2. Priority key

| Priority | Meaning |
|---|---|
| **P1 · Quick win** | High value, no methodology change. Start now. |
| **P2 · Strategic** | High value, needs methodology or template sign-off. Start the approval conversation now. |
| **P3 · Later** | High long-term value, high effort or methodology-led. Plan after phase 1 proves itself. |
| **On hold** | May duplicate an existing tool. Validate the need first. |

## 3. Build approach key

| Approach | Meaning |
|---|---|
| **Code** | Same steps every time, no AI. Results are fully repeatable. |
| **Workflow** | Fixed sequence of steps, with an LLM doing one part, such as writing a summary. |
| **Agent** | The model chooses the next step based on what it finds. Used only where the path cannot be known in advance. |

---

## 4. Summary

| Rank | # | Improvement | Phase | Priority | Value | Effort | Methodology approval | Build approach | Platform |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | Automated data validation | 1 | P1 | High | Low | No | Code | Databricks |
| 2 | 8 | Automated reconciliation, including multi-source | 1 | P1 | High | Low–medium | No | Code | Databricks |
| 3 | 14 | Issue investigation and data requests | 1 | P1 | High | Medium | No | **Agent** + workflow | Databricks, optional Copilot |
| 4 | 1 | Automated data mapping | 1 | P1 | High | Medium | No | Workflow | Databricks |
| 5 | 11 | Batch entry handling | 1 | P1 | High | Medium–high | Partly | Code | Databricks |
| 6 | 6 | Automated workpaper generation | 2 | P2 | High | Medium | Yes | Workflow | Databricks + Copilot or Office files |
| 7 | 3 | Better risk explanations | 2 | P2 | High | Medium | Yes | Workflow | Databricks |
| 8 | 15 | Unrecorded liabilities search | 2 | P2 | High | Medium | Partly | Code + **agent** for evidence | Databricks |
| 9 | 4 | Prior-year comparison | 2 | P2 | Medium–high | Medium | Partly | Code | Databricks |
| 10 | 5 | Automated exception grouping | 2 | P2 | Medium | Medium–high | Partly | **Agent** (light) | Databricks |
| 11 | 10 | Feedback-based analytics | 3 | P3 | High, long-term | High | Yes | **Agent** | Databricks |
| 12 | 13 | Recalculation templates: interest, revenue, fees, amortization | 3 | P3 | Medium–high | Medium | Partly | Workflow | Databricks; Alteryx for one-offs |
| 13 | 15 | Unrecorded liabilities search | 45% | 20% | 25% | 10% | Databricks |
| 16 | Related-party matching | 40% | 45% | 5% | 10% | Databricks |
| 12 | Expectation-based tests | 3 | P3 | High | High | Yes | Code | Databricks |
| 14 | 16 | Related-party matching | 3 | P3 | Medium–high | Medium–high | Yes | Code | Databricks |
| 15 | 9 | Enhanced dashboards | On hold | On hold | Medium | Low–medium | No | Code | Power BI |
| 16 | 7 | Interactive exception investigation | On hold | On hold | Medium | High | No | Code | Power BI or Databricks App |

---

## 5. Full register

Items 1–10 keep the original wording from colleagues, except where noted. Items 11–14 came from the capabilities and limitations review, and 15–16 from the 28-case comparison.

| Rank | # | Improvement | Current approach | Proposed enhancement | Benefit | Current effort | Owner | Dependency | Success measure |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | Automated data validation | Data is reviewed and prepared before processing. | Introduce automated checks for missing fields, duplicates, unbalanced entries and invalid dates. | Identify data issues earlier. | TBD (hrs per engagement) | Build: data team · Approve: data manager | None | Data issues caught before processing; reruns avoided |
| 2 | 8 | Automated reconciliation | Completeness and accuracy procedures are required for input data. | Build standardized reconciliation reports comparing source data with processed populations. *Added in v3:* GL-to-TB reconciliation and multi-source reconciliation across billing, GL, payment and operational data. | Strengthen data reliability. | TBD | Build: data team · Approve: data manager | Access to source totals or trial balance | Share of engagements with an automated reconciliation report; unreconciled differences found |
| 3 | 14 | Issue investigation and data requests | Analysts trace failed checks and reconciliation differences by hand, then write requests to engagement teams. | An agent investigates failed checks using read-only drill-down queries and reports the likely cause with evidence. A workflow drafts the data request; a person approves and sends it. | Cut the time spent tracing data issues and chasing missing data. | TBD | Build: data team · Approve: data manager | Items 2 and 8 in place; approved LLM and agent platform | Time to resolve a failed check; share of agent findings confirmed correct by analysts |
| 4 | 1 | Automated data mapping | Engagement teams complete the AITS Setup Workbook and map GL fields and accounts. | Automatically suggest field and account mappings based on prior-year configurations. | Reduce repetitive setup work. | TBD | Build: data team · Approve: data manager | Prior-year setup workbooks stored in a usable form | Share of suggested mappings accepted without change; setup time |
| 5 | 11 | Batch entry handling | Large batch journals are processed like any other entry, so debit–credit relationships are unclear. | Identify batch journals, split them into logical sub-entries where reference fields allow, or score them separately with their own rules. | More reliable risk scores and account-combination tests for complex entries. | TBD | Build: data team · Approve: data manager, with methodology input on scoring | Reference fields in the extract that link related lines | Share of batch lines assigned to a clear debit–credit pair; false flags on batch entries |
| 6 | 6 | Automated workpaper generation | CDST uses an Alteryx routine to populate parts of the AITS Testing Workpaper. | Integrate AITS results directly with standardized audit workpapers. | Reduce manual processing. | TBD | Build: data team · Approve: audit methodology | Approved workpaper template | Workpaper sections filled automatically; manual edits needed |
| 7 | 3 | Better risk explanations | AITS provides risk scores and control-point results. | Generate plain-language explanations of why transactions were flagged. | Help auditors interpret results faster. | TBD | Build: data team · Approve: audit methodology | **AITS must expose its score drivers**; explanations come only from them | Share of explanations auditors accept as accurate; review time per flag |
| 8 | 15 | Unrecorded liabilities search | Auditors review payments made after year-end for obligations that belonged in the prior period. | Match post-year-end payments and invoices to service periods, flag items that should have been accrued, and let an agent gather supporting evidence for auditor review. | Faster, more complete search for unrecorded liabilities. | TBD | Build: data team · Approve: engagement leads and methodology | AP subledger, payment data and invoice dates after year-end | Share of subsequent payments tested; unrecorded liabilities found |
| 9 | 4 | Prior-year comparison | Results are reviewed for each analysis period. | Compare risk patterns across years and highlight significant changes. | Improve risk assessment. | TBD | Build: data team · Approve: engagement leads | Prior-year results kept in a comparable format; agreed definition of "significant" | Significant changes highlighted and confirmed useful by teams |
| 10 | 5 | Automated exception grouping | Engagement teams identify subgroups based on transaction characteristics. | Suggest groups of transactions sharing similar risk characteristics. | Reduce manual analysis. | TBD | Build: data team · Approve: engagement leads | Agreement on how groups may be used in testing | Share of suggested groups teams use; analysis time |
| 11 | 10 | Feedback-based analytics | AITS applies predefined statistical, machine-learning and rules-based control points. | Analyze recurring legitimate exceptions to suggest improvements for future analyses, subject to methodology approval. | Reduce unnecessary investigation. | TBD | Build: data team · Approve: audit methodology | Reviewer decisions recorded consistently across engagements | Fall in exceptions closed as legitimate |
| 12 | 13 | Recalculation templates | AITS does not recalculate amounts; Alteryx workflows are built per engagement where required. | Standard, reusable recalculation templates for interest, revenue, fees and amortization schedules, comparing expected with recorded amounts. Note: recalculation proves the arithmetic, not that a transaction exists. | Detect calculation errors AITS cannot see. | TBD | Build: data team · Approve: audit methodology on which areas | Source terms available as data, or documents that can be read reliably | Differences found; recalculation time saved |
| 13 | 12 | Expectation-based tests | AITS compares transactions with each other, so consistent errors and normal-looking fraud can pass. | Compare recorded amounts with independent expectations, such as volumes × prices or contract terms. | Catch errors that look normal to anomaly detection. | TBD | Build: data team with audit methodology · Approve: audit methodology | Independent data sources; methodology design | Errors found that AITS did not flag |
| 14 | 16 | Related-party matching | Related parties are identified through inquiry and manual review. | Match vendor and customer master data against known related parties by name, address and bank account, and flag likely matches. | Surface possible undisclosed related-party transactions for follow-up. | TBD | Build: data team · Approve: audit methodology | Related-party list; vendor and customer master data | Likely matches found and confirmed by auditors |
| 15 | 9 | Enhanced dashboards | MindBridge provides risk visualizations and transaction drill-down. | Add customizable Power BI reporting by account, period, entity and risk category. | Improve communication of results. | TBD | Build: data team · Approve: data manager | **Confirm what MindBridge cannot already show** | Dashboards used per engagement; user feedback |
| 16 | 7 | Interactive exception investigation | Auditors investigate medium- and high-risk transactions. | Provide enhanced filtering, transaction comparisons and investigation tracking. | Improve audit efficiency. | TBD | Build: data team · Approve: data manager | **Confirm overlap with MindBridge drill-down** | Investigation time per transaction; items tracked to closure |

---

## 6. Build effort and platform

Share of build effort by type of work. Rough estimates.

| # | Improvement | Data engineering | Analytics and ML | LLM and agent logic | Integration | Platform |
|---|---|---|---|---|---|---|
| 2 | Data validation | 85% | 5% | 0% | 10% | Databricks |
| 8 | Reconciliation, including multi-source | 75% | 15% | 0% | 10% | Databricks |
| 14 | Issue investigation and data requests | 40% | 10% | 40% | 10% | Databricks, optional Copilot for email drafts |
| 1 | Data mapping | 20% | 40% | 30% | 10% | Databricks |
| 11 | Batch entry handling | 50% | 40% | 0% | 10% | Databricks |
| 6 | Workpaper generation | 30% | 0% | 20% | 50% | Databricks + Copilot or Office files |
| 3 | Risk explanations | 30% | 30% | 35% | 5% | Databricks |
| 4 | Prior-year comparison | 40% | 40% | 15% | 5% | Databricks |
| 5 | Exception grouping | 15% | 55% | 25% | 5% | Databricks |
| 10 | Feedback analytics | 20% | 60% | 15% | 5% | Databricks |
| 13 | Recalculation templates | 45% | 15% | 30% | 10% | Databricks + document reading; Alteryx for one-offs |
| 15 | Unrecorded liabilities search | 45% | 20% | 25% | 10% | Databricks |
| 16 | Related-party matching | 40% | 45% | 5% | 10% | Databricks |
| 12 | Expectation-based tests | 35% | 50% | 5% | 10% | Databricks |
| 9 | Dashboards | 30% | 10% | 0% | 60% | Power BI |
| 7 | Investigation screens | 30% | 10% | 10% | 50% | Power BI or Databricks App |

**Across the backlog, roughly two-thirds is data engineering and analytics.** The LLM and agent layer is about a quarter, and integration about a tenth.

---

## 7. AITS core capabilities

What AITS does today, its own stated limitation, and the backlog items that reduce that limitation.

| Transaction characteristic | AITS capability | Important limitation | Items that help |
|---|---|---|---|
| Duplicate journal entries | Detects entries matching defined duplicate criteria | Legitimate recurring entries may also match | 10, 4 |
| Unusual transaction amounts | Identifies amounts that differ from typical patterns | Unusual amounts may be valid | 3, 4 |
| Rare account combinations | Detects uncommon debit-credit pairings | Rare does not necessarily mean incorrect | 3, 1, 11 |
| Unbalanced journal entries | Identifies debit-credit imbalances in the analyzed data | A balanced entry can still be fraudulent | 2, 12 |
| Complex journal entries | Identifies structurally complicated postings | Complexity alone does not indicate an error | 11, 3 |
| Unusual posting dates | Flags entries meeting configured date criteria | Legitimate year-end entries may trigger | 4, 10 |
| Suspicious descriptions | Searches for configured keywords | Depends on available descriptions and selected keywords | 2 |
| Unusual account trends | Identifies changes in posting patterns | A legitimate business change may explain the result | 4, 3 |

**Note:** "unbalanced entries" appears twice in this system. In AITS it is a risk test on individual entries. In item 2 it is a data check: many unbalanced entries usually mean a broken extract, which should be fixed before scoring.

---

## 8. Known limitations

The eight limitations of the current system, grouped by how they can be addressed.

| # | Limitation | Explanation | Example | Group | Addressed by |
|---|---|---|---|---|---|
| 3 | Missing transactions | AITS cannot reliably identify transactions absent from the input data without independent completeness information. | 200 transactions missing from the GL extract. | **A · Bad inputs** | 8, 14 |
| 4 | Incorrect account mapping | Incorrect mapping can distort risk scores and hide unusual account combinations. | Different GL accounts incorrectly grouped under one category. | **A · Bad inputs** | 1, 2 |
| 5 | Complex batch entries | Complicated journal structures can make debit-credit relationships difficult to identify accurately. | A batch journal containing hundreds of debit and credit entries. | **A · Bad inputs** | 11 |
| 6 | Legitimate unusual transactions | AITS may flag valid transactions as high risk (false positives). | A legitimate one-time acquisition adjustment. | **B · Limits of anomaly detection** | 3, 4, 5, 10 (reduce, not remove) |
| 1 | Fraud resembling normal transactions | Fraudulent entries may receive low-risk scores if they follow normal patterns. | Fake revenue recorded using regular accounts and typical amounts. | **B · Limits of anomaly detection** | 12 |
| 7 | Errors in routine transactions | Incorrect transactions may go undetected when their characteristics are consistent with normal activity. | Recurring invoices consistently recorded at incorrect amounts. | **B · Limits of anomaly detection** | 12 |
| 2 | Incorrect calculations | AITS does not independently recalculate amounts to verify mathematical accuracy. | Interest recorded as $12,000 when the correct amount is $10,500. | **C · Outside the tool's scope** | 13 |
| 8 | Errors requiring business context | AITS cannot independently establish whether transactions comply with contracts or accounting requirements. | Revenue recognized before contractual performance obligations are satisfied. | **C · Outside the tool's scope** | Auditor judgment; audit-lane tools such as accounting memos |

- **Group A** is data work. Phase 1 addresses all three.
- **Group B** cannot be fixed by better anomaly scoring. False positives can be reduced; normal-looking errors need a different kind of test (item 12).
- **Group C** needs procedures outside AITS. Recalculation is partly automatable; business context stays with auditors.

---

## 9. AITS and Alteryx across 28 audit cases

Collected from colleagues and online sources. **Before sharing, mark which rows come from each source.** The Databricks column is a proposal.

**Zones:** 1 = custom logic, 2 = standard risk analytics, 3 = judgment-led.

| # | Zone | Category | Audit case | AITS capability / limitation | Alteryx capability / limitation | Recommended approach | Proposed Databricks role | Backlog item |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | Recalculation | Interest recalculation | Can identify unusual interest postings but cannot independently recalculate contractual interest. | Calculates expected interest using principal, rate and dates. | Alteryx | Standard interest template | 13 |
| 2 | 1 | Recalculation | Revenue recalculation | Identifies unusual revenue transactions but cannot verify customized pricing formulas. | Recalculates revenue using quantities, rates and contractual terms. | Alteryx | Standard revenue template where pricing is common | 13 |
| 3 | 1 | Recalculation | Fee recalculation | Cannot independently verify contractual billing accuracy. | Calculates expected fees and compares them with client billing. | Alteryx | Standard fee template | 13 |
| 4 | 1 | Reconciliation | GL-to-TB reconciliation | Not designed for customized source-to-target reconciliations. | Aggregates GL transactions and compares balances against TB. | Alteryx | Core of the readiness gate | 8 |
| 5 | 1 | Data validation | Missing transactions | Cannot reliably identify records absent from the provided population. | Compares independent datasets to identify missing records. | Alteryx + source evidence | Completeness checks against independent totals | 8, 14 |
| 6 | 1 | Data preparation | Data transformation | Limited general-purpose ETL functionality. | Cleans, standardizes, joins and transforms datasets. | Alteryx | Standard pipelines for repeated formats | 2, 1 |
| 7 | 1 | Business logic | Complex business rules | Limited to supported use cases and configured analytics. | Applies customized conditional logic and calculations. | Alteryx | Only where rules repeat across engagements | — |
| 8 | 1 | Reconciliation | Multi-source reconciliation | Not designed for arbitrary multi-system reconciliation. | Joins billing, GL, payment and operational datasets. | Alteryx | Multi-source reconciliation templates | 8 |
| 9 | 1 | Recalculation | Amortization schedules | Cannot independently generate contractual amortization. | Calculates principal, interest and outstanding balances. | Alteryx | Standard amortization template | 13 |
| 10 | 1 | Exception testing | Custom exception testing | Cannot automatically execute every engagement-specific rule. | Identifies exceptions using customized conditions. | Alteryx | Library of reusable exception rules | — |
| 11 | 2 | Risk analysis | Unusual transaction detection | Uses predefined statistical and analytical control points. | Requires custom rules or statistical models. | AITS | None: use AITS | — |
| 12 | 2 | Risk analysis | Transaction risk scoring | Produces weighted risk scores using configured control points. | Requires custom scoring methodology and validation. | AITS | None: use AITS | — |
| 13 | 2 | Risk analysis | Rare account combinations | Identifies uncommon debit-credit relationships. | Requires custom account-pairing and frequency analysis. | AITS | Feed correct mappings and batch splits into AITS | 1, 11 |
| 14 | 2 | Statistical analysis | Statistical outlier detection | Uses statistical and machine-learning techniques. | Requires statistical tools or custom models. | AITS | None: use AITS | — |
| 15 | 2 | Statistical analysis | Benford's Law analysis | Includes predefined digit-distribution control points. | Requires custom implementation. | AITS | None: use AITS (custom build is simple, but AITS is the standard) | — |
| 16 | 2 | Journal analysis | Complex journal entries | Evaluates journal complexity and monetary flows. | Requires custom logic to reconstruct journal relationships. | AITS | Batch entry handling before scoring | 11 |
| 17 | 2 | Risk analysis | Multi-factor risk assessment | Combines multiple control points into an overall risk score. | Requires custom design, weighting and validation. | AITS | Explanations and triage of results | 3, 5 |
| 18 | 2 | Audit analytics | Standardized audit risk analytics | Provides established audit-specific analytical methods. | Custom workflows require separate design and evaluation. | AITS | None: use AITS | — |
| 19 | 3 | Fraud detection | Fictitious revenue | Fraudulent entries may appear normal. | Recalculations may pass despite nonexistent transactions. | Supporting evidence + auditor judgment | Expectation-based tests to target procedures | 12 |
| 20 | 3 | Fraud detection | Management override | Some fraudulent entries may follow normal patterns. | Rule-based testing may miss transactions outside programmed criteria. | AITS + targeted audit procedures | Expectation-based tests; unpredictable selections | 12 |
| 21 | 3 | Accounting compliance | Incorrect revenue recognition | Cannot independently determine whether contractual performance obligations are satisfied. | Can calculate amounts but requires correctly interpreted accounting rules. | Contract review + audit procedures | None: audit lane | — |
| 22 | 3 | Completeness | Unrecorded liabilities | Cannot identify every obligation absent from available data. | Cannot identify missing obligations without independent information. | Subsequent payments + supplier evidence | Subsequent-payment matching; agent gathers evidence | 15 |
| 23 | 3 | Related parties | Undisclosed related-party transactions | May identify unusual patterns but cannot establish undisclosed relationships. | Can match known parties but cannot independently identify every undisclosed relationship. | Independent investigation + audit procedures | Master-data matching for follow-up | 16 |
| 24 | 3 | Valuation | Incorrect asset valuation | Cannot independently establish fair value. | Can calculate valuations using supplied models and assumptions. | Valuation models + specialist judgment | None: specialists | — |
| 25 | 3 | Valuation | Impairment assessment | Cannot independently determine recoverable amounts. | Can model discounted cash flows but cannot validate assumptions independently. | Financial modeling + audit judgment | None: specialists | — |
| 26 | 3 | Compliance | Contractual non-compliance | Transaction patterns cannot establish compliance with every contract term. | Can test programmed conditions but requires interpreted contractual requirements. | Contract review + Alteryx where appropriate | Programmable contract conditions only | 13 |
| 27 | 3 | Data reliability | Source data authenticity | Cannot independently establish that source records are genuine and complete. | Can validate consistency but cannot independently establish authenticity. | Source-system controls + independent evidence | Cross-system consistency checks | 2, 8 |
| 28 | 3 | Audit conclusion | Overall audit opinion | Cannot independently determine whether sufficient appropriate audit evidence exists. | Cannot independently determine whether financial statements are fairly presented. | Auditor professional judgment | None | — |

**Takeaways**
- **Zone 2 belongs to AITS.** The backlog strengthens its inputs and outputs, not its scoring.
- **Most of the backlog sits in zone 1.** Repeated logic moves to standardized Databricks templates; one-off logic can stay in Alteryx.
- **Zone 3 still has data opportunities** (cases 19, 20, 22, 23, 26, 27), but the auditor always decides.

---

## 10. Agent scope

Agents are used only where the next step depends on what was just found.

| Phase | Real agents | Everything else |
|---|---|---|
| 1 | **Issue investigation** (item 14) | Validation, reconciliation and batch handling as code; mapping, report and data-request drafts as workflows |
| 2 | **Exception grouping and triage** (item 5), if phase 1's agent proves reliable; **evidence gathering** for unrecorded liabilities (item 15) | Explanations and workpapers as workflows; prior-year comparison as code |
| 3 | **Feedback analysis** (item 10), once enough reviewer decisions exist | Recalculation as a workflow; expectation tests as code |

**Agents never:** produce numbers, decide whether something is an error, send messages or change data without approval, or change tests and thresholds.

**Trust levels:** every agent starts as an assistant (suggests, a person acts), moves to supervised (acts, a person approves before anything leaves) and only becomes trusted (acts alone) on low-risk steps with a proven record.

In Data Studio Genie's design, these components map to the Data Acquisition, Data Processing, Troubleshooting, Result Checking and Documentation agents.

---

## 11. Key dependencies and notes

- **Items 2 and 8 work best as one deliverable:** automated data readiness, producing a readiness report with a verdict of ready, ready with warnings, or blocked.
- **Item 14 needs items 2 and 8 first.** The agent investigates their failures.
- **Item 3 depends on AITS exposing its score drivers.** If AITS gives only a score, explanations cannot be trusted. Check this before committing.
- **Items 9 and 7 may overlap with MindBridge.** Confirm what users cannot already do there.
- **Items 3, 6, 10 and 12 change what auditors rely on or file as evidence,** so methodology sign-off is needed before they go live.

---

## 12. Next steps

- [ ] Fill in **Current effort** for each item, starting with phase 1: hours of data preparation and reconciliation per engagement, and how often runs are repeated because of data problems
- [ ] Confirm **Owner** for build and approval
- [ ] Check whether AITS outputs expose score drivers (item 3)
- [ ] Check the MindBridge overlap for items 7 and 9
- [ ] Write the one-page phase 1 proposal
- [ ] Agree phase 1 scope and two or three pilot engagements with the data manager
- [ ] Start the methodology conversation for phase 2 items
- [ ] Mark the source of each row in the 28-case comparison (colleague or online)
- [ ] List existing Alteryx workflows that are repeated across engagements, as candidates for Databricks templates
