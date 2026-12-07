# MCM: Metadata and Data Catalog — maturity questions (NDI v2.0)
Arabic domain name: «البيانات الوصفية ودليل البيانات». 3 questions; the NDMO standard has 6 controls and 20 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

Shorthand used below (each expands to the full list wherever it appears):
- **Standard status report** — for every initiative or project: its state (started, in progress, completed or delayed) with reasons for any delay or obstacle; percentage progress of plan and roadmap activities and milestones, naming the activities actually finished; proof of progress (e.g. reports, photos, documents, meeting minutes).
- **Standard KPI cards** — one card per indicator, each with: name/code; owner; coordinator; description; objective measured (naming the specification or process it belongs to); formula; unit (e.g. %, number); baseline; target; measurement frequency (monthly/quarterly/half-yearly/yearly); data sources; collection method (manual/automated); polarity (+ means higher is better, − means lower is better); current value against target; status (e.g. achieved/delayed/not achieved). The report must also give improvement recommendations drawn from actual values and attach the source documents for the data used.

## MCM.MQ.1 — Metadata and Data Catalog plan
Pages: EN edition App I pp. 27–28, App II pp. 117–119 · AR edition App I p. 26, App II pp. 107–108.
Question (paraphrase): Has the entity drawn up, and is it carrying out, a plan to bring together and manage metadata across the whole entity?

### L0 Absence of Capabilities · specs: — · EN App I p. 27, App II p. 117
- Meaning: No plan exists for integrating or managing metadata.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 27, App II p. 117
- Meaning: Metadata is handled reactively and ad hoc, only when a need comes up.
- Evidence:
  - Report on recorded or documented metadata — must show: metadata captured during individual projects or held in standalone applications.

### L2 Defined · specs: MCM.1.1 MCM.4.3 · EN App I p. 27, App II p. 117 · changed in v2.0: acceptance criteria
- Meaning: A Metadata and Data Catalog implementation plan exists, with a roadmap listing activities, resources and budget.
- Evidence:
  - Metadata and Data Catalog plan [MCM.1.1] — must show: recent; approved by the entity's authority holder; covers implementation of the MCM tool/solution; roadmap of projects and milestones for the Data Catalog tool, including at least what this domain's specifications need; resources and budget assigned to implementing the Data Catalog automation tool.
  - Metadata structure [MCM.4.3] — must show: up to date and approved; the approved metadata architecture; which business metadata fields the Data Catalog must hold; any extra fields the entity's own needs or other regulations call for, documented in the Data Catalog.

### L3 Activated · specs: — · EN App I pp. 27–28, App II pp. 117–118 · builds on L2
- Meaning: The entity is carrying out a current, approved plan together with a metadata structure for metadata and the Data Catalog, including identifying and prioritising critical systems and attributes.
- Evidence: Everything for L2, plus:
  - MCM plan implementation status report — must show: up to date and approved; covers plan and roadmap; where every initiative or project stands (started / in progress / completed / delayed) with reasons for delays or obstacles; percentage progress of activities and milestones, naming what has actually been done; proof of progress (e.g. reports, photos, documents, meeting minutes).
  - Metadata structure implementation report — must show: up to date and approved; how far the metadata structure has been implemented.

### L4 Managed · specs: — · EN App I p. 28, App II p. 118 · builds on L3
- Meaning: The plan and its activities are tracked for effectiveness against KPIs set in advance.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on the MCM plan and activities — must show: up to date; approved by the authority holder; built on pre-defined KPI cards (for example, percentage of plan requirements achieved); one card per KPI with at least: name/code, owner, coordinator, description, objective measured (naming the specification or process it belongs to), formula, unit, baseline, target, measurement frequency (monthly / quarterly / twice-yearly / yearly), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved / delayed / not achieved etc.); the report also gives improvement recommendations drawn from actual values and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 28, App II p. 119 · builds on L4
- Meaning: The plan and activities are watched regularly so they keep improving.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on the plan — must show: up to date; approved by the authority holder; ongoing improvement of the entity-wide metadata integration and management plan, based on KPI results and developments in the domain; reviews carried out; results of each review; improvements made, with supporting documents.


