import json, datetime

with open('results.json', encoding='utf-8') as f:
    fresh = json.load(f)
M = {r['full_name']: r for r in fresh}

AREA_ORDER = [
    "1. Spec-Driven Development",
    "2. Test-Driven Development",
    "3. Autonomous Agents (scheduled/self-hosted)",
    "4. Multi-Agent Orchestration",
    "5. Self-Learning / Self-Improving Agents",
]

C = {
    "1. Spec-Driven Development": [],
    "2. Test-Driven Development": [
        ("mjhea0/flaskr-tdd", "Flask TDD intro tutorial (test-driven workflow, 2016 classic)"),
    ],
    "3. Autonomous Agents (scheduled/self-hosted)": [
        ("firecrawl/firecrawl", "Web context API (search/scrape/crawl) that feeds autonomous agents"),
        ("browser-use/browser-use", "Browser automation so AI agents can operate websites autonomously"),
        ("daytonaio/daytona", "Secure elastic sandbox infra for running AI-generated code (autonomous execution)"),
        ("e2b-dev/awesome-ai-agents", "Curated index of autonomous AI agents"),
        ("zai-org/Open-AutoGLM", "Open phone-agent model+framework — autonomous GUI/phone control"),
        ("vxcontrol/pentagi", "Fully autonomous agent system for penetration-testing tasks"),
        ("GreyDGL/PentestGPT", "LLM-powered autonomous penetration-testing agent framework"),
        ("0x4m4/hexstrike-ai", "MCP server: agents autonomously run 150+ cybersecurity tools"),
        ("ntegrals/openbrowser", "Autonomous toolkit for browser-based AI agents"),
        ("BlockRunAI/ClawRouter", "Agent-native LLM router for autonomous agents (one wallet, <1ms routing)"),
    ],
    "4. Multi-Agent Orchestration": [
        ("DietrichGebert/ponytail", "Coding-agent skill/prompt: 'laziest senior dev' — delete code, don't write it"),
        ("Graphify-Labs/graphify", "Turn codebase+docs+SQL+PDFs into queryable knowledge graph; /graphify skill for Claude Code/Codex"),
        ("infiniflow/ragflow", "Self-hosted RAG engine fused with agent capabilities"),
        ("dair-ai/Prompt-Engineering-Guide", "Reference guide: prompt/context engineering + AI agents"),
        ("ComposioHQ/awesome-claude-skills", "Curated list of Claude Skills for agent workflows"),
        ("microsoft/ai-agents-for-beginners", "18-lesson course on building AI agents (Microsoft)"),
        ("shanraisshan/claude-code-best-practice", "Vibe coding -> agentic engineering best practices"),
        ("rohitg00/ai-engineering-from-scratch", "Learn/build/ship AI-engineering curriculum"),
        ("bojieli/ai-agent-book", "《深入理解 AI Agent》 — agent design & engineering (open-source, Chinese)"),
        ("AstrBotDevs/AstrBot", "Agent framework w/ IM integration + plugins"),
        ("wshobson/agents", "Multi-harness agentic plugin marketplace (Claude Code/Codex/Cursor/Copilot/Antigravity)"),
        ("HKUDS/Vibe-Trading", "Personal multi-agent trading agent"),
        ("mukul975/Anthropic-Cybersecurity-Skills", "817 cybersecurity skills for AI agents (MITRE ATT&CK/NIST mapped)"),
        ("NirDiamant/GenAI_Agents", "50+ tutorials: basic bots -> multi-agent systems"),
        ("THU-MAIC/OpenMAIC", "Open multi-agent interactive classroom"),
        ("muratcankoylan/Agent-Skills-for-Context-Engineering", "Agent skills for context engineering & multi-agent architectures"),
        ("xbtlin/ai-berkshire", "Multi-agent value-investing research framework (Buffett/Munger methodology)"),
    ],
    "5. Self-Learning / Self-Improving Agents": [
        ("AkariAsai/self-rag", "Self-reflective RAG (retrieve->generate->critique) — self-correction research reference"),
    ],
}

missing = [fn for area in C for fn, _ in C[area] if fn not in M]
if missing:
    print("MISSING FROM FRESH DATA:", missing)

total = sum(len(v) for v in C.values())

ts = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
path = f"digests/{ts}.md"

lines = []
lines.append("# AI-Agent Engineering Workflows - GitHub Research Digest (incremental)")
lines.append("")
lines.append(f"Generated: {ts} (UTC)")
lines.append("Source: GitHub Search API, 8 queries with `stars:>1000`.")
lines.append(f"Incremental diff vs prior digest (2026-08-30T07-28-06Z): {total} NEW repos not previously reported. (No previously-reported repo grew >=300 stars this run.)")
lines.append("")

for area in AREA_ORDER:
    items = C.get(area, [])
    items = sorted(items, key=lambda x: -M[x[0]]['stars'])
    lines.append(f"## {area} ({len(items)})")
    lines.append("")
    for fn, why in items:
        r = M[fn]
        stars = f"{r['stars']:,}"
        lang = r['language'] or "n/a"
        desc = (r['description'] or "").replace("\n", " ").strip()
        if len(desc) > 170:
            desc = desc[:170] + ".."
        lines.append(f"- [{fn}]({r['html_url']}) - **{stars}** stars - {lang} - {desc}")
        lines.append(f"  - *Why relevant:* {why}")
    lines.append("")

with open(path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("Wrote", path, "total new repos:", total)
print("Per area:", {a: len(C[a]) for a in AREA_ORDER})
