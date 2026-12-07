# RMD: Reference and Master Data Management — maturity questions (NDI v2.0)
Arabic domain name: «إدارة البيانات المرجعية والرئيسية». 3 questions; the NDMO standard has 6 controls and 18 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

## RMD.MQ.1 — RMD management plan
Pages: EN edition App I pp. 62–63, App II pp. 193–196 · AR edition App I pp. 59–60, App II pp. 172–174.
Question (paraphrase): Whether the entity has a plan, and is carrying it out, to strengthen how it manages reference and master data.

### L0 Absence of Capabilities · specs: — · EN App I p. 62, App II p. 193
- Meaning: No RMD management plan exists.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 62, App II p. 193
- Meaning: Reference and master data are handled reactively, without formal practices.
- Evidence:
  - Current RMD practices — must show: a report on how reference and/or master data are managed today.

### L2 Defined · specs: RMD.1.1 · EN App I p. 62, App II pp. 193–194
- Meaning: An approved RMD management plan exists, with a roadmap of activities, resources, training and budget for delivering it.
- Evidence:
  - RMD management plan [RMD.1.1] — must show: recent; approved by the entity's authority holder; roadmap of activities and milestones that at least covers what the domain's specifications need; resources and budget assigned to the roadmap activities.

### L3 Activated · specs: RMD.3.1 RMD.4.1 RMD.6.1 RMD.6.2 · EN App I pp. 62–63, App II pp. 194–195 · builds on L2
- Meaning: The plan and roadmap are being delivered; RMD roles are defined and active; business and IT data stewards are assigned within the data management organisation; staff who manage RMD are trained as part of change management; change requests and decisions are logged; registered RMD initiatives are carried through the Statement of Architecture Work.
- Evidence: Everything for L2, plus:
  - Plan implementation status report — must show: status of each initiative/project (started, in progress, completed, delayed) with reasons for delays or challenges; progress percentages for activities and milestones with what was actually done; supporting proof (reports, photos, documents or minutes).
  - RMD training status report [RMD.3.1] — must show: samples of RMD awareness activities (messages, publications, lectures or workshops); a sample training attendance certificate for staff.
  - RMD operating model showing stewardship coverage [RMD.4.1] — must show: business and IT data stewards named for every defined RMD set.
  - RMD change request log [RMD.6.1] — must show: one consolidated log with the change requests and the decisions taken on them.
  - RMD documents and artefacts [RMD.6.2] — must show: planning documents and supporting artefacts for RMD initiatives, including a register of the architecture status of every initiative (e.g. Statement of Architecture Work scope document).

### L4 Managed · specs: — · EN App I p. 63, App II pp. 195–196 · builds on L3
- Meaning: The effectiveness of the plan and activities is tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for the RMD plan — must show: up to date; approved by the entity's authority holder; predefined KPIs with indicator cards, each card with name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency (monthly/quarterly/biannual/annual), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved/delayed/not achieved etc.); plus improvement recommendations based on actual values and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 63, App II p. 196 · builds on L4
- Meaning: The plan and activities are reviewed and refreshed on an ongoing basis.
- Evidence: Everything for L4, plus:
  - RMD plan continuous improvement report — must show: up to date; approved by the entity's authority holder; improvement driven by KPI results and domain developments; reviews held; outcome of each review; improvements made, with supporting documents.


## RMD.MQ.2 — RMD lifecycle processes
Pages: EN edition App I pp. 64–65, App II pp. 197–200 · AR edition App I pp. 60–61, App II pp. 174–177.
Question (paraphrase): Whether the entity has defined and runs processes that manage RMD objects from creation through to archiving.

### L0 Absence of Capabilities · specs: — · EN App I p. 64, App II p. 197
- Meaning: No RMD management processes exist.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 64, App II p. 197
- Meaning: RMD operations happen reactively or only within some projects, without formal practices.
- Evidence:
  - Projects or initiatives with identified RMD — must show: proof of an existing project or initiative that works with identified reference and/or master data objects.

