# DG: Data Governance — maturity questions (NDI v2.0)
Arabic domain name: «حوكمة البيانات». 4 questions; the NDMO standard has 8 controls and 28 specifications in this domain.
Sources: SDAIA, *National Data Index*, v2.0, November 2026, English and Arabic editions (PDF page numbers, equal to the printed page numbers in the English edition); NDMO, *Data Management and Personal Data Protection Standards*, v1.5, January 2021 (priorities and scope). For every level this file gives what the level means (Appendix I) and each acceptance evidence item with what its acceptance criteria require (Appendix II), in SDAIA's order. The items follow SDAIA's English edition closely but are Goava's paraphrase; words in quotation marks are SDAIA's own. The NDI text is SDAIA's material (see NOTICE). If the user attaches a newer edition of the NDI, that edition overrides this file.

Entry format: `Lx Name · specs · EN pages (App I, App II) · changed in v2.0 · builds on`, then **Meaning** (Appendix I's level description) and **Evidence**: each acceptance evidence item, its specification in square brackets, and after "must show:" what the acceptance criteria require. Where SDAIA words the requirement to provide an item with "should" rather than "must" or "shall", the item is marked "(SDAIA: should)". "Should" inside an item that SDAIA otherwise words with "must" is not marked; for example, every KPI report's "The report should also include:" before the improvement recommendations and supporting documents. "Builds on Lx" ("Everything for Lx, plus") means Appendix I makes the level cumulative: it needs everything for the level below as well. "Changed in v2.0: <parts>" marks a level that SDAIA changed in substance between NDI v1.1 and v2.0, and names the parts that changed: description (Appendix I level description), acceptance evidence (Appendix I) or acceptance criteria (Appendix II). Changes of wording only, or only of the regulatory reference (for example "NDMO" becoming "SDAIA"), are not flagged. The related specifications did not change in any level. All 252 levels were compared with v1.1 on 6 December 2026: a level without the flag did not change in substance.

Shorthand used below (each expands to the full list wherever it appears):
- **Standard KPI cards** — one card per indicator, each with: name/code; owner; coordinator; description; objective measured (naming the specification or process it belongs to); formula; unit (e.g. %, number); baseline; target; measurement frequency (monthly/quarterly/half-yearly/yearly); data sources; collection method (manual/automated); polarity (+ means higher is better, − means lower is better); current value against target; status (e.g. achieved/delayed/not achieved). The report must also give improvement recommendations drawn from actual values and attach the source documents for the data used.

## DG.MQ.1 — DM & PDP strategy and plan
Pages: EN edition App I pp. 19–20, App II pp. 95–98 · AR edition App I pp. 18–19, App II pp. 91–93.
Question (paraphrase): Does the entity have a DM & PDP strategy and an implementation plan in force, with KPIs it measures on an ongoing basis so it can keep improving?

### L0 Absence of Capabilities · specs: — · EN App I p. 19, App II p. 95 · changed in v2.0: description
- Meaning: There is no data management strategy.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 19, App II p. 95
- Meaning: Some DM practices exist, but nothing is formalised or approved.
- Evidence:
  - Report on current data practices — must show: the data-related practices the entity follows today.

### L2 Defined · specs: DG.1.1 DG.1.2 DG.1.4 · EN App I p. 19, App II pp. 95–96
- Meaning: An entity-wide DM & PDP strategy covering every DM domain has been written, and DM guiding principles exist.
- Evidence:
  - DM & PDP strategy [DG.1.1] — must show: approved; current DM challenges; strategic requirements, both internal (from the entity's business strategy) and external (from the national DM & PDP strategy); DM & PDP vision, mission and strategic objectives; strategic and operational KPIs with targets spanning the 3–5-year strategy period; budget needed to deliver the strategy, broken down by initiative.
  - DM guiding principles [DG.1.2] — must show: may be part of the strategy or a separate document; the principles behind the entity's culture of DM and data processing, so one shared DM & PDP concept spreads across the entity.
  - Strategy approval decision letter [DG.1.4] — must show: the entity's data strategy approved by the entity's Data Management Committee or by its authority holder.

### L3 Activated · specs: DG.1.3 · EN App I p. 20, App II p. 96 · builds on L2
- Meaning: The entity has turned the strategy into a DM & PDP implementation plan and is carrying it out across all DM domains.
- Evidence: Everything for L2, plus:
  - DM & PDP implementation plan [DG.1.3] — must show: initiatives covering all DM domains; a prioritised list of initiatives with descriptions; a three-year roadmap that closes the gaps between current and target state.
  - Implementation status report — must show: where every initiative or project stands (started / in progress / completed / delayed) with an explanation of delays or obstacles; percentage progress of plan and roadmap activities and milestones, naming what has actually been done; proof of progress (e.g. reports, photos, documents, meeting minutes).

### L4 Managed · specs: — · EN App I p. 20, App II pp. 96–97 · builds on L3
- Meaning: Delivery of the strategy and plan is tracked in every DM domain against KPIs set in advance.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on the strategy and plan — must show: up to date; approved by the entity's authority holder; effectiveness measured against the KPIs and scorecards defined in the strategy and plan; one card per KPI with at least: name/code, owner, coordinator, description, objective measured (naming the specification or process it belongs to), formula, unit, baseline, target, measurement frequency (monthly / quarterly / twice-yearly / yearly), data sources, collection method (manual/automated), polarity (+/-), current value against target, status (achieved / delayed / not achieved etc.); the report also gives improvement recommendations drawn from the actual values and supporting documents for the data used.

### L5 Pioneer · specs: DG.6.1 DG.7.2 · EN App I p. 20, App II pp. 97–98 · changed in v2.0: acceptance criteria · builds on L4
- Meaning: The strategy is refreshed and improved regularly in line with current good practice in every DM domain; the plan is reviewed and revised regularly to follow strategy changes and shifting business needs.
- Evidence: Everything for L4, plus:
  - Plan improvement report [DG.6.1] — must show: continuous improvement mechanisms for the DM & PDP plan identified, applied and monitored; documented periodic DM & PDP reviews and their outcomes; documented changes to the originally approved plan, where there are any.
  - Strategy improvement report [DG.7.2] — must show: continuous improvement mechanisms for the DM & PDP strategy identified, applied and monitored; the updated strategy; updated DG practices (DM organisation, roles, processes, technologies); improvement mechanisms for all DM domains.


## DG.MQ.2 — DM policies, standards, guidelines
Pages: EN edition App I pp. 21–22, App II pp. 98–102 · AR edition App I pp. 19–21, App II pp. 94–96.
Question (paraphrase): Has the entity written and put into effect DM policies, standards and guidelines covering every DM domain?

### L0 Absence of Capabilities · specs: — · EN App I p. 21, App II p. 98
- Meaning: No DM policies, standards or guidelines exist.
- Evidence: None required.

### L1 Establishing · specs: DG.2.1 · EN App I p. 21, App II p. 98 · changed in v2.0: acceptance criteria
- Meaning: Some DM-related policies and standards exist but are not formalised or approved; a gap analysis has identified which DM & PDP policies still need writing.
- Evidence:
  - Gap analysis of DM & PDP policies, controls and guidelines [DG.2.1] — must show: analysis of SDAIA's DM & PDP standards and guidelines; identification and analysis of every data-related policy and control issued by oversight entities and the entity's sector regulator(s); the entity's own internal needs for DM & PDP controls, analysed; recommendations to close the gaps; a concrete list of the policies it plans to write, consistent with SDAIA's published policies.

### L2 Defined · specs: DG.2.2 · EN App I p. 21, App II p. 99 · builds on L1
- Meaning: Approved policies, standards and guidelines exist for all DM domains.
- Evidence: Everything for L1, plus:
  - Entity DM policies, with standards and guidelines as needed [DG.2.2] — must show: policies cover all DM domains; approved by the Data Management and Governance Committee, with the approval evidence attached; each policy has at least: name, version number, release date, document control (who prepared, reviewed, approved), version history, terminology, goal, scope, guiding principles, policy statement, roles and responsibilities, related policies, references, policy owner.

### L3 Activated · specs: DG.5.1 · EN App I p. 21, App II pp. 99–100 · builds on L2
- Meaning: The policies are being applied through defined procedures and standards, giving governance and consistent, managed compliance across the entity.
- Evidence: Everything for L2, plus:
  - Policy implementation status report — must show: percentage progress in building the processes and procedures that put the policies into practice.
  - Proof of policy adoption — must show: every policy communicated to its relevant stakeholders (e.g. notification emails, publication on the entity's official portal).
  - Compliance management framework [DG.5.1] — must show: approved; scope of the periodic compliance audit; processes to plan and run the audit; processes and tools to report audit results; processes and plans to remediate and escalate non-compliance.

### L4 Managed · specs: DG.7.1 DG.5.2 DG.5.3 · EN App I pp. 21–22, App II pp. 100–102 · changed in v2.0: description · builds on L3
- Meaning: Policies, standards and processes are tracked against pre-defined KPIs, and compliance with SDAIA's regulatory requirements is audited periodically.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on policies and standards [DG.7.1, KPIs 3 and 6] — must show (SDAIA: should): up to date; approved by the authority holder; KPIs taken from the DM strategy and implementation plan; standard KPI cards, recommendations and supporting data.
  - Compliance audit results report [DG.5.2] — must show: outcome of each compliance-monitoring procedure; compliant / non-compliant for each specification; explanation of each result with sufficient evidence; a remediation recommendation for every non-compliance; accountable stakeholder and target completion date per recommendation.
  - Compliance monitoring report [DG.5.3] — must show: a periodic compliance audit procedure in place with compliance points monitored; aligned with the national DM & DG compliance framework; compliance audit scores produced by the periodic audits.

### L5 Pioneer · specs: — · EN App I p. 22, App II p. 102 · builds on L4
- Meaning: Policies are reviewed and updated regularly as things change, and innovative mechanisms make policy compliance monitoring efficient and effective.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on DM, DG and PDP policies — must show (SDAIA: should): based on KPI results and relevant developments; reviews carried out; results of each review; improvements made, with supporting documents; innovative mechanisms the entity built for monitoring compliance with DM & PDP policies and standards.


## DG.MQ.3 — Data Management Organization roles
Pages: EN edition App I pp. 22–25, App II pp. 102–112 · AR edition App I pp. 21–23, App II pp. 97–103.
Question (paraphrase): Has the entity created, and made operational, every role its Data Management Organization needs under SDAIA's regulatory requirements?

### L0 Absence of Capabilities · specs: — · EN App I p. 22, App II p. 102
- Meaning: There is no official or approved Data Management Organization structure.
- Evidence: None required.

### L1 Establishing · specs: DG.4.1 DG.4.3 DG.4.4 · EN App I pp. 22–23, App II pp. 103–105 · changed in v2.0: acceptance evidence, acceptance criteria
- Meaning: A Data Management Office exists, and a CDO and a DM/DG officer have been appointed (the description says one officer; the evidence asks for both a Data Governance Officer and a Data Management Officer).
- Evidence:
  - Decision establishing the Data Management Office [DG.4.1] — must show: issued by the authority holder; office set up to oversee delivery of the national DM, DG & PDP strategy; duties include at least: applying SDAIA's specific and shared national policies, standards and controls; applying the entity's Data Guide based on SDAIA-approved policies; finding and handling DM & PDP requirements and challenges; preparing compliance reports against approved standards and policies and sending them to the National Data Management Office; raising DM maturity across the entity.
  - CDO appointment decision [DG.4.3] — must show: authority holder; the office head "must be dedicated to the position on a full-time basis" (p. 103); approved job description for the Data Office Director covering: running the Data Office under SDAIA's approved requirements, aligned with the entity's own regulations; overseeing and carrying out DM & PDP activities; coordinating with the NDMO (printed "NDOMO") and the entity's office; overseeing compliance monitoring for SDAIA laws, policies and standards, including across DM domains; following PDP violation investigations and notifying the Office; strategic alignment, priorities, budget and delivery of initiatives; reviewing DM & PDP KPIs and producing periodic reports.
  - Data Governance Officer appointment decision (no specification printed beside this row; DG.4.4, the Data Governance Officer specification, is printed beside the next row, p. 22) — must show: authority holder; approved job description covering: designing, implementing and reviewing the entity-wide DG framework; working to the organisational operating model, including central coordination of DG activities, initiative planning, policy and process development, awareness and training, creating and maintaining templates, and tracking KPIs and actions.
  - Data Management Officer appointment decision [DG.4.4 as printed, p. 22] — must show: authority holder; approved job description covering: coordination and technical support for data, DM and data integration work to improve data use, data quality and access to information; working to the operating model, including upkeep of Data Catalog metadata, of the Data Classification Register and of reference/master data requests and their register, handling data sharing agreements and analytics requests, and coordinating delivery among stakeholders; comparable roles: Data Sharing Specialist, Data Classification Specialist, Reference and Master Data Specialist.

### L2 Defined · specs: DG.4.2 DG.4.6 DG.4.8 DG.4.11 · EN App I p. 23, App II pp. 105–107 · changed in v2.0: acceptance criteria · builds on L1
- Meaning: A Data Management and Governance Committee has been formed, and a Compliance Officer, a Legal Advisor and a Business Data Executive have been appointed.
- Evidence: Everything for L1, plus:
  - Committee formation decision [DG.4.2] — must show: authority holder; committee charter with roles and responsibilities and working rules; a statement in the decision that the committee guides and oversees the DM strategy at organisational level.
  - Compliance Officer appointment decision [DG.4.6] — must show: authority holder; approved job description covering monitoring of compliance with DM & PDP regulations and policies.
  - Business Data Executive appointment decision [DG.4.8] — must show: authority holder; approved job description covering: complying with data classification, privacy and FOI regulations and with DM policies and standards in the department; delivering DM roadmap initiatives and tracking the department's KPIs; promoting the DM programme in the department; identifying the department's functional data requirements; handling data issues and risks and raising them (to the "Business Data Specialist", in the source's words); coordinating with IT on technical matters (the source says "IT Data Executives"); acting as DM point of contact for their scope.
  - Legal Advisor appointment decision [DG.4.11] — must show: authority holder; approved job description covering: reviewing SDAIA laws and policies, working out what they mean for the entity and helping it adopt them; helping draft sector data regulations in line with international model standards; legal advice to the Data Management Office; checking the legal wording of the entity's contracts, agreements and policies.

### L3 Activated · specs: DG.4.9 DG.4.10 DG.4.7 DG.4.5 · EN App I pp. 23–24, App II pp. 107–111 · changed in v2.0: acceptance evidence, acceptance criteria · builds on L2
- Meaning: Every DM role required by regulation is in place and working across the entity; data stewardship/ownership is defined, with business and technical support for critical data systems and critical data elements.
- Evidence: Everything for L2, plus:
  - Business Data Steward appointment decision(s) [DG.4.9] — must show: authority holder; approved job description covering: supporting and ensuring application of classification, privacy and FOI regulations and DM policies and standards in the department; sitting on the entity's Data Management Committee for their sector and raising issues; leading and managing the Business Data Executives in their sector; overseeing roadmap initiatives and the sector's KPIs; promoting the DM programme in the sector.
  - IT Data Stewards list / appointment decision [DG.4.10] — must show: authority holder; approved job description (the source names "Data Technologists and Technicians" here) covering: technical support to the DMO team and Business Data Executives on policies, standards and roadmap initiatives; ensuring compliance with DM standards and specifications; choosing and implementing DM tools that fit the technical environment and getting business users to adopt them; promoting awareness of DM tools; monitoring technical DM KPIs and reporting on them.
  - PDP Officer appointment decision [DG.4.7] — must show: authority holder; approved job description covering: monitoring compliance with PDP laws, regulations and policies; investigating non-compliance with the PDPL and its Regulations and reporting on it; advising the Data Office Director and staff who process personal data; helping those staff carry out impact assessments; supporting the Office Director in coordinating with the NDMO on personal-data processing.
  - Open Data and Information Access Officer appointment decision [DG.4.5] — must show: authority holder; approved job description (the source calls the role "Data Access Officer") covering: developing and running the Open Data Program; building the entity's roadmap for these programmes (requirements, progress tracking, KPI reports, improvement proposals); gathering input from Business Data Stewards and Business Data Executives in each department; overseeing handling of public-information access requests under the FOI requirements; keeping FOI request records and making sure requested information is published.
  - Data Quality Officer appointment decision — must show: authority holder; approved job description covering: ensuring data accuracy, completeness and consistency; working to the operating model, including running DQ activities with Business and IT Data Stewards, setting validation requirements, monitoring results, and coordinating fixes for DQ issues and resolution of DQ challenges.
  - Data Analytics Officer appointment decision — must show: authority holder; approved job description covering: building and applying models, finding patterns and trends, and making recommendations for decisions; working to the operating model, including defining and modelling analytics use cases, building analytical models, analysing data and producing insights; comparable roles: Data Scientist, Data Analytics Specialist.
  - Data Management Organization structure — must show: documented and approved; roles and responsibilities; approved job description for each role; authorisation (reviews, approvals, decision-making).
  - Data stewardship / ownership structure — must show: documented and approved; identified data domains; for each data domain a Business Data Executive, a Business Data Steward and an IT Data Steward; roles and responsibilities.

### L4 Managed · specs: DG.7.1 · EN App I p. 24, App II pp. 111–112 · builds on L3
- Meaning: The organisation and its structure are fully in place and operating; roles are tracked through pre-defined KPIs and periodically updated and improved.
- Evidence: Everything for L3, plus:
  - KPI monitoring report on DM Organization roles [DG.7.1, KPI 1] — must show (SDAIA: should): up to date; approved by the authority holder; KPIs taken from the strategy and implementation plan; standard KPI cards, recommendations and supporting data.

### L5 Pioneer · specs: — · EN App I pp. 24–25, App II p. 112 · builds on L4
- Meaning: The entity periodically reviews and revises the responsibilities of DMO staff, data owners, business data specialists and the IT Data Stewards.
- Evidence: Everything for L4, plus:
  - Continuous improvement report on DM Organization roles and responsibilities — must show: reviews carried out; results of each review; improvements made, with supporting documents.


## DG.MQ.4 — Change management and awareness
Pages: EN edition App I pp. 25–27, App II pp. 112–116 · AR edition App I pp. 24–25, App II pp. 103–106.
Question (paraphrase): Does the entity run change management for DM, covering awareness, communication, change control and capability building?

### L0 Absence of Capabilities · specs: — · EN App I p. 25, App II p. 112
- Meaning: No formal change management practices exist.
- Evidence: None required.

### L1 Establishing · specs: — · EN App I p. 25, App II p. 113
- Meaning: DM training, awareness and communication happen reactively and ad hoc; change control exists but is informal.
- Evidence:
  - Evidence of DM communication — must show: communications about DM practices (e.g. emails, correspondence).
  - Training and awareness report — must show: names of DM, DG & PDP training courses delivered; awareness programmes run across DM, DG & PDP domains; a sample attendance certificate for staff trained in those domains.

### L2 Defined · specs: — · EN App I pp. 25–26, App II p. 113 · builds on L1
- Meaning: An organisation-wide change management plan exists for DM training, awareness and communication.
- Evidence: Everything for L1, plus:
  - Change Management Plan — must show: covers all DM domains; contains at least a DM & PDP training plan for all domains, a DM communication plan, a stakeholder engagement plan, and a change control plan for data system changes.

### L3 Activated · specs: DG.3.1 DG.6.2 DG.1.4 DG.8.1 DG.8.2 DG.8.3 · EN App I p. 26, App II pp. 113–115 · builds on L2
- Meaning: The DM, DG & PDP strategy has been announced through internal channels; change management is applied in all DM domains; formal channels handle DM issues, escalations, resolutions and approvals; published DM documents and artefacts are version-controlled.
- Evidence: Everything for L2, plus:
  - Change management status report — training and awareness [DG.3.1] — must show: training delivered to staff across all DM domains; activities raising awareness of SDAIA's laws, policies and regulatory requirements (e.g. emails, publications, lectures, workshops); activities raising awareness of SDAIA's national DM, DG & PDP strategy; awareness activities on the DM domains of the national DM & PDP framework, aimed at the relevant DM & PDP roles.
  - Change management status report — communication [DG.6.2] — must show: evidence of ongoing communication on DM, DG & PDP programme activities and key decisions; storage of DM & DG documents and artefacts; measurement of DM & DG KPIs; updates to DM & DG policies and processes; updates on compliance reports, implementation plans and the DM & DG regulatory environment.
  - Stakeholder engagement and socialisation plan status report [DG.1.4] — must show: the identified stakeholders are being engaged to build and improve the DM & PDP programme.
  - Data Governance Approvals Register [DG.8.1] — must show (SDAIA: should): the CDO's DG decisions with their justifications; DM & DG committee decisions.
  - Data Management Issue Tracking Register [DG.8.2] — must show (SDAIA: should): a sample of DM & DG issues raised by business and technical users; evidence those issues were resolved.
  - Version control evidence [DG.8.3] — must show: a sample register, record or document created by the entity, showing its domain name, issue date, update dates, version control and the changes made.

### L4 Managed · specs: DG.7.1 · EN App I p. 26, App II pp. 115–116 · changed in v2.0: acceptance criteria · builds on L3
- Meaning: Progress and effectiveness of change management are tracked with pre-defined KPIs.
- Evidence: Everything for L3, plus:
  - Change management KPI monitoring report [DG.7.1, KPIs 2, 4, 5, 7, 8] — must show: up to date; approved by the authority holder; KPIs from the change management plan covering at least: periodic meetings of the internal DM/DG/PDP committee; training and awareness sessions completed; attendance rates at those sessions; time taken to resolve DM & PDP issues; number of change requests resolved and closed; number of data sharing requests received; standard KPI cards, recommendations and supporting data.

### L5 Pioneer · specs: — · EN App I pp. 26–27, App II p. 116 · builds on L4
- Meaning: Change management is reviewed regularly and keeps developing through innovative mechanisms and methods in DM areas.
- Evidence: Everything for L4, plus:
  - Change management continuous improvement report — must show (SDAIA: should): based on KPI results and the entity's own innovative methods; reviews carried out; results of each review; improvements made, with supporting documents; the innovative change-management mechanisms and methods used.

## Specifications in the DG domain (NDMO Standards v1.5)

| ID | Control | Short label (paraphrase) | Priority | Binds | Cited at (NDI v2.0) |
|---|---|---|---|---|---|
| DG.1.1 | DG.1 | DM & PDP strategy with set contents | P1 | All in-scope entities | DG.MQ.1 L2 |
| DG.1.2 | DG.1 | Adopt the national guiding principles | P1 | All in-scope entities | DG.MQ.1 L2 |
| DG.1.3 | DG.1 | DM & PDP plan with three-year roadmap | P1 | All in-scope entities | DG.MQ.1 L3 |
| DG.1.4 | DG.1 | Formal strategy approval and internal socialisation | P1 | All in-scope entities | DG.MQ.1 L2, DG.MQ.4 L3 |
| DG.2.1 | DG.2 | Gap analysis of policies and guidelines | P1 | All in-scope entities | DG.MQ.2 L1 |
| DG.2.2 | DG.2 | Entity policies aligned with national ones | P1 | All in-scope entities | DG.MQ.2 L2 |
| DG.3.1 | DG.3 | DM & PDP training for relevant staff | P1 | All in-scope entities | DG.MQ.4 L3 |
| DG.4.1 | DG.4 | Establish a Data Management Office | P1 | All in-scope entities | DG.MQ.3 L1 |
| DG.4.2 | DG.4 | Establish a Data Management Committee | P1 | All in-scope entities | DG.MQ.3 L2 |
| DG.4.3 | DG.4 | Appoint a Chief Data Officer | P1 | All in-scope entities | DG.MQ.3 L1 |
| DG.4.4 | DG.4 | Appoint a Data Governance Officer | P1 | All in-scope entities | DG.MQ.3 L1 |
| DG.4.5 | DG.4 | Appoint an Open Data and Information Access Officer | P1 | All in-scope entities; optional / not applicable for private organisations (the role serves Open Data and FOI) | DG.MQ.3 L3 |
| DG.4.6 | DG.4 | Appoint a Compliance Officer | P1 | All in-scope entities | DG.MQ.3 L2 |
| DG.4.7 | DG.4 | Appoint a Personal Data Protection Officer | P1 | All in-scope entities | DG.MQ.3 L3 |
| DG.4.8 | DG.4 | Appoint Business Data Executives | P1 | All in-scope entities | DG.MQ.3 L2 |
| DG.4.9 | DG.4 | Appoint Business Data Stewards | P1 | All in-scope entities | DG.MQ.3 L3 |
| DG.4.10 | DG.4 | Appoint IT Data Stewards | P1 | All in-scope entities | DG.MQ.3 L3 |
| DG.4.11 | DG.4 | Appoint a Legal Advisor | P1 | All in-scope entities | DG.MQ.3 L2 |
| DG.5.1 | DG.5 | Define compliance management practices | P2 | All in-scope entities | DG.MQ.2 L3 |
| DG.5.2 | DG.5 | Record results of every compliance audit | P2 | All in-scope entities | DG.MQ.2 L4 |
| DG.5.3 | DG.5 | Periodic audits producing compliance scores | P2 | All in-scope entities | DG.MQ.2 L4 |
| DG.6.1 | DG.6 | Review the DM & PDP plan periodically | P2 | All in-scope entities | DG.MQ.1 L5 |
| DG.6.2 | DG.6 | Ongoing communication on DM activities | P2 | All in-scope entities | DG.MQ.4 L3 |
| DG.7.1 | DG.7 | Data governance KPIs (eight minimum) | P2 | All in-scope entities | DG.MQ.2 L4, DG.MQ.3 L4, DG.MQ.4 L4 |
| DG.7.2 | DG.7 | Continuous improvement across all DM domains | P2 | All in-scope entities | DG.MQ.1 L5 |
| DG.8.1 | DG.8 | Register of CDO governance decisions | P2 | All in-scope entities | DG.MQ.4 L3 |
| DG.8.2 | DG.8 | Register of DM issues and resolutions | P3 | All in-scope entities | DG.MQ.4 L3 |
| DG.8.3 | DG.8 | Version control for DM documents | P2 | All in-scope entities | DG.MQ.4 L3 |
