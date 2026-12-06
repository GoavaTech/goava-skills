# Contributing

Thank you for helping. Corrections from practitioners are the most valuable contribution: a wrong page number, a misread criterion, a rule that changed.

## Before you open a pull request

1. **Open an issue first** for anything larger than a typo, and say which source (document, version, page or article) supports the change.
2. **Stay close to the source.** The NDI reference files (`questions-*.md`) restate each level's meaning, acceptance evidence and acceptance criteria: keep them faithful to SDAIA's text, put SDAIA's exact words in double quotation marks, give the page, and note any anomaly in the source rather than correcting it silently. Elsewhere, from SDAIA's documents copy only identifiers, counts, level names, page numbers, single terms and short quotations with their source. Laws and regulations: cite the article and paraphrase; keep quotations short. SDAIA's material stays SDAIA's (see [NOTICE](NOTICE)).
3. **Cite everything.** Every requirement in a reference file carries its question ID, specification ID or article, and the page.
4. **Markdown only.** No scripts, hooks, servers or instructions to fetch URLs (see [SECURITY.md](SECURITY.md)).
5. **Language.** British English; formal Modern Standard Arabic. Arabic NDI terms come only from SDAIA's Arabic edition, never from your own translation.
6. **No promotion.** No product claims, prices, customer or partner names.

## Keeping copies in step

Each skill must work on its own (for example when uploaded to Claude.ai as a zip), so some reference files are copied into several skills. When you change one, change every copy:

| File | Copies in |
|---|---|
| `references/questions-*.md` (14 files), `index-method.md`, `evidence-rules.md`, `terms-ar.md` | all three `ndi` skills |
| `references/pdpl-basics.md`, `references/pending-draft-2026.md` | all three `pdpl` skills |
| `LICENSE` | the repository root and both plugin folders |
| `NOTICE` | the repository root, both plugin folders and all six skill folders |

To check that the copies match, compare checksums, for example `md5sum plugins/ndi/skills/*/references/questions-dg.md`: every copy must print the same value. For `NOTICE`, run `md5sum NOTICE plugins/*/NOTICE plugins/*/skills/*/NOTICE`: all nine copies must print the same value.

## Versions

Installs follow `main`, so users only see that something changed when the version does. Every pull request that changes content (a skill, a reference file, an evaluation case, NOTICE, LICENSE or a README):

- bumps `version` in the three manifests: `.claude-plugin/marketplace.json` (three times: `metadata.version` and each plugin entry) and both `plugins/*/.claude-plugin/plugin.json` files, plus `metadata.version` in each `SKILL.md`;
- adds a CHANGELOG.md entry for the new version;
- updates the README lines that name the current version (English and Arabic) and the current release in SECURITY.md.

Use a patch version (0.1.x) for corrections and packaging, a minor version for new skills or new source editions.

## When a source changes

- Update the reference files, the `sources` and `last_verified` metadata of each affected skill, the README's sources table and CHANGELOG.md.
- Add or update evaluation cases in `evals/` that would catch the old answer.

## Licence of contributions

By contributing you agree that your contribution is licensed under CC BY 4.0, as described in [LICENSE](LICENSE) and [NOTICE](NOTICE). Code contributions are not accepted (see [SECURITY.md](SECURITY.md)).
