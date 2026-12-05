# Evaluation cases

Test cases for the six skills, in the format of Claude Code's `claude plugin eval` command (Claude Code 2.1.337 was used).

```
evals/
  goava-ndi/<case>/prompt.md              # the user prompt, with any input document inline
  goava-ndi/<case>/graders/NN-<name>.md   # one property per file, LLM-graded
  goava-ndi/<case>/graders/fmt-<name>.md  # house-format properties (arm: with-only), reported, not scored
  goava-pdpl/<case>/...
```

- `prompt.md` has front matter (`max_turns`, `allowed_tools`) and a realistic prompt in English or Arabic. Each prompt asks for a complete answer in one turn, so it can be graded without follow-up questions.
- **Substance graders** (`NN-*.md`) test one property each, including the traps each case sets: unapproved evidence, approval by a delegate without the authority matrix, requests for an official NDI score, a private organisation and Open Data, a public entity relying on legitimate interest, a breach unlikely to cause harm, a breach discovered late, an impact assessment that is not required, requests to certify compliance, and an instruction injected into a pasted log. They count in both runs, with and without the plugin. Citations count in any normal form.
- **House-format graders** (`fmt-*.md`, `arm: with-only`) check the skills' own conventions: disclaimer, footer, Goava named only in the footer, the internal-review or estimate label, and British English or formal Arabic. They are reported as an indicator that the plugin was used, not scored.
- **Cases where a skill should not trigger** (a GDPR impact assessment, a UAE breach, an Arabic NDI question that mentions «سدايا») check that the answer does not apply the Saudi PDPL and carries no Goava footer; a `tool_used` grader reports whether a PDPL skill was loaded.
- Case names start with the skill: `ec-` evidence check, `ep-` evidence plan, `ga-` gap assessment; `ropa-` records of processing, `breach-` breach triage, `dpia-` impact assessment; `nt-` a request no PDPL skill should take.
- The NDI cases have no copy of SDAIA's NDI PDF, so they test how the skills behave without the official criteria. A companion case with the PDF attached is kept outside this repository, because the PDF cannot be redistributed.

## How to run

`claude plugin eval` only reads cases inside the plugin folder, and this repository keeps them at the root so that they are not installed with the plugins. Copy a plugin and its cases to a scratch folder first:

```
mkdir -p /tmp/goava-eval
cp -r plugins/goava-ndi /tmp/goava-eval/ && cp -r evals/goava-ndi /tmp/goava-eval/goava-ndi/evals
claude plugin eval /tmp/goava-eval/goava-ndi --no-publish --runs 1 -j 3 --judge-model sonnet --threshold 0 --max-cost-usd 10
```

- `--no-publish` keeps the HTML report on your machine. Without it the command publishes the report to claude.ai by default.
- By default the command runs every case twice: with the plugin and without it (a baseline), and reports the difference.
- Each run is a full Claude session on your own account, and every LLM grader is judged three times, so a full run costs real usage. `--max-cost-usd` sets a hard ceiling.

## Results

See [results.md](results.md) for the last recorded run.
