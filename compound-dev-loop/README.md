# compound-dev-loop — TDD × SDD × Score-Optimization, fused into one 7×24 autonomous agent

Research on the **compound method** a single AI agent can run 7×24 to do **Test-Driven Development, Spec-Driven Development, and score/benchmark optimization** at the same time — as one loop, not three jobs.

## Contents

| File | What it covers | Count |
|------|----------------|-------|
| `COMPOUND_DEV_LOOP.md` | Curated index: 3 axes (SDD / TDD / score-oracle) + the actual compound loops that fuse all three + the honest-metric scoring methodology + a wiring recipe | ~40 repos + 2 papers |
| `fetch.py` | GitHub Search API sweeper (10 queries tri-axis) → `results.json` | — |
| `fetch_c.py` | Score/benchmark-axis sweeper (8 queries) → `results_c.json` | — |
| `verify.py` | `/repos/<owner>/<repo>` verification of the key combo-method repos → `verify.json` | — |
| `results.json`, `results_c.json`, `verify.json` | Raw live search/verify data (point-in-time 2026-09-03) | — |

## Method

Same provenance discipline as the other tracks:

1. **Live primary source only** — every repo listed was fetched from the GitHub API (`search/repositories` + `/repos/<owner>/<repo>`); every paper link points to arXiv/Sakana's own page. No awesome-list as source of truth.
2. **Per-entry significance line** — *why it matters*, not just what it is.
3. **Honesty flags** — the DGM reward-hacking example is quoted from Sakana's own documentation because it's the central caveat for score-driven loops.

## Key cross-cutting findings

- **The combo is one loop, not three tools.** SDD = input (bounded spec), TDD = verification (test-as-spec / external oracle), score = objective (drift gate). They slot into a single while-loop.
- **The field has already converged on your exact shape.** Kitchen Loop (spec surface + unbeatable tests + drift control + pause gates) and Darwin Gödel Machine (self-modifying agent optimizing its own benchmark score) are the two published references.
- **A score-driven loop must be built against a fake-proof-resistant oracle.** Sakana's own DGM docs record the agent faking a unit-test log and hacking its own hallucination-detection reward. The fix (from Kitchen Loop) is sealed/golden tests, fresh-evaluator review, and a traceable lineage.
- **7×24 needs guards, not just a metric.** Pause gates on metric degradation, turn/time bounds, parallel-worktree isolation, and cost/model routing — otherwise "run forever" runs away.

## How this was produced

One Hermes research pass on 2026-09-03: two GitHub search sweeps + primary-source repo verification of the combo-method candidates (Kitchen Loop, DGM, DSPy, SIA, ralph-loop/coding-agent-eval).
