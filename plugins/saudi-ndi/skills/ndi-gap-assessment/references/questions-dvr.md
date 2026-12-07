# DVR: Data Value Realization — maturity questions (NDI v2.0)
Arabic domain name: «تحقيق القيمة من البيانات». 2 questions; the NDMO standard has 4 controls and 8 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

## DVR.MQ.1 — Data value plan and use cases
Pages: EN edition App I pp. 75–77, App II pp. 236–241 · AR edition App I pp. 72–73, App II pp. 202–206.
Question (paraphrase): Whether the entity has a plan to find, record and capture revenue from its data and to run data-driven cost-saving initiatives and use cases.

### L0 Absence of Capabilities · specs: — · EN App I p. 75, App II p. 236
- Meaning: No plan exists to get value from data or cut costs with data, and no revenue or cost-saving use cases have been identified.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 75, App II pp. 236–237
- Meaning: Some value realisation, cost-saving and use-case work happens, but only as needed and without formal DVR practices.
- Evidence:
  - List of existing DVR activities — must show: proofs of concept or other temporary tasks that support data value realisation; the DVR practices in place now; for each activity, its name, purpose and achieved or expected output.

### L2 Defined · specs: DVR.1.2 DVR.1.1 · EN App I p. 76, App II p. 237
- Meaning: An approved plan sets out how value will be gained from data through revenue and cost-saving initiatives; use cases are chosen following ethical use-case guidelines; payback period and ROI are projected for each use case; DVR roles and responsibilities are documented.
- Evidence:
  - DVR plan [DVR.1.2] — must show: recent; approved by the entity's authority holder; aimed at enabling data revenue and data-based cost reduction; roadmap of activities and milestones for the use cases that at least covers what the domain's specifications need; resources and budget assigned to deliver the use cases.
  - List of revenue and cost-saving use cases [DVR.1.1] — must show, for each use case: name; type (revenue generation from data or data products, or cost saving through efficiency); stakeholders needed, the lead official and the target beneficiary; business requirements; data sources and required data fields; technology needed.
  - Payback and ROI per use case [DVR.1.1] — must show: estimated payback period and ROI for every DVR use case.
  - (The description also expects documented DVR roles and responsibilities, but no L2 evidence item asks for them; the organisational structure appears at L3.)

### L3 Activated · specs: DVR.3.1 · EN App I p. 76, App II pp. 237–238 · builds on L2
- Meaning: The plan is being delivered through revenue and cost-saving use cases; DVR roles are active within the data management organisation; implemented use cases are maintained.
- Evidence: Everything for L2, plus:
  - DVR monitoring and maintenance report [DVR.3.1] — must show: ROI and payback measured and validated against the income target in the plan (the source calls it the "Data Value Realization and Income Plan", p. 238); change request documents raised for end-user change needs; defects and malfunctions reported for implemented use cases.
  - DVR plan implementation status report — must show: status of each initiative/project (started, in progress, completed, delayed) with reasons for delays or challenges; progress percentages for activities and milestones with what was actually done; supporting proof (reports, photos, documents or minutes).
  - Organisational structure for DVR activities — must show: documented; approved by the entity's authority holder; roles and responsibilities; approved job description per role; authorities for review, approval and decisions.

### L4 Managed · specs: DVR.4.1 · EN App I p. 76, App II pp. 238–240 · builds on L3
- Meaning: The efficiency of plan delivery and DVR activities is tracked with predefined KPIs, in line with SDAIA's regulatory requirements.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for DVR use cases [DVR.4.1, KPIs 1, 2, 6, 7 per App I] — must show: up to date; approved by the entity's authority holder; KPIs with indicator cards covering number of data products developed, number of revenue requests for data or data products, payback period of DVR use cases, ROI of DVR use cases; each card has name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency (monthly/quarterly/biannual/annual), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved/delayed/not achieved etc.); plus improvement recommendations based on actual values and supporting documents for the data used.
  - KPI monitoring report for DVR plan and activities (no specification tagged: App I prints DVR.4.1 once for the level, p. 76, and its KPIs 1, 2, 6 and 7 are the use-case KPIs of the report above) — must show: up to date; approved by the entity's authority holder; effectiveness of the plan and activities measured with predefined KPIs and indicator cards (the source says "covering the following:" but lists no KPIs, p. 239); the same card fields as above; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 77, App II pp. 240–241 · changed in v2.0: acceptance criteria · builds on L4
- Meaning: Delivery of the DVR plan is reviewed and improved on a regular basis.
- Evidence: Everything for L4, plus:
  - DVR plan review and continuous improvement document — must show: up to date; approved by the entity's authority holder; improvement of the DVR plan driven by KPI results and domain developments; reviews held; outcome of each review; improvements made, with supporting documents.
  - Revised and updated DVR KPIs — must show: the revised KPIs; each indicator card with name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-). In v2.0 the card field list stops at polarity (p. 241): current value, status, recommendations and supporting data are not listed here.
  - Proof of new partnerships — must show: evidence of new partnerships, for example a copy of any signed MoU; and, where the partnership produced new use cases or data products, a short description of each with its purpose and expected value.


