# DAM: Data Architecture and Modelling — maturity questions (NDI v2.0)
Arabic domain name: «النمذجة وهيكلة البيانات». 2 questions; the NDMO standard has 7 controls and 13 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

## DAM.MQ.1 — Data architecture improvement plan
Pages: EN edition App I pp. 50–52, App II pp. 169–174 · AR edition App I pp. 48–49, App II pp. 151–154.
Question (paraphrase): Whether the entity has a plan, and is carrying it out, to strengthen its data architecture capabilities.

### L0 Absence of Capabilities · specs: — · EN App I p. 50, App II p. 169
- Meaning: There is no plan for data architecture and modelling.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 50, App II p. 169
- Meaning: Architecture and modelling work is done reactively, without formal practices.
- Evidence:
  - Current DAM practices — must show: a report describing the practices in use today.

### L2 Defined · specs: DAM.3.1 DAM.3.2 DAM.3.3 DAM.1.1 DAM.2.1 · EN App I p. 51, App II pp. 169–171
- Meaning: An approved DAM plan exists; current-state and target-state data architectures are documented in line with the enterprise architecture; a gap analysis has produced a prioritised roadmap; a standard EA framework is adopted; DAM policies are published.
- Evidence:
  - DAM plan [DAM.1.1] — must show: recent; approved by the entity's authority holder; roadmap of activities and milestones towards the target architecture that at least covers what the domain's specifications need; resources and budget assigned to implement the target architecture.
  - Current-state data architecture and existing technical architecture [DAM.3.1] — must show: approved; conceptual, logical and physical data models; current business and decision-making processes; key system components (applications, data stores, processing platforms, analytics tools used in key processes); data flows and lineage.
  - Target-state data architecture [DAM.3.2] — must show: approved; conceptual, logical and physical data models; target business and decision-making processes; target key system components; data flows and lineage.
  - Future-state gap assessment [DAM.3.3] — must show: analysis of gaps between current and target architectures, used as an input to the DAM plan.
  - Enterprise architecture framework — must show: approved; the EA framework and the general model of its components, giving a business and IT blueprint tied to the entity's strategic objectives.
  - DAM policy [DAM.2.1] — must show: approved by the entity's authority holder; for each policy: name, owner, release number and date, version history, goal, scope, terminology, roles and responsibilities, references, document control (prepared, reviewed, approved); a policy statement covering at least: target architecture meets the DM & PDP strategy requirements; target architecture is mapped to the overall EA; target architecture uses a recognised EA framework (e.g. TOGAF, Zachman); regular monitoring and updating of data models.

### L3 Activated · specs: — · EN App I p. 51, App II pp. 171–172 · builds on L2
- Meaning: The target-architecture roadmap is being delivered; IT architecture chooses and builds the technical capabilities that business architecture outcomes need; business and enterprise architecture teams align on standards such as DMBOK and TOGAF.
- Evidence: Everything for L2, plus:
  - DAM plan progress report — must show: completion percentages of the initiatives and projects in the DAM plan.
  - EA framework implementation report — must show: samples from the EA tool in use, or the National EA certificate of approval, as proof the approved framework is applied.

### L4 Managed · specs: DAM.6.1 · EN App I p. 51, App II pp. 172–173 · builds on L3
- Meaning: The effectiveness of the DAM plan and activities is tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for the DAM plan [DAM.6.1] — must show: up to date; approved by the entity's authority holder; measures progress in moving from current to target architecture using predefined KPIs and indicator cards (the source announces a minimum KPI list here but gives none; ambiguous in the source); each card has name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency (monthly/quarterly/biannual/annual), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved/delayed/not achieved etc.); plus improvement recommendations based on actual values and supporting documents for the data used.

### L5 Pioneer · specs: DAM.5.1 DAM.5.2 · EN App I p. 52, App II pp. 173–174 · builds on L4
- Meaning: Changes to current or target architecture go through a defined change management process; SDLC checkpoints keep the target architecture under review; the roadmap, priorities and artefacts are refreshed regularly to match EA strategy and key initiatives.
- Evidence: Everything for L4, plus:
  - Data architecture continuous improvement report — must show: improvement mechanisms identified, implemented and monitored, based on KPI results and domain developments; records of periodic architecture reviews and their results; the improvement mechanisms.
  - Architecture change management process [DAM.5.1] — must show: how changes to current and target architectures are reviewed, approved and implemented; scope covering at least requests for new DAM initiatives and changes to current-state architecture documents of existing initiatives.
  - Change control document — must show: scope of change; impact assessment; change procedures; roles and responsibilities; approval details; requester details.
  - Data architecture checkpoints report [DAM.5.2] — must show: checkpoints built into the SDLC covering at least: checking whether existing architecture components can be reused; validating new data models against the enterprise data model; checking whether the project requires changes to the enterprise data model.


## DAM.MQ.2 — Data flows, models and modelling practice
Pages: EN edition App I pp. 52–54, App II pp. 174–177 · AR edition App I pp. 49–51, App II pp. 154–157.
Question (paraphrase): Whether the entity has established and runs DAM practices, covering data flows, data models and governance aspects.

### L0 Absence of Capabilities · specs: — · EN App I p. 52, App II p. 174
- Meaning: No DAM practices exist.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 52, App II p. 174
- Meaning: Data flows are mapped to business processes and data models documented only when a specific project needs it.
- Evidence:
  - Current data flow and modelling activities — must show: proof of the processes used today for data flow and DAM practices; current conceptual and logical data models; data lineage documents showing flows aligned with business requirements.

