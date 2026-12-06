# Changelog

All notable changes are recorded here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.1.0] — Unreleased

### Added
- Marketplace `goava-skills` with two plugins.
- `ndi` (SDAIA National Data Index v2.0, November 2026):
  - `ndi-evidence-check` — review a draft evidence file against its question and level (criteria read from the user's copy of the NDI) and the submission rules; verdict per evidence item only.
  - `ndi-evidence-plan` — evidence list, owners, file names and deadline plan per question and target level.
  - `ndi-gap-assessment` — internal self-assessment interview, estimates per question with counts only (no score, percentage or band), specification gaps by priority, gap register and roadmap.
  - References for all 42 questions and 252 levels (IDs, level names, related specifications, English and Arabic page numbers, changed-in-v2.0 flags and a short summary per level; not SDAIA's acceptance evidence or criteria), the 191 cited specifications with priorities and government-only flags, the evidence rules, and Arabic NDI terms and fixed lines.
- `pdpl` (Personal Data Protection Law and Implementing Regulation, as in force on 4 December 2026):
  - `pdpl-records-of-processing` — record of processing activities entries.
  - `pdpl-breach-triage` — breach triage, 72-hour clock, draft notices and incident record.
  - `pdpl-impact-assessment` — impact assessment trigger screen, assessment and risk register.
  - Flags for the draft amendments to the Implementing Regulation consulted on from 6 October to 5 November 2026 (not in force).
- Evaluation cases for every skill (`evals/`), including cases where a skill should not trigger and a prompt-injection case.
- Plugin icons, and a copy of `LICENSE` and `NOTICE` in each plugin folder.
- Guides for ChatGPT, Codex CLI, the Gemini app and Gemini CLI (`docs/`, English and Arabic), linked from both READMEs.
- README (English and Arabic), DISCLAIMER, SECURITY, CONTRIBUTING, NOTICE and the CC BY 4.0 licence.
