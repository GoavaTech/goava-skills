# Evidence plan template and scheduling method

Sources: SDAIA, *National Data Index*, version 2.0, November 2026, English edition, p. 95 and Appendices I–II; SDAIA NDI platform user guide, version 1.0, February 2024, pp. 4–11 (naming, formats, size, roles, closing of the filling window; see `evidence-rules.md`). The template, owner suggestions and lead times are **Goava's suggestions**, not SDAIA's rules. Paraphrased by Goava; not SDAIA's text.

## Evidence register (one row per file)

| # | Question | Level | Evidence item (short) | Specification | Criteria at (NDI p.) | File name | Owner (role) | Approver | Depends on | Draft due | Approval due | Upload due | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DG.MQ.1 | 2 | Approved DM & PDP strategy | DG.1.1 | 95–96 | `DG_C_1_1 DM and PDP Strategy.pdf` | Data Management Office | Authority holder (per authority matrix) | — | | | | Not started |

Rules for filling it:
- One row per evidence **file**. If one specification needs several files, number them (`DG_C_1_4_1`, `DG_C_1_4_2`).
- Include every level from 1 up to the target level where the level is cumulative (G10; see `index-method.md`).
- Give the item a short name and the NDI page of its criteria. Put what the item must show in the section below the register, by row number, not in a register column, so the table stays readable.
- Maturity evidence without a specification: `<DOMAIN>_M_<n>`, numbered in order within the domain; keep the mapping (e.g. `DG_M_1` = DG.MQ.1 L1) in this register.
- Add **one row for the approved authority matrix** (p. 95). It has no NDI naming example; suggest `DG_M_<n> Approved Authority Matrix.pdf` and tell the user the code is a suggested convention, not SDAIA's rule.
- Status values: Not started, Drafting, In review, Awaiting approval, Approved, Uploaded, Returned by auditor.

## Owner suggestions (roles, adapt to the entity)

| Domain | Usual owner of the evidence | Usual contributors |
|---|---|---|
| DG | Data Management Office | Data Governance Officer, Data Management and Governance Committee, Compliance Officer |
| MCM | Data Management Office (metadata lead) | IT, data stewards |
| DQ | Data Quality Officer | business data stewards, IT |
| DO | IT operations | Data Management Office |
| DCM | records and document management unit | IT |
| DAM | enterprise or data architecture team | IT |
| DSI | data sharing / integration lead | legal, IT |
| RMD | master data lead | business data stewards |
| BIA | analytics team (Data Analytics Officer) | business units |
| DVR | Data Management Office | finance, strategy |
| OD | Open Data and Information Access Officer | communications |
| FOI | Open Data and Information Access Officer | legal |
| DC | classification officer | data owners, cybersecurity |
| PDP | Personal Data Protection Officer | legal, cybersecurity |

These are typical, not required by the NDI, except where a question asks for a named role (for example DG.MQ.3's appointments).

## Back-scheduling from the window's closing date

Nothing can be uploaded after the filling window closes (G12). Work back from that date (working days, suggested). Working days here mean Sunday to Thursday; remove the entity's official holidays (for example the Eid breaks) and tell the user you have done so:

| Milestone | Default lead time before closing | Why |
|---|---|---|
| All files uploaded, entity auditor review done | 5 working days | the auditor can return questions to data entry; leave time for one round |
| Entity approver sign-off on the platform | 3 working days | final approval submits the form |
| Documents approved by the authority holder or delegate | 15 working days | approval meetings and signatures take time |
| Drafts complete for internal review | 30 working days | review and rework |
| Level 4 monitoring reports | at least one full reporting period earlier | KPIs need measured history |
| Level 5 review and improvement records | at least one review cycle earlier | needs evidence of a completed improvement cycle |

If the user does not know the closing date, plan with a placeholder date `D` and express every deadline as `D − n working days`. Do not guess the date: neither the NDI v2.0 document nor the platform guide states the measurement cycle dates.

## Plan summary (put above the register)

- Target: question by question, the target level and why (current estimate, effort, priority).
- Counts: files to produce, files that exist and only need updating or approval, approvals needed.
- Critical path: the items that block others (strategy before plan; policies before compliance reports; appointments before role-based evidence).
- Risks: missing owners, approvals that need a committee meeting, evidence that needs history (levels 4–5).
