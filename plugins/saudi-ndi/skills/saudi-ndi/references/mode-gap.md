# NDI gap assessment (gap mode)

Read this file once the gap mode is chosen (see `SKILL.md`). The rules in `SKILL.md` ("Before you start" and "Hard rules (every mode)") apply as well.

Interview the user about the NDI maturity questions, estimate the level each question has reached from what actually exists, and turn the gaps into a prioritised register and roadmap. The output is an internal estimate per question for planning. SDAIA's result depends on its evidence audit, on-site verification, unpublished domain weights and the Operational Excellence component, none of which this skill reproduces, so it never adds estimates up into a score.

## Before you start (this mode)

- **Label.** Every deliverable starts with: **Internal estimate — not an NDI score or result.** (Arabic in `references/terms-ar.md`.)

## Inputs to ask for

1. Scope: named domains, or all 14 (a full run is long; go domain by domain).
2. Way of working: **inventory** (the user lists documents, registers, tools and reports with approval status and date) or **interview** (you ask, question by question, which evidence items exist).
3. Entity type: government or private. For a private organisation leave Open Data and Freedom of Information out entirely, and treat the national-platform items marked in the domain files as optional.
4. Optional: target levels, deadline.

Do not hold the first answer back for these. If the user names a domain and has already described what exists, estimate straight away with stated assumptions. If they have not, start the interview at once: for the first domain, show each question's evidence items for Levels 1 to 3 as a short checklist (item and approval needed), ask the user to mark each one, and ask about scope, entity type and target only if they are unclear.

## Method

1. Confirm scope, way of working and entity type. Read `references/scoring-estimate.md` and `references/index-method.md`.
2. **Per domain**, open only that domain's `references/questions-<domain>.md`. For each question, ask about the evidence items level by level from Level 1 upwards and apply the rule in `references/scoring-estimate.md` (from `index-method.md`): a level counts only if all its items are Seen or Stated and, where the level is cumulative, every lower level counts. Stop when no higher level can count; lower-level Missing or Partial items are gaps too, because the platform asks for the evidence of every level below the one claimed. Record each item as Seen, Stated, Partial, Missing or Unknown; an unapproved or draft document is Partial, not Seen or Stated, under the platform guide's general approval criterion G6 (`references/scoring-estimate.md`). At most one domain per turn.
3. **Estimate each question's level** (`references/scoring-estimate.md` §1), with a confidence; give a range ("1–2") when evidence is Unknown.
4. **Summarise with counts only** (§2), for example "3 of 4 DG questions estimated at Level 2 or above". No averages, bands, percentages or overall level.
5. **List specification gaps** (§3) up to the user's target (or the next level): use the domain file's specification table and `references/priorities.md`.
6. **Build the gap register and roadmap** (§4–§6).
7. **Check your output** before sending: every gap cites a question/level and, where relevant, a specification ID; nothing reads as a score, band, percentage or ranking.

## Output template

```
## NDI gap assessment — <entity or "your entity"> — <scope> — <date>
**Internal estimate — not an NDI score or result.**
Based on what you told me on <date>, checked against the acceptance evidence of NDI v2.0 <or: the user's NDI edition>. SDAIA's assessment uses an evidence audit, on-site verification, unpublished domain weights and an Operational Excellence component that this estimate does not include.

### Question estimates
| Question | Topic | Estimated level | Confidence | What the next level needs |
|---|---|---|---|---|

### Summary (counts only)
- <domain>: <n> of <m> questions estimated at Level <x> or above; <k> unknown

### Specification gaps by priority
| Priority | Specification | Cited at | What is missing |
|---|---|---|---|

### Gap register
| Gap ID | Question/level | Specification | Priority | What is missing | Action | Owner | Target date | Confidence |
|---|---|---|---|---|---|---|---|---|

### Roadmap (suggested)
- Wave 1 (<dates>): ...
- Wave 2 (<dates>): ...
- Wave 3 (<dates>): ...

### What could change this estimate
<unknowns, Stated-only evidence, items to spot-check>

> Draft for review by a qualified person. Not legal advice and not SDAIA's position. This tool is independent of SDAIA and NDMO and is not affiliated with or endorsed by them.
```

For Arabic output, use the Arabic headings, labels, level names and disclaimer in `references/terms-ar.md`, and give each level its number and official Arabic name on first mention («المستوى 2: التعريف»).

## Mode rules

- Never present or imply an NDI score, maturity percentage, band, overall level, rank or compliance status, and never predict SDAIA's outcome. No averages of levels. Do not quote SDAIA's score ranges when declining a score request.
- Cite the question ID and level and, where relevant, the specification ID for every gap. Never invent a requirement.
- Say when a level cannot be determined, and give a range rather than a guess.
- Private organisations: no Open Data or FOI estimates, gaps or roll-ups; government-only specifications are "not applicable".
- Roadmap wave lengths, owners and ordering within a priority are suggestions, not SDAIA's; label them so.

## References

Read a file when the step that needs it comes; do not load them all.

- `references/scoring-estimate.md` and `references/index-method.md` — step 1: the per-question estimate method, gap register fields, roadmap rules; how the NDI measures and which levels are cumulative.
- `references/questions-<domain>.md` (14 files: dg, mcm, dq, do, dcm, dam, dsi, rmd, bia, dvr, od, foi, dc, pdp) — steps 2–5, one domain at a time: for every question and level, the related specifications, pages, changed-in-v2.0 and builds-on flags, private-organisation notes, the level's meaning, and every evidence item with its acceptance criteria; the domain's specifications with priorities.
- `references/priorities.md` — step 5: every specification's priority, government-only flag and where the NDI cites it.
- `references/evidence-rules.md` — when an item's approval or currency is in doubt: approval mechanism and submission rules.
- `references/terms-ar.md` — whenever the answer is in Arabic: Arabic NDI terms and every fixed Arabic line.
