# goava-ndi

Three skills for SDAIA's National Data Index (NDI, «المؤشر الوطني للبيانات», «نضيء»), version 2.0 (November 2026):

- **`ndi-evidence-check`** reviews a draft evidence document against the acceptance criteria for its maturity question and level, read from your copy of the NDI, and against the submission rules, and lists what to fix before upload.
- **`ndi-evidence-plan`** lists the evidence for each question and target level, with related specifications, file names, owners, approvers and a deadline plan.
- **`ndi-gap-assessment`** interviews you about the maturity questions, estimates each question's level, and produces a gap register by NDMO priority and a roadmap. It gives counts per domain, never a score, percentage or band.

All outputs are internal reviews or estimates and drafts for review by a qualified person. They are never NDI scores or results, and this plugin is independent of SDAIA and NDMO.

The references hold question and specification IDs, page numbers and short summaries of each level, not SDAIA's acceptance evidence or criteria. Attach SDAIA's NDI v2.0 PDF (from SDAIA's National Data Index page) or paste the pages a skill names, so it can check against the official criteria.

Install in Claude Code:

```
/plugin marketplace add GoavaTech/goava-skills
/plugin install goava-ndi@goava-skills
```

See the [repository README](../../README.md) for other ways to install, example prompts, sources and the full disclaimer. Licence: CC BY 4.0 for Goava's content ([LICENSE](LICENSE)); SDAIA material and the laws are excluded ([NOTICE](NOTICE)).

Maintained by Goava (غوافا) — [goava.sa](https://goava.sa/?utm_source=github&utm_medium=skills&utm_campaign=ndi-pdpl-skills)
