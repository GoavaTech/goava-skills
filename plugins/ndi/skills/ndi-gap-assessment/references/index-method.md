# How the NDI measures (v2.0)

Sources: SDAIA, *National Data Index*, version 2.0, November 2026, English edition, pp. 7–19, 95 and 282 (PDF page numbers equal the printed numbers); Arabic edition, same version, pp. 12–16 for the Arabic terms. NDMO, *Data Management and Personal Data Protection Standards*, version 1.5, January 2021, section 8 (PDF pp. 13–14). Paraphrased by Goava; not SDAIA's text. Check the official documents before relying on any item.

## Who is assessed

- Government entities that are in scope of the index (v2.0 pp. 7, 9). Private organisations are not assessed, but many use the index and the NDMO standards as a reference.

## The components

| Part | What it measures | How | Weight in the consolidated score |
|---|---|---|---|
| DM Practices Maturity Assessment («قياس نضج تطبيق الممارسات في إدارة البيانات») | Maturity of data management practices in 14 domains, through 42 questions | The entity answers the maturity assessment form and uploads supporting evidence; SDAIA audits the evidence and verifies it through on-site assessments by specialised audit teams (p. 14) | 60% (p. 14) |
| Operational Excellence (OE) Assessment («قياس التميز التشغيلي») | Use of SDAIA's national data platforms in 6 domains (MCM, DQ, DO, DSI, RMD, OD) | Quantitative metrics from the platforms; details are in SDAIA's separate OE document, not in the NDI (p. 282) | 40% (p. 14) |
| Compliance Status Report («تقرير حالة الامتثال») | Whether the entity implements the regulatory requirements issued by SDAIA, specification by specification | Generated from the answers and evidence submitted in the maturity form (p. 17) | **Unsettled.** The revision table (p. 3) says the report is integrated "into the Maturity component"; pp. 8 and 13–14 list it in addition to the two components. Do not say compliance is outside the score, and do not say how it counts |

- The maturity domains each have a weighting factor, but the weights are **not published** (p. 13).
- The assessment runs on SDAIA's National Data Governance Platform («منصة حوكمة البيانات الوطنية»), pp. 8, 13. NDI v1.1 and older guidance called it the NDI platform («منصة «نضيء»»), after the index's Arabic name «نضيء».
- Neither the measurement cycle nor its dates are given in the document.

## Maturity levels and score bands

Unchanged from v1.1 (v2.0 p. 16). Arabic names are from the v2.0 Arabic edition.

**For understanding SDAIA's official method only. Never apply these ranges or percentages to an internal estimate, and never place a user's entity in a band.**

| Level | English | Arabic | Score range (0–5) | Percentage |
|---|---|---|---|---|
| 0 | Absence of Capabilities | غياب القدرات | 0–0.24 | 0%–4.9% |
| 1 | Establishing | البناء | 0.25–1.24 | 5%–24.9% |
| 2 | Defined | التعريف | 1.25–2.49 | 25%–49.9% |
| 3 | Activated | التفعيل | 2.5–3.99 | 50%–79.9% |
| 4 | Managed | التمكن | 4–4.74 | 80%–94.9% |
| 5 | Pioneer | الريادة | 4.75–5 | 95%–100% |

Rough meaning of each level (paraphrase of p. 16): 0 no defined practices; 1 basic practices exist but follow no standard; 2 formal practices developed; 3 processes and tools implemented, first automation; 4 centralised governance measured by KPIs; 5 continuous improvement and innovation, a model for others.

## How a question's level works

- Each of the 42 questions has levels 0 to 5, each with a description, acceptance evidence (Appendix I) and acceptance criteria (Appendix II).
- Evidence is **cumulative**: from level 3 upwards, and at level 2 for DG.MQ.2, DG.MQ.3, DG.MQ.4, DSI.MQ.1, BIA.MQ.4 and PDP.MQ.1, Appendix I says the level needs all the evidence of the level below plus its own. The platform guide asks the entity to attach the evidence for the level it claims **and every level below it**.
- Many levels list **related specifications** (99 of 252 levels; 191 distinct IDs). These are specifications of the NDMO Data Management and Personal Data Protection Standards; v2.0 calls them "regulatory requirements issued by SDAIA" and cites them by ID.

## Compliance status

- Two results per specification (p. 17): **Compliant** («ممتثلة») when the specification's requirements are met, as shown by all the evidence that covers it; **Non-Compliant** («غير ممتثلة») if any of its requirements is not implemented.
- v1.1 said partial implementation counted towards a compliance score. **v2.0 drops that**: a specification's compliance status has no partial credit. (p. 17 says this of compliance status per specification, not of maturity levels.)

## Approval of evidence (new in v2.0)

- v2.0 adds an approval rule for evidence (§8.2.1, p. 95). In short: whoever holds the authority, or someone they delegate under the entity's approved **authority matrix** («مصفوفة الصلاحيات المعتمدة»), approves the documents that need approval, and the entity includes that matrix with its evidence.

## Operational Excellence

- OE metrics are no longer in the NDI. Appendix III (p. 282) points to SDAIA's separate Operational Excellence (OE) document. OE uses eight national platforms (p. 14): NDL, DMP, NDC, GSB, RDP, ODP, Collaborative Data Labs (CDL) and Tawakkalna. Appendix III (p. 282) lists only seven: it leaves out CDL.
- OE level names (p. 17): Unacceptable, Low, Moderate, Good, Excellent, Leader.
- **These skills do not assess OE.** Any estimate they give covers maturity only, so it can never be read as a consolidated NDI score.

## NDMO priorities

From the NDMO standards v1.5, section 8 (PDF pp. 13–14), not from the NDI:
- **P1:** foundational specifications, to be implemented first (year 1 after the standards' release).
- **P2:** improvements (from year 2). **P3:** advanced maturity (from year 3).
- One specification, DC.2.1, has "as specified by NCA" instead of a priority.
- The standards gave government entities a three-year roadmap: P1 by the end of year 1, P1–P2 by year 2, all by year 3. For other organisations treat the priorities as a suggested order.
- Counts in the specification rows: 77 P1, 97 P2, 16 P3, 1 NCA. The standard's own summary table says 76 P1 and 98 P2; the difference is one Open Data row.

## What the index does not publish

- Domain weights; how question levels roll up into a domain or overall maturity level; how, or whether, the compliance status counts in the maturity component or the consolidated score; the cycle dates. Say so whenever a user asks.
