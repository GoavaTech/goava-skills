# Goava skills for Saudi data governance

Agent skills that help data governance, privacy and compliance practitioners in Saudi Arabia work with two sets of rules:

- **SDAIA's National Data Index (NDI, «المؤشر الوطني للبيانات», «نضيء»), version 2.0 (November 2026)** and the NDMO Data Management and Personal Data Protection Standards it cites.
- **The Personal Data Protection Law (PDPL)** and its Implementing Regulation, as in force on 4 December 2026, with the pending draft amendments flagged.

The skills follow the open [Agent Skills](https://agentskills.io) format: each is a folder with a `SKILL.md` and reference files. They are plain Markdown, contain no code and fetch nothing at run time. They answer in Arabic or English, following the user.

**The NDI skills work from your copy of SDAIA's NDI.** To respect SDAIA's terms, they hold only identifiers, page numbers and short summaries of each level, not SDAIA's acceptance evidence or criteria. For an exact check, attach SDAIA's *National Data Index* v2.0 PDF (from SDAIA's National Data Index page on sdaia.gov.sa) or paste the pages the skill names. Without it, a skill works from its summaries and says that its check is not against the full criteria.

[العربية](README.ar.md)

> **Important.** Everything these skills produce is a draft for review by a qualified person. It is not legal advice and not SDAIA's position. This project is independent and is not affiliated with, endorsed by or approved by SDAIA, NDMO or any government entity. NDI outputs are internal estimates, never NDI scores or results. See [DISCLAIMER.md](DISCLAIMER.md).

## The six skills

| Plugin | Skill | What it does |
|---|---|---|
| `ndi` | [`ndi-evidence-check`](plugins/ndi/skills/ndi-evidence-check/SKILL.md) | Reviews a draft evidence document against the acceptance criteria for its maturity question and level, read from your copy of the NDI, and against the submission rules (approval under the authority matrix, current version, naming, formats, size). Lists what is missing; the verdict is about that evidence item only. |
| `ndi` | [`ndi-evidence-plan`](plugins/ndi/skills/ndi-evidence-plan/SKILL.md) | For each question and target level: the cumulative evidence list (read from your copy of the NDI), related specifications, file names, owners, approvers and a deadline plan worked back from the filling window's close. |
| `ndi` | [`ndi-gap-assessment`](plugins/ndi/skills/ndi-gap-assessment/SKILL.md) | Interviews you domain by domain, estimates the level of each question, lists specification gaps by priority, and outputs a gap register and roadmap. Results are internal estimates per question with counts only: no score, percentage or band. |
| `pdpl` | [`pdpl-records-of-processing`](plugins/pdpl/skills/pdpl-records-of-processing/SKILL.md) | Interviews you about a processing activity and produces record-of-processing (RoPA) entries with the fields the Implementing Regulation requires. |
| `pdpl` | [`pdpl-breach-triage`](plugins/pdpl/skills/pdpl-breach-triage/SKILL.md) | Triages a personal data breach: harm test, the 72-hour clock, draft notices to SDAIA and to data subjects, and an incident record. |
| `pdpl` | [`pdpl-impact-assessment`](plugins/pdpl/skills/pdpl-impact-assessment/SKILL.md) | Screens whether an impact assessment (DPIA) is required, then drafts one with the required minimum elements and a risk register. |

## Example prompts

**NDI (`ndi`)**
- "I've attached our draft Data Management Policy and the NDI v2.0 PDF. Is the policy ready to upload as evidence for DG.MQ.2 Level 2? What is missing?"
- «راجع قرار تشكيل مكتب إدارة البيانات المرفق كدليل للسؤال DG.MQ.3 المستوى الأول، وما الذي ينقصه قبل الرفع؟»
- "Plan the evidence for Data Quality (DQ.MQ.1 to DQ.MQ.4) at Level 3. The NDI PDF is attached and the filling window closes on 15 March 2027. Give owners, file names and deadlines."
- "Run an NDI self-assessment for the Data Governance and Personal Data Protection domains and give me a gap register and a 12-month roadmap." (This starts an interview: the skill asks about each question before it estimates anything.)

**PDPL (`pdpl`)**
- "Help me write the record of processing for our payroll activity. We use an outsourced payroll provider in Bahrain."
- «اكتشفنا صباح اليوم أن ملف إكسل يحتوي على أسماء وأرقام هويات 3,000 عميل أُرسل بالخطأ إلى جهة خارجية. ما الخطوات والمدد؟ وجهّز مسودة الإشعار لسدايا.»
- "We are launching CCTV with facial recognition at our branches. Do we need an impact assessment under the PDPL? If so, draft it with a risk register."
- "A laptop with an encrypted disk was stolen last night. Do we have to notify SDAIA within 72 hours?"

## Install

The repository is a [Claude Code plugin marketplace](https://docs.claude.com/en/docs/claude-code/plugin-marketplaces) named `goava-skills` with two plugins.

### Claude Code

```
/plugin marketplace add GoavaTech/goava-skills
/plugin install ndi@goava-skills
/plugin install pdpl@goava-skills
```

From a terminal: `claude plugin marketplace add GoavaTech/goava-skills`, then `claude plugin install ndi@goava-skills` and `claude plugin install pdpl@goava-skills`.

### Claude.ai and Claude Desktop (upload a skill)

1. Download or clone this repository.
2. Zip **one skill folder**, for example `plugins/ndi/skills/ndi-evidence-check`, so that the zip contains the folder `ndi-evidence-check` with `SKILL.md` inside it.
3. In Claude, open **Settings**, then **Capabilities**, and make sure code execution and skills are turned on.
4. In the **Skills** section, choose **Upload skill** and select the zip.
5. Repeat for each skill you want. Each skill folder is self-contained and carries its licence line; the plugin folders also hold a copy of `LICENSE` and `NOTICE`.

### Other tools

Any agent that reads the Agent Skills format can use the folders under `plugins/*/skills/`. Copy a skill folder to wherever your tool loads skills from.

## Use with ChatGPT and Gemini

The skills are plain Markdown, so other assistants can use them too. Full steps, limits and sources are in [docs/chatgpt.md](docs/chatgpt.md) and [docs/gemini.md](docs/gemini.md). In short, as of 6 December 2026:

| Product | How | Tested |
|---|---|---|
| ChatGPT Business, Enterprise, Healthcare, Edu | **Plugins** → **Skills** → **Add** → **Upload from your computer**, one zipped skill folder at a time. | No |
| ChatGPT Go, Plus, Pro | One project per skill: upload `SKILL.md` and its `references/` files as project files and paste a short instruction. ChatGPT Free allows 5 files per project, too few for any skill. | No |
| Codex CLI | `codex plugin marketplace add GoavaTech/goava-skills`, then `codex plugin add ndi@goava-skills` and `codex plugin add pdpl@goava-skills`; or copy skill folders to `~/.agents/skills/`. | Install and skill discovery only |
| Gemini app | **Customize** → **Skills** → **Create** → **Upload**, one skill folder at a time. | No |
| Gemini CLI | `gemini skills install https://github.com/GoavaTech/goava-skills.git --path plugins/ndi/skills` (and `plugins/pdpl/skills`). | Install and skill discovery only |

Custom GPTs and Gems are being retired, so the guides do not use them (Gems only as a fallback for Workspace accounts that have no skills yet). "Tested" means we ran the install without signing in and checked that the tool lists the skills; we have not run a conversation in any of these products. Whatever the product, every output is a draft for review by a qualified person.

## What version 0.1.0 contains

Six skills in two plugins, their reference files, evaluation cases (`evals/`) and documentation. All Markdown and JSON, plus a PNG icon per plugin; no code.

## Sources and versions

| Topic | Documents | Version used |
|---|---|---|
| NDI | SDAIA, *National Data Index*, English and Arabic editions | 2.0, November 2026 |
| NDI | NDMO, *Data Management and Personal Data Protection Standards* (specification IDs and priorities) | 1.5, January 2021 |
| NDI | SDAIA, NDI platform user guide (evidence naming, formats, size) | 1.0, February 2024 |
| PDPL | Personal Data Protection Law (Royal Decree M/19 of 9/2/1443H, amended by M/148 of 5/9/1444H) | consolidated text |
| PDPL | Implementing Regulation; Regulation on Personal Data Transfer outside the Kingdom; SDAIA guidelines | as listed in each skill |
| PDPL | Draft amendments to the Implementing Regulation (public consultation 6 October to 5 November 2026) | **not in force**; flagged only |

All content was last verified on **4 December 2026**. Each skill warns you when it is more than six months older than the conversation date. SDAIA's material is summarised and cited, not reproduced: the NDI references give identifiers, page numbers and short summaries, and the skills read SDAIA's criteria from your own copy of the document. See [NOTICE](NOTICE).

## Human in the loop

These skills draft; people decide. A qualified person must review every output before it is used, submitted to SDAIA or sent to anyone. The skills never submit, send or publish anything themselves.

## Licence

- Everything in this repository: [CC BY 4.0](LICENSE). The repository contains no code. When you reuse it, credit it as: "Based on goava-skills by Goava (https://goava.sa), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes were made." (Leave out "Changes were made." if you made none.)
- SDAIA and NDMO material and the laws themselves are not covered by the licence: see [NOTICE](NOTICE).

See also [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [CHANGELOG.md](CHANGELOG.md).

---

Maintained by Goava (غوافا) — [goava.sa](https://goava.sa/?utm_source=github&utm_medium=skills&utm_campaign=ndi-pdpl-skills)
