# web-agent-research — AI Agent Website Building: Skills, MCP Servers & Builders

Research on the ecosystem for building websites with AI agents: what agent **skills** to install, which **MCP servers** to wire up, and which **agentic website builders** exist end-to-end.

## Contents

| File | What it covers | Count |
|------|----------------|-------|
| `WEBSITE_BUILDING_SKILLS.md` | `SKILL.md`-format agent skills for frontend/web dev (design, React/Next.js, component libraries, testing, deploy) | 24 skills |
| `WEB_DEV_MCP_SERVERS.md` | MCP servers for building/testing/debugging websites (browser automation, design-to-code, deploy, a11y/perf, search/screenshots) | 20 servers |
| `AGENTIC_WEBSITE_BUILDERS.md` | End-to-end AI website builders (Replit Agent, Lovable, Bolt.new, v0, Framer, Cursor, Devin, …) | 13 tools |

## Method

All three indexes follow the same provenance discipline:

1. **Primary sources only** — every entry is verified against the owning GitHub repo / official docs / first-party site. Blog roundups and directories (`agenticskills.io`, awesome-lists) were used only as *pointers* to locate candidates, never as the source of truth.
2. **Cited per entry** — each entry carries its source URL plus author/platform, install command (for skills), transport (for MCP), or maker/pricing/stack (for builders).
3. **Significance line** — each entry states *why it matters*, not just what it is.
4. **Security flags** — MCP servers note transport and any security caveats (browser-profile exposure, tool-scope minimization, API-key handling); builders note category churn and sunsets.

## Key cross-cutting findings

- **The SKILL.md open standard is consolidating.** First-party skills now exist from Anthropic, Vercel Labs, shadcn, Svelte, Angular, and Addy Osmani — and Next.js has gone further, folding `next-best-practices` *into the framework itself* (bundled docs + auto-generated `AGENTS.md`/`CLAUDE.md` in 16.3+). The trend: skill knowledge migrating into the toolchain.
- **De-facto MCP standards are emerging.** Playwright MCP and Chrome DevTools MCP dominate browser automation/debugging; Figma (first-party) + Framelink lead design-to-code; Vercel/Cloudflare/GitHub/Netlify are the official deploy/CI layer. First-party servers are the authoritative tier, and ~73% of public MCP servers fail basic security checks — audit before installing.
- **Website builders split by who owns the output.** Full-stack-with-deploy (Lovable, Bolt.new, v0, Replit) vs design-first (Framer, Durable) vs code-first (Cursor, Devin). Softgen is the notable anti-lock-in full-stack option (you keep repo + Supabase + Vercel). Firebase Studio is sunsetting March 22 2027.

## How this was produced

Three parallel Hermes background research agents (one per file), each fetching primary sources directly and cross-checking directory pointers via the GitHub API / official docs. Produced 2026-09-01.
