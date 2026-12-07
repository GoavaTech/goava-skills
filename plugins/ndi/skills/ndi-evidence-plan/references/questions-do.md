# DO: Data Storage & Operations — maturity questions (NDI v2.0)
Arabic domain name: «تخزين وتشغيل البيانات». 3 questions; the NDMO standard has 5 controls and 14 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

## DO.MQ.1 — Operations, storage and retention plan
Pages: EN edition App I pp. 40–41, App II pp. 144–149 · AR edition App I pp. 37–38, App II pp. 130–134.
Question (paraphrase): Whether the entity has a plan, and is carrying it out, for meeting its needs in data operations, storage and retention.

### L0 Absence of Capabilities · specs: — · EN App I p. 40, App II p. 144
- Meaning: There is no plan covering data operations, storage, retention or disaster recovery.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 40, App II p. 144
- Meaning: Operations, storage and retention are handled, but reactively and case by case.
- Evidence:
  - Initial operations and storage plan (approved) — must show: a roadmap with activities and milestones; resources and budget assigned.

### L2 Defined · specs: DO.1.1 DO.1.3 DO.2.1 DO.1.2 DO.1.4 · EN App I p. 40, App II pp. 144–146
- Meaning: An approved operations and storage plan and roadmap exist, covering storage forecasting, budget and resources, and system prioritisation, and aligned with policy work, tool choice, continuity, backup and DR plans.
- Evidence:
  - Developed operations and storage plan [DO.1.1] — must show: approved by the entity's authority holder; roadmap of activities and milestones that at least covers what the domain's specifications need; resources and budget assigned to the roadmap activities.
  - Information systems priority list [DO.1.3] — must show: systems ranked by business criticality (for continuity); ranking matches the recovery order in the DR plan.
  - Approved policies for operations, storage, retention and business continuity [DO.2.1] — must show: a report on the approved policies covering at least storage conditions that protect data in a disaster; retention periods by data type, classification level, business value and legal requirements; disposal/destruction rules by type and classification; actions on accidental permanent data loss. Each policy document has at least: title, owner, version number and history, release date, objective, stakeholders/target audience, policy statement, scope, terminology, roles and responsibilities, communication process, how compliance is monitored, document control (prepared, reviewed, approved), activation mechanisms, approval, references.
  - Periodic storage capacity forecasting plan [DO.1.2] — must show: a periodic forecast report for proactive capacity planning including historical storage use; performance evaluation of the entity's applications and needs; list of upcoming applications to be built.
  - Database technology evaluation process and selection criteria [DO.1.4] — must show: TCO (at least licensing, support, training, hardware); availability of skilled people internally and in the market; existing related software tools in the entity; volume and velocity limits; reliability; scalability; security controls.

### L3 Activated · specs: DO.1.2 DO.1.4 · EN App I pp. 40–41, App II pp. 146–148 · builds on L2
- Meaning: The plan is being carried out, operations/storage/retention roles are assigned and active within the data management organisation, database performance is reported and storage capacity is forecast periodically.
- Evidence: Everything for L2, plus:
  - Plan implementation status report — must show: status of each initiative/project (started, in progress, completed, delayed) with reasons for delays or challenges; progress percentages for activities and milestones with what was actually done; supporting proof (reports, photos, documents or minutes).
  - Storage trend forecast [DO.1.2] — must show: forecast of future storage capacity needs; budget estimate for future storage purchases.
  - Database technology evaluation report [DO.1.4] — must show: performance of the database technologies; vendor support availability for the current version of each; support availability for related tools and operating systems.
  - Application performance assessment — must show: transaction counts per application; percentage of work done through applications (automation rate); availability of applications to users.
  - Application development roadmap with status report — must show: activities and milestones; development prioritisation; development status of each application.
  - Budget estimates for future storage procurement — must show: a report of estimated budgets for future storage purchases.
  - Data operations orchestration document — must show: teams assigned to operate and maintain system data and to process and analyse data.

### L4 Managed · specs: DO.5.1 · EN App I p. 41, App II pp. 148–149 · builds on L3
- Meaning: Progress and effectiveness of the operations plan are tracked against predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for the operations plan [DO.5.1] — must show: up to date; approved by the entity's authority holder; KPIs with indicator cards covering at least storage capacity percentage, percentage of total capacity used (the first two items overlap; ambiguous in the source), utilisation per database type, percentage of capacity used for backups, number of data transactions executed, average query execution time; each card has name/code, owner, coordinator, description, objective measured (with the specification or process it belongs to), formula, unit, baseline, target, measurement frequency (monthly/quarterly/biannual/annual), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved/delayed/not achieved etc.); the report also gives improvement recommendations based on actual values and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 41, App II p. 149 · builds on L4
- Meaning: Operations, storage, retention and recovery practices are reviewed and improved on an ongoing basis.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on operations, storage and retention — must show: up to date; approved by the entity's authority holder; improvement of the storage plan driven by KPI results and domain developments; reviews held; outcome of each review; improvements made, with supporting documents.