## DVR.MQ.2 — Data revenue generation process
Pages: EN edition App I pp. 77–78, App II pp. 241–244 · AR edition App I p. 74, App II pp. 206–208.
Question (paraphrase): Whether the entity runs practices that support a process for earning revenue from data.

### L0 Absence of Capabilities · specs: — · EN App I p. 77, App II p. 241
- Meaning: No processes exist for revenue or cost-saving use cases.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 77, App II p. 241
- Meaning: There is no formal revenue process; revenue work happens reactively when needed.
- Evidence:
  - Existing practices supporting data revenue — must show: a list of current DVR-related activities (e.g. reports, dashboards).

### L2 Defined · specs: DVR.2.1 DVR.2.2 DVR.2.3 · EN App I p. 77, App II pp. 241–242
- Meaning: A documented and approved revenue process covers choosing a pricing scheme, calculating total cost and aligning the charging model with business needs.
- Evidence:
  - Defined pricing scheme [DVR.2.1] — must show: a suitable pricing model for every data item or data product expected to earn revenue.
  - Price calculation for data or data products [DVR.2.2] — must show: total cost for each revenue-earning data item or product, including at least data collection cost (collecting, cleansing, curating) and data development cost (analytical models, visualisations, other value-added services).
  - Approved charging model per data item or product [DVR.2.3] — must show: the approved charging model for each revenue-earning item (e.g. subscription, consumption-based, freemium/premium, one-time fee; list not exhaustive); approved by the entity's authority holder; still valid.

### L3 Activated · specs: DVR.2.4 · EN App I p. 78, App II p. 242 · builds on L2
Private organisations (the skills' guidance, not SDAIA's text): DVR.2.4, the only specification at this level, binds government entities only (specifications table below); treat this level's evidence as optional / not applicable.
- Meaning: The revenue process is in use: every data item or product expected to earn revenue goes to the internal DMO as a revenue generation request with the required documents.
- Evidence: Everything for L2, plus:
  - Proof of revenue generation requests to the internal DMO [DVR.2.4] — must show: requests sent to the entity's DMO; each with description of the data or data product; pricing scheme/model documentation for the product and the service; proposed charging model; proposed final unit price; justification where the price departs from the Cost Recovery Pricing Scheme. (The NDI names the entity's internal DMO; specification DVR.2.4 names NDMO.)

### L4 Managed · specs: DVR.4.1 · EN App I p. 78, App II pp. 242–243 · builds on L3
- Meaning: The efficiency of the revenue process is tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for the revenue process [DVR.4.1, KPIs 3, 4, 5 per App I] — must show: up to date; approved by the entity's authority holder; KPIs with indicator cards covering at least number of data products that earned revenue, total revenue from data or data products, total cost saved by cost-saving use cases; each card has name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 78, App II pp. 243–244 · builds on L4
- Meaning: The revenue process is reviewed and improved on a regular basis.
- Evidence: Everything for L4, plus:
  - Continuous improvement report for the revenue process — must show: based on KPI results and domain developments; innovation or improvement mechanisms used; records of periodic reviews of the pricing model, price calculation and charging model, with results; any new or innovative pricing, charging or revenue models; improvement recommendations or updates arising from the reviews.

## Specifications in the DVR domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| DVR.1.1 | DVR.1 | Revenue and cost-saving use cases with ROI | P1 | All in-scope entities | DVR.MQ.1 L2 |
| DVR.1.2 | DVR.1 | DVR plan with roadmap and budget | P1 | All in-scope entities | DVR.MQ.1 L2 |
| DVR.2.1 | DVR.2 | Pricing scheme per revenue-earning product | P2 | All in-scope entities | DVR.MQ.2 L2 |
| DVR.2.2 | DVR.2 | Total cost calculation per data product | P2 | All in-scope entities | DVR.MQ.2 L2 |
| DVR.2.3 | DVR.2 | Adopted charging model per data product | P2 | All in-scope entities | DVR.MQ.2 L2 |
| DVR.2.4 | DVR.2 | Revenue generation request to NDMO | P2 | Government entities only | DVR.MQ.2 L3 |
| DVR.3.1 | DVR.3 | Monitor and maintain live use cases | P3 | All in-scope entities | DVR.MQ.1 L3 |
| DVR.4.1 | DVR.4 | DVR KPIs (products, requests, revenue, savings, ROI) | P2 | All in-scope entities | DVR.MQ.1 L4, DVR.MQ.2 L4 |
