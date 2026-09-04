# PRODUCTIVITY_SETUP.md — Technical-Doc Writing + Coding Desktop Setup (2026)

> Grounded, practical setup for an efficient coding/technical-writing desktop. Sections: (1) technical-doc writing via docs-as-code, (2) CLI/terminal stack, (3) VS Code efficiency, (4) file-explorer organization. Sources cited at the end. Written for Windows + git-bash, with WSL2/macOS/Linux notes where relevant.

---

## 1. Technical doc writing — docs-as-code

**The 2026 default:** write docs like code. Markdown + Git + pull requests + CI/CD, stored in the **same repo** as the code it describes.

### The four layers

| Layer | What it is | Tools |
|-------|-----------|-------|
| **Authoring** | Markdown in a `docs/` dir (or MDX / +frontmatter) | Standard markdown; GitHub-style admonitions `> [!NOTE] / [!WARNING]`; Mermaid for diagrams; KaTeX for math. |
| **Building** | Static site generator converts markdown → site | **Docusaurus** (React, most full-featured, big sites, ~50k stars), **Hugo** (Go, fastest ≈1ms/page, steep Go-template learning curve), **Astro Starlight** (zero-JS default, Pagefind search, perf-focused), **VitePress** (Vue, minimal config), **MkDocs** (Python, simplest). |
| **Deploying** | CI/CD deploys on merge; preview on PR | GitHub Actions / GitLab CI. Free hosting: Vercel, Netlify, Cloudflare Pages with automatic **preview deployments on PRs**. |
| **Distributing** | Last mile to non-devs (they don't read the docs site) | Markdown publishing / Slack / email / Google Docs. Most teams forget this layer. |

**Practical best practices**

- Solo/small team → **one `docs/` directory** in the main repo. Move to a dedicated docs repo only at scale.
- **Only rebuild docs when docs change** — `paths: ['docs/**']` filter in CI so code-only commits skip the docs build.
- **QA layer (the differentiator):** markdownlint (markdown linting) + **Vale** (prose/style linting) + a link checker. Without this you have "we put .md in git," not docs-as-code.
- **Editor:** VS Code + Markdown All-in-One + markdownlint + Code Spell Checker. Turn **off** AI autocomplete for prose — `"github.copilot.enable": { "markdown": false }` — it's almost always wrong in prose.

---

## 2. CLI / terminal stack (highest ROI per hour)

The recurring 2026 "fast terminal" stack and what each replaces:

| Tool | Replaces | Why it's better |
|------|----------|-----------------|
| **Starship** | default prompt | Fast, informative, cross-shell. Skip Oh My Zsh (bloated, loads 200+ files). |
| **Atuin** | shell history (`~/.zsh_history`) | SQLite searchable, full-screen fuzzy search, filter by dir/exit-code, syncable. Biggest "never lose a command" win. |
| **zoxide** | `cd` | Learns your dirs — `z proj` jumps without typing full paths. |
| **fzf** | Ctrl-R / file finding | Fuzzy-search everything. |
| **ripgrep (`rg`)** | `grep` | 10–100x faster, smarter defaults. |
| **bat** | `cat` | Syntax highlighting + line numbers. |
| **eza** | `ls` | Icons, git status, tree view. |
| **git-delta** | `git diff` | Side-by-side, syntax-aware diffs. |
| **lazygit** | git CLI for complex ops | TUI for staging/branching/rebasing. |
| **gh CLI** | Browser GitHub | PRs/issues/actions from terminal. |
| **jq** | manual JSON parsing | JSON Swiss-army-knife. |
| **tmux / Zellij** | single terminal windows | Persistent sessions — SSH drops don't kill your work. |

**5-minute instal (macOS form; adapt to Windows/WSL):**

```bash
brew install starship zoxide fzf ripgrep bat eza git-delta lazygit gh jq tmux
# ~/.zshrc
eval "$(starship init zsh)"
eval "$(zoxide init zsh)"
source <(fzf --zsh)
alias cat="bat"
alias ls="eza"
```

**Windows-specific:** run the CLI stack inside **WSL2 + Ubuntu** for best fidelity, or use git-bash (handles most of the above). Terminal emulator: **Windows Terminal** is a solid baseline; **Warp** (block output + AI, now cross-platform) or **Ghostty** (GPU-rendered) are newer alternatives on macOS/Linux.

---

## 3. VS Code efficiency

### Core extension set (real IDs)

```
esbenp.prettier-vscode          — format on save
dbaeumer.vscode-eslint          — lint
usernamehw.errorlens            — inline error/warning (biggest day-to-day win)
eamodio.gitlens                 — inline blame/history
christian-kohler.path-intellisense — file-path autocomplete
PKief.material-icon-theme       — icons
ms-vscode-remote.remote-ssh     — edit remote files like local
mhutchie.git-graph              — visual history
```

### Extension hygiene (where people lose performance)

1. **Use VS Code Profiles** — a "Frontend" profile, a "Python" profile, a "Writing" profile — instead of one bloated extension list across every context.
2. `Developer: Show Running Extensions` to find CPU hogs. Extensions that inject into **every file type** are the real slowdown.
3. **Sync** with built-in Settings Sync, or commit a `.vscode/extensions.json` with a `recommendations` array per repo (VS Code prompts devs to install them).
4. **Audit every 6 months** — built-in features keep replacing extensions (linked editing killed Auto Rename Tag; bracket-pair colorization killed Bracket Pair Colorizer).

**Philosophy:** master 5 extensions before adding a 6th. The extensions matter less than how well you use the ones you keep.

---

## 4. File explorer / file organization

**The consistent advice across every source:**

- **Keep folder depth to 3–4 levels maximum.** Deep nesting is the #1 failure mode.
- **Organize by function / project, not by person.** `Projects > ClientX > Assets > Drafts / Final`. Don't mix "Tom's files" with project files.
- **Name with an ISO date prefix:** `YYYY-MM-DD_Project_V001.ext`. Leading dates sort chronologically; use `v001/v002` suffixes, never "final_final."
- **Broad top-level buckets:** Work / Projects / Personal / Archive. **Archive after 6–12 months** — get finished projects out of active view.
- **Rely on search + metadata more than deep folders.**

**Windows File Explorer — keyboard muscle memory:**
`Win+E` open · `Ctrl+T` new tab · `Ctrl+W` close tab · `Ctrl+Shift+N` new folder · `F2` rename · `Ctrl+F` jump to search · `Alt+D` address bar · `Shift+Delete` permanent delete.

**Windows caveats:** watch OneDrive "online-only" files (cloud files can silently be unavailable); default Explorer search is slow for code — use `rg` / a power search instead.

---

## Sources

- unmarkdown.com — *Docs-as-Code in 2026: The Complete Guide*; *Build a Docs-as-Code Pipeline with Markdown and AI*
- dev.to — *VS Code Extensions for Productivity in 2026: The Complete Developer Guide* (real extension IDs, settings.json snippets)
- raxxo.shop + rockstardeveloperuniversity — *Best Terminal Tools / Best CLI Tools for Developers in 2026*
- medium.com/vmacwrites — *The Ultimate Terminal Stack in 2026: Cross-Platform (macOS/Linux/Windows)*
- windowsforum.com — *Master Windows 11 File Explorer*; ourcodeworld.com — *How Developers Organize Project Files*
