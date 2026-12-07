# DQ: Data Quality — maturity questions (NDI v2.0)
Arabic domain name: «جودة البيانات». 4 questions; the NDMO standard has 4 controls and 13 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

Shorthand used below (each expands to the full list wherever it appears):
- **Standard KPI cards** — one card per indicator, each with: name/code; owner; coordinator; description; objective measured (naming the specification or process it belongs to); formula; unit (e.g. %, number); baseline; target; measurement frequency (monthly/quarterly/half-yearly/yearly); data sources; collection method (manual/automated); polarity (+ means higher is better, − means lower is better); current value against target; status (e.g. achieved/delayed/not achieved). The report must also give improvement recommendations drawn from actual values and attach the source documents for the data used.

## DQ.MQ.1 — Data quality plan
Pages: EN edition App I pp. 33–34, App II pp. 130–133 · AR edition App I p. 31, App II pp. 118–120.
Question (paraphrase): Has the entity drawn up, and is it carrying out, a DQ plan aimed at raising the quality of its data?

### L0 Absence of Capabilities · specs: — · EN App I p. 33, App II p. 130
- Meaning: There is no formal DQ plan.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 33, App II p. 130
- Meaning: DQ activities happen reactively or ad hoc.
- Evidence:
  - Report on existing DQ activities — must show, for each activity: copies or screenshots of supporting emails; copies or screenshots of supporting documents; screenshots of supporting systems.

### L2 Defined · specs: DQ.1.2 · EN App I p. 33, App II p. 130
- Meaning: An approved DQ management plan exists, with a roadmap listing activities, resources and budget.
- Evidence:
  - DQ implementation plan [DQ.1.2] — must show: recent; approved by the entity's authority holder; aimed at improving the entity's data; roadmap of activities and milestones for putting DQ management in place, covering at least what this domain's specifications need; resources and budget assigned to delivering the plan.

### L3 Activated · specs: — · EN App I p. 33, App II p. 131 · changed in v2.0: acceptance criteria · builds on L2
Private organisations (the skills' guidance, not SDAIA's text): part of this level relies on SDAIA's National Register of Data Quality Challenges, a national platform; treat that part as optional / not applicable.
- Meaning: The plan and roadmap are being carried out, and DQ roles and responsibilities are clearly set in line with the Data Management Organization structure.
- Evidence: Everything for L2, plus:
  - DQ plan implementation status report — must show: up to date and approved; covers plan and roadmap; where every initiative or project stands (started / in progress / completed / delayed) with reasons for delays or obstacles; percentage progress of activities and milestones, naming what has actually been done; proof of progress (e.g. reports, photos, documents, meeting minutes); the DQ challenges identified and the processes to deal with them on a set timeline, coordinated with SDAIA and recorded in the "National Register of Data Quality Challenges" (held on the National Data Governance Platform), as Royal Court Circular No. 94115 (25/11/1447 AH) requires.
  - DQ roles and responsibilities report — must show: up to date and approved; how far the defined DQ roles are in place; the DQ roles of Data Stewards; their responsibilities in DQ operations; list of employees assigned to the DQ roles.
  - Report on resources for the DQ plan — must show: up to date and approved; current state of the resources allocated; the people, processes and tools needed for DQ activities.

### L4 Managed · specs: — · EN App I p. 33, App II pp. 131–132 · changed in v2.0: acceptance criteria · builds on L3
- Meaning: Delivery of the DQ plan and activities is tracked against KPIs set in advance.
- Evidence: Everything for L3, plus:
  - DQ plan KPI monitoring report — must show: up to date; approved by the authority holder; how effectively the plan is being delivered; KPIs including at least DQ plan effectiveness, DQ challenges, and total time to resolve DQ challenges against target timelines; one card per KPI with at least: name/code, owner, coordinator, description, objective measured (naming the specification or process it belongs to), formula, unit, baseline, target, measurement frequency (monthly / quarterly / twice-yearly / yearly), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved / delayed / not achieved etc.); the report also gives improvement recommendations drawn from actual values and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 34, App II p. 133 · changed in v2.0: acceptance criteria · builds on L4
- Meaning: The plan and activities are watched regularly for optimisation and improvement, and DQ management is built into the data lifecycle and the Software Development Lifecycle (SDLC).
- Evidence: Everything for L4, plus:
  - Continuous improvement report on the DQ plan and activities — must show: up to date and approved; based on KPI results and developments in the domain; reviews carried out; review documentation and outcomes relating to DQ challenges; results of each review; improvements made, with supporting documents.


## DQ.MQ.2 — DQ management practices
Pages: EN edition App I pp. 34–36, App II pp. 133–139 · AR edition App I pp. 32–33, App II pp. 120–125.
Question (paraphrase): Has the entity built and applied practices that manage and improve the quality of its data?

