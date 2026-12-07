# Contributing

Thank you for helping. Corrections from practitioners are the most valuable contribution: a wrong page number, a misread criterion, a rule that changed.

## Before you open a pull request

1. **Open an issue first** for anything larger than a typo, and say which source (document, version, page or article) supports the change.
2. **Stay close to the source.** The NDI reference files (`questions-*.md`) restate each level's meaning, acceptance evidence and acceptance criteria: keep them faithful to SDAIA's text, put SDAIA's exact words in double quotation marks, give the page, and note any anomaly in the source rather than correcting it silently. Elsewhere, from SDAIA's documents copy only identifiers, counts, level names, page numbers, single terms and short quotations with their source. Laws and regulations: cite the article and paraphrase; keep quotations short. SDAIA's material stays SDAIA's (see [NOTICE](NOTICE)).
3. **Cite everything.** Every requirement in a reference file carries its question ID, specification ID or article, and the page.
4. **Markdown only in the plugins.** Nothing under `plugins/` may contain scripts, hooks, servers or instructions to fetch URLs (see [SECURITY.md](SECURITY.md)). The one maintenance script, `scripts/maintain.py`, stays outside the plugins.
5. **Language.** British English; formal Modern Standard Arabic. Arabic NDI terms come only from SDAIA's Arabic edition, never from your own translation.
6. **No promotion.** No product claims, prices, customer or partner names.

## Keeping copies in step

Each skill must work on its own (for example when uploaded to Claude.ai as a zip), so some files are copied into several skills. Each copied file has one source. **Edit the source, never a copy**, then run the sync:

| Source (edit this) | Copied to |
|---|---|
| `shared/pdpl/<file>` (`pdpl-basics.md`, `pending-draft-2026.md`, `activity-card.md`) | `references/<file>` in all three `saudi-pdpl` skills |
| `LICENSE` (repository root) | both plugin folders |
| `NOTICE` (repository root) | both plugin folders and all four skill folders |

```
python3 scripts/maintain.py sync    # copy every source to its destinations
python3 scripts/maintain.py check   # list any copy that differs or is missing
python3 scripts/maintain.py list    # show the full mapping
```

The mapping is written out at the top of `scripts/maintain.py`. A new file placed in `shared/pdpl/` is copied to all three skills of the `saudi-pdpl` plugin; mention it in the skills' reference lists. The `saudi-ndi` plugin has one skill, also named `saudi-ndi`, so its reference files (the 14 `questions-*.md` files, `index-method.md`, `evidence-rules.md`, `terms-ar.md` and the mode files) have no copies: edit them in `plugins/saudi-ndi/skills/saudi-ndi/references/`. The script needs only Python 3 and its standard library.

On every pull request and push to `main`, GitHub Actions (`.github/workflows/check.yml`) runs `check` and `lint`. `lint` checks that each `SKILL.md` has front matter whose `name` equals its folder and whose `description` is at most 1,024 bytes; that the manifests parse and every version (manifests and `SKILL.md` metadata) is the same; that each plugin's name equals its folder and its marketplace entry, and its icon exists; that no text file in a plugin names an image file (the plugin directory refuses such a plugin; only `plugin.json` points to the icon); that `plugins/` holds only Markdown, JSON and images, no text file of 256 KiB or more, at most 512 files and less than 500 KiB (512,000 bytes) of text per plugin (Anthropic's plugin directory accepts more only from Verified organisations); and that the repository has no symbolic links. Run both before you open a pull request.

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

By contributing you agree that your contribution is licensed under CC BY 4.0, as described in [LICENSE](LICENSE) and [NOTICE](NOTICE). Code contributions are not accepted (see [SECURITY.md](SECURITY.md)), apart from fixes to `scripts/maintain.py` and the check workflow.