## MCM.MQ.2 — Data Catalog tool
Pages: EN edition App I pp. 28–30, App II pp. 119–125 · AR edition App I pp. 27–28, App II pp. 109–113.
Question (paraphrase): Is a tool for managing metadata and running the Data Catalog in use at the entity?

### L0 Absence of Capabilities · specs: — · EN App I p. 28, App II p. 119
- Meaning: No tool is used to manage the entity's metadata.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 28, App II p. 119
- Meaning: Metadata is kept by hand or in standalone applications, without a standard tool.
- Evidence:
  - Evidence of existing metadata — must show: identified metadata exists in standalone applications or for a particular project.

### L2 Defined · specs: MCM.1.2 MCM.1.3 · EN App I pp. 28–29, App II pp. 119–121
- Meaning: Tool requirements are documented and a suitable tool chosen against business and regulatory needs; data sources for the catalog are identified and prioritised; a target metadata architecture exists.
- Evidence:
  - Selected Data Catalog tool — must show: approved report naming the chosen technology, with vendor, version and specifications.
  - Prioritised data sources report [MCM.1.2] — must show: approved; catalog sources, each with an approved priority; definitions of the entity's business and technical metadata.
  - Target metadata architecture [MCM.1.3] — must show: developed and approved; at least: metadata sources (the data sources that feed the catalog); the Data Catalog as the central metadata repository; metadata flows between sources and repository; the metadata model the catalog uses.
  - Tool implementation requirements report — must show: approved; procurement approval for a catalog automation tool; approved plan to implement that tool.
  - Data Catalog training plan — must show: recent; approved by the authority holder; approval date and validity/expiry date; delivery dates; scope; objectives; content covering the catalog concept and its benefits, beginner and advanced lessons on the automated tool, and hands-on exercises built on use cases; target audiences; training and awareness topics; delivery methods and channels; MCM awareness channels including emails or text messages, publications, and lectures or workshops.

### L3 Activated · specs: MCM.5.1 MCM.2.1 MCM.2.2 MCM.3.2 MCM.5.3 MCM.3.1 MCM.5.4 · EN App I pp. 29–30, App II pp. 121–122 · builds on L2
- Meaning: The tool is live and populated with metadata, linked to the metadata repository with proper access rights, and keeps activity and tracking logs as an audit trail; power users are identified and trained; a training and communication plan drives awareness and adoption; the tool is kept on its latest version.
- Evidence: Everything for L2, plus:
  - Evidence of the implemented tool [MCM.5.1] — must show: report proving the Data Catalog tool is in place in the entity.
  - Data access approval process [MCM.2.1] — must show: approved report documenting how authorisation is given to connect the catalog tool to the entity's data sources.
  - Metadata access approval process [MCM.2.2] — must show: approved report documenting scope-based access approval to metadata, with at least: system/tool name and version number; description of how access is requested and approved; a sample of role-based access groups.
  - Adoption and usage evidence [MCM.3.2] — must show: metadata populated in the tool; identified power users (advanced users who can coach others); a communication plan linking power users with other catalog users, giving at least a description of the communication actions and processes, their frequency, and the target audience.
  - Periodic audit report on catalog usage [MCM.5.3] — must show: audit samples of user information, of operations users carried out, and of the catalog's activity history and separately kept tracking/audit-trail logs.
  - Evidence of training delivered [MCM.3.1] — must show: delivered according to the plan; list of training programmes and awareness campaigns with topics, dates and attendee names; samples of MCM awareness activities (emails or text messages, publications, lectures or workshops); a sample staff attendance certificate.
  - Tool versioning report [MCM.5.4] — must show: developer of the tool in use; version number in use; date that version went live in the entity; number and date of the developer's latest release; the version-management approach used when something prevents upgrading to the latest release.