## DO.MQ.2 — Database operations procedures
Pages: EN edition App I pp. 42–44, App II pp. 149–152 · AR edition App I pp. 39–40, App II pp. 134–136.
Question (paraphrase): Whether database operations follow a defined methodology, processes and SOPs.

### L0 Absence of Capabilities · specs: — · EN App I p. 42, App II p. 149
- Meaning: No practices or processes exist for running and managing databases.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 42, App II p. 150
- Meaning: Database operations happen, but without a standard approach and with few or no documented procedures.
- Evidence:
  - Proof of database operations carried out — must show: examples such as e-mails or screenshots.

### L2 Defined · specs: DO.3.1 DO.3.2 DO.3.3 DO.3.4 · EN App I p. 42, App II p. 150
- Meaning: Processes for database operations, monitoring, storage configuration and access control are defined; roles and support levels are set; SOPs assign responsibilities across operations and IT; the DBMS is kept current; SLAs guide operations.
- Evidence (one process document covering items A–E):
  - A. Database monitoring [DO.3.1] — must show: a process for regular monitoring and reporting of database performance.
  - B. Database access control [DO.3.2] — must show: a detailed process for granting employees access to databases.
  - C. Storage configuration management [DO.3.3] — must show: configuration identification; change control; status accounting; configuration audits.
  - D. DBMS versioning [DO.3.4] — must show: a management plan for new releases/versions; the strategy with its analysis and rationale.
  - E. Database performance SLAs and OLAs — must show: the process for defining them.

### L3 Activated · specs: DO.3.1 DO.3.5 · EN App I pp. 42–43, App II pp. 150–151 · builds on L2
- Meaning: The defined processes are in use, with SOPs for performance monitoring and reporting, role-based access, configuration management and DBMS versioning (production changes); SOPs cover support levels, communication, escalation and resolution with all stakeholders; operations roles are filled; SLAs and OLAs are enforced as agreed with the business.
- Evidence: Everything for L2, plus:
  - Database monitoring status report [DO.3.1] — must show: capacity (unused storage); availability to users when needed; query execution performance (times, durations, errors); tracking of database changes for root-cause analysis.
  - Database operations operating model — must show: approved; team roles and responsibilities; procedures and practices for managing database operations; supporting technologies.
  - Proof of agreements (SLAs and OLAs) [DO.3.5] — must show: a report on database performance agreements including the timeframe in which the database is available to users; maximum completion time for electronic transactions on a given application; escalation steps for each agreement when it is breached.

### L4 Managed · specs: — · EN App I p. 43, App II pp. 151–152 · builds on L3
- Meaning: Database operations processes and SOPs are tracked against predefined KPIs and thresholds.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for database operations management — must show: up to date; approved by the entity's authority holder; predefined KPIs with indicator cards, each card with name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I pp. 43–44, App II p. 152 · builds on L4
- Meaning: Operations and storage practices are continuously improved; leading practices such as DataOps are assessed and adopted; SLA/OLA and KPI/KQI metrics are reviewed proactively; preventive measures keep operations running; lessons are kept in a knowledge base.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on operations and storage processes — must show: based on KPI results and domain developments; proof that data processes and storage are automated; periodic reviews and their documented results; the improvement mechanisms in place.
  - Knowledge base documents — must show: lessons learnt, test/trial cases and user stories; a log of errors and issues; the solutions to those errors and issues.


## DO.MQ.3 — Backup, DR and business continuity
Pages: EN edition App I pp. 44–45, App II pp. 153–158 · AR edition App I pp. 41–42, App II pp. 137–140.
Question (paraphrase): Whether the entity has business continuity practices for its data, including backup, disaster recovery and a defined BCP.

### L0 Absence of Capabilities · specs: — · EN App I p. 44, App II p. 153
- Meaning: No continuity plans, practices or processes exist, including backup and DR.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 44, App II p. 153
- Meaning: Backup and DR happen reactively and case by case.
- Evidence:
  - Sample backup instructions — must show: a sample instruction document for storage backups (e-mail, guide or manual).