### L2 Defined · specs: RMD.1.2 RMD.1.3 RMD.1.4 RMD.2.1 RMD.5.1 · EN App I p. 64, App II pp. 197–198
- Meaning: Processes for managing RMD objects across business and technical applications are defined; requirements are documented from business needs; objects are identified, prioritised and classed as internal or external; match-and-merge standards and rules are set; lifecycle processes (create, modify, archive) and their SLAs are defined.
- Evidence:
  - Identified, prioritised and categorised RMD objects [RMD.1.2] — must show: master data objects (internal and external); reference data objects (internal and external); the sources and applications that create, read, update and delete them; objects logically grouped and prioritised.
  - Reference data categorisation [RMD.1.3] — must show: internal and external reference data.
  - Master data categorisation [RMD.1.4] — must show: internal and external master data. (The criterion text says "reference data" here, p. 197; apparently a copy error.)
  - RMD requirements [RMD.2.1] — must show: RMD roles across the lifecycle from creation to archiving; rules for matching and merging master records from several sources into Golden Records; requirements for supplying Golden Records to consuming applications; requirements for supplying reference data objects to consuming applications; data quality requirements for RMD objects, as input to the initial data quality assessment in the DQ domain.
  - SLAs for RMD lifecycle management [RMD.5.1] — must show (SDAIA: should): time frame for carrying out an RMD request; escalation steps when an SLA is breached.

### L3 Activated · specs: RMD.4.2 · EN App I p. 64, App II pp. 198–199 · builds on L2
Private organisations (the skills' guidance, not SDAIA's text): use of the National Reference Data Platform, a national platform, is optional / not applicable.
- Meaning: The RMD processes are in use; match, merge and survivorship rules are built into transformation rules and applied in the entity's applications; standard reference data rules are embedded and managed centrally, taking national reference data into account.
- Evidence: Everything for L2, plus:
  - RMD lifecycle management process [RMD.4.2] — must show: a process from creation to archiving/disposal, with roles and steps for at least creating, modifying and archiving RMD objects and instances.
  - Proof of participation in or use of national reference datasets — must show: sample screenshots showing (a) reference datasets the entity has published to the National Reference Data Platform, (b) platform datasets the entity consumes, (c) the upload steps the entity followed.

### L4 Managed · specs: RMD.5.2 · EN App I p. 65, App II pp. 199–200 · builds on L3
- Meaning: The lifecycle processes for RMD objects are tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI and SLA monitoring report for RMD processes [RMD.5.2] — must show: up to date; approved by the entity's authority holder; KPIs with indicator cards covering number of incorrect values in master data records, mean time to repair (MTTR) for RMD quality issues, and volume of change requests to RMD objects; each card has name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 65, App II p. 200 · builds on L4
- Meaning: RMD processes and standards are continuously monitored and improved.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on RMD processes and standards — must show: based on KPI results and domain developments; proof that RMD processes are automated; periodic reviews and their documented results; the improvement mechanisms.


## RMD.MQ.3 — RMD data hub as trusted source
Pages: EN edition App I pp. 65–67, App II pp. 201–206 · AR edition App I pp. 62–63, App II pp. 177–181.
Question (paraphrase): Whether the entity runs a data hub or tool that acts as the trusted source behind its RMD processes.

### L0 Absence of Capabilities · specs: — · EN App I p. 65, App II p. 201
- Meaning: No tools are used to manage reference and master data.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 65, App II p. 201
- Meaning: RMD sits in separate data sources with no standard tooling.
- Evidence:
  - Proof of RMD held in standalone sources — must show: reference and/or master data managed inside databases used for a particular ongoing project.

### L2 Defined · specs: RMD.2.2 RMD.2.3 RMD.2.4 RMD.2.5 · EN App I pp. 65–66, App II pp. 201–203
- Meaning: The needed hub/tool has been identified from business and technical requirements; a hub implementation pattern is agreed and the hub designed; conceptual and information architectures follow from that design; RMD models are built; technical requirements for the hub are documented from the target information architecture.
- Evidence:
  - Target RMD architecture design [RMD.2.2] — must show: a chosen hub implementation pattern for master data based on the entity's RMD requirements; centralised management of reference data, with the hub as the single source where reference data is created and changed; all critical consuming applications take reference data from the hub.
  - RMD conceptual architecture [RMD.2.3] — must show: based on the selected hub design, with foundational components and their high-level capabilities; architecture description; component definitions and purposes (hub, data sources, consuming applications etc.); overall conceptual diagram showing how components meet the RMD requirements.
  - RMD information architecture [RMD.2.4] — must show: based on the conceptual architecture; inventory of RMD objects with metadata definitions; conceptual and logical master data model with relationships; inventory of RMD sources; match-and-merge rules for building Golden Records; RMD flows (one- or two-way) for master records between sources and hub, Golden Records between hub and critical consuming applications, and reference data between hub and critical consuming applications.
  - RMD hub/tool technical requirements [RMD.2.5] — must show: based on the target information architecture; workflow management (creating and changing RMD records; assigning MDM stewardship); version control of record changes over time; functional capabilities (e.g. import, export, mappings, automating collection and cleansing tasks); technical capabilities (e.g. API integration with upstream and downstream systems); security for data exchange between hub and connected systems.

