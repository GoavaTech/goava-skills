# DSI: Data Sharing & Interoperability — maturity questions (NDI v2.0)
Arabic domain name: «تكامل البيانات ومشاركتها». 4 questions; the NDMO standard has 8 controls and 16 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

## DSI.MQ.1 — DSI plan and integration strategy
Pages: EN edition App I pp. 55–56, App II pp. 178–182 · AR edition App I pp. 52–53, App II pp. 158–162.
Question (paraphrase): Whether the entity has a data sharing and integration plan, consistent with the data sharing policies, and is carrying it out.

### L0 Absence of Capabilities · specs: — · EN App I p. 55, App II p. 178
- Meaning: No plan exists for data sharing or integration.
- Evidence: None required.

### L1 Establishing · specs: DSI.1.1 · EN App I p. 55, App II p. 178
- Meaning: Data is shared reactively and partly by manual exchange, inside the entity and with others; an initial integration assessment has located pain points and inefficiencies in data movement.
- Evidence:
  - List of current DSI practices — must show: the names of current DSI practices and activities; for each, at least one kind of proof (e-mail copies or screenshots, document copies, system screenshots).
  - Initial data integration assessment results [DSI.1.1] — must show: updated and approved; inventory of all IT components (data sources, systems, applications, data stores); high-level lineage with the rules by which data changes and how often; data models used by those components; list of all challenges found in data movement and integration.

### L2 Defined · specs: DSI.1.2 DSI.1.3 · EN App I p. 55, App II pp. 178–180 · builds on L1
- Meaning: A target integration architecture is built from the pain points; an integration strategy and implementation plan address them; data sharing policies for internal and external sharing follow SDAIA's Data Sharing Regulations; a training plan covers everyone involved in sharing.
- Evidence: Everything for L1, plus:
  - Data integration strategy — must show: approved by the entity's authority holder with an effective date; approved within the last three years; objectives, initiatives, projects and metrics for the integration activities and milestones, at least covering what the domain's specifications need; implementation roadmap; resources and budget assigned for the domain.
  - Target data integration architecture [DSI.1.2] — must show: integration requirements; architecture diagram; architecture components.
  - Data integration plan, including sharing activities [DSI.1.3] — must show: recent; approved by the entity's authority holder; summary architecture briefs; roadmap and charters of the projects and initiatives; resources and budget assigned to them.
  - Data sharing policies — must show: updated; approved by the authority holder; aligned with SDAIA's current National Data Governance policies; each policy has title, owner, version number and history, release date, objective, stakeholders, target audience, policy statement, scope, terminology, roles and responsibilities, communication process, monitoring procedure, document control (prepared, reviewed, approved), activation mechanisms, approval, references.
  - DSI training and awareness plan — must show: recent; approved by the entity's authority holder; programme dates; objectives covering at least the topics in SDAIA's requirements or policies on sharing (e.g. when the sharing process applies, good sharing practice, consequences of mishandling data, sharing standards, controls and principles); training methods and channels; awareness campaign channels (e-mail or SMS, publications, lectures or workshops).

### L3 Activated · specs: DSI.2.1 · EN App I pp. 55–56, App II pp. 180–181 · builds on L2
- Meaning: The plan and roadmap are being delivered; roles for handling sharing requests and integration work are assigned in line with the data management organisation and SDAIA's sharing regulations; sharing training runs according to the plan.
- Evidence: Everything for L2, plus:
  - Integration plan status report — must show: updated and approved; status of each initiative/project (started, in progress, completed, delayed) with reasons for delays or challenges; progress percentages for activities and milestones with what was actually done; supporting proof (reports, photos, documents or minutes).
  - DSI roles and responsibilities report — must show: updated; approved by the entity's authority holder; stewardship roles and responsibilities for DSI processes; named individuals assigned to them.
  - Data sharing training progress report [DSI.2.1] — must show: updated; approved by the entity's authority holder; target audience; programmes and campaigns delivered (topics, dates, attendee names, attendance certificates); samples of awareness activities (e-mail or SMS, publications, lectures or workshops).

### L4 Managed · specs: — · EN App I p. 56, App II pp. 181–182 · builds on L3
- Meaning: Delivery of DSI activities against the plan is tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for the integration plan and sharing activities — must show: up to date; approved by the entity's authority holder; effectiveness measured with predefined KPIs and indicator cards, each card with name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency (monthly/quarterly/biannual/annual), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved/delayed/not achieved etc.); plus improvement recommendations based on actual values and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 56, App II p. 182 · builds on L4
- Meaning: The plan and activities are continuously refined to support innovation and stay compliant with the sharing policies.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on the integration plan and sharing activities — must show: up to date; approved by the entity's authority holder; based on KPI results and domain developments; reviews held; outcome of each review; enhancements made, with supporting documents.


