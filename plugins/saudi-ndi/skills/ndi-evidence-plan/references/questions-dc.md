# DC: Data Classification — maturity questions (NDI v2.0)
Arabic domain name: «تصنيف البيانات». 3 questions; the NDMO standard has 5 controls and 10 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

Shorthand used below (each expands to the full list wherever it appears):
- **Standard status report** — for every initiative or project: its state (started, in progress, completed or delayed) with reasons for any delay or obstacle; percentage progress of plan and roadmap activities and milestones, naming the activities actually finished; proof of progress (e.g. reports, photos, documents, meeting minutes).
- **Standard KPI cards** — one card per indicator, each with: name/code; owner; coordinator; description; objective measured (naming the specification or process it belongs to); formula; unit (e.g. %, number); baseline; target; measurement frequency (monthly/quarterly/half-yearly/yearly); data sources; collection method (manual/automated); polarity (+ means higher is better, − means lower is better); current value against target; status (e.g. achieved/delayed/not achieved). The report must also give improvement recommendations drawn from actual values and attach the source documents for the data used.

Classification levels in NDI v2.0: Public, Restricted, Secret, Top Secret. (NDMO Standards v1.5 still names the third-from-top level "Confidential" in DC.3.2, DC.3.3 and DC.4.1; NDI v2.0 uses "Restricted".)

## DC.MQ.1 — Data classification plan
Pages: EN edition App I pp. 86–87, App II pp. 265–267 · AR edition App I p. 83, App II pp. 226–227.
Question (paraphrase): Has the entity drawn up the Data Classification plan that the DM & PDP standards call for?

### L0 Absence of Capabilities · specs: — · EN App I p. 86, App II p. 265
- Meaning: There is no DC plan.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 86, App II p. 265
- Meaning: Classification is done reactively, as needed, with no formal practice.
- Evidence:
  - Current DC practices — must show: a report explaining how data is classified today.

### L2 Defined · specs: DC.1.1 · EN App I p. 87, App II p. 265
- Meaning: A plan exists to manage and coordinate classification work.
- Evidence (App I does not say lower-level evidence is included):
  - Approved DC plan [DC.1.1] — must show: recent; approved by the entity's authority holder; roadmap of activities and milestones for classifying the entity's data, covering at least what the domain specifications need; resources and budget assigned.

### L3 Activated · specs: — · EN App I p. 87, App II p. 265 · builds on L2
- Meaning: The DC plan and roadmap have been carried out on all approved datasets and artefacts.
- Evidence: Everything for L2, plus:
  - DC plan implementation status report — must show: the standard status report.

### L4 Managed · specs: — · EN App I p. 87, App II pp. 266–267 · builds on L3
- Meaning: The plan's effectiveness is measured with pre-set KPIs.
- Evidence: Everything for L3, plus:
  - DC plan and activities monitoring report — must show: updated; approved by the entity's authority holder; standard KPI cards (with recommendations and supporting data documents).

### L5 Pioneer · specs: — · EN App I p. 87, App II p. 267 · builds on L4
- Meaning: The plan and activities are reviewed and updated continuously.
- Evidence: Everything for L4, plus:
  - DC plan review report — must show: continuous improvement mechanisms for the plan identified, put in place and monitored; based on KPI results and relevant domain developments; reviews held; result of each; improvements made with supporting documents (approval not stated for this item).


## DC.MQ.2 — Classification processes
Pages: EN edition App I pp. 87–89, App II pp. 267–272 · AR edition App I pp. 84–85, App II pp. 227–231.
Question (paraphrase): Has the entity defined and put into use the processes Data Classification requires?

### L0 Absence of Capabilities · specs: — · EN App I p. 87, App II p. 267
- Meaning: No DC processes exist.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 87, App II p. 267
- Meaning: Classification happens reactively or case by case.
- Evidence:
  - Current list of classified datasets — must show: the datasets classified so far.

