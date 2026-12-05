# DC: Data Classification — maturity questions (NDI v2.0)
Arabic domain name: «تصنيف البيانات». 3 questions; the NDMO standard has 5 controls and 10 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). The question paraphrases and level summaries are Goava's own short summaries, not SDAIA's text and not its acceptance evidence or criteria. **For the evidence items and acceptance criteria, read Appendix I and Appendix II of the official NDI v2.0 at the pages given** (the user's copy, from SDAIA's National Data Index page).

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`. "Builds on Lx" means Appendix I makes the level cumulative: it needs everything for the level below as well.

## DC.MQ.1 — Data classification plan
Pages: EN edition App I pp. 86–87, App II pp. 265–267 · AR edition App I p. 83, App II pp. 226–227.
Question (paraphrase): Has the entity drawn up the Data Classification plan that the DM & PDP standards call for?

### L0 Absence of Capabilities · specs: — · EN App I p. 86, App II p. 265
Summary: No data classification plan.

### L1 Establishing · specs: — · EN App I p. 86, App II p. 265
Summary: Data is classified reactively, as the need arises.

### L2 Defined · specs: DC.1.1 · EN App I p. 87, App II p. 265
Summary: A plan is in place to organise and steer classification activity.

### L3 Activated · specs: — · EN App I p. 87, App II p. 265 · builds on L2
Summary: The plan and roadmap have been applied to all approved datasets and artefacts.

### L4 Managed · specs: — · EN App I p. 87, App II pp. 266–267 · builds on L3
Summary: The plan's effectiveness is tracked with agreed indicators.

### L5 Pioneer · specs: — · EN App I p. 87, App II p. 267 · builds on L4
Summary: The plan and its activities are revisited and updated on a continuing basis.


## DC.MQ.2 — Classification processes
Pages: EN edition App I pp. 87–89, App II pp. 267–272 · AR edition App I pp. 84–85, App II pp. 227–231.
Question (paraphrase): Has the entity defined and put into use the processes Data Classification requires?

### L0 Absence of Capabilities · specs: — · EN App I p. 87, App II p. 267
Summary: No classification processes exist.

### L1 Establishing · specs: — · EN App I p. 87, App II p. 267
Summary: Data is classified reactively or one case at a time.

### L2 Defined · specs: DC.2.1 · EN App I p. 88, App II pp. 267–268 · changed in v2.0: acceptance criteria
Summary: Frameworks are defined for ranking datasets and judging impact to set protection levels, alongside a way to inventory data.

### L3 Activated · specs: DC.3.1 DC.1.2 DC.3.2 DC.3.3 DC.5.1 · EN App I p. 88, App II pp. 268–270 · builds on L2
Summary: All owned datasets and artefacts are inventoried and given levels based on potential harm, with matching controls and a register.

### L4 Managed · specs: DC.4.1 · EN App I p. 89, App II pp. 270–271 · changed in v2.0: acceptance criteria · builds on L3
Summary: Classification processes are tracked with agreed indicators.

### L5 Pioneer · specs: — · EN App I p. 89, App II pp. 271–272 · builds on L4
Summary: Classification keeps improving, with new tools explored to scan data and prioritise it proactively.


## DC.MQ.3 — Classification reviews
Pages: EN edition App I pp. 89–90, App II pp. 272–274 · AR edition App I pp. 85–86, App II pp. 231–233.
Question (paraphrase): Has the entity reviewed every classified dataset and artefact to confirm its assigned level is the most suitable one under the DC policies?

### L0 Absence of Capabilities · specs: — · EN App I p. 89, App II p. 272
Summary: Classifications are not reviewed.

### L1 Establishing · specs: — · EN App I p. 89, App II p. 272
Summary: Levels are rechecked only when a need arises.

### L2 Defined · specs: — · EN App I p. 89, App II p. 272
Summary: A mechanism is defined for reviewing every classified dataset and artefact.

### L3 Activated · specs: DC.3.4 DC.3.5 · EN App I pp. 89–90, App II pp. 272–273 · builds on L2
Summary: Reviews run across the entity and the confirmed levels appear as metadata in the data catalogue.

### L4 Managed · specs: — · EN App I p. 90, App II pp. 273–274 · builds on L3
Summary: The review mechanism is tracked with agreed indicators.

### L5 Pioneer · specs: — · EN App I p. 90, App II p. 274 · builds on L4
Summary: The review process improves on a continuing basis.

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
