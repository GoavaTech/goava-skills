# DO: Data Storage & Operations — maturity questions (NDI v2.0)
Arabic domain name: «تخزين وتشغيل البيانات». 3 questions; the NDMO standard has 5 controls and 14 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). The question paraphrases and level summaries are Goava's own short summaries, not SDAIA's text and not its acceptance evidence or criteria. **For the evidence items and acceptance criteria, read Appendix I and Appendix II of the official NDI v2.0 at the pages given** (the user's copy, from SDAIA's National Data Index page).

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`. "Builds on Lx" means Appendix I makes the level cumulative: it needs everything for the level below as well.

## DO.MQ.1 — Operations, storage and retention plan
Pages: EN edition App I pp. 40–41, App II pp. 144–149 · AR edition App I pp. 37–38, App II pp. 130–134.
Question (paraphrase): Whether the entity has a plan, and is carrying it out, for meeting its needs in data operations, storage and retention.

### L0 Absence of Capabilities · specs: — · EN App I p. 40, App II p. 144
Summary: No plan exists for data operations, storage, retention or recovery.

### L1 Establishing · specs: — · EN App I p. 40, App II p. 144
Summary: Data operations and storage are managed only reactively as cases arise.

### L2 Defined · specs: DO.1.1 DO.1.3 DO.2.1 DO.1.2 DO.1.4 · EN App I p. 40, App II pp. 144–146
Summary: The entity has an approved plan and roadmap for data operations and storage, addressing capacity forecasting and resourcing and aligned with continuity and recovery planning.

### L3 Activated · specs: DO.1.2 DO.1.4 · EN App I pp. 40–41, App II pp. 146–148 · builds on L2
Summary: The plan is in execution, operations roles are working within the data management function, and performance and capacity are reported periodically.

### L4 Managed · specs: DO.5.1 · EN App I p. 41, App II pp. 148–149 · builds on L3
Summary: The operations plan's progress and impact are measured against agreed indicators.

### L5 Pioneer · specs: — · EN App I p. 41, App II p. 149 · builds on L4
Summary: Practices across operations, storage, retention and recovery keep being refined over time.


## DO.MQ.2 — Database operations procedures
Pages: EN edition App I pp. 42–44, App II pp. 149–152 · AR edition App I pp. 39–40, App II pp. 134–136.
Question (paraphrase): Whether database operations follow a defined methodology, processes and SOPs.

### L0 Absence of Capabilities · specs: — · EN App I p. 42, App II p. 149
Summary: No database operations practices exist.

### L1 Establishing · specs: — · EN App I p. 42, App II p. 150
Summary: Databases are run with no common approach and little documented procedure.

### L2 Defined · specs: DO.3.1 DO.3.2 DO.3.3 DO.3.4 · EN App I p. 42, App II p. 150
Summary: Database operations processes are defined, with standard operating procedures assigning responsibilities and service levels guiding the work.

### L3 Activated · specs: DO.3.1 DO.3.5 · EN App I pp. 42–43, App II pp. 150–151 · builds on L2
Summary: The defined procedures are in daily use, operations roles are filled, and service and operational level agreements with the business are enforced.

### L4 Managed · specs: — · EN App I p. 43, App II pp. 151–152 · builds on L3
Summary: Database operations processes and procedures are measured against agreed indicators and thresholds.

### L5 Pioneer · specs: — · EN App I pp. 43–44, App II p. 152 · builds on L4
Summary: Operations practices improve continually, with leading approaches such as DataOps adopted and lessons captured in a knowledge base.


## DO.MQ.3 — Backup, DR and business continuity
Pages: EN edition App I pp. 44–45, App II pp. 153–158 · AR edition App I pp. 41–42, App II pp. 137–140.
Question (paraphrase): Whether the entity has business continuity practices for its data, including backup, disaster recovery and a defined BCP.

### L0 Absence of Capabilities · specs: — · EN App I p. 44, App II p. 153
Summary: No business continuity, backup or recovery practice exists.

### L1 Establishing · specs: — · EN App I p. 44, App II p. 153
Summary: Backup and disaster recovery are handled reactively, case by case.

### L2 Defined · specs: DO.4.1 DO.4.2 · EN App I p. 44, App II pp. 153–154
Summary: Continuity, backup and recovery plans are defined in line with SDAIA requirements, with recovery time and point objectives set for critical systems.

### L3 Activated · specs: DO.4.3 · EN App I pp. 44–45, App II pp. 154–156 · builds on L2
Summary: Continuity, backup and recovery processes operate at least for critical systems, recovery arrangements have been settled jointly by business and IT teams, and incident response teams are active.

### L4 Managed · specs: — · EN App I p. 45, App II pp. 156–157 · builds on L3
Summary: Continuity and disaster recovery practices are measured against agreed indicators.

### L5 Pioneer · specs: — · EN App I p. 45, App II pp. 157–158 · builds on L4
Summary: Recovery processes improve continually, recovery objectives are tested periodically, and the continuity plan is revised to reflect lessons and business needs.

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