### L4 Managed · specs: MCM.6.1 · EN App I p. 30, App II pp. 122–124 · builds on L3
- Meaning: Metadata changes are monitored through automated notifications, and adoption and use of the tool are tracked against pre-defined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on catalog adoption and usage [MCM.6.1] — must show: up to date; approved by the authority holder; KPIs covering at least: registered users; active users; logins; metadata queries run; annotations (tags, comments) added to data assets; ratings added to data assets; trust certificates assigned to metadata; standard KPI cards.
  - Approved list of metadata quality KPIs — must show: approved, pre-defined KPI cards for metadata quality covering at least completeness, accuracy and consistency; standard KPI cards with recommendations and supporting data.

### L5 Pioneer · specs: — · EN App I p. 30, App II pp. 124–125 · builds on L4
- Meaning: Capture and exchange of business, technical and operational metadata is automated end to end; the catalog is continually monitored and improved, and updated whenever the National Data Bank (NDB) specifies a change.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on metadata and catalog tool quality — must show: up to date and approved; based on KPI results and domain developments; periodic review documents and their results; improvement mechanisms and enhancements made, with supporting documents; resources assigned to the improvement plan.
  - Metadata management automation report — must show: up to date and approved; proof that metadata management is fully automated end to end with a fully implemented catalog tool (e.g. automated metadata collection and exchange, shown by reports or screenshots).


## MCM.MQ.3 — Metadata management processes
Pages: EN edition App I pp. 31–32, App II pp. 125–130 · AR edition App I pp. 29–30, App II pp. 114–117.
Question (paraphrase): Has the entity defined and put into practice formal metadata management processes (such as prioritisation, population, access and quality-issue handling), backed by collaboration across the entity?

### L0 Absence of Capabilities · specs: — · EN App I p. 31, App II p. 125
- Meaning: There is no process for managing metadata.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 31, App II p. 125
- Meaning: Metadata is handled reactively and ad hoc (for example within projects or initiatives), with no formal practice.
- Evidence:
  - Evidence of existing metadata processes — must show: a document describing the processes currently used (e.g. reports, screenshots).

### L2 Defined · specs: MCM.4.2 MCM.4.4 MCM.4.5 MCM.4.6 MCM.4.7 · EN App I p. 31, App II pp. 125–126
- Meaning: Processes exist for managing metadata across business and technical applications, covering prioritisation, population, access, annotation, certification and quality, agreed through collaboration across the entity.
- Evidence:
  - Metadata identification process report — must show: how business and technical metadata for the catalog are identified and defined.
  - Metadata prioritisation process report — must show: how identified metadata is prioritised.
  - Metadata population process report [MCM.4.2] — must show: how metadata is registered and populated in the catalog; set up as a workflow in the automated catalog tool.
  - Metadata update process report [MCM.4.4] — must show: how catalog metadata is updated; set up as a workflow in the tool.
  - Metadata quality process report [MCM.4.5] — must show: how metadata quality issues are found and fixed; a way to report issues and produce remediation within defined SLAs; set up as a workflow in the tool.
  - Metadata annotation process report [MCM.4.6] — must show: regular review of user annotations (tags, comments) on catalog metadata; set up as a workflow in the tool.
  - Metadata certification process report [MCM.4.7] — must show: regular review of trust certificates that users assign to catalog metadata; set up as a workflow in the tool.

### L3 Activated · specs: MCM.5.2 MCM.4.1 · EN App I pp. 31–32, App II pp. 126–127 · builds on L2
- Meaning: The defined processes run end to end; update processes are automated as catalog workflows; an integrated metamodel is deployed with role-based access; metadata quality issues are found and fixed; complete metadata is collected and enriched; DG, DM and business teams work together through the tool.
- Evidence: Everything for L2, plus:
  - Evidence of processes running as catalog workflows — must show: approved report proving implementation and adoption, with a workflow chart for each of the seven processes (identification, prioritisation, population, update, quality, annotation, certification); a recent, approved report of the business metadata registered in the metadata repository; a recent, approved report of the technical metadata registered there.
  - Logs or list of notifications on metadata changes [MCM.5.2] — must show: logs or alerts triggered by metadata changes.
  - Evidence of telling catalog users about metadata updates — must show: report on contacting catalog users (e.g. by email) whenever metadata is updated.
  - Metadata Stewardship Coverage Model [MCM.4.1] — must show: report explaining the coverage model.

