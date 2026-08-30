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

## Purpose

Two recurring research tracks, both driven by AI web-scraping agents:

1. Discover high-value agent/repo tooling (spec-driven dev, TDD, autonomous + multi-agent, self-learning).
2. Collect the source material needed to distill game teams/personas into advisor skills.

## How to re-run the scrapers

```bash
cd github-research && python3 fetch.py          # re-run the GitHub search queries -> results.json
```

The digests were produced by Hermes cron jobs (now paused); see each folder's `digests/` for the collected output.
