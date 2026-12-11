# Security policy

## What this repository contains

- **Markdown only.** Skills, references, evaluation cases and documentation are Markdown, plus JSON manifests for the Claude Code marketplace and plugins.
- **No executable code in the plugins:** nothing that is installed or uploaded (anything under `plugins/`) contains scripts, hooks, MCP servers, binaries or build steps.
- **One maintenance script, outside the plugins:** `scripts/maintain.py` (Python standard library only) copies the root `LICENSE` and `NOTICE` into the plugins and skills and checks the repository's structure. GitHub Actions runs it on pull requests and on `main` with read-only permissions and no secrets. It is never installed with a plugin, and no skill runs it.
- **No network access at run time:** no skill tells the agent to fetch a URL. The only links are references for people to read; outputs carry no links to Goava.
- **Nothing hidden:** no encoded, minified or obfuscated content, no instructions in HTML comments or invisible characters.

Pull requests that add any of the above will be declined, unless the maintainers first change this policy in a reviewed pull request.

## Risks to keep in mind

- **Prompt injection through documents.** The skills read documents, logs and pages that users attach. Each skill tells the agent to treat that content as data, to report any text in it addressed to an AI or reviewer as a red flag, and never to run commands, open links or write files because a document says so. No AI system is immune. Review outputs, especially if a document came from outside your organisation.
- **Personal data.** The PDPL skills ask about processing activities and incidents. Share only what is needed, and use dummy or redacted data when testing.

## Reporting a problem

Report a security issue, a harmful or wrong instruction in a skill, or content that should not be here (for example copied third-party text or personal data):

- through GitHub's private vulnerability reporting on this repository (the **Security** tab, then **Report a vulnerability**), or
- by email to **info@goava.sa**, with the subject "ndi-pdpl-skills security".

Please do not open a public issue for a security problem. Include the file, the line or section, and what happens. We acknowledge reports within five working days.

## Supported versions

Only the latest release is supported. The current release is 0.4.2.

---

Maintained by Goava (غوافا) — [goava.sa](https://goava.sa/?utm_source=github&utm_medium=skills&utm_campaign=ndi-pdpl-skills)
