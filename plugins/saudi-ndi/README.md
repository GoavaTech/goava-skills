# saudi-ndi

One skill, `saudi-ndi`, for SDAIA's National Data Index (NDI, «المؤشر الوطني للبيانات», «نضيء»), version 2.0 (November 2026). It works in three modes and picks the mode from your request, asking one question if the request is unclear:

- **Check** reviews a draft evidence document against the acceptance criteria for its maturity question and level and against the submission rules, and lists what to fix before upload.
- **Plan** lists the evidence for each question and target level and what each item must show, with related specifications, file names, owners, approvers and a deadline plan.
- **Gap assessment** interviews you about the maturity questions, checks what exists against each level's acceptance evidence, estimates each question's level, and produces a gap register by NDMO priority and a roadmap. It gives counts per domain, never a score, percentage or band.

Until 0.3.0 these were three separate skills (`ndi-evidence-check`, `ndi-evidence-plan`, `ndi-gap-assessment`); see [Upgrading to 0.3.0](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/README.md#upgrading-to-030-ndi-skills-merged).

The reference files carry, for all 42 questions and 252 levels, what each level means, every acceptance evidence item and what its acceptance criteria require, with English and Arabic page numbers, so you do not need to attach the NDI document. They closely paraphrase SDAIA's English edition, with SDAIA's own words in quotation marks, and were verified against the English and Arabic editions on 6 December 2026. SDAIA's document remains the authority, and that material is not covered by Goava's licence ([NOTICE](NOTICE)). If SDAIA issues a newer edition, attach it and the skill follows it.

Install in Claude Code:

```
/plugin marketplace add GoavaTech/ndi-pdpl-skills
/plugin install saudi-ndi@ndi-pdpl-skills
```

Up to 0.2.1 this plugin was called `ndi`. If you installed it under that name, see [Upgrading](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/README.md#upgrading-from-021-or-earlier).

## Example prompts

- "I've attached our draft Data Management Policy. Is it ready to upload as evidence for DG.MQ.2 Level 2? What is missing?"
- «راجع قرار تشكيل مكتب إدارة البيانات المرفق كدليل للسؤال DG.MQ.3 المستوى الأول، وما الذي ينقصه قبل الرفع؟»
- "Plan the evidence for Data Quality (DQ.MQ.1 to DQ.MQ.4) at Level 3. The filling window closes on 15 March 2027. Give owners, file names and deadlines."
- "Run an NDI self-assessment for the Data Governance and Personal Data Protection domains and give me a gap register and a 12-month roadmap." (This starts an interview: the skill asks about each question before it estimates anything.)

## What the plugin runs and what it does with your data

The plugin is Markdown only: skill instructions and reference files. It runs no code, has no hooks or MCP servers, makes no network calls and fetches nothing at run time. It stores nothing: the documents and answers you give it stay in your conversation with your AI tool, and Goava receives none of them. Follow your organisation's rules before you share documents with any AI tool.

## Disclaimer

Every output is a draft for review by a qualified person. NDI outputs are internal reviews or estimates, never an NDI score, level, percentage or result, and they do not predict SDAIA's assessment. Outputs are not legal advice and not SDAIA's position. This plugin is independent of SDAIA and NDMO and is not affiliated with or endorsed by them. Full text: [DISCLAIMER.md](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/DISCLAIMER.md).

See the [repository README](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/README.md) for other ways to install, including a zip of each skill for Claude.ai, and for sources and versions. Licence: CC BY 4.0 for Goava's content ([LICENSE](LICENSE)); SDAIA material, the laws, Goava's name and the plugin icon are excluded ([NOTICE](NOTICE)). Report a problem: [issues](https://github.com/GoavaTech/ndi-pdpl-skills/issues).

Maintained by Goava (غوافا) — [goava.sa](https://goava.sa/?utm_source=github&utm_medium=skills&utm_campaign=ndi-pdpl-skills)