### L2 Defined · specs: DO.4.1 DO.4.2 · EN App I p. 44, App II pp. 153–154
- Meaning: Continuity, backup and DR plans and processes are defined in line with SDAIA's regulatory requirements, and RTO/RPO are set for critical systems (e.g. backup frequency, backup location, medium, scope).
- Evidence:
  - Backup and recovery processes [DO.4.1] — must show: backup frequency per information system; backup scope per system (data and database transaction logs); backup location (storage medium and physical site); periodic checks that backups completed, using copies in non-production environments.
  - BCP and processes — must show: risk assessment and business impact analysis; roles and responsibilities; alternative work sites; infrastructure; incident management; how continuity steps are communicated to stakeholders such as staff and customers; periodic scenario-based training and simulations to test the response and find improvements.
  - DR plan and processes [DO.4.2] — must show: prioritised list of systems with recovery order; roles for handling and responding to incidents; steps to trigger a response to each incident; steps to limit damage to critical operations; RPO per system in the plan; RTO per system in the plan; recovery/restoration activities; periodic scenario-based training and simulations.
  - Database change and rollback actions — must show: the defined measures and steps to apply changes to each database and to roll them back when needed.

### L3 Activated · specs: DO.4.3 · EN App I pp. 44–45, App II pp. 154–156 · builds on L2
- Meaning: The BCP and the backup and recovery processes are in operation, at least for critical systems; role-based access to production data and all RTO/RPO arrangements (high availability, load balancing etc.) are agreed with business and IT and put in place; incident response teams are active.
- Evidence: Everything for L2, plus:
  - Technical design document — must show: infrastructure details of the main site and the DR site; processes and procedures for data recovery; system architecture (hardware, software, network); tasks of the DR technical team; testing and maintenance procedures for DR.
  - BCP run report — must show: the output after executing the BCP, with results and recommendations; implementation status of the BCP, practices and processes.
  - DR plan run report — must show: the output after executing the DR plan, with results and recommendations; implementation status of the DR plan, practices and processes.
  - Change request form for production data changes — must show: approved form/template; requester details; description of the change; reason; impact on the current system, daily operations and end users; implementation steps; backup plan; testing period before final approval; rollback plan; approval by the entity's authority holder.
  - Production data access control document [DO.4.3] — must show: based on an authorisation matrix by job role; the change requests that start the process; steps for controlled implementation of database changes; steps for reversing changes when problems are found. (The listed contents describe a change process rather than access control; ambiguous in the source.)

### L4 Managed · specs: — · EN App I p. 45, App II pp. 156–157 · builds on L3
- Meaning: BCP and DR practices are tracked against predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for BCP and DR — must show: up to date; approved by the entity's authority holder; effectiveness of the BCP and DR measured with predefined KPIs and indicator cards, each card with name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 45, App II pp. 157–158 · builds on L4
- Meaning: Backup, recovery and DR processes are continuously improved; RTO and RPO are exercised and validated periodically; the BCP is revised regularly for lessons, trends and business needs.
- Evidence: Everything for L4, plus:
  - BCP continuous improvement report — must show: based on KPI results and domain developments; improvements made to at least the BCP, production access control processes, backup and recovery processes, and the DR plan; periodic reviews and their documented results; the improvement mechanisms (the source words these two items in terms of "data processes and storage", pp. 157–158).

## Specifications in the DO domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| DO.1.1 | DO.1 | Data operations plan with roadmap and budget | P1 | All in-scope entities | DO.MQ.1 L2 |
| DO.1.2 | DO.1 | Periodic storage capacity and budget forecasts | P2 | All in-scope entities | DO.MQ.1 L2, DO.MQ.1 L3 |
| DO.1.3 | DO.1 | Rank systems by criticality for recovery order | P1 | All in-scope entities | DO.MQ.1 L2 |
| DO.1.4 | DO.1 | Process for evaluating and choosing DBMS software | P2 | All in-scope entities | DO.MQ.1 L2, DO.MQ.1 L3 |
| DO.2.1 | DO.2 | Storage, retention and disposal policy | P1 | All in-scope entities | DO.MQ.1 L2 |
| DO.3.1 | DO.3 | Regular database performance monitoring and reporting | P2 | All in-scope entities | DO.MQ.2 L2, DO.MQ.2 L3 |
| DO.3.2 | DO.3 | Role-based database access process | P2 | All in-scope entities | DO.MQ.2 L2 |
| DO.3.3 | DO.3 | Storage configuration management process | P2 | All in-scope entities | DO.MQ.2 L2 |
| DO.3.4 | DO.3 | Keep DBMS on current release or justify | P3 | All in-scope entities | DO.MQ.2 L2 |
| DO.3.5 | DO.3 | Database performance SLAs with escalation | P2 | All in-scope entities | DO.MQ.2 L3 |
| DO.4.1 | DO.4 | Backup and recovery process per system | P2 | All in-scope entities | DO.MQ.3 L2 |
| DO.4.2 | DO.4 | Disaster recovery plan with RPO and RTO | P2 | All in-scope entities | DO.MQ.3 L2 |
| DO.4.3 | DO.4 | Controlled production database change process | P2 | All in-scope entities | DO.MQ.3 L3 |
| DO.5.1 | DO.5 | Storage usage KPIs | P2 | All in-scope entities | DO.MQ.1 L4 |