### L4 Managed · specs: MCM.6.2 · EN App I p. 32, App II pp. 128–129 · builds on L3
- Meaning: Metadata processes and activities are tracked against pre-defined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on metadata processes — must show: up to date; approved by the authority holder; how effectively the processes are being implemented; standard KPI cards with recommendations and supporting data.
  - KPI monitoring report on metadata quality [MCM.6.2] — must show: up to date; approved by the authority holder; KPI cards covering at least completeness ("completeness level of business and data dictionaries"), accuracy (how well definitions and descriptions fit the business context) and consistency (how uniform definitions are across departments); standard KPI cards with recommendations and supporting data.

### L5 Pioneer · specs: — · EN App I p. 32, App II pp. 129–130 · builds on L4
- Meaning: Metadata processes and practices are watched regularly so they keep improving, and optimisation techniques are applied to building taxonomies, ontologies or semantic representations.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on metadata management practices — must show: up to date and approved; based on KPI results and domain developments; periodic review documents and their results; improvement mechanisms and the improvements made, with supporting documents.

## Specifications in the MCM domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| MCM.1.1 | MCM.1 | Data Catalog implementation plan | P1 | All in-scope entities | MCM.MQ.1 L2 |
| MCM.1.2 | MCM.1 | Prioritise data sources for the catalog | P1 | All in-scope entities | MCM.MQ.2 L2 |
| MCM.1.3 | MCM.1 | Document a target metadata architecture | P1 | All in-scope entities | MCM.MQ.2 L2 |
| MCM.2.1 | MCM.2 | Approval process for connecting data sources | P2 | All in-scope entities | MCM.MQ.2 L3 |
| MCM.2.2 | MCM.2 | Role-based access to the catalog | P2 | All in-scope entities | MCM.MQ.2 L3 |
| MCM.3.1 | MCM.3 | Data Catalog training for users | P2 | All in-scope entities | MCM.MQ.2 L3 |
| MCM.3.2 | MCM.3 | Power users and adoption communication plan | P3 | All in-scope entities | MCM.MQ.2 L3 |
| MCM.4.1 | MCM.4 | Stewards assigned to all catalog metadata | P2 | All in-scope entities | MCM.MQ.3 L3 |
| MCM.4.2 | MCM.4 | Metadata population as a tool workflow | P2 | All in-scope entities | MCM.MQ.3 L2 |
| MCM.4.3 | MCM.4 | Metadata structure per NDMO catalog guidelines | P1 | All in-scope entities | MCM.MQ.1 L2 |
| MCM.4.4 | MCM.4 | Metadata update as a tool workflow | P2 | All in-scope entities | MCM.MQ.3 L2 |
| MCM.4.5 | MCM.4 | Metadata quality issue process with SLAs | P1 | All in-scope entities | MCM.MQ.3 L2 |
| MCM.4.6 | MCM.4 | Regular review of user annotations | P3 | All in-scope entities | MCM.MQ.3 L2 |
| MCM.4.7 | MCM.4 | Regular review of trust certificates | P2 | All in-scope entities | MCM.MQ.3 L2 |
| MCM.5.1 | MCM.5 | Implement an automated Data Catalog tool | P2 | All in-scope entities | MCM.MQ.2 L3 |
| MCM.5.2 | MCM.5 | Automated notifications of metadata changes | P2 | All in-scope entities | MCM.MQ.3 L3 |
| MCM.5.3 | MCM.5 | Track catalog user activity as audit trail | P2 | All in-scope entities | MCM.MQ.2 L3 |
| MCM.5.4 | MCM.5 | Keep the catalog tool on current release | P2 | All in-scope entities | MCM.MQ.2 L3 |
| MCM.6.1 | MCM.6 | Catalog usage and adoption KPIs | P2 | All in-scope entities | MCM.MQ.2 L4 |
| MCM.6.2 | MCM.6 | Metadata quality KPIs | P2 | All in-scope entities | MCM.MQ.3 L4 |