## DSI.MQ.2 — Internal and external data sharing process
Pages: EN edition App I pp. 56–58, App II pp. 182–186 · AR edition App I pp. 53–55, App II pp. 162–165.
Question (paraphrase): Whether the entity has defined and runs processes for sharing data internally and with other entities.

### L0 Absence of Capabilities · specs: — · EN App I p. 56, App II p. 182
- Meaning: No process exists for sharing data inside or outside the entity.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 57, App II p. 183
- Meaning: Data is shared internally and externally when needed, without formal practices.
- Evidence:
  - Current DSI practices, internal and external — must show: a report on current sharing practices and processes inside the entity and with others; for each, at least one kind of proof (e-mail copies or screenshots, document copies, system screenshots).

### L2 Defined · specs: DSI.5.1 DSI.7.1 DSI.7.2 · EN App I p. 57, App II pp. 183–184
- Meaning: An approved, standard sharing mechanism (forms, process, agreements) handles requests by classification level in line with sharing principles and regulations; request forms are given to requestors; internal and external Data Sharing Agreements exist.
- Evidence:
  - Data sharing process documentation, with classification levels and timelines [DSI.5.1] — must show: request reception; role assignment; classification level check; assessment against sharing principles; decision and feedback to the requestor; Business Data Executive approval; design and implementation of sharing controls; signing of the Data Sharing Agreement; delivery of data to the requestor.
  - Internal and external request forms — must show: the entity's approved templates for both kinds of request.
  - Internal Data Sharing Agreement template [DSI.7.1] — must show: internal agreements covering sharing between information systems within the entity (the evidence name says template, the criterion asks for the agreements; ambiguous in the source).
  - External Data Sharing Agreement template [DSI.7.2] — must show: purpose of sharing; details of the requesting and providing entities; lawful/regulatory basis; sharing details (date, duration etc.); liability provisions; signed by both the requestor and the Business Data Executive.

### L3 Activated · specs: DSI.5.1 DSI.6.1 DSI.7.1 DSI.7.2 DSI.7.3 · EN App I pp. 57–58, App II pp. 184–185 · builds on L2
Private organisations (the skills' guidance, not SDAIA's text): the certified national exchange channels named here (for example the Government Service Bus) are government channels, and DSI.6.1 (the request channel on the official government website) binds government entities only (specifications table below); treat those parts as optional / not applicable.
- Meaning: The sharing mechanism is in operation inside and outside the entity; external sharing uses only SDAIA-certified channels (e.g. Government Service Bus, National Information Center network) per SDAIA's Data Sharing Policy; controls ensure only authorised parties access and use shared data according to its sensitivity; live agreements are reviewed regularly; the official website has a channel for sharing requests.
- Evidence: Everything for L2, plus:
  - Proof the sharing process is operating (e.g. the mechanism communicated) [DSI.5.1] — must show: correspondence establishing a communication channel between the entities; communication showing approval of a formal sharing mechanism.
  - Proof of sharing through SDAIA-certified channels — must show: a report on electronic exchanges with requesting entities via certified channels (e.g. Data Marketplace, Government Service Bus); may include system screenshots or records and a report on use of the official government website.
  - Access authorisation controls document — must show: authorisation and usage controls for access to the official website channel that receives requests (the description speaks of controls on access to shared data; ambiguous in the source).
  - Requests submitted to and by the entity through the channel [DSI.6.1] — must show: records listing requests received and requests sent.
  - Entity responses to sharing requests — must show: acknowledgements of receipt together with the responses.
  - Adoption of the internal agreement template [DSI.7.1] — must show: a report proving the template was used for an internal request.
  - Adoption of the external agreement template [DSI.7.2] — must show: a report proving the template was used for a request from an external entity.
  - Documented review outcomes of agreements [DSI.7.3] — must show: a report on the results of the documented agreement reviews.

### L4 Managed · specs: DSI.8.1 · EN App I p. 58, App II pp. 185–186 · builds on L3
- Meaning: Sharing efficiency, progress and compliance are measured with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for sharing processes [DSI.8.1, KPIs 3, 4, 5, 6, 7 per App I] — must show: up to date; approved by the entity's authority holder; KPIs with indicator cards covering requests received, requests accepted/denied, requests sent, number of live agreements, average evaluation time per request in days; each card has name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.
  - Compliance audit methodology — must show: the methodology document (no minimum contents are given in the source).

### L5 Pioneer · specs: — · EN App I p. 58, App II p. 186 · builds on L4
- Meaning: Sharing is automated and kept current; practices are reviewed against changing business goals; data-as-a-service and data products are built and maintained proactively; DSI is fully automated and scalable with full protection and privacy control.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on DSI processes — must show: based on KPI results and domain developments; proof of process automation; periodic reviews and evaluations with documented results; improvements made, with supporting documents.


