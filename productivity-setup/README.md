# productivity-setup — technical doc + coding best-practice desktop setup

Research + ready-to-apply config for an efficient coding/technical-writing desktop: tools, file-explorer organization, CLI/terminal stack, and VS Code tuning.

## Contents

| File | What it covers |
|------|----------------|
| `PRODUCTIVITY_SETUP.md` | The main guide. Four sections: docs-as-code workflow, CLI/terminal stack, VS Code efficiency, file-explorer organization. Grounded in cited 2026 sources. |
| `settings.json` | Ready-to-use VS Code `settings.json` (formatting on save, lint, error-lens, perf-friendly). |
| `extensions.json` | Ready-to-use VS Code `extensions.json` (recommended extension IDs). Install with `code --install-extension <id>` or drop in a repo's `.vscode/`. |
| `bashrc-alias-block.txt` | Snippet of CLI aliases + shell init lines (starship, zoxide, fzf, bat/eza/rg/delta) to paste into `~/.bashrc` / `~/.zshrc`. |

## Audience / environment

Written for a developer on **Windows with git-bash** (and notes for WSL2/macOS/Linux where it matters). Sources are 2026-era: docs-as-code SSG comparisons, developer terminal/CLI tooling roundups, VS Code extension guides, and file-organization best practices.

## Key cross-cutting takeaways

- **Docs = code.** Markdown + Git + PRs + CI/CD, stored in the same repo. The QA layer (markdownlint + Vale + link checker) is what separates real docs-as-code from "we put .md in git."
- **Highest ROI per setup hour is the CLI stack**, not the editor: Starship prompt + Atuin history + zoxide/fzf navigation + bat/rg/delta replacements.
- **VS Code: prefer a few well-mastered extensions over many.** Use Profiles to separate contexts; audit the list every 6 months because built-in features keep replacing extensions (linked editing, bracket-pair colorization).
- **File explorer: keep depth to 3–4 levels, use `YYYY-MM-DD`-prefixed names, organize by function not person, archive after 6–12 months.**

## How this was produced

One research pass on 2026-09-04 (web search + extraction). Grounded in: unmarkdown.com (docs-as-code 2026), dev.to VS Code 2026 guide, raxxo.shop + rockstardeveloperuniversity (terminal tools), medium.com cross-platform terminal stack, windowsforum + ourcodeworld (file organization).
