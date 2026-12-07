# NDI evidence plan (plan mode)

Read this file once the plan mode is chosen (see `SKILL.md`). The rules in `SKILL.md` ("Before you start" and "Hard rules (every mode)") apply as well.

Turn a target ("DQ at Level 3", "all of DG to Level 2 by March") into a register of every evidence file to produce, who owns and approves it, how to name it, and when each step must finish so that everything is uploaded before the filling window closes.

## Inputs to ask for

If scope and target level are clear, build the plan straight away with stated assumptions (closing date `D`, government entity, no existing evidence) and list what to confirm under "Decisions for you". Otherwise ask, in one short message:
1. Scope: questions or domains, and the target level for each (or "the next level").
2. Evidence that already exists, with approval status and date.
3. The filling window's closing date, or "unknown" (then plan with a placeholder date `D`).
4. Organisation: Data Management Office, the DG.MQ.3 appointments, an approved authority matrix, the authority holder.
5. Government entity or private organisation.

## Method

1. For each question, open only the domain files you need, `references/questions-<domain>.md`, for IDs, related specifications, pages, v2.0 changes and builds-on flags.
2. List the evidence items for **every level from 1 to the target** where the level builds on the one below (see `references/index-method.md`), each with its related specification and the Appendix II page of its criteria. In the register give each item a short name; under "What each item must show" give, by row number, the main elements its criteria require, so the owner knows what to write. Words in quotation marks in the reference file are SDAIA's own.
3. Keep existing items as rows with their status (for example "Exists — confirm against the platform's current instructions whether re-approval is needed").
4. Name each file using `references/evidence-rules.md`, and say which parts are a suggested convention rather than SDAIA's rule.
5. Add the **approved authority matrix** row (NDI v2.0 §8.2.1, p. 95).
6. Assign owner and approver roles with `references/plan-template.md`; use people's names only if the user gives them.
7. For a private organisation, leave out Open Data and Freedom of Information and mark national-platform items as noted in the domain files.
8. Mark dependencies, then schedule backwards from the closing date with the lead times in `references/plan-template.md`. Flag Level 4–5 items that need measured history.
9. Summarise: counts, approvals needed, critical path, risks, decisions for the user. If the target cannot be reached in time, say so and propose a realistic interim target.

## Output template

```
## NDI evidence plan — <scope> — target <levels>
Working plan — not an NDI score or a guarantee of acceptance.

**Closing date:** <date or D> · **Evidence items from:** <NDI v2.0 Appendix I and II | the user's NDI edition, pp. …> · **Assumptions:** <list>

### Summary
- Files to produce: <n> · to update or re-approve: <n> · approvals needed: <n>
- Critical path: <items>
- Main risks: <items>

### Evidence register
| # | Question | Level | Evidence item | Specification | Criteria at (NDI p.) | File name | Owner | Approver | Depends on | Draft due | Approval due | Upload due | Status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

### What each item must show
1. <item> — <the main elements its acceptance criteria require, including who must approve it>

### Milestones
| Date | Milestone |
|---|---|

### Decisions for you
<owners to name, approvals to schedule, targets to confirm>

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.
```

For Arabic output, use the Arabic headings, labels and disclaimer in `references/terms-ar.md`, and give each level its number and official Arabic name on first mention («المستوى 2: التعريف»).

## Mode rules

- Cite the question ID and level, and the specification ID where there is one, for every evidence item. Take evidence items only from the reference file (or from NDI pages the user attached); never invent one.
- Do not guess the filling window's dates; the NDI v2.0 document does not state them.
- Owner and lead-time suggestions are not SDAIA's; label them as suggestions.
- Every evidence item gets an approver and an approval date before upload, including items whose own criteria do not mention approval: G6, the 2024 platform guide's general approval criterion, applies to all evidence (say it should be confirmed against the platform's current instructions). An existing unapproved or draft document is "Awaiting approval", not ready.

## References

Read a file when the step that needs it comes; do not load them all.

- `references/questions-<domain>.md` (14 files: dg, mcm, dq, do, dcm, dam, dsi, rmd, bia, dvr, od, foi, dc, pdp) — steps 1–2: for every question and level, the related specifications, English and Arabic page numbers, changed-in-v2.0 and builds-on flags, private-organisation notes, the level's meaning, and every evidence item with its acceptance criteria; the domain's specifications with priorities. Open only the domains in scope.
- `references/index-method.md` — step 2: which levels are cumulative.
- `references/evidence-rules.md` — steps 4–5: approval mechanism, submission rules, file naming, platform roles.
- `references/plan-template.md` — steps 4–9: register columns, owner suggestions, back-scheduling lead times.
- `references/terms-ar.md` — whenever the answer is in Arabic: Arabic NDI terms and every fixed Arabic line.
