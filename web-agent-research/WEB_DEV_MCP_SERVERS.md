# Web Dev MCP Servers — Curated Index

MCP (Model Context Protocol) servers useful for **building, testing, and debugging websites and web apps**. Every entry was verified against its primary source (GitHub repo, official docs, or first-party site) during September 2026; blog roundups were used only as discovery pointers, never as the source of truth.

## Method

- Primary sources only: GitHub `README`s, official docs, npm pages, and first-party product docs.
- Each entry lists: one-line description, **Source** URL, **Transport** (stdio / HTTP / SSE), and a **Significance** line for web development.
- Deployment notes flag **widely deployed vs niche**, and call out any security concerns stated in the server's own README or docs.
- Star counts are approximate and were captured at time of research (September 2026).

---

## 1. Browser Automation & Testing

### Playwright MCP (Microsoft)
Drive any Chromium/Firefox/WebKit browser through structured accessibility snapshots rather than screenshots — click, type, navigate, screenshot, and assert on pages.
- **Source:** https://github.com/microsoft/playwright-mcp
- **Transport:** stdio (`npx @playwright/mcp@latest`) and standalone HTTP (`npx @playwright/mcp@latest --port 8931` → `http://localhost:8931/mcp`)
- **Significance:** The de-facto standard for LLM-driven browser automation; powers most "agent opens the browser" workflows and is the reference others (e.g. BrowserMCP) were forked from. **Widely deployed** — first-party Microsoft, actively maintained.