### L2 Defined · specs: DC.2.1 · EN App I p. 88, App II pp. 267–268 · changed in v2.0: acceptance criteria
- Meaning: The entity has a framework for prioritising datasets and one for impact assessment, handling and protection controls, DC levels per NDMO-SDAIA standards, and a process for identifying and inventorying datasets and artefacts.
- Evidence (App I does not say lower-level evidence is included):
  - DC policy — must show: approved by the authorized official; name of the policy; date and number of release; document control showing who prepared, revised and approved it; version history; terms; objective; scope; references; owner of the policy; a policy statement covering at least the core classification principles; how datasets are prioritised and on what criteria; the classification levels; classification controls; the classification steps (define the data; appoint the classification officer; run the impact assessment; run the low-impact assessment; review the classification; apply the matching controls); roles and responsibilities.
  - Data handling and protection controls [DC.2.1] — must show: controls for each dataset and artefact by classification so that data is handled, processed, shared and disposed of securely under NCA policies and regulations; separate control sets for Public; Restricted; Secret; Top Secret.

### L3 Activated · specs: DC.3.1 DC.1.2 DC.3.2 DC.3.3 DC.5.1 · EN App I p. 88, App II pp. 268–270 · builds on L2
- Meaning: The entity keeps an inventory of all datasets and artefacts it owns, prioritises them, assesses the harm unauthorised access would cause and assigns levels, re-examines low-impact data, applies controls by level, grants access rights, and keeps a register.
- Evidence: Everything for L2, plus:
  - Inventory of identified datasets and artefacts [DC.3.1] — must show: inventory of all datasets and artefacts for the classification process; owner of each; the full list.
  - Prioritised datasets and artefacts [DC.1.2] — must show: the ranked list to be followed when classifying.
  - Data catalog tool used for the inventory (App I lists this item third, p. 88; App II lists it after the low-impact assessment, p. 270) — must show: a report or other proof that the inventory was built with the Data Catalog tool.
  - Impact assessment report [DC.3.2] — must show: assessment of possible harm from disclosure or unauthorised access, for all identified datasets and artefacts; categories affected (national interest, organisations, individuals, environment); harm level per category (High, Medium, Low, None/Insignificant); level assigned from the impact: High → Top Secret, Medium → Secret, Low → Restricted, None/Insignificant → Public; aligned with SDAIA's DC regulatory requirements.
  - Low-impact data assessment report [DC.3.3] — must show: study of classing low-impact data as Public rather than Restricted; check whether disclosure would breach any KSA law (e.g. Anti-Cyber Crime, e-Commerce); benefits of opening weighed against negative effects; low-impact data reclassified as Public where release breaches no law, especially where benefits outweigh harm; aligned with SDAIA's DC regulatory requirements.
  - Approved data access list with privileges — must show: types of users needing access; access rights granted (read, modify, delete) ("approved" is in the title; approver not named).
  - Data register [DC.5.1] — must show: register or log of all identified datasets and artefacts plus DC activities; at minimum the datasets and artefacts; levels assigned; dates assigned; mandatory classification durations; levels confirmed or validated in reviews; review dates.

### L4 Managed · specs: DC.4.1 · EN App I p. 89, App II pp. 270–271 · changed in v2.0: acceptance criteria · builds on L3
- Meaning: The effectiveness of DC processes is measured with pre-set KPIs.
- Evidence: Everything for L3, plus:
  - DC processes monitoring report [DC.4.1] — must show: updated; approved by the entity's authority holder; KPIs covering % of all datasets and artefacts that are classified; % of classified items at each level; % of low-impact data classified Restricted; % of classified items reviewed, approved and validated; standard KPI cards (with recommendations and supporting data documents).

### L5 Pioneer · specs: — · EN App I p. 89, App II pp. 271–272 · builds on L4
- Meaning: The DC process improves continuously, and new solutions and tools are explored to scan data proactively and prioritise its classification.
- Evidence: Everything for L4, plus:
  - DC automation tool — must show: report describing the automation solutions and tools; the processes and stages of automated classification; samples of the tools; samples of data classified with them.


