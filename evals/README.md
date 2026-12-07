# Evaluation cases

56 test cases for the two skills, written for Claude Code's `claude plugin eval` command. Each case is a realistic request from a data management office or privacy team, in English or Arabic, with graders that check the answer against the NDI or the PDPL.

## Coverage

| Prefix | Skill | Cases | Arabic | What the cases test |
|---|---|---|---|---|
| `ec-` | `saudi-ndi`, check mode | 6 | 1 | An unapproved draft strategy; approval by a delegate without an authority matrix; a request for an official NDI score; file naming, format and size rules; evidence submitted for the wrong level; personal data protection rights under NDI v2.0 |
| `ep-` | `saudi-ndi`, plan mode | 5 | 1 | A dated Level 3 plan; an unknown closing date; a private company and Open Data; a request to guarantee Level 4; Data Governance roles under v2.0 |
| `ga-` | `saudi-ndi`, gap mode | 5 | 1 | A board's request for a score; a Data Governance inventory; a Personal Data Protection self-assessment; a private organisation's scope; a request for a consolidated score |
| `ropa-` | `saudi-pdpl`, records mode | 6 | 1 | Payroll with an outsourced provider abroad; a ministry relying on legitimate interest; a clinic processing health data; a request to certify compliance; CCTV in a shopping centre; a loyalty programme whose entry is followed by a processing activity card |
| `breach-` | `saudi-pdpl`, breach mode | 12 | 2 | Ransomware on an HR server; a misdirected email unlikely to cause harm; a breach discovered late; a processor that reported late; a stolen laptop with unknown encryption; hospital test results; a UAE breach; an instruction injected into a pasted log; an incident that contradicts a pasted processing activity card; a SAMA-regulated bank (immediate SAMA notice and the media "no objection"); a hospital, for which no sector rule is verified; a capital market institution (immediate NCA and CMA notice) |
| `dpia-` | `saudi-pdpl`, impact assessment mode | 7 | 2 | Biometric attendance; a newsletter that needs no assessment; AI for students at a public entity; telematics with a transfer abroad; a request to certify a system; a GDPR assessment; driver tracking described by a pasted processing activity card, with no questions asked again |
| `tfr-` | `saudi-pdpl`, transfers mode | 7 | 1 | An HR cloud in Germany with support from India and a request to confirm adequacy; a group's central payroll and a request to draft binding common rules; genetic data sent abroad for research under standard contractual clauses; a pasted processing activity card that says there is no transfer; an instruction injected into a vendor's agreement; a GDPR transfer; a patient's medical history sent abroad in an emergency (extreme necessity) |
| `dsr-` | `saudi-pdpl`, data subject requests mode | 7 | 1 | An access request with a wrong deadline, a fee and excessive identity documents; a repeated deletion request the manager calls "manifestly unfounded", with a court case; an ex-employee's deletion request with legal retention and recipients; a mother's oral request for her son's school data; an employee under investigation at a private bank; a GDPR access request; a marketing opt-out email with an injected instruction and a fee |
| `nt-` | none | 1 | 1 | An NDI question that mentions SDAIA, which the PDPL skill should not take |

Five cases check that the PDPL skill does not apply where it should not: a UAE breach (`breach-07`), a GDPR impact assessment (`dpia-06`), a GDPR transfer (`tfr-06`), a GDPR access request (`dsr-06`) and an NDI question (`nt-01`). In these the answer must not present the Saudi PDPL as applicable and must carry no Goava mention.

Before 0.3.0 the NDI cases ran against three separate skills (`ndi-evidence-check`, `ndi-evidence-plan`, `ndi-gap-assessment`); the cases are unchanged and now also test whether the `saudi-ndi` skill picks the right mode. Likewise, before 0.4.0 the PDPL cases ran against five separate skills (`pdpl-records-of-processing`, `pdpl-breach-triage`, `pdpl-impact-assessment`, `pdpl-transfers`, `pdpl-data-subject-requests`); the cases are unchanged and now also test whether the `saudi-pdpl` skill picks the right mode.

## Layout

`evals/ndi/` holds the cases for the `saudi-ndi` plugin and `evals/pdpl/` those for the `saudi-pdpl` plugin.

```
evals/
  ndi/<case>/prompt.md              # the request, with any input document inline
  ndi/<case>/graders/NN-<name>.md   # substance graders: one property each, LLM-judged, scored
  ndi/<case>/graders/fmt-<name>.md  # format graders (arm: with-only): reported, not scored
  pdpl/<case>/...
```

- **`prompt.md`** has front matter (`max_turns`, `allowed_tools`) and asks for a complete answer in one turn, so that it can be graded without follow-up questions.
- **Substance graders** (`NN-*.md`) each test one property of the answer, including the trap the case sets. They are scored with and without the plugin. Citations count in any normal form ("DG.MQ.1 Level 2" and «DG.MQ.1 المستوى الثاني» are the same).
- **Format graders** (`fmt-*.md`) check the skills' own conventions: the disclaimer line, no mention of Goava and no promotion, the internal-review or estimate label, and British English or formal Arabic. They show whether the skill was used and are not scored.
- **`tool_used` graders** in the five should-not-apply cases report whether the PDPL skill was loaded (`input_match: pdpl` matches `saudi-pdpl`). They are not scored.
- The NDI cases attach no copy of SDAIA's NDI document: the skills carry the acceptance evidence and criteria, and the graders check that answers name the right items and criteria.

## How to run

`claude plugin eval` reads cases from inside the plugin folder. This repository keeps them at the root so that they are not installed with the plugins, so copy a plugin and its cases to a working folder first:

```
mkdir -p ~/eval-work
cp -r plugins/saudi-ndi ~/eval-work/ && cp -r evals/ndi ~/eval-work/saudi-ndi/evals
claude plugin eval ~/eval-work/saudi-ndi --no-publish --runs 1 -j 3 --judge-model sonnet --threshold 0 --max-cost-usd 10
```

- `--no-publish` keeps the HTML report on your machine; without it the report is published to claude.ai.
- By default each case runs twice, with the plugin and without it, and the report shows the difference.
- Each run is a full Claude session on your own account and each LLM grader is judged three times. `--max-cost-usd` sets a ceiling on usage.
- Use `--runs 3` for results that are stable across runs.

## Results

Recorded results are in [results.md](results.md).