### L0 Absence of Capabilities · specs: — · EN App I p. 34, App II p. 133
- Meaning: No DQ practices exist.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 34, App II p. 133
- Meaning: Some DQ practices exist but are informal; data issues are found and fixed reactively or ad hoc.
- Evidence:
  - Existing DQ initiatives — must show: report on the DQ initiatives running now.
  - Existing issue-detection processes — must show: report on how DQ issues are currently detected.
  - Existing correction or validation processes — must show: report on the processes now used to correct or validate data.

### L2 Defined · specs: DQ.1.1 DQ.2.1 DQ.2.3 · EN App I pp. 34–35, App II pp. 133–135
- Meaning: Data elements are ranked by business importance for DQ management; DQ dimensions are set for the priority datasets; DQ rules (formats, mandatory fields, checks on entered values) are documented; issue-management processes exist to find and fix DQ issues.
- Evidence:
  - Prioritised list of data elements [DQ.1.1] — must show: data elements ranked by business requirements; the priority data includes at least the entity's master data.
  - DQ dimensions for the entity's datasets [DQ.2.1] — must show at least: completeness (records are complete); uniqueness (no duplicate records); timeliness (data is current and available when needed); validity (records fit the set formats, types and ranges); accuracy (values match the real values); consistency (data agrees across the business and across sources).
  - DQ rules report [DQ.2.1] — must show: rules aligned with the dimensions, each with at least: rule owner; business description of what the rule checks; mapping of rules to each of the six dimensions for the data being measured; the data attributes the rules validate; metrics calculated when a rule is run; escalation threshold that triggers a DQ alert.
  - DQ issue management and remediation processes [DQ.2.3] — must show: developed and approved; a remediation plan with at least: root-cause analysis; impact analysis that sets the issue's level (local/limited or entity-wide); DQ targets for each issue per dimension, set by context; options for fixing the root cause, with feasibility analysis; a data-cleansing specification for when the fix does not correct the root cause; the chosen option and its rationale; implementation status of the chosen fix (including any change); review of the fix and confirmation that the issue is resolved; plus a roadmap with milestones for resolving identified issues; resources allocated to the issue-identification plan.

