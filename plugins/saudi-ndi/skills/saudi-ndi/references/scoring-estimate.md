# Internal estimate method

Sources: SDAIA, *National Data Index*, version 2.0, November 2026, English edition, pp. 13–17 (components, levels, compliance status) and Appendices I–II; NDMO, *Data Management and Personal Data Protection Standards*, version 1.5, January 2021, section 8 (priorities). The method below is **Goava's own**, written for internal self-assessment. SDAIA does not publish how question levels roll up, nor the domain weights, so nothing here reproduces SDAIA's calculation.

Every output that uses this method carries the label: **Internal estimate — not an NDI score or result.**

## 1. Estimate the level of one question

1. Start at level 0.
2. Go up one level at a time. A level counts as **reached** only if everything it needs is in place **and**, where the level is cumulative (see `index-method.md`), every lower level is reached. Take the evidence items and their criteria from the level's evidence list in `questions-<domain>.md` (or from NDI pages the user attached, where they differ).
3. For each item, record what the user told you:
   - **Seen**: the user shared the document or quoted it and it meets the criteria listed.
   - **Stated**: the user says it exists and is approved, but you have not seen it.
   - **Partial**: it exists but misses at least one listed criterion (for example not approved, out of date, missing a required section).
   - **Missing** or **Unknown**.
   - **Approval.** An unapproved or draft document is **Partial**, never Seen or Stated, for any item: G6 in `evidence-rules.md` (the 2024 platform guide's general criterion "Approved by the entity", read with N1–N2) applies to every piece of evidence, and some items' own criteria also require approval (N5). In the output, say that G6 is the guide's general approval criterion and should be confirmed against the platform's current instructions; do not present it as the item's own criterion where the item has none.
   - **Currency.** If the user says a document was issued or approved before the current year, record the item on its content and approval, and list as a point to confirm whether a current-year version or re-approval is needed: G5 in `evidence-rules.md` ("the latest version, including the current year"), which this skill reads as a point to confirm against the platform's current instructions, not as an automatic failure. Name the document and its year when you raise it.
4. The estimated level is the highest level that counts as reached under step 2: all its items Seen or Stated and, where the level is cumulative, every lower level reached. Partial items do not count (the skills' cautious convention, not a published SDAIA rule: SDAIA publishes no partial-credit rule for maturity evidence), and an auditor will not accept an unapproved document where approval is required.
5. Missing or Partial items of a lower level are gaps even when a higher, non-cumulative level is reached, because the platform asks for the evidence of the level claimed and every level below it (`index-method.md`).
6. Give a **confidence** for each question: High (all items for the estimated level Seen), Medium (some Stated), Low (mostly Stated or the user was unsure).
7. Note the **next level's** missing items: these are the gaps to close.

## 2. Summarise (counts only)

- Report, per domain, how many questions are estimated at each level or above, for example "3 of 4 DG questions estimated at Level 2 or above; 1 unknown".
- Do **not** average levels, map anything to SDAIA's score ranges or percentages, or give a domain or overall level. SDAIA's domain weights are not published, its assessment audits evidence on site, and the Operational Excellence component is not estimated, so any such number would read as a score.
- For a private organisation, leave Open Data and Freedom of Information out of the counts.

## 3. Specification gaps

For each specification cited at a level up to the target level:
- **Gap** if the level that cites it is not reached, or the user says the requirement is not implemented.
- **Likely met** if its level is reached with Seen evidence; **Unverified** if only Stated.
- Do not grade specifications as partly compliant. Where the user's evidence covers only part of a specification, mark it a gap and say which part is missing.
- Note that a specification's own text (NDMO standards) can ask for more than the NDI acceptance criteria. These skills carry the NDI acceptance criteria only, not the specifications' full text; recommend reading the specification itself before claiming compliance.

## 4. Priorities for the roadmap

Order the gaps:
1. P1 specifications that are gaps, then P2, then P3 (priorities from `questions-<domain>.md` tables; summary in `priorities.md`).
2. Within a priority, foundations first: DG.MQ.1 (strategy and plan), DG.MQ.2 (policies), DG.MQ.3 (organisation and roles) usually unlock evidence for the other domains.
3. Then maturity-only gaps (evidence with no related specification), by the user's target level.
4. Government-only specifications (Open Data, Freedom of Information, DSI.6.1, DVR.2.4) do not apply to private organisations; mark them "not applicable (government only)" for a private user.

## 5. Gap register fields

| Field | Content |
|---|---|
| Gap ID | `GAP-<domain>-<nn>` |
| Question and level | e.g. DQ.MQ.1 L3 |
| Specification | ID, or "maturity only" |
| Priority | P1, P2, P3, NCA, or "—" for maturity-only |
| What is missing | the evidence item and the criterion not met |
| Evidence status | Missing, Partial, Unknown |
| Proposed action | the document or practice to create, approve or run |
| Owner | role (not a person's name unless the user gives it) |
| Target date | from the roadmap |
| Confidence | of the finding: High, Medium, Low |

## 6. Roadmap

- Group actions into waves the user can resource, for example: Wave 1 (0–3 months) P1 gaps and DG foundations; Wave 2 (3–9 months) P2 gaps and level 3 implementation evidence; Wave 3 (9–18 months) KPIs and monitoring for level 4, then level 5 continuous improvement. The wave lengths are a suggestion; adjust to the user's dates and the filling window.
- Level 4 and 5 evidence needs a history of monitoring reports, so it cannot be produced in the last weeks before a submission. Say so.
