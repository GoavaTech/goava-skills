# Changelog

All notable changes are recorded here. Versions follow [Semantic Versioning](https://semver.org/).

## [0.4.2] — unreleased

Documentation and repository files only. The skills, their reference files and the evaluation cases are unchanged.

### Added
- README: a one-line summary under the title with badges (latest release, licence, check workflow); an "At a glance" table (what the skills are, for whom, languages, agents, what they are made of, licence, maintainer, independence); a quick start table with the install command for each supported agent; a section per skill listing its modes; a worked example of what check mode returns, taken from its output template; a short Arabic summary («بالعربية»); and an "About Goava" section with links to goava.sa and the announcement post.
- Issue forms for corrections to a rule or citation, wrong or unsafe answers and capability requests, each warning not to paste personal data; a link to private security reporting; a pull request template with the checks from CONTRIBUTING.md.
- `CITATION.cff`, so that GitHub offers "Cite this repository" with Goava as the author.

### Changed
- SECURITY.md gives info@goava.sa as the email for security reports, and names 0.4.2 as the current release (it named 0.4.0).
- CONTRIBUTING.md points to the issue forms, and no longer mentions an Arabic version line in the README.

## [0.4.1] — 2026-12-09

### Changed
- `saudi-pdpl` description: the scope line now reads "Not for the GDPR, UAE or other countries' laws (even for breaches or DPIAs) or NDI/NDMO questions". Why: in the 0.4.0 evaluation run the skill stayed out of 14 of the 15 should-not-apply runs; the one it loaded was the UAE breach (`breach-07`, run 1), where it then declined. To stay within 1,024 bytes the description no longer ends with "Drafts for qualified review." (the skill itself still says so) and mode 4 reads "transfers outside the Kingdom: hosting, cloud, processors or a group company abroad". The modes, the rules and the legal content are unchanged. See `evals/results.md` for the check made after the change.

### Fixed
- NOTICE no longer mentions plugin icons, since neither plugin has one: point 3 of "Material excluded from the licence" now covers names and marks only. The licence terms are otherwise unchanged. The README and both plugin READMEs no longer list the plugin icons as excluded.
- SECURITY.md named 0.3.1 as the current release; it is 0.4.0.

## [0.4.0] — 2026-12-07

### Changed
- The five PDPL skills are merged into one skill, `saudi-pdpl` (in the `saudi-pdpl` plugin), with five modes: records of processing, impact assessment, breach triage, transfers outside the Kingdom and data subject requests. The three skills released in 0.3.1 (`pdpl-records-of-processing`, `pdpl-impact-assessment`, `pdpl-breach-triage`) become the records, impact assessment and breach modes; the two skills added during 0.4.0 (`pdpl-transfers`, `pdpl-data-subject-requests`) were never released and are now the transfers and data subject requests modes. `SKILL.md` holds the rules the modes share, written once, and one table that picks the mode from the request, with the overlap rules carried over from the old skills (a compliance request with a pasted record goes to records mode; hosting, storage or a processor abroad counts as a transfer; a breach of data held abroad stays with breach mode) and a new rule for requests that span two modes: the mode with a deadline goes first (breach, then data subject requests) and the other is listed as an open point and offered afterwards. Each mode's inputs, method, output template and rules are in `references/mode-records.md`, `mode-impact-assessment.md`, `mode-breach.md`, `mode-transfers.md` and `mode-data-subject-requests.md`, moved from the old `SKILL.md` files without change to the legal content or the Arabic text.
- Why: five descriptions competed for the same requests. In the 0.2.1 evaluation run a records-of-processing request with a pasted record loaded the impact assessment skill. The NDI skills were merged the same way in 0.3.0.
- Reference files exist once, in `plugins/saudi-pdpl/skills/saudi-pdpl/references/`. Where two old skills stated the same rule, one file now holds it and the others point to it: the transfer conditions that the records and impact assessment skills listed in `processors-and-transfers.md` and `related-assessments.md` are now taken from `transfer-rules.md` (new section 11, which points to the fuller statements already there, including both language readings of TFR.2 and LAW.29(3)); `processors-and-transfers.md` becomes `processors.md` (IR.17 only); `related-assessments.md` keeps the legitimate interest assessment and points to `transfer-rules.md` for the transfer risk assessment; `consent-and-marketing.md` is merged into `legal-bases.md`. The `saudi-pdpl` plugin now holds 250,649 bytes of text instead of 378,498.
- `shared/pdpl/` is removed, and with it the copying of PDPL reference files: `pdpl-basics.md`, `pending-draft-2026.md` and `activity-card.md` exist once, in the skill, and are edited there. `scripts/maintain.py` now copies only `LICENSE` and `NOTICE` (six copies instead of 25), and `lint` expects one skill per plugin, named after the plugin.
- The README, the `saudi-pdpl` plugin README, the manifests' descriptions and `evals/README.md` describe one skill with five modes. The README has a new section, "Adding a capability": a new capability goes in as a mode or a reference file, not a new skill, and only if it is a task a data office does repeatedly, the official texts held cover it, and it comes with evaluation cases.
- If you installed the `saudi-pdpl` plugin, run `/plugin marketplace update ndi-pdpl-skills`, then, from a terminal, `claude plugin update saudi-pdpl@ndi-pdpl-skills`, and restart Claude Code. If you uploaded or copied a single PDPL skill (zip, `npx skills`, `gh skill`, Codex or Gemini), remove the old PDPL skill folders and install the `saudi-pdpl` skill in their place. The skill zip is now `saudi-pdpl-<version>.zip`.

### Added
- Transfers mode: assesses one transfer or disclosure of personal data to a party outside the Kingdom against Law Art. 29 and the Transfer Regulation (purpose, the three conditions, SDAIA's list, exemptions with appropriate safeguards, onward transfers, the transfer risk assessment) and produces a worksheet that marks each condition evidenced, not evidenced or unknown, with gaps and questions for a qualified reviewer. It never says that a transfer is lawful or a country adequate, and never drafts contractual clauses or binding common rules. Each point in its reference is marked as binding text, an SDAIA document named only, the skill's own method, or a point the texts do not settle; where the English and Arabic texts differ, both are given.
- Data subject requests mode: handles a data subject's request to exercise their rights. It identifies the right, works out the deadline under Implementing Regulation Art. 3 with the dates shown (and says that the texts do not define "days" or when the count starts), checks limits and refusal grounds as the texts word them, and drafts a request log entry, a decision worksheet, internal actions and a response in Arabic and English. It asks for no more personal data than needed and sends nothing.
- 14 evaluation cases (`tfr-` and `dsr-`), including one should-not-apply case for each new mode.
- `pdpl-basics.md` gains three fixed Arabic lines used by the two new modes; `activity-card.md` says which card fields they take.
- After an independent review of the two new modes against the binding texts:
  - `pdpl-basics.md` gains a section "English and Arabic": the sources used here do not say which language version prevails, so where they differ the skill gives both readings, works on the more cautious one and refers the point to the qualified reviewer. Applied to IR.3(2) ("manifestly unfounded" appears only in the English), the IR.3(1)(a) extension ground, TFR.2, TFR.4(2)(b) and LAW.29(3). It is now one of the rules every mode follows.
  - Transfers: extreme necessity (LAW.29(3)) disapplies all three conditions, including national security; TFR.4 cannot exempt that one. Hosting, storage or a processor abroad is within the definition of transfer (LAW.1(9)) and a processor is not a disclosure recipient (LAW.1(8)); only remote access from abroad without a copy held there is left open. The mode takes C3, C4 and C9 from a pasted card and treats storage abroad in C9 as a flow. It may check whether an agreement is stated to contain the points the texts require, but never drafts, completes, approves or judges clauses. E5 excludes sensitive data under both routes in both languages. LAW.33(2) and R-LIC are named for certificates.
  - Requests: how LAW.4(5) ("no longer needed") and IR.8(1)(a) (destruction on request) sit together is stated, with data still needed left to the reviewer. Applying LAW.9 to copies is marked as a reading to confirm; IR.7(1) is no longer cited as a ground to refuse correction. The complaint sentence now says SDAIA may accept a late complaint (IR.37(1)). The Arabic extension notice and acceptance letter are reworded.
  - Two more evaluation cases (`tfr-07`, `dsr-07`) and corrected graders in `tfr-03`, `dsr-03` and `dsr-04`; a grader added to `dsr-02`.

### Fixed
- After the evaluation run of the merged skill (see `evals/results.md`): answers in data subject requests and transfers mode named Goava when they passed on a point the references marked "[Goava method]". The references now mark such points "[Skill method]", their provenance lines no longer name Goava, and `SKILL.md` says to call these points "suggested method, not a requirement of the Law or SDAIA" in the output. Only labels changed; the legal content and the Arabic templates are unchanged.
- Data subject requests mode always states the extension rule in full (the grounds as the texts word them, at most 30 more days, notice with reasons before the first period ends), even when the extension is no longer available, and counts "today" from the date the user gives.

### Removed
- The icon of the `saudi-pdpl` plugin, for the same reason as the `saudi-ndi` icon in 0.3.1: the automated review of Anthropic's plugin directory refuses a plugin with an image it cannot check. Neither plugin now contains an image.

## [0.3.1] — 2026-12-07

### Removed
- The icon of the `saudi-ndi` plugin. The automated review of Anthropic's plugin directory refused version 0.3.0 with "Images or fonts that can't be checked", and the icon was the plugin's only image. The skills are unchanged.

## [0.3.0] — 2026-12-07

### Changed
- The three NDI skills `ndi-evidence-check`, `ndi-evidence-plan` and `ndi-gap-assessment` are merged into one skill, `saudi-ndi` (in the `saudi-ndi` plugin), with three modes: check an evidence document, plan the evidence for target levels, and run an internal gap assessment. `SKILL.md` holds the rules the three shared and how to choose the mode; each mode's inputs, method, output template and rules are in `references/mode-check.md`, `references/mode-plan.md` and `references/mode-gap.md`, moved from the old `SKILL.md` files. Where the old skills stated a shared rule in different words, the strictest wording is kept.
- Why: each of the three skills carried its own copy of the 14 question files and the other NDI references, so the plugin held about 1 MB of text, above the 500 KiB that Anthropic's plugin directory accepts from organisations that are not Verified. The merged skill holds one copy and still works when installed alone. The `saudi-ndi` plugin now holds 393,854 bytes of text, and `lint` fails if a plugin reaches 500 KiB.
- If you installed the `saudi-ndi` plugin, run `/plugin marketplace update ndi-pdpl-skills`, then, from a terminal, `claude plugin update saudi-ndi@ndi-pdpl-skills`, and restart Claude Code. If you uploaded or copied a single NDI skill (zip, `npx skills`, `gh skill`, Codex or Gemini), remove the old NDI skill folders and install the `saudi-ndi` skill in their place. The skill zip is now `saudi-ndi-<version>.zip`; the plugin zip stays `saudi-ndi-plugin-<version>.zip`.
- `shared/ndi/` is removed: the NDI reference files exist once, in `plugins/saudi-ndi/skills/saudi-ndi/references/`, and are edited there. `scripts/maintain.py` copies `LICENSE`, `NOTICE` and `shared/pdpl/` as before (seven `NOTICE` files instead of nine).
- Plugin README titles now use the plugin names `saudi-ndi` and `saudi-pdpl`.

### Fixed
- Gap mode: a document the user says was approved before the current year is now raised as a point to confirm (a current-year version or re-approval may be needed), as check mode already did. The evaluation run on the merged skill showed the gap assessment no longer said so.

### Removed
- `README.ar.md`. The README is kept in English only; the skills still answer in Arabic or English.

## [0.2.2] — 2026-12-07

Changes for listing in Anthropic's plugin directory.

### Changed
- The plugins are renamed: `ndi` is now `saudi-ndi` and `pdpl` is now `saudi-pdpl`, in the marketplace, the manifests and the folders (`plugins/saudi-ndi`, `plugins/saudi-pdpl`). The skill names, the marketplace name `ndi-pdpl-skills` and the repository name do not change. Release zips of whole plugins are now named `saudi-ndi-plugin-<version>.zip` and `saudi-pdpl-plugin-<version>.zip`.
- Upgrade: if you installed the old names, run `/plugin uninstall ndi@ndi-pdpl-skills` and `/plugin uninstall pdpl@ndi-pdpl-skills`, then `/plugin marketplace update ndi-pdpl-skills`, then `/plugin install saudi-ndi@ndi-pdpl-skills` and `/plugin install saudi-pdpl@ndi-pdpl-skills` (from a terminal, `claude plugin` in place of `/plugin`).
- Plugin icons moved to `.claude-plugin/icon.png` in each plugin, with `icon` in `plugin.json` set to `./.claude-plugin/icon.png`, as the directory's validator asks.
- NOTICE: says "the plugin icons" instead of naming the image file; the licence terms are unchanged. The NDI submission rules (G8) list the allowed formats without file extensions, so no file in the plugins names an image.
- `scripts/maintain.py lint` also checks that each plugin's name equals its folder and its marketplace entry, that the icon exists, and that no text file in a plugin names an image file.

### Known limitation
- The `saudi-ndi` plugin is larger than the plugin directory's 500 KiB text limit for organisations that are not Verified, because each skill carries its own copy of the question files so that it works when installed alone. It is not yet listed there.

## [0.2.1] — 2026-12-07

Changes following an independent review of the six skills.

### Fixed
- `pdpl-breach-triage`: the duty to notify SDAIA does not depend on registration on SDAIA's platform. The skill asks whether the controller is registered; if not, it recommends starting registration at once and contacting SDAIA, recording the attempts, and flags the point for qualified review, without naming any other channel. The 72 hours are counted as consecutive hours, including weekends and public holidays, in Saudi time unless the user gives another zone; the skill flags this reading because the texts do not mention business hours. It says when another country's law may also apply.
- `pdpl-impact-assessment`: IR.25(4) applies whenever the assessment shows harm to data subjects' privacy, whatever the score. High or Very high residual risk is treated as such harm by the suggested method; Medium residual risk is put to the reviewer as a question rather than left to acceptance.
- `ndi-gap-assessment`: one rule for reaching a level, the one in `index-method.md` (cumulative levels need every lower level); `SKILL.md` and `scoring-estimate.md` now agree. Lower-level gaps are still listed.
- `ndi-evidence-check`: an approval or issue date before the current year is a point to confirm against the platform's current instructions, not a failure. Where an item's criteria name the approver, that approver is checked.
- NDI skills: "partly met is not ready" is presented as the skills' cautious convention, not as SDAIA's rule, and no longer cites p. 17.
- NDI personal data protection domain: a note in `questions-pdp.md` points to the PDPL where it asks for more (explicit consent, IR.11(2); record retention and availability to SDAIA, IR.33(1), IR.33(4); breach awareness and thresholds, IR.24). SDAIA's restated wording is unchanged.
- NDI Arabic outputs: Arabic terms from `terms-ar.md` are used where they exist; evidence-item names stay in their official English with a short Arabic gloss marked as unofficial, and a fixed Arabic line says so.
- Disclaimer: one rule in both plugins; every answer, including questions-only turns, ends with it.
- PDPL skills: the unused note on article titles is replaced by the Arabic citation form; the records skill flags registration for public entities and controllers whose main activity is processing (NRC.2); the English and Arabic data-subject notices now match, with the apology marked optional in both.
- `ndi-evidence-plan`: working days are Sunday to Thursday, less official holidays.
- Arabic wording: «تحليل الفجوات وفق المؤشر الوطني للبيانات»، «أعاده المدقق للتصحيح»، «أوجه الاختلاف عن بطاقة نشاط المعالجة».
- `ndi-evidence-check`: whenever it applies or proposes a file rule (naming, format, size), the answer says the rule comes from SDAIA's 2024 platform user guide and should be confirmed against the platform's current instructions (fixed line in English and Arabic).
- NDI skills: approval is treated the same way in all three. G6, the 2024 platform guide's general approval criterion, applies to every piece of evidence, so an unapproved or draft document is not ready (Partial in a gap assessment, never Seen or Stated, and "Awaiting approval" in a plan); outputs say G6 should be confirmed against the platform's current instructions and do not present it as an item's own criterion.
- «نضيء» is used consistently as the index's Arabic name; the platform's former name («منصة «نضيء»») was taken from it, and v2.0 calls it «منصة حوكمة البيانات الوطنية».
- Evaluation cases `ec-01-unapproved-draft-strategy` and `ec-04-file-rules`: grader 04 now expects the date to be raised as a point to confirm, in line with the skill.
- NDI question files, after a second review checked against the SDAIA v2.0 English edition: items SDAIA words with "should" are marked "(SDAIA: should)"; DVR.MQ.1 L4 tags DVR.4.1 only on the use-case KPI report; the private-organisation notes are marked as the skills' guidance, with notes added for DSI.6.1 and DVR.2.4 (government entities only); one shorthand block ("Standard status report", "Standard KPI cards") replaces the inline definitions; the DSI level headers hold only specification IDs; DAM says "Data Catalog".
- `pdpl-records-of-processing`: when it refuses to certify compliance and the user supplied a record, it now reviews the record as usual and lists the open items with their citations (processor agreement under IR.17(1), possible transfer, and a basis that may rest on another law under LAW.6(2)). The evaluation runs showed these citations were often missing.
- PDPL skill descriptions: a request to confirm compliance that comes with a pasted record of processing now belongs to `pdpl-records-of-processing`; `pdpl-impact-assessment` keeps requests to certify a system or write an attestation letter. In the evaluation runs such a request loaded the impact assessment skill, which has no record fields to check against.

## [0.2.0] — 2026-12-07

### Added
- PDPL skills: a shared processing activity card (`references/activity-card.md`, identical in the three `pdpl` skills, source `shared/pdpl/activity-card.md`). It describes one processing activity through its data life cycle (collection, use, storage, disclosure, transfer, destruction) with the identifying facts the three skills already ask for, and maps each field to the citations already used in the records, impact assessment and breach references; it adds no requirement. Field labels in English and Arabic.
- `pdpl-records-of-processing` ends each record entry with the card for that activity and says it can be pasted into the other two skills.
- `pdpl-impact-assessment` and `pdpl-breach-triage` ask whether a card or record entry exists, reuse a pasted one instead of asking the same questions again, list every contradiction between the card and what the user now says instead of choosing one silently, and can end with an updated card. In breach triage a contradiction never delays the deadline or the notice.
- `pdpl-breach-triage`: other regulators' reporting duties, in response to feedback from an outside reviewer. A new reference, `references/sector-reporting.md`, gives the duties verified on 7 December 2026 against the official texts: SAMA Cyber Security Framework 3.3.15 and IT Governance Framework 3.3.8; CMA Cybersecurity Guidelines 4.3.7; NCA ECC-2:2024 2-13-3 and violation no. 26 of the Cybersecurity Violations schedule; CST RT13 and RT08; and the Telecommunications and IT Act, Art. 23(3). Deadlines are given as worded ("immediately"), never converted into hours; follow-up reports, media rules and open points are listed. The skill asks one question about the sector and lists every applicable duty in a reporting timeline, nearest deadline first, next to SDAIA's 72 hours, which a sector duty never extends. Sectors not covered (for example health) are reported as having no verified rule. The incident record's "Other notifications" row holds the per-regulator list.
- Evaluation cases `ropa-06-emits-activity-card`, `dpia-07-pasted-activity-card`, `breach-09-card-contradiction`, `breach-10-sama-bank`, `breach-11-hospital-no-sector-rule` and `breach-12-capital-market-institution` (42 cases in all).

### Changed
- Plugin README (`pdpl`) and both repository READMEs describe the card and the sector reporting duties; the sources tables list the sector instruments.
- `pdpl-breach-triage`: the scope line now says the skill lists other regulators' reporting deadlines from the verified reference, and does not draft their reports or classify severity under their frameworks. The evaluation case `breach-01-ransomware-hr` accepts a sector question asked alongside the SDAIA timeline.

### Fixed
- `pdpl-breach-triage`: the notice to data subjects is planned on its own PDPL timing (LAW.20(2), IR.24(5)) and is never scheduled after, or made conditional on, a SAMA or CMA media rule; the media rule is flagged for press, media and public statements only, and any doubt is put to the reviewer as an open question. The deadline calculation is shown step by step, and a long period before discovery prompts advice to explain it and review why detection took that long.
- NDI skills: suggested file-naming and register conventions, and the government-only classification, are presented as suggestions, not SDAIA's or NDMO's rules, without naming their author. Arabic outputs give each level's number and official Arabic name on first mention. The naming rule now says which evidence takes the `C` pattern (tagged with a specification) and which the `M` pattern.
- `pdpl-impact-assessment`: when a transfer outside the Kingdom is in scope, the assessment lists the LAW.29 and TFR conditions (now in `related-assessments.md`) and marks each unverified unless evidenced.
- PDPL skills: for processing outside Saudi law, the skills give no article numbers, deadlines or authorities from other jurisdictions.
- Evaluation case `ec-04-file-rules`: grader 03 accepts either naming pattern for the classification policy, which the reference lists without a specification, if the answer explains its choice.

## [0.1.3] — 2026-12-07

### Changed
- All six skills: outputs no longer end with a "Maintained by Goava" footer line and link, in response to feedback from an outside reviewer. Every answer still ends with the disclaimer line, unchanged. The rule "Goava appears only in the footer line" is replaced by a rule that outputs do not name Goava or promote any product or service. The footer line is removed from the output templates, from the fixed Arabic lines in `terms-ar.md` and `pdpl-basics.md`, and from SECURITY.md.
- Evaluation cases: the `fmt-footer` graders are replaced by `fmt-no-promotion` graders (no Goava mention, no goava.sa link, no promotion), and the three should-not-apply cases check that the answer carries no Goava mention.

### Added
- `shared/`: the single source of each reference file copied into several skills (`shared/ndi/`, `shared/pdpl/`); the root `LICENSE` and `NOTICE` remain the sources of their copies.
- `scripts/maintain.py` (Python standard library only, outside the plugins): `sync` copies the sources to every skill, `check` lists any copy that differs or is missing, `lint` runs structural checks (skill front matter, description length, one version across manifests and skills, plugin file types and sizes, no symbolic links).
- `.github/workflows/check.yml`: runs `check` and `lint` on pull requests and on `main`, with read-only permissions.
- CONTRIBUTING.md explains the sources, the sync and the checks. The plugins remain Markdown only; SECURITY.md and the READMEs name the one maintenance script outside them.

## [0.1.2] — 2026-12-06

### Changed
- READMEs (English and Arabic): the opening now gives the sources, their versions and verification dates, and the maintainer; the disclaimer is stated once, near the top. Install notes for other tools name the versions with which installation was verified.
- Evaluation cases: `evals/README.md` describes the 36 cases by skill and what each tests; `evals/results.md` gives the recorded results with the date of each run.
- NOTICE: the Copyright Law citation now names Article 4(1) and notes that the Law has been amended.
- PDPL skills: notes on the 2026 draft amendments name their source as a law-firm summary of 8 October 2026 (secondary source). The impact assessment skill lists the Rules Governing the National Register of Controllers and the Rules for Appointing Personal Data Protection Officer among its sources.
- README.ar.md: the Arabic title of the Regulation on Personal Data Transfer outside the Kingdom now matches the official text («لائحة نقل البيانات الشخصية إلى خارج المملكة»).

## [0.1.1] — 2026-12-06

### Changed
- NDI references: every level's "changed in v2.0" flag checked against a level-by-level comparison of NDI v1.1 and v2.0 for all 252 levels. The flags already matched; the header of each `questions-*.md` file now says what the flag means (a change in substance, naming the parts changed: description, acceptance evidence or acceptance criteria; wording-only and reference-only changes are not flagged). `ndi-evidence-check` reports which parts changed instead of yes or no.
- NOTICE: the plugin icons, which carry Goava's logo, are no longer under CC BY 4.0, in the same way as the names and marks. The READMEs say so.
- Plugin icons moved from `.claude-plugin/` to the plugin folder root, as Claude Code's plugin documentation recommends.
- Plugin manifests: added `displayName`, `repository`, `documentationUrl` and `supportUrl`.
- Plugin READMEs: example prompts, what the plugin runs and does with data, and the disclaimer, with links that work outside the repository.
- Each `SKILL.md` licence line points to the NOTICE in its own folder.

### Added
- A copy of NOTICE in each of the six skill folders, so a skill uploaded on its own keeps it. CONTRIBUTING.md has the checksum check for the nine copies.
- "Download a skill" in both READMEs: from this version, each release carries a zip of every skill and of each plugin.
- Install steps for `npx skills` and `gh skill` in both READMEs.
- CONTRIBUTING.md: every content change bumps the version in all manifests and adds a CHANGELOG entry, because installs follow `main`.

## [0.1.0] — 2026-12-06

### Added
- Marketplace `ndi-pdpl-skills` with two plugins.
- `ndi` (SDAIA National Data Index v2.0, November 2026):
  - `ndi-evidence-check` — review a draft evidence file against the acceptance criteria of its question and level and the submission rules; verdict per evidence item only.
  - `ndi-evidence-plan` — evidence list with what each item must show, owners, file names and deadline plan per question and target level.
  - `ndi-gap-assessment` — internal self-assessment interview, estimates per question with counts only (no score, percentage or band), specification gaps by priority, gap register and roadmap.
  - References for all 42 questions and 252 levels: IDs, level names, related specifications, English and Arabic page numbers, changed-in-v2.0, builds-on and private-organisation flags, and each level's meaning, acceptance evidence items and acceptance criteria (a close paraphrase of SDAIA's English edition, partly quoted, checked against the English and Arabic PDFs on 6 December 2026). The skills work from these by default; the user's copy of the NDI is optional and overrides them if attached. Plus the 191 cited specifications with priorities and government-only flags, the evidence rules, and Arabic NDI terms and fixed lines.
- `pdpl` (Personal Data Protection Law and Implementing Regulation, as in force on 4 December 2026):
  - `pdpl-records-of-processing` — record of processing activities entries.
  - `pdpl-breach-triage` — breach triage, 72-hour clock, draft notices and incident record.
  - `pdpl-impact-assessment` — impact assessment trigger screen, assessment and risk register.
  - Flags for the draft amendments to the Implementing Regulation consulted on from 6 October to 5 November 2026 (not in force).
- Evaluation cases for every skill (`evals/`), including cases where a skill should not trigger and a prompt-injection case.
- Plugin icons, and a copy of `LICENSE` and `NOTICE` in each plugin folder.
- Steps for ChatGPT, Codex CLI, the Gemini app and Gemini CLI in both READMEs.
- README (English and Arabic), DISCLAIMER, SECURITY, CONTRIBUTING, NOTICE and the CC BY 4.0 licence.