### L3 Activated · specs: DQ.1.3 DQ.2.3 DQ.2.5 DQ.2.4 · EN App I p. 35, App II pp. 135–136 · builds on L2
- Meaning: DQ management is in operation: an initial assessment has found issues and periodic assessments are scheduled; root causes are analysed and fixes developed; standard DQ tools run with automated workflows and defined rules.
- Evidence: Everything for L2, plus:
  - Initial and periodic DQ assessment report [DQ.1.3] — must show: initial and periodic assessments both planned and carried out; each covers at least: gathering business requirements for the quality of in-scope data; setting DQ rules from those requirements; data profiling against the rules; reporting findings and issues to the relevant department; plans with milestones to fix the issues found.
  - Resolution status report for identified DQ issues [DQ.2.3] — must show: implementation status of the chosen fix; review of the fix and confirmation that the issue is resolved.
  - Evidence of DQ tools automating issue workflows [DQ.2.5] — must show: tools activated for DQ issue management with at least: data profiling (statistical analysis at attribute, table, cross-domain and cross-system level); DQ rules management (creating, developing and running rules); DQ issue management (automated workflows to report and resolve issues).
  - DQ service level agreements [DQ.2.4] — must show: defined and implemented; timeline and deadline for producing a remediation plan; timeline and deadline for implementing and reviewing DQ changes; escalation steps when an SLA is missed.
  - List of DQ system enforcements adopted — must show: report listing the system enforcements in use (the source's examples are "the Standard Implementation Mechanism & the Standard Implementation Result", p. 136; ambiguous in the source).

### L4 Managed · specs: DQ.3.2 · EN App I pp. 35–36, App II pp. 136–138 · builds on L3
- Meaning: Effectiveness of DQ practices is tracked with pre-defined KPIs; agreed DQ thresholds are monitored against pre-defined SLAs; the issue-resolution process is monitored for effectiveness.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on DQ practices — must show: up to date; approved by the authority holder; KPIs covering at least: issues resolved against issues reported; issues resolved after their deadline; total time to produce a remediation plan for a newly found issue; total time to resolve an issue (root-cause fix); standard KPI cards.
  - DQ threshold monitoring report — must show: approved; threshold values for each DQ rule monitored and updated.
  - Issue-resolution process monitoring report [DQ.3.2] — must show: up to date and approved; at least the same four measures (resolved vs reported; resolved late; time to remediation plan; time to root-cause fix).

### L5 Pioneer · specs: — · EN App I p. 36, App II pp. 138–139 · builds on L4
- Meaning: Profiling and identification of critical datasets are done proactively with advanced AI/ML methods; DQ tools keep being optimised; remediation is proactive, with critical data systems, data entities (objects) and attributes monitored; DQ management industry standards are applied, or entity-specific standards developed.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on DQ tools — must show: up to date and approved; tools monitored periodically and optimised regularly, based on KPI results and domain developments; reviews carried out; results of each review; improvements made, with supporting documents.
  - Continuous improvement report on DQ management practices — must show: up to date and approved; improvement mechanisms identified, applied and regularly monitored; reviews carried out; results of each review; improvements made, with supporting documents; measured impact of DQ practices on data quality across all systems against the entity's targets, with supporting documents.
  - Adopted DQ industry standards — must show: evidence of the DQ management standards adopted (e.g. ISO 8000).


## DQ.MQ.3 — DQ monitoring and reporting
Pages: EN edition App I pp. 36–38, App II pp. 139–141 · AR edition App I pp. 34–35, App II pp. 125–127.
Question (paraphrase): Has the entity set up and applied practices to monitor its data quality and report on its status?

### L0 Absence of Capabilities · specs: — · EN App I p. 36, App II p. 139
- Meaning: Data quality is neither monitored nor reported.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 36, App II p. 139
- Meaning: DQ is monitored reactively or ad hoc.
- Evidence:
  - Existing DQ monitoring practices — must show: up to date and approved report describing how DQ is monitored now.
  - Evidence of current DQ status — must show: up to date and approved report on the present state of DQ.

### L2 Defined · specs: DQ.2.2 · EN App I pp. 36–37, App II p. 139
- Meaning: DQ monitoring and reporting are defined and formalised so DQ activities are kept up and recorded regularly; DQ processes and a plan exist for DQ audits at set checkpoints.
- Evidence:
  - DQ monitoring plan [DQ.2.2] — must show: defined and formalised; the activities needed to monitor and record DQ status regularly; resources assigned to carry them out.
  - DQ checkpoints report — must show: the specific checkpoints set for DQ monitoring.

### L3 Activated · specs: DQ.2.2 DQ.4.3 DQ.4.2 DQ.4.1 · EN App I p. 37, App II pp. 139–140 · builds on L2
- Meaning: Data quality is monitored and its status recorded regularly; reviews take place at the set checkpoints; a DQ issue-reporting workflow runs in the Data Catalog tool; DQ rules and monitoring results are held as metadata in that tool.
- Evidence: Everything for L2, plus:
  - DQ scorecards or dashboards [DQ.2.2] — must show: DQ rules run on defined triggers (schedule or event); identified issues reported to data stewards and owners (at least a Business Data Steward and a Business Data Executive).
  - Report on DQ metadata in the Data Catalog tool [DQ.4.3] — must show: DQ metadata registered through the process set in the MCM domain; at least the existing DQ rules and the results of DQ monitoring.
  - DQ support process running as a workflow [DQ.4.2] — must show: DQ support set up as a workflow to fix issues found in DQ reviews; a clear route by which data users raise DQ issues with Business Data Stewards; a workflow in the automated Data Catalog tool.
  - Results of DQ checkpoint reviews [DQ.4.1] — must show: review/audit results for the checkpoints; a log of detected DQ issues; a remediation plan for them.

### L4 Managed · specs: DQ.3.1 · EN App I pp. 37–38, App II pp. 140–141 · builds on L3
- Meaning: DQ trends and reporting are tracked against pre-defined KPIs and set targets.
- Evidence: Everything for L3, plus:
  - DQ monitoring trends with KPIs [DQ.3.1] — must show: up to date; approved by the authority holder; how effectively monitoring is carried out; KPIs covering at least: issues reported through the implemented DQ rules; issues reported by Data Catalog users; number of DQ rules deployed; standard KPI cards.

### L5 Pioneer · specs: — · EN App I p. 38, App II p. 141 · builds on L4
- Meaning: Monitoring and reporting practices are reviewed periodically and improved as business and technical requirements change.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on DQ monitoring and reporting — must show: up to date and approved; based on KPI results and domain developments; reviews carried out; results of each review; improvements made, with supporting documents.


## DQ.MQ.4 — Data standards and NDC definitions
Pages: EN edition App I pp. 38–39, App II pp. 141–143 · AR edition App I pp. 35–36, App II pp. 128–129.
Question (paraphrase): Has the entity set DQ standards and definitions for its datasets, and published or uploaded those definitions to the National Data Catalog (NDC)?

### L0 Absence of Capabilities · specs: — · EN App I p. 38, App II p. 141
- Meaning: The entity's datasets have no standards or definitions.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 38, App II p. 142
- Meaning: Datasets and DQ standards are defined ad hoc and reactively, project by project.
- Evidence:
  - Existing list of data standards and definitions — must show: up to date and approved; the current DQ standards listed and the data definitions explained.

### L2 Defined · specs: — · EN App I pp. 38–39, App II p. 142
Private organisations (the skills' guidance, not SDAIA's text): identifying datasets for the National Data Catalog (NDC) is optional / not applicable; the internal definitions still apply.
- Meaning: Definitions and standards exist for a set of domains or attributes, in line with the DQ dimensions; metadata definitions are given for all data attributes, consistent with the DQ definitions; the datasets whose metadata should go on the NDC are identified.
- Evidence:
  - Data standards for data elements — must show: up to date and approved; the standards developed for data elements.
  - Identified metadata with definitions — must show: up to date and approved; the identified metadata and their definitions.
  - Datasets to be published on the NDC — must show: up to date and approved; the datasets identified for publication.

### L3 Activated · specs: — · EN App I p. 39, App II p. 142 · builds on L2
Private organisations (the skills' guidance, not SDAIA's text): onboarding and publishing to the National Data Catalog (NDC), a national platform, is optional / not applicable.
- Meaning: The entity is onboarded on the NDC and has populated its metadata definitions there; it develops and applies its own standards for entity-specific domains or attributes; it uploads metadata to the NDC as required.
- Evidence: Everything for L2, plus:
  - Report on standards and definitions uploaded to the NDC — must show: up to date and approved; proof that the entity's data standards and definitions are published on the NDC.
  - Entity-specific list of applied definitions and standards — must show: up to date and approved; the approved entity-specific definitions and data standards.

### L4 Managed · specs: — · EN App I p. 39, App II pp. 142–143 · builds on L3
Private organisations (the skills' guidance, not SDAIA's text): the NDC-related part of the monitoring is optional / not applicable.
- Meaning: Data definitions and standardisation processes are reviewed and tracked through pre-defined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on definitions and standardisation — must show: up to date; approved by the authority holder; KPIs covering at least: percentage of data elements defined; percentage of business metadata attributes defined and published to the NDC; percentage of technical metadata attributes defined and published on the NDC; standard KPI cards.

### L5 Pioneer · specs: — · EN App I p. 39, App II p. 143 · builds on L4
Private organisations (the skills' guidance, not SDAIA's text): the NDC-related part of the improvement work is optional / not applicable.
- Meaning: Standards are created proactively for all new and future systems and keep being improved across the entity's data systems; regular checks confirm that standards and definitions exist and are applied for the datasets.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on standards and definitions, in the entity and on the NDC — must show: up to date and approved; based on KPI results and domain developments; periodic review documents and their results; improvement mechanisms; improvements made, with supporting documents.

## Specifications in the DQ domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| DQ.1.1 | DQ.1 | Rank data for DQ, master data first | P1 | All in-scope entities | DQ.MQ.2 L2 |
| DQ.1.2 | DQ.1 | DQ plan with roadmap and budget | P1 | All in-scope entities | DQ.MQ.1 L2 |
| DQ.1.3 | DQ.1 | Initial DQ assessment with remediation plans | P1 | All in-scope entities | DQ.MQ.2 L3 |
| DQ.2.1 | DQ.2 | Document DQ rules for each dimension | P2 | All in-scope entities | DQ.MQ.2 L2 |
| DQ.2.2 | DQ.2 | Regular rule-based DQ monitoring and reporting | P2 | All in-scope entities | DQ.MQ.3 L2, DQ.MQ.3 L3 |
| DQ.2.3 | DQ.2 | Defined process to resolve DQ issues | P2 | All in-scope entities | DQ.MQ.2 L2, DQ.MQ.2 L3 |
| DQ.2.4 | DQ.2 | DQ service level agreements | P2 | All in-scope entities | DQ.MQ.2 L3 |
| DQ.2.5 | DQ.2 | Tools automating DQ management | P2 | All in-scope entities | DQ.MQ.2 L3 |
| DQ.3.1 | DQ.3 | KPIs on DQ trends against targets | P2 | All in-scope entities | DQ.MQ.3 L4 |
| DQ.3.2 | DQ.3 | KPIs on DQ issue resolution | P2 | All in-scope entities | DQ.MQ.2 L4 |
| DQ.4.1 | DQ.4 | DQ checkpoint reviews within the SDLC | P2 | All in-scope entities | DQ.MQ.3 L3 |
| DQ.4.2 | DQ.4 | Catalog workflow for users to report issues | P3 | All in-scope entities | DQ.MQ.3 L3 |
| DQ.4.3 | DQ.4 | Publish DQ rules and results as metadata | P3 | All in-scope entities | DQ.MQ.3 L3 |
