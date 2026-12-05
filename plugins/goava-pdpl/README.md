# goava-pdpl

Three Agent Skills for the Saudi Personal Data Protection Law (PDPL) and its Implementing Regulation. Each one drafts a working document from a short interview and cites the article behind every requirement.

| Skill | What it does |
|---|---|
| `pdpl-records-of-processing` | Interviews you one processing activity at a time and drafts record-of-processing entries with the fields required by IR Art. 33 and Law Art. 31, guidance fields from SDAIA's guideline, legal basis checks, sensitive data, processors, transfers outside the Kingdom, and a gaps list. |
| `pdpl-breach-triage` | Establishes the facts and the time of awareness, applies the harm test, works out the 72-hour deadline for notifying SDAIA, and drafts the SDAIA notice, a data-subject notice in Arabic and English, and an incident record. |
| `pdpl-impact-assessment` | Screens the impact assessment («تقويم الأثر») triggers in IR Art. 25, then drafts the assessment with its minimum elements, a risk register, measures, residual risk and sign-off, with links to legitimate interest and transfer risk assessments. |

The skills apply the texts in force on 4 December 2026. Where the draft amendments to the Implementing Regulation consulted on in October–November 2026 would change an answer, they add a separate note marked "Pending draft (not in force)".

Install in Claude Code:

```
/plugin marketplace add GoavaTech/goava-skills
/plugin install goava-pdpl@goava-skills
```

**Disclaimer.** Every output is a draft for review by a qualified person. It is not legal advice and not SDAIA's position. These skills are independent of SDAIA and NDMO and are not affiliated with or endorsed by them. See the [root README](../../README.md) and [DISCLAIMER](../../DISCLAIMER.md).

Licence: CC BY 4.0 for Goava's content ([LICENSE](LICENSE)); the laws and SDAIA material are excluded ([NOTICE](NOTICE)).

Maintained by Goava (غوافا) — https://goava.sa/?utm_source=github&utm_medium=skills&utm_campaign=ndi-pdpl-skills