## DSI.MQ.3 — Data integration architecture
Pages: EN edition App I pp. 59–60, App II pp. 186–189 · AR edition App I pp. 56–57, App II pp. 166–168.
Question (paraphrase): Whether the entity has defined and put in place an integration architecture that moves data efficiently between stores, systems and applications.

### L0 Absence of Capabilities · specs: — · EN App I p. 59, App II p. 186
- Meaning: Nothing governs how data moves between the entity's systems and applications.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 59, App II pp. 186–187
- Meaning: Data is moved between stores, systems and applications as needed, with no formal architecture.
- Evidence:
  - Proof of data movement or integration — must show: examples inside the entity and with other entities.

### L2 Defined · specs: DSI.3.1 DSI.3.2 · EN App I p. 59, App II p. 187
- Meaning: Business requirements are set for each integration initiative, and each has a solution design based on the target integration architecture and its requirements document.
- Evidence:
  - Integration requirements document [DSI.3.1] — must show: defined scope; business goals; timeline; resources; cost estimate; functional requirements; non-functional requirements.
  - Solution design document [DSI.3.2] — must show: solution overview; target integration architecture; data orchestration as a data flow diagram (DFD); source-to-target mapping with the technical data format at source and target and the transformations needed at every intermediate staging point.

### L3 Activated · specs: DSI.3.3 · EN App I p. 59, App II pp. 187–188 · builds on L2
- Meaning: The architecture is being implemented through an integration development lifecycle per initiative; solutions are tested before production; sources are connected through approved integration patterns.
- Evidence: Everything for L2, plus:
  - Standard entity-wide integration development lifecycle — must show: approved; lifecycle stages; roles and responsibilities; practices applied during development.
  - Test scripts and executed integration and functional tests [DSI.3.3] — must show: aligned with the plan and solution design; defined test use cases; proof a test environment was set up; use cases run in that environment with documented results.

### L4 Managed · specs: DSI.8.1 DSI.3.4 · EN App I p. 59, App II pp. 188–189 · builds on L3
- Meaning: The effectiveness of integration initiatives is tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for integration initiatives [DSI.8.1, KPIs 1, 2 per App I] — must show: up to date; approved by the entity's authority holder; KPIs with indicator cards covering data transfer rate between systems/applications and latency between sources and targets; each card has name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.
  - Integration solution monitoring and maintenance document [DSI.3.4] — must show: reports of detected bugs or errors; end-user change requests for changed business requirements.

### L5 Pioneer · specs: — · EN App I p. 60, App II p. 189 · builds on L4
- Meaning: The integration architecture is reviewed regularly and practices improved with modern methods such as CI/CD pipelines that automate solution improvement.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on integration practices — must show: updated and approved; based on KPI results and domain developments; periodic reviews with documented results; improvements made, with supporting documents.
  - Improvement mechanisms, e.g. CI/CD pipeline details — must show: the automation pipeline for continuous integration and delivery.


## DSI.MQ.4 — Sharing controls and ETL/ELT processes
Pages: EN edition App I pp. 60–62, App II pp. 189–193 · AR edition App I pp. 57–58, App II pp. 168–171.
Question (paraphrase): Whether the entity has put in place, and operates, controls on sharing and processes that transform and move data efficiently.

### L0 Absence of Capabilities · specs: — · EN App I p. 60, App II p. 189
- Meaning: No controls or processes exist for sharing, transforming or moving data.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 60, App II p. 189
- Meaning: Controls on sharing and movement between applications are applied reactively, without formal controls or processes.
- Evidence:
  - Existing integration or movement processes — must show: a report on the current integration or data movement processes in the entity.

### L2 Defined · specs: DSI.4.1 DSI.4.2 · EN App I pp. 60–61, App II p. 190
- Meaning: Sharing controls, processes and standards for transformation and movement are defined; a risk assessment of DSI processes is done; processes to classify and protect data and support privacy are defined.
- Evidence:
  - ETL process [DSI.4.1] — must show: a report on the processes and standards for integrating data from different sources and loading it into the data warehouse (Extract, Transform, Load).
  - ELT process [DSI.4.2] — must show: a report on the processes and standards for landing unstructured data unchanged, in its original format, in the data lake (Extract, Load, Transform).
  - Risk assessment of datasets to be shared — must show: an assessment of risks that sharing the entity's datasets may cause.
  - Defined data sharing controls — must show: a report on the controls identified and defined for sharing.

