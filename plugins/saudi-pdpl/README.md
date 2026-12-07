# saudi-pdpl

One Agent Skill, `saudi-pdpl`, for the Saudi Personal Data Protection Law (PDPL) and its Implementing Regulation, with five modes. Each mode drafts a working document from a short interview and cites the article behind every requirement. The skill picks the mode from your request.

| Mode | What it does |
|---|---|
| Records of processing | Interviews you one processing activity at a time and drafts record-of-processing entries with the fields required by IR Art. 33 and Law Art. 31, guidance fields from SDAIA's guideline, legal basis checks, sensitive data, processors, transfers outside the Kingdom, and a gaps list. |
| Breach triage | Establishes the facts and the time of awareness, applies the harm test, works out the 72-hour deadline for notifying SDAIA, lists the verified reporting duties to sector regulators (SAMA, CMA, NCA, CST) in order of deadline, and drafts the SDAIA notice, a data-subject notice in Arabic and English, and an incident record. |
| Impact assessment | Screens the impact assessment («تقويم الأثر») triggers in IR Art. 25, then drafts the assessment with its minimum elements, a risk register, measures, residual risk and sign-off, with links to legitimate interest and transfer risk assessments. |
| Transfers | Assesses one transfer or disclosure of personal data to a party outside the Kingdom against Law Art. 29 and the Transfer Regulation: purpose, the three conditions, SDAIA's list (which you check), exemptions with appropriate safeguards, onward transfers and the transfer risk assessment. A worksheet marks each condition evidenced, not evidenced or unknown, with gaps and questions for a qualified reviewer. It never says a transfer is lawful or a country adequate, and never drafts contractual clauses or binding common rules. |
| Data subject requests | Handles a data subject's request to exercise their rights: identifies the right, works out the deadline under IR Art. 3 with the dates shown, checks limits and refusal grounds as the texts word them (including where the English and Arabic differ), and drafts a request log entry, a decision worksheet, internal actions and a response in Arabic and English. It asks for no more personal data than needed and sends nothing. |

The modes share a **processing activity card**: a short description of one processing activity through its data life cycle (collection, use, storage, disclosure, transfer, destruction). Records mode writes it after each record entry; paste it into a request for any of the other four modes and they reuse it instead of asking the same questions again, and flag anything you now say that contradicts it. The record, the assessment and the breach scope then describe the activity in the same way.

The skill applies the texts in force on 4 December 2026, the date it was last verified (7 December 2026 for the transfers and data subject requests modes); the sector reporting rules in breach mode were verified on 7 December 2026. Sector first notices are worded "immediately" and are listed as such, never converted into hours. Where the draft amendments to the Implementing Regulation consulted on in October–November 2026 would change an answer, the skill adds a separate note marked "Pending draft (not in force)".

Install in Claude Code:

```
/plugin marketplace add GoavaTech/ndi-pdpl-skills
/plugin install saudi-pdpl@ndi-pdpl-skills
```

Up to 0.2.1 this plugin was called `pdpl`. If you installed it under that name, see [Upgrading](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/README.md#upgrading-from-021-or-earlier). Up to 0.3.1 the plugin held five separate skills; from 0.4.0 it holds one: see [Upgrading to 0.4.0](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/README.md#upgrading-to-040-pdpl-skills-merged).

## Example prompts

- "Help me write the record of processing for our payroll activity. We use an outsourced payroll provider in Bahrain."
- «اكتشفنا صباح اليوم أن ملف إكسل يحتوي على أسماء وأرقام هويات 3,000 عميل أُرسل بالخطأ إلى جهة خارجية. ما الخطوات والمدد؟ وجهّز مسودة الإشعار لسدايا.»
- "We are launching CCTV with facial recognition at our branches. Do we need an impact assessment under the PDPL? If so, draft it with a risk register."
- "A laptop with an encrypted disk was stolen last night. Do we have to notify SDAIA within 72 hours?"
- "Our HR system will move to a cloud provider's data centre in Germany, with support staff in India. What do we need to check under the PDPL before we go live?"
- «تلقينا عبر البريد الإلكتروني يوم 3 نوفمبر طلباً من عميل يريد نسخة من جميع بياناته الشخصية لدينا. ما المدة المتاحة للرد؟ وجهّز مسودة الرد.»

## What the plugin runs and what it does with your data

The plugin is Markdown only: the skill's instructions and reference files. It runs no code, has no hooks or MCP servers, makes no network calls and fetches nothing at run time. It stores nothing: the facts you give it, which may include personal data, stay in your conversation with your AI tool, and Goava receives none of them. Share only what is needed, and use dummy or redacted data when you test.

## Disclaimer

Every output is a draft for review by a qualified person. It is not legal advice and not SDAIA's position, and the skill does not certify that an organisation complies with the PDPL. Breach deadlines run in real time: do not wait for the skill's output to start your incident process. The skill is independent of SDAIA and NDMO and are not affiliated with or endorsed by them. Full text: [DISCLAIMER.md](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/DISCLAIMER.md); other ways to install, including a zip of the skill for Claude.ai: [repository README](https://github.com/GoavaTech/ndi-pdpl-skills/blob/main/README.md).

Licence: CC BY 4.0 for Goava's content ([LICENSE](LICENSE)); the laws, SDAIA material, Goava's name and the plugin icon are excluded ([NOTICE](NOTICE)). Report a problem: [issues](https://github.com/GoavaTech/ndi-pdpl-skills/issues).

Maintained by Goava (غوافا) — [goava.sa](https://goava.sa/?utm_source=github&utm_medium=skills&utm_campaign=ndi-pdpl-skills)
