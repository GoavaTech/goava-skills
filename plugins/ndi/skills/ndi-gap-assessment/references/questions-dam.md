# DAM: Data Architecture and Modelling — maturity questions (NDI v2.0)
Arabic domain name: «النمذجة وهيكلة البيانات». 2 questions; the NDMO standard has 7 controls and 13 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). The question paraphrases and level summaries are Goava's own short summaries, not SDAIA's text and not its acceptance evidence or criteria. **For the evidence items and acceptance criteria, read Appendix I and Appendix II of the official NDI v2.0 at the pages given** (the user's copy, from SDAIA's National Data Index page).

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`. "Builds on Lx" means Appendix I makes the level cumulative: it needs everything for the level below as well.

## DAM.MQ.1 — Data architecture improvement plan
Pages: EN edition App I pp. 50–52, App II pp. 169–174 · AR edition App I pp. 48–49, App II pp. 151–154.
Question (paraphrase): Whether the entity has a plan, and is carrying it out, to strengthen its data architecture capabilities.

### L0 Absence of Capabilities · specs: — · EN App I p. 50, App II p. 169
Summary: No data architecture plan exists.

### L1 Establishing · specs: — · EN App I p. 50, App II p. 169
Summary: Architecture and modelling work happens only when needed, with no formal practice.

### L2 Defined · specs: DAM.3.1 DAM.3.2 DAM.3.3 DAM.1.1 DAM.2.1 · EN App I p. 51, App II pp. 169–171
Summary: An approved plan sets out current and target data architectures aligned with enterprise architecture, and a gap analysis yields a prioritised roadmap under published policies.

### L3 Activated · specs: — · EN App I p. 51, App II pp. 171–172 · builds on L2
Summary: The roadmap towards the target architecture is being delivered, with business and technical architecture teams working to common recognised frameworks.

### L4 Managed · specs: DAM.6.1 · EN App I p. 51, App II pp. 172–173 · builds on L3
Summary: The plan and architecture activities are measured with agreed performance indicators.

### L5 Pioneer · specs: DAM.5.1 DAM.5.2 · EN App I p. 52, App II pp. 173–174 · builds on L4
Summary: Architecture changes pass through formal change control and lifecycle checkpoints, and the roadmap is refreshed regularly to match enterprise priorities.


## DAM.MQ.2 — Data flows, models and modelling practice
Pages: EN edition App I pp. 52–54, App II pp. 174–177 · AR edition App I pp. 49–51, App II pp. 154–157.
Question (paraphrase): Whether the entity has established and runs DAM practices, covering data flows, data models and governance aspects.

### L0 Absence of Capabilities · specs: — · EN App I p. 52, App II p. 174
Summary: No data architecture or modelling practice.

### L1 Establishing · specs: — · EN App I p. 52, App II p. 174
Summary: Data flows and models are documented only when a particular project calls for it.

### L2 Defined · specs: DAM.3.4 DAM.3.5 DAM.4.1 DAM.7.1 · EN App I pp. 52–53, App II pp. 174–176
Summary: Business processes are linked to the data flows behind them, and an enterprise data model in standard notation is backed by modelling guidelines and a register of designs.

### L3 Activated · specs: DAM.4.2 · EN App I pp. 53–54, App II p. 176 · builds on L2
Summary: Published integration patterns and modelling tools are in use, and models sit in the catalogue linked to business terms to support lineage and impact analysis.

### L4 Managed · specs: — · EN App I p. 54, App II pp. 176–177 · builds on L3
Summary: Data architecture and modelling practices are tracked with agreed performance indicators.

### L5 Pioneer · specs: — · EN App I p. 54, App II p. 177 · builds on L4
Summary: Flow-to-process mapping is continuously monitored and improved, with varied latency and format patterns and real-time sharing of entity-wide data structures.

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