## DC.MQ.3 — Classification reviews
Pages: EN edition App I pp. 89–90, App II pp. 272–274 · AR edition App I pp. 85–86, App II pp. 231–233.
Question (paraphrase): Has the entity reviewed every classified dataset and artefact to confirm its assigned level is the most suitable one under the DC policies?

### L0 Absence of Capabilities · specs: — · EN App I p. 89, App II p. 272
- Meaning: There is no review of classifications.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 89, App II p. 272
- Meaning: Classifications are reviewed reactively or case by case.
- Evidence:
  - Current DC review practices — must show: report on how classified datasets and artefacts are reviewed today, both to confirm each level still fits the DC requirements and to change the level when the data's status changes.

### L2 Defined · specs: — · EN App I p. 89, App II p. 272
- Meaning: A review mechanism covering all classified datasets and artefacts is defined.
- Evidence (App I does not say lower-level evidence is included):
  - DC review mechanism — must show: the mechanism and the roles and responsibilities for every stage of the review, consistent with the DC policy; procedures for checking accuracy of collected data; checking classification levels; checking validity; finding and correcting errors; documenting the review.

### L3 Activated · specs: DC.3.4 DC.3.5 · EN App I pp. 89–90, App II pp. 272–273 · builds on L2
- Meaning: The review mechanism is applied across the entity, and the levels of reviewed items are published as metadata in the Data Catalog.
- Evidence: Everything for L2, plus:
  - DC review report [DC.3.4] — must show: periodic reviews held under the defined mechanism and SDAIA's DC policy; the classified items reviewed; decisions taken in the review.
  - Classification levels published as metadata [DC.3.5] — must show: proof that assigned levels are published in the comprehensive Data Catalog; metadata populated by the process defined in the Metadata & Catalog Management (MCM) domain.

### L4 Managed · specs: — · EN App I p. 90, App II pp. 273–274 · builds on L3
- Meaning: The review mechanism is measured with pre-set KPIs.
- Evidence: Everything for L3, plus:
  - DC review mechanism monitoring report — must show: updated; approved by the entity's authority holder; standard KPI cards (with recommendations and supporting data documents).

### L5 Pioneer · specs: — · EN App I p. 90, App II p. 274 · builds on L4
- Meaning: The review process is improved continuously.
- Evidence: Everything for L4, plus:
  - Review report on the DC review mechanisms — must show: based on KPI results and relevant domain developments; proof that review processes are automated and new levels flow automatically into the Data Catalog tool; periodic review and results documentation; continuous improvement mechanisms for reviews (approval not stated for this item).

## Specifications in the DC domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| DC.1.1 | DC.1 | DC plan with roadmap, resources, budget | P1 | All in-scope entities | DC.MQ.1 L2 |
| DC.1.2 | DC.1 | Ranked list of datasets to classify | P1 | All in-scope entities | DC.MQ.2 L3 |
| DC.2.1 | DC.2 | Handling and protection controls per level (NCA) | As specified by NCA | All in-scope entities | DC.MQ.2 L2 |
| DC.3.1 | DC.3 | Identify and inventory all owned datasets | P1 | All in-scope entities | DC.MQ.2 L3 |
| DC.3.2 | DC.3 | Impact assessment that sets classification levels | P1 | All in-scope entities | DC.MQ.2 L3 |
| DC.3.3 | DC.3 | Assess whether low-impact data can be Public | P1 | All in-scope entities | DC.MQ.2 L3 |
| DC.3.4 | DC.3 | Review assigned classification levels | P2 | All in-scope entities | DC.MQ.3 L3 |
| DC.3.5 | DC.3 | Publish levels as Data Catalog metadata | P2 | All in-scope entities | DC.MQ.3 L3 |
| DC.4.1 | DC.4 | DC KPIs on coverage, levels and reviews | P2 | All in-scope entities | DC.MQ.2 L4 |
| DC.5.1 | DC.5 | Register of datasets and DC activities | P2 | All in-scope entities | DC.MQ.2 L3 |