### L3 Activated · specs: DSI.4.1 DSI.4.2 · EN App I p. 61, App II pp. 190–192 · builds on L2
- Meaning: ETL/ELT processes and sharing controls are in use (warehouse loading from many sources; raw unstructured data kept in the lake); standards for development, transformation and movement apply across applications; security controls follow the National Cybersecurity Authority (NCA); shared datasets get controls required by the Data Sharing Policy and other rules.
- Evidence: Everything for L2, plus:
  - Implemented ETL process [DSI.4.1] — must show: Extract (identify sources; extract; stage temporarily in a physical store such as disk or memory); Transform (mapping/planning; de-duplication, filling missing values, filtering, sorting, joining, splitting; review to validate correctness); Load (store transformed data in the warehouse).
  - Implemented ELT process [DSI.4.2] — must show: Extract (identify sources; extract); Load (store raw native-format data in the lake); Transform (mapping/planning; the same transformation operations; review to validate correctness).
  - Implemented controls report — must show: controls applied to ETL/ELT (e.g. sharing, integration, access authorisation); proof that everyone involved in sharing applied suitable security controls in line with laws, regulations and NCA requirements; proof they are authorised to view, obtain and use the data (possibly with security screening depending on sensitivity under the DC standards) and are trained to handle shared data; proof they applied the management and protection controls in SDAIA's National Data Governance policies, e.g. legal basis, delegation/authorisation, data type, pre-processing, sharing method, use and maintenance, sharing duration, number of times shared, cancellation, liability provisions.

### L4 Managed · specs: — · EN App I p. 61, App II p. 192 · builds on L3
- Meaning: The effectiveness of DSI controls, processes and standards is tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for DSI controls, processes and standards — must show: up to date; approved by the entity's authority holder; predefined KPIs with indicator cards, each card with name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I pp. 61–62, App II p. 193 · builds on L4
- Meaning: Sharing and integration controls and practices are continuously improved using advanced interoperability approaches (e.g. event-driven, event sourcing, data mesh); transformed and merged data is offered as a service (DaaS) for transactions, reporting, analysis and innovation; periodic audits of applications and systems are automated.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on DSI processes and control automation — must show: updated and approved; covers mechanisms to automate DSI controls, standards and practices; periodic reviews with documented results; improvements made, with supporting documents.

## Specifications in the DSI domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| DSI.1.1 | DSI.1 | Initial assessment of integration pain points | P1 | All in-scope entities | DSI.MQ.1 L1 |
| DSI.1.2 | DSI.1 | Target data integration architecture | P1 | All in-scope entities | DSI.MQ.1 L2 |
| DSI.1.3 | DSI.1 | Integration plan with roadmap and budget | P1 | All in-scope entities | DSI.MQ.1 L2 |
| DSI.2.1 | DSI.2 | Sharing training for involved staff | P2 | All in-scope entities | DSI.MQ.1 L3 |
| DSI.3.1 | DSI.3 | Requirements document per integration initiative | P1 | All in-scope entities | DSI.MQ.3 L2 |
| DSI.3.2 | DSI.3 | Solution design with DFD and mapping | P1 | All in-scope entities | DSI.MQ.3 L2 |
| DSI.3.3 | DSI.3 | Integration and functional testing before production | P2 | All in-scope entities | DSI.MQ.3 L3 |
| DSI.3.4 | DSI.3 | Monitor and maintain live integrations | P3 | All in-scope entities | DSI.MQ.3 L4 |
| DSI.4.1 | DSI.4 | Documented ETL process into the warehouse | P2 | All in-scope entities | DSI.MQ.4 L2, DSI.MQ.4 L3 |
| DSI.4.2 | DSI.4 | Documented ELT process into the data lake | P2 | All in-scope entities | DSI.MQ.4 L2, DSI.MQ.4 L3 |
| DSI.5.1 | DSI.5 | Follow the regulated nine-step sharing process | P1 | All in-scope entities | DSI.MQ.2 L2, DSI.MQ.2 L3 |
| DSI.6.1 | DSI.6 | Sharing request channel on official website | P1 | Government entities only | DSI.MQ.2 L3 |
| DSI.7.1 | DSI.7 | Template for internal sharing agreements | P2 | All in-scope entities | DSI.MQ.2 L2, DSI.MQ.2 L3 |
| DSI.7.2 | DSI.7 | Signed external agreements with agreed controls | P1 | All in-scope entities | DSI.MQ.2 L2, DSI.MQ.2 L3 |
| DSI.7.3 | DSI.7 | Regular review of live agreements | P2 | All in-scope entities | DSI.MQ.2 L3 |
| DSI.8.1 | DSI.8 | Integration and sharing KPIs | P2 | All in-scope entities | DSI.MQ.2 L4, DSI.MQ.3 L4 |