### L2 Defined · specs: DAM.3.4 DAM.3.5 DAM.4.1 DAM.7.1 · EN App I pp. 52–53, App II pp. 174–176
- Meaning: Data lake requirements and a partitioning strategy for the target architecture are defined; data flows are mapped to business processes; the enterprise data model uses a standard notation (e.g. UML) at all three levels; architecture projects, references and model designs are kept in a register; the modelling lifecycle has defined processes and guidelines (naming, data types, physical deployment, optimisation).
- Evidence:
  - Approved business processes for data architecture and related data flows — must show: the business procedures run on the data architecture; roles and responsibilities that secure compliance with DAM policies and systematic delivery of architecture work.
  - Big data considerations including data lake requirements [DAM.3.4] — must show: requirements for a data storage/lake environment based on a neutral big data reference architecture (e.g. NIST), with big data components built into the target architecture; at least: ingest (turning semi-structured and unstructured data into structured form); infrastructure (network, compute, storage for large and varied data); platform (distributed storage with distributed processing).
  - Data processing considerations including partitioning strategy [DAM.3.5] — must show: a partitioning strategy for the target architecture that handles data volume, variety and velocity efficiently; covers both real-time and batch processing.
  - Model representation [DAM.4.1] — must show: a chosen and documented notation method for business structures, relationships and notations at conceptual, logical and physical levels, used across the application development lifecycle (the source says "planning method" and "code", p. 175; ambiguous in the source, the specification says diagramming method).
  - DAM register [DAM.7.1] — must show: how at least the data and technical architecture projects, reference documents and data model designs are stored.
  - Technical standards and best practices for model representation — must show: a standard method for building data models following good practice (e.g. naming conventions, data types, core attributes, physical deployment considerations, improvements).

### L3 Activated · specs: DAM.4.2 · EN App I pp. 53–54, App II p. 176 · builds on L2
- Meaning: DAM practices are in use; several integration and flow patterns are designed, published and run on principles such as "Capture Once Use Many"; information flows follow these patterns; DAM tools are in place; models are loaded into the Data Catalog and the logical model is linked to glossaries and technical attributes for lineage and impact analysis; the enterprise data model is used across the SDLC and development uses a modelling tool.
- Evidence: Everything for L2, plus:
  - Data integration pattern implementation document — must show: the integration pattern diagrams implemented in the data architecture.
  - Proof of DAM tools and technologies in use [DAM.4.2] — must show: chosen and implemented tools covering at least architecture design (visual data/system components and flow diagrams); data modelling (create and change objects, attributes and relationships; reverse-engineer existing models); data lineage (capture and keep inter-system flows for impact analysis).
  - Proof the enterprise data model is in the Data Catalog — must show: the Data Catalog updated from new or changed data models so the two stay aligned.
  - Proof of applying technical data standards — must show: 3 samples of data models that apply the standards set in the model representation technical standards document.

### L4 Managed · specs: — · EN App I p. 54, App II pp. 176–177 · builds on L3
- Meaning: DAM practices are tracked with predefined KPIs.
- Evidence: Everything for L3, plus:
  - KPI monitoring report for DAM practices — must show: up to date; approved by the entity's authority holder; effectiveness measured with predefined KPIs and indicator cards (the criterion says "implementing the DAM plan", p. 176, although the evidence item names DAM practices), each card with name/code, owner, coordinator, description, objective measured (with linked specification or process), formula, unit, baseline, target, measurement frequency, data sources, collection method (manual/automated), polarity (+/-), current value against target, status; plus improvement recommendations and supporting documents for the data used.

### L5 Pioneer · specs: — · EN App I p. 54, App II p. 177 · builds on L4
- Meaning: The mapping of data flows to business processes is continuously monitored, measured and improved: multi-latency, multi-format flows and patterns are adopted and mapped; entity-wide data structures and services are mapped to processes and shared in real time.
- Evidence: Everything for L4, plus:
  - Continuous improvement report including DAM business process documentation — must show: based on KPI results and domain developments; proof that DAM processes are automated; periodic reviews of DAM practices and their documented results; the improvement mechanisms.

## Specifications in the DAM domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| DAM.1.1 | DAM.1 | DAM plan with roadmap and budget | P1 | All in-scope entities | DAM.MQ.1 L2 |
| DAM.2.1 | DAM.2 | Published DAM policy for target architecture | P1 | All in-scope entities | DAM.MQ.1 L2 |
| DAM.3.1 | DAM.3 | Document baseline current-state architecture | P1 | All in-scope entities | DAM.MQ.1 L2 |
| DAM.3.2 | DAM.3 | Define target-state data architecture | P2 | All in-scope entities | DAM.MQ.1 L2 |
| DAM.3.3 | DAM.3 | Gap analysis between current and target | P2 | All in-scope entities | DAM.MQ.1 L2 |
| DAM.3.4 | DAM.3 | Data lake requirements on a reference framework | P2 | All in-scope entities | DAM.MQ.2 L2 |
| DAM.3.5 | DAM.3 | Partitioning strategy for real-time and batch | P2 | All in-scope entities | DAM.MQ.2 L2 |
| DAM.4.1 | DAM.4 | Standard diagramming notation for data models | P2 | All in-scope entities | DAM.MQ.2 L2 |
| DAM.4.2 | DAM.4 | Toolset for design, modelling and lineage | P2 | All in-scope entities | DAM.MQ.2 L3 |
| DAM.5.1 | DAM.5 | Architecture change management process | P2 | All in-scope entities | DAM.MQ.1 L5 |
| DAM.5.2 | DAM.5 | Architecture checkpoints in the SDLC | P2 | All in-scope entities | DAM.MQ.1 L5 |
| DAM.6.1 | DAM.6 | KPIs on progress towards target architecture | P2 | All in-scope entities | DAM.MQ.1 L4 |
| DAM.7.1 | DAM.7 | Register of architecture projects and models | P2 | All in-scope entities | DAM.MQ.2 L2 |