### Chrome DevTools MCP (Google)
Gives a coding agent full control of a live Chrome instance — network request inspection, console messages with source-mapped stack traces, screenshots, and Chrome DevTools performance traces (field data pulled from Google's CrUX API).
- **Source:** https://github.com/ChromeDevTools/chrome-devtools-mcp
- **Transport:** stdio (`npx chrome-devtools-mcp@latest`) and HTTP
- **Significance:** The strongest option for **performance and debugging** of real Chrome — not just automation. ~50k stars. README carries an explicit security disclaimer: it exposes the full browser/DevTools surface to the MCP client, so don't point it at a browser containing sensitive data. **Widely deployed**, first-party Google (Apache-2.0).

### Browser Use
Python library + MCP server that lets an AI agent operate a browser like a human — open pages, click, type, fill forms, extract structured data — against any LLM.
- **Source:** https://github.com/browser-use/browser-use
- **Transport:** stdio (MCP server) plus a Python API and hosted cloud; installs a CLI/skill for Claude Code, Codex, Cursor, Hermes
- **Significance:** ~112k stars — the largest browser-automation agent project. Useful for end-to-end web task automation and scraping-as-agent rather than raw page control. MIT.

### BrowserMCP
MCP server + Chrome extension that drives your **existing, logged-in** Chrome profile locally — so it inherits your sessions and avoids basic bot detection by using your real browser fingerprint.
- **Source:** https://github.com/browsermcp/mcp
- **Transport:** WebSocket (local server ↔ Chrome extension); NOT stdio/HTTP
- **Significance:** Best when you need authenticated sessions and CAPTCHA avoidance without re-logging in. README notes it "cannot yet be built on its own" (depends on monorepo packages). ~7k stars. Security note: operations run locally and stay on-device, but they act on your real profile, so a misbehaving agent has your actual accounts. Adapted from Playwright MCP.

---

## 2. Design-to-Code

### Figma MCP Server (official)
Connect your agent to Figma for design context, code generation from selected frames, writing directly to the Figma canvas, Code Connect component mapping, and FigJam/Make resource retrieval.
- **Source:** https://developers.figma.com/docs/figma-mcp-server/ (guide: https://help.figma.com/hc/en-us/articles/32132100833559-Guide-to-the-Figma-MCP-server)
- **Transport:** remote HTTP (`https://mcp.figma.com/mcp`) — preferred — plus a desktop server run from the Figma app
- **Significance:** The first-party design-to-code bridge. "Write to canvas" and code-from-frame are remote-server-only. Desktop server requires a Dev/Full seat. **Widely deployed**, first-party Figma.

### Framelink Figma MCP (Figma Context MCP)
Community server that feeds simplified Figma layout/styling data (via the Figma API) to coding agents so they can implement designs in one shot.
- **Source:** https://github.com/GLips/Figma-Context-MCP
- **Transport:** stdio (`npx -y figma-developer-mcp --figma-api-key=KEY --stdio`)
- **Significance:** The most popular third-party Figma→code MCP (~16k stars) and a common alternative when you don't want/need the official server. Requires a personal Figma access token (put in env, not chat).

### Builder.io MCP
Connects your agent to your Builder design system: component docs, tokens, Figma-to-code via `vcp://` quick-copy IDs, and direct UI implementation using your design system.
- **Source:** https://www.builder.io/c/docs/builder-mcp
- **Transport:** stdio (`npx @builder.io/dev-tools@latest mcp`)
- **Significance:** Design-system-grounded code generation (not raw screenshot translation). Requires a Builder account and Node 20+.

### shadcn MCP (official)
Lets an agent browse, search, and install components/blocks from shadcn registries directly into your project using natural language.
- **Source:** https://ui.shadcn.com/docs/mcp
- **Transport:** stdio (configured per-project; reads `components.json` registries)
- **Significance:** The sanctioned way to drive shadcn/ui (React, plus Vue/Svelte/RN via community servers) from an agent. Supports private/third-party registries.

### 21st MCP (formerly Magic MCP)
Search 10,000+ React/Tailwind components, generate new UI with AI, and publish your own — from inside Cursor / Claude Code / Windsurf.
- **Source:** https://github.com/21st-dev/magic-mcp
- **Transport:** HTTP (`https://21st.dev/api/mcp`, `x-api-key` header); legacy stdio proxy `@21st-dev/magic` still works
- **Significance:** "v0 in your editor" for Tailwind/React UI generation. ~5.7k stars. Note: old Magic API keys were reset — generate a fresh key at 21st.dev/mcp.

---

## 3. Deployment & Hosting

### Vercel MCP (official)
Read Vercel projects, teams, deployments, build logs, runtime logs/errors, and web analytics, and deploy code — no Git repo required.
- **Source:** https://vercel.com/docs/mcp (endpoint `https://mcp.vercel.com`)
- **Transport:** remote HTTP, OAuth-gated (hosted; no local install / no token env var)
- **Significance:** First-party Vercel control for agents. Historically read-only; a `deploy_to_vercel` tool that ships files to a new/existing project shipped in mid-2026, but env-var/domain/rollback mutation is still absent — verify current tool list before relying on it. **Widely deployed** but newer.

### Netlify MCP (official)
Create, build, deploy, and manage Netlify projects via the Netlify API/CLI — including access controls, env vars/secrets, form submissions, and extensions.
- **Source:** https://github.com/netlify/netlify-mcp
- **Transport:** stdio (`npx -y @netlify/mcp`)
- **Significance:** First-party Netlify deployment + config management. Requires Node 22+ and a Netlify account. Smaller adoption (~60 stars) but official.

### Cloudflare MCP Server (official)
A suite of remote MCP servers for Cloudflare: Workers/KV/R2/D1/Queues (Workers Bindings), Browser Rendering, and Cloudflare One CASB.
- **Source:** https://github.com/cloudflare/mcp-server-cloudflare
- **Transport:** remote HTTP (e.g. `https://bindings.mcp.cloudflare.com/mcp`), OAuth/API-token scoped
- **Significance:** Build and deploy Workers/edge apps, and render pages server-side for scraping/screenshotting. ~4k stars, first-party Cloudflare (Apache-2.0).

### GitHub MCP Server (official)
Issue/PR automation, repo/code search, Actions workflow control, security tooling (code scanning, secret scanning), and more — the CI/CD + repo side of web dev.
- **Source:** https://github.com/github/github-mcp-server
- **Transport:** remote HTTP (`https://api.githubcopilot.com/mcp`) and Docker; auth via PAT or OAuth
- **Significance:** Glues coding agents to GitHub for code review, bug triage, and deployment pipelines. ~33k stars. Scoped by toolset (`issues`, `pull_requests`, `actions`, `code_security`, …) — enable only what you need to limit blast radius.

---

## 4. Validation, Accessibility & Performance

### Axe MCP Server (Deque)
Official accessibility-testing server: `analyze` scans web pages with axe, `remediate` returns AI-powered code-level fixes for violations.
- **Source:** https://github.com/dequelabs/axe-mcp-server-public
- **Transport:** stdio; requires an Axe DevTools subscription + API key
- **Significance:** The first-party a11y tool — WCAG automated testing plus remediation guidance inside your IDE. **Widely deployed** among accessibility-focused teams. Requires paid subscription (free/community self-hosted alternatives exist but are less authoritative).

### Lighthouse MCP Server (community)
Runs Google Lighthouse audits — performance score, Core Web Vitals, accessibility, SEO, best-practices, security — and returns optimization recommendations.
- **Source:** https://github.com/danielsogl/lighthouse-mcp-server
- **Transport:** stdio
- **Significance:** Brings Lighthouse's lab metrics into agent workflows. Community-maintained (unofficial) — treat as a convenience wrapper over Lighthouse, not a Google product.

### Storybook MCP (official)
Exposes UI component knowledge and development workflows — `@storybook/mcp` serves component info, `@storybook/addon-mcp` runs an MCP server inside your Storybook dev server.
- **Source:** https://github.com/storybookjs/addon-mcp
- **Transport:** stdio / runs within Storybook dev server; plugins for Claude Code and Codex
- **Significance:** Ties agents to your actual component library and stories for component-level building/testing. Early-stage (~270 stars) but first-party (MIT). Requires Node 24+.

---

## 5. Debugging & Monitoring

### Sentry MCP (official)
Search issues, pull full error context (stack traces, breadcrumbs, replay), run Seer root-cause/autofix, and resolve issues — designed for human-in-the-loop debugging.
- **Source:** https://github.com/getsentry/sentry-mcp
- **Transport:** stdio and remote (Sentry-hosted)
- **Significance:** Brings production errors/traces into the agent's debugging loop. Installable as a Claude Code plugin that auto-delegates a `sentry-mcp` subagent. **Widely deployed**, first-party Sentry.

---

## 6. Search, Content & Screenshots

### Firecrawl MCP (official)
Scrape any URL to clean markdown, search the web, crawl sites, extract structured JSON, and run deep research — plus a developer-index search over GitHub issues/PRs/READMEs/docs.
- **Source:** https://github.com/firecrawl/firecrawl-mcp-server
- **Transport:** stdio (`npx -y firecrawl-mcp`) and hosted HTTP (`https://mcp.firecrawl.dev/v2/mcp`; OAuth/API-key)
- **Significance:** The standard way to give agents clean web content and live-page interaction. Hosted keyless tier works rate-limited; self-host via `FIRECRAWL_API_URL`. Never put the API key in the server URL or chat.

### Exa MCP (official)
Web search, code search, full-page fetching to clean markdown, and multi-step research via Exa Agent.
- **Source:** https://github.com/exa-labs/exa-mcp-server
- **Transport:** hosted HTTP (`https://mcp.exa.ai/mcp`, anonymous rate-limited or OAuth/API key)
- **Significance:** Search-and-fetch for agents; useful for grounding web-dev answers in real docs/code. First-party Exa (npm `exa-mcp-server`, ~25k weekly downloads).

### ScreenshotOne MCP (official)
Render website screenshots (full-page, viewport, device emulation) and query API quota — for visual verification and regression checks.
- **Source:** https://github.com/screenshotone/mcp
- **Transport:** stdio (`npx --yes @screenshotone/mcp`, `SCREENSHOTONE_API_KEY` env) plus a hosted MCP server
- **Significance:** Niche but handy for visual testing/QA and archiving renders. Requires a ScreenshotOne API key. ~36 stars — small, single-vendor.

---

## Quick notes

- **Transport mix:** browser/design/deploy servers lean stdio for local agent workflows; hosted platforms (Vercel, Cloudflare, GitHub, Exa, Firecrawl, Figma remote) lean remote HTTP with OAuth.
- **Security posture:** local stdio browser servers (Playwright, Chrome DevTools MCP) act on a real browser — isolate them from sensitive profiles. Extension-based servers (BrowserMCP) use your real logged-in session. Hosted servers expose account-level actions (deploy, secrets, issues) — enable minimal tool scopes.
- **Authority ranking (most → least authoritative):** first-party official servers (Playwright, Chrome DevTools MCP, Figma, GitHub, Cloudflare, Vercel, Netlify, Sentry, Axe, Storybook, Firecrawl, Exa) > popular community servers (Browser Use, Framelink, 21st, shadcn) > niche/community wrappers (Lighthouse MCP, ScreenshotOne).
