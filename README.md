# ai-scrape-research

Workspace for AI-driven web scraping and research — using AI to scrape, collect, and distill resources (GitHub repos, game-team source material, methodologies) into structured, reusable outputs.

## Contents

- `github-research/` — GitHub Search API research (>1000★ repos for spec-driven dev, TDD, autonomous/multi-agent, self-learning agents).
  - `AGENTS_REPO.md` — curated repo index with link + description + significance per repo.
  - `fetch.py` — the search-API scraper (8 queries, dedup, JSON output).
  - `results.json` — consolidated, deduped data.
  - `raw/` — per-query raw JSON (q1–q8).
  - `digests/` — per-run cron digests.
- `game-team-distillation/` — research on distilling game teams (Rockstar, miHoYo, Tencent, plus a broad 3A / Chinese / indie sweep) into AI "advisor skills".
  - `digests/` — per-run digests grouped by distillation-method vs per-team source material.
- `zhihu-research/` — 知乎游戏开发干货文章检索 (2020–2026, 渲染/AI 优先, Top 100).
  - `ZHIHU_GAME_DEV_TOP100.md` — curated index (96 篇, grouped by 渲染/AI/引擎/性能/学习路线).
  - `top100.json` — selected structured data (title/url/votes/year/tag).
  - `results.json` — full 231-candidate extraction (dates + 赞同数).
  - `README.md` — method (search-engine enumeration + full-text extraction, since Zhihu's own API is login-walled).
- `compound-dev-loop/` — research on the **compound method** where one AI agent runs 7×24 doing TDD + SDD + score/benchmark-optimization *at the same time* (one loop, not three jobs). Curated (~40 repos + Kitchen Loop & Darwin Gödel Machine papers), GitHub API-verified.
  - `COMPOUND_DEV_LOOP.md` — curated index: 3 axes (SDD/tests/score-oracle) + the compound loops that fuse all three + an honest-metric scoring methodology + a wiring recipe.
  - `fetch.py` / `fetch_c.py` / `verify.py` — live GitHub search + primary-source verification scripts, plus their raw JSON (`results.json`, `results_c.json`, `verify.json`).
- `productivity-setup/` — technical-doc writing + coding desktop setup (tools, CLI/terminal stack, VS Code tuning, file-explorer organization). Grounded in 2026 sources.
  - `PRODUCTIVITY_SETUP.md` — the main guide: docs-as-code workflow, CLI stack, VS Code efficiency, file organization.
  - `settings.json` / `extensions.json` / `bashrc-alias-block.txt` — ready-to-apply configs.
- `web-agent-research/` — AI agent website-building ecosystem (skills + MCP servers + builders), primary-source cited.
  - `WEBSITE_BUILDING_SKILLS.md` — 24 SKILL.md skills for frontend/web dev (design, React/Next.js, component libs, testing, deploy).
  - `WEB_DEV_MCP_SERVERS.md` — 20 MCP servers for building/testing/debugging sites (browser, design-to-code, deploy, a11y/perf, search).
  - `AGENTIC_WEBSITE_BUILDERS.md` — 13 end-to-end AI website builders (Replit Agent, Lovable, Bolt.new, v0, Framer, Cursor, Devin, …).
  - `README.md` — index + method + cross-cutting findings.
- `unreal-agent-research/` — [UE5 / UE6 agent workflows](unreal-agent-research/README.md): editor connection, tooling counts, Blueprint/Verse verification, and the evidence needed before claiming UE6 compatibility.
- `ue-agent-research/` — Unreal Engine 5.6 agent usage methods (Editor AI Copilots, MCP servers, .uasset binary bridge, Learning Agents RL/IL, StateTree + MassEntity).
  - `UE56_AGENT_ECOSYSTEM.md` — Full technical analysis and architecture guide.
  - `README.md` — Overview and document map.

## Purpose

Two recurring research tracks, both driven by AI web-scraping agents:

1. Discover high-value agent/repo tooling (spec-driven dev, TDD, autonomous + multi-agent, self-learning).
2. Collect the source material needed to distill game teams/personas into advisor skills.

## How to re-run the scrapers

```bash
cd github-research && python3 fetch.py          # re-run the GitHub search queries -> results.json
```

The digests were produced by Hermes cron jobs (now paused); see each folder's `digests/` for the collected output.