### L3 Activated · specs: RMD.4.3 RMD.4.4 · EN App I p. 66, App II pp. 203–204 · builds on L2
- Meaning: The chosen hub is live and operated as the entity-wide trusted source for RMD, and can take on new sources and support workflows and customisations (e.g. localisation, privacy, consent, hierarchy management, exception handling, automated alerts).
- Evidence: Everything for L2, plus:
  - Implemented RMD hub [RMD.4.3] — must show: physical hub technical components deployed to meet the target information architecture; master data model set up in the hub as defined; RMD objects loaded; replication running between master data source systems and the hub; synchronisation running between the hub and consuming applications.
  - Workflow documents establishing the hub as trusted source [RMD.4.4] — must show: proof that the hub is the trusted source for every information system or new application that needs the relevant RMD objects.

### L4 Managed · specs: — · EN App I p. 66, App II pp. 204–205 · changed in v2.0: acceptance criteria · builds on L3
- Meaning: Adoption and use of the hub are tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for hub/tool capabilities — must show: up to date; approved by the entity's authority holder; hub/tool capabilities monitored with predefined KPIs and indicator cards (no minimum KPI list is given); each card has name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I pp. 66–67, App II pp. 205–206 · builds on L4
- Meaning: The hub is regularly checked so that it covers all new and changed sources, its tools stay optimised and automation grows with industry trends; a central hub/tool hosts and maintains all RMD objects as the trusted source.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on the RMD information architecture and hub — must show: based on KPI results and domain developments; periodic reviews of hub/tool performance with documented results; improvement mechanisms for the hub/tool.

## Specifications in the RMD domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| RMD.1.1 | RMD.1 | RMD plan with roadmap and budget | P1 | All in-scope entities | RMD.MQ.1 L2 |
| RMD.1.2 | RMD.1 | Identify, group and prioritise RMD objects | P1 | All in-scope entities | RMD.MQ.2 L2 |
| RMD.1.3 | RMD.1 | Class reference data as internal or external | P1 | All in-scope entities | RMD.MQ.2 L2 |
| RMD.1.4 | RMD.1 | Class master data as internal or external | P1 | All in-scope entities | RMD.MQ.2 L2 |
| RMD.2.1 | RMD.2 | Documented RMD lifecycle and provisioning requirements | P1 | All in-scope entities | RMD.MQ.2 L2 |
| RMD.2.2 | RMD.2 | Choose a data hub implementation pattern | P1 | All in-scope entities | RMD.MQ.3 L2 |
| RMD.2.3 | RMD.2 | Conceptual architecture for the RMD environment | P1 | All in-scope entities | RMD.MQ.3 L2 |
| RMD.2.4 | RMD.2 | Information architecture: objects, models, sources, flows | P2 | All in-scope entities | RMD.MQ.3 L2 |
| RMD.2.5 | RMD.2 | Technical requirements for the RMD hub | P2 | All in-scope entities | RMD.MQ.3 L2 |
| RMD.3.1 | RMD.3 | Training for staff who manage RMD | P2 | All in-scope entities | RMD.MQ.1 L3 |
| RMD.4.1 | RMD.4 | Business and IT stewards for all RMD | P1 | All in-scope entities | RMD.MQ.1 L3 |
| RMD.4.2 | RMD.4 | Lifecycle process: create, modify, archive | P2 | All in-scope entities | RMD.MQ.2 L3 |
| RMD.4.3 | RMD.4 | Implement and load the RMD hub | P2 | All in-scope entities | RMD.MQ.3 L3 |
| RMD.4.4 | RMD.4 | Hub as trusted source for new systems | P2 | All in-scope entities | RMD.MQ.3 L3 |
| RMD.5.1 | RMD.5 | SLAs for the RMD lifecycle process | P2 | All in-scope entities | RMD.MQ.2 L2 |
| RMD.5.2 | RMD.5 | RMD KPIs (errors, MTTR, change volume) | P2 | All in-scope entities | RMD.MQ.2 L4 |
| RMD.6.1 | RMD.6 | Register of change requests and decisions | P2 | All in-scope entities | RMD.MQ.1 L3 |
| RMD.6.2 | RMD.6 | Register of Statement of Architecture Work documents | P2 | All in-scope entities | RMD.MQ.1 L3 |
