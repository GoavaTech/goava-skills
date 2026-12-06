# RMD: Reference and Master Data Management — maturity questions (NDI v2.0)
Arabic domain name: «إدارة البيانات المرجعية والرئيسية». 3 questions; the NDMO standard has 6 controls and 18 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). The question paraphrases and level summaries are Goava's own short summaries, not SDAIA's text and not its acceptance evidence or criteria. **For the evidence items and acceptance criteria, read Appendix I and Appendix II of the official NDI v2.0 at the pages given** (the user's copy, from SDAIA's National Data Index page).

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`. "Builds on Lx" means Appendix I makes the level cumulative: it needs everything for the level below as well.

## RMD.MQ.1 — RMD management plan
Pages: EN edition App I pp. 62–63, App II pp. 193–196 · AR edition App I pp. 59–60, App II pp. 172–174.
Question (paraphrase): Whether the entity has a plan, and is carrying it out, to strengthen how it manages reference and master data.

### L0 Absence of Capabilities · specs: — · EN App I p. 62, App II p. 193
Summary: No plan for reference and master data management.

### L1 Establishing · specs: — · EN App I p. 62, App II p. 193
Summary: Reference and master data are managed case by case, without formal practice.

### L2 Defined · specs: RMD.1.1 · EN App I p. 62, App II pp. 193–194
Summary: An approved plan with a resourced roadmap sets out how reference and master data management will be delivered.

### L3 Activated · specs: RMD.3.1 RMD.4.1 RMD.6.1 RMD.6.2 · EN App I pp. 62–63, App II pp. 194–195 · builds on L2
Summary: The roadmap is under way, with stewardship roles assigned and change decisions recorded.

### L4 Managed · specs: — · EN App I p. 63, App II pp. 195–196 · builds on L3
Summary: The plan's effectiveness is measured with agreed performance indicators.

### L5 Pioneer · specs: — · EN App I p. 63, App II p. 196 · builds on L4
Summary: The plan and its activities are regularly revisited and brought up to date.


## RMD.MQ.2 — RMD lifecycle processes
Pages: EN edition App I pp. 64–65, App II pp. 197–200 · AR edition App I pp. 60–61, App II pp. 174–177.
Question (paraphrase): Whether the entity has defined and runs processes that manage RMD objects from creation through to archiving.

### L0 Absence of Capabilities · specs: — · EN App I p. 64, App II p. 197
Summary: No processes for managing reference and master data.

### L1 Establishing · specs: — · EN App I p. 64, App II p. 197
Summary: Reference and master data operations happen reactively or within individual projects.

### L2 Defined · specs: RMD.1.2 RMD.1.3 RMD.1.4 RMD.2.1 RMD.5.1 · EN App I p. 64, App II pp. 197–198
Summary: Lifecycle processes and service levels for reference and master data objects are defined, with requirements documented and match-and-merge rules agreed.

### L3 Activated · specs: RMD.4.2 · EN App I p. 64, App II pp. 198–199 · builds on L2
Private organisations: use of the National Reference Data Platform, a national platform, is optional / not applicable.
Summary: The processes run in practice, with matching and survivorship rules applied in applications and reference data rules managed centrally with national sources in mind.

### L4 Managed · specs: RMD.5.2 · EN App I p. 65, App II pp. 199–200 · builds on L3
Summary: Lifecycle processes for master and reference objects are tracked with agreed indicators.

### L5 Pioneer · specs: — · EN App I p. 65, App II p. 200 · builds on L4
Summary: Processes and standards are monitored and improved continuously.


## RMD.MQ.3 — RMD data hub as trusted source
Pages: EN edition App I pp. 65–67, App II pp. 201–206 · AR edition App I pp. 62–63, App II pp. 177–181.
Question (paraphrase): Whether the entity runs a data hub or tool that acts as the trusted source behind its RMD processes.

### L0 Absence of Capabilities · specs: — · EN App I p. 65, App II p. 201
Summary: No tooling supports reference and master data management.

### L1 Establishing · specs: — · EN App I p. 65, App II p. 201
Summary: Reference and master data are scattered across separate sources with no standard tooling.

### L2 Defined · specs: RMD.2.2 RMD.2.3 RMD.2.4 RMD.2.5 · EN App I pp. 65–66, App II pp. 201–203
Summary: The required hub has been identified from requirements and designed, with its architecture and data models worked out.

### L3 Activated · specs: RMD.4.3 RMD.4.4 · EN App I p. 66, App II pp. 203–204 · builds on L2
Summary: The selected hub is in operation and serves the whole entity as its trusted source, able to onboard new sources and support workflows.

### L4 Managed · specs: — · EN App I p. 66, App II pp. 204–205 · changed in v2.0: acceptance criteria · builds on L3
Summary: Uptake of the hub is measured with agreed performance indicators.

### L5 Pioneer · specs: — · EN App I pp. 66–67, App II pp. 205–206 · builds on L4
Summary: The hub is checked regularly to absorb new sources and extend automation, acting as the central trusted home for all reference and master data.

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
