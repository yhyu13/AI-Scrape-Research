import json, datetime

# Load all repos once (dedup by full_name)
repos = {}
for i in range(1, 9):
    with open(f"raw/q{i}.json") as f:
        data = json.load(f)
    for it in data.get("items", []):
        fn = it["full_name"]
        if fn not in repos:
            repos[fn] = {
                "url": it["html_url"],
                "stars": it["stargazers_count"],
                "desc": it.get("description") or "",
                "lang": it.get("language") or "",
            }

# Classification: full_name -> (area, why)
AREA_ORDER = [
    "1. Spec-Driven Development",
    "2. Test-Driven Development",
    "3. Autonomous Agents (scheduled/self-hosted)",
    "4. Multi-Agent Orchestration",
    "5. Self-Learning / Self-Improving Agents",
]

C = {}  # area -> list of (full_name, why)

def add(area, fn, why):
    C.setdefault(area, []).append((fn, why))

# --- 1. Spec-driven ---
A1 = "1. Spec-Driven Development"
for fn, why in [
    ("github/spec-kit", "GitHub's official Spec-Driven Development toolkit (PRD -> spec -> plan -> tasks)"),
    ("Fission-AI/OpenSpec", "Spec-driven dev (SDD) for AI coding assistants; diff-native specs"),
    ("gsd-build/get-shit-done", "Meta-prompting + context engineering + SDD system for Claude Code"),
    ("gsd-build/gsd-2", "SDD system for long autonomous agent runs without losing the big picture"),
    ("buildermethods/agent-os", "Injects codebase standards and writes better specs for SDD"),
    ("Pimzino/spec-workflow-mcp", "MCP server exposing structured SDD workflow tools + live dashboard"),
    ("Pimzino/claude-code-spec-workflow", "Requirements->Design->Tasks->Implementation workflow for Claude Code"),
    ("gemini-cli-extensions/conductor", "SDD plugin for Antigravity/Claude Code (specify, plan, implement)"),
    ("sdi2200262/agentic-project-management", "Spec-driven multi-agent workflow framework for complex projects"),
    ("maxritter/pilot-shell", "Spec-driven planning + enforced TDD + persistent memory for coding agents"),
    ("Priivacy-ai/spec-kitty", "SDD with kanban dashboard, git worktrees, auto-merge"),
    ("Gentleman-Programming/agent-teams-lite", "Orchestrator + 9 sub-agents; zero-dep, pure-Markdown SDD"),
    ("ChristopherKahler/paul", "Plan-Apply-Unify Loop - structured SDD for Claude Code"),
    ("modu-ai/moai-adk", "SPEC-driven plan/run/sync harness with 5 quality gates"),
    ("open-gsd/gsd-pi", "Meta-prompting + context engineering SDD for long autonomous runs"),
    ("JuliusBrussee/cavekit", "Compressed SDD plugin for Claude Code (frozen; moved to caveman)"),
    ("withkynam/vibecode-pro-max-kit", "SDD harness with self-improving context memory, 15 agents, 33 skills"),
]:
    add(A1, fn, why)

# --- 2. TDD ---
A2 = "2. Test-Driven Development"
for fn, why in [
    ("quii/learn-go-with-tests", "Canonical TDD-by-example in Go"),
    ("mockito/mockito", "De-facto Java mocking framework for unit tests"),
    ("sinonjs/sinon", "JS test spies/stubs/mocks - core TDD toolkit"),
    ("onsi/ginkgo", "Modern BDD/TDD testing framework for Go"),
    ("cweill/gotests", "Auto-generates Go test boilerplate (test scaffolding)"),
    ("Behat/Behat", "Behavior-driven development (Gherkin) for PHP"),
    ("nunit/nunit", ".NET unit-testing framework"),
    ("cpputest/cpputest", "Unit testing + mocking framework for C/C++"),
    ("open-source-labs/Spearmint", "GUI for generating clean JS tests (assisted test authoring)"),
]:
    add(A2, fn, why)

# --- 3. Autonomous ---
A3 = "3. Autonomous Agents (scheduled/self-hosted)"
for fn, why in [
    ("cline/cline", "Autonomous coding agent as SDK / IDE extension / CLI"),
    ("google-gemini/gemini-cli", "Open-source AI agent in the terminal"),
    ("Mintplex-Labs/anything-llm", "Local-first, self-hosted agent experience"),
    ("khoj-ai/khoj", "Self-hosted AI second brain - schedule automations, deep research"),
    ("aaif-goose/goose", "Extensible agent - install/execute/edit/test with any LLM"),
    ("reworkd/AgentGPT", "Assemble & deploy autonomous agents in the browser"),
    ("zeroclaw-labs/zeroclaw", "Fast, small autonomous personal-assistant infrastructure"),
    ("assafelovic/gpt-researcher", "Autonomous deep-research agent (any LLM)"),
    ("virattt/dexter", "Autonomous deep financial-research agent"),
    ("Fosowl/agenticSeek", "Fully local autonomous agent (no APIs)"),
    ("openai/symphony", "Isolated autonomous implementation runs for teams"),
    ("Tencent/WeKnora", "RAG platform with autonomous reasoning agent + self-maintaining wiki"),
    ("snarktank/ralph", "Autonomous loop that runs until all PRD items complete"),
    ("elizaOS/eliza", "Agentic operating system (plugins, swarm)"),
    ("PrimeIntellect-ai/prime-agent", "Self-improving RLM agent for long-running autonomous coding"),
    ("agent0ai/agent-zero", "General autonomous agent framework"),
    ("TransformerOptimus/SuperAGI", "Dev-first autonomous agent framework"),
    ("wanshuiyin/Auto-claude-code-research-in-sleep", "Overnight autonomous ML research loops (ARIS)"),
    ("Untrivial-ai/agent-orchestrator", "Fleet of coding agents; autonomous CI fixes, merge conflicts"),
    ("MervinPraison/PraisonAI", "24/7 autonomous self-improving agent workforce"),
    ("OpenBMB/XAgent", "Autonomous LLM agent for complex task solving"),
    ("NVIDIA/OpenShell", "Safe private runtime for autonomous agents"),
    ("Upsonic/Upsonic", "Build autonomous agents in Python"),
    ("osaurus-ai/osaurus", "Native macOS harness - persistent memory, autonomous execution"),
]:
    add(A3, fn, why)

# --- 4. Multi-agent ---
A4 = "4. Multi-Agent Orchestration"
for fn, why in [
    ("obra/superpowers", "Agentic skills framework + subagent-driven-development methodology"),
    ("affaan-m/ECC", "Agent-harness perf system - skills, instincts, memory, research-first dev"),
    ("NousResearch/hermes-agent", "Agent harness that grows with you (skills, subagents)"),
    ("deepseek-ai/deepseek-harness", "Plugin-native agent harness (everything is a plugin)"),
    ("langchain-ai/langchain", "The agent engineering platform (multiagent, LangGraph)"),
    ("TauricResearch/TradingAgents", "Multi-agent LLM financial trading framework"),
    ("bytedance/deer-flow", "Long-horizon SuperAgent harness (sandboxes, subagents, memory)"),
    ("FoundationAgents/MetaGPT", "Multi-agent framework - 'AI software company', NL programming"),
    ("ruvnet/ruflo", "Agent meta-harness - swarms, adaptive memory, self-learning"),
    ("microsoft/autogen", "Programming framework for agentic (multi-agent) AI"),
    ("crewAIInc/crewAI", "Orchestrating role-playing autonomous agents"),
    ("stablyai/orca", "ADE for fleets of parallel agents"),
    ("code-yeongyu/oh-my-openagent", "Agent harness for complex codebases (orchestration)"),
    ("run-llama/llama_index", "Document agent platform (multi-agents, RAG)"),
    ("HKUDS/nanobot", "Lightweight self-hosted agent framework, multi-agent workflows"),
    ("zhayujie/CowAgent", "Agent harness - plans, self-evolves with memory, multi-channel"),
    ("Hmbown/CodeWhale", "Rust coding agent with multi-agent orchestration"),
    ("langchain-ai/langgraph", "Graph-based agent orchestration - resilient agents"),
    ("Yeachan-Heo/oh-my-claudecode", "Teams-first multi-agent orchestration for Claude Code"),
    ("OpenBMB/ChatDev", "LLM-powered multi-agent collaboration for dev"),
    ("agentscope-ai/agentscope", "Build/run trustworthy multi-agent systems"),
    ("openai/openai-agents-python", "Lightweight multi-agent workflow framework"),
    ("mastra-ai/mastra", "Modern TS framework for agents + workflows"),
    ("deepset-ai/haystack", "Orchestration framework - pipelines, agents, memory, routing"),
    ("openai/swarm", "Educational multi-agent orchestration (ergonomic, lightweight)"),
    ("alibaba/open-code-review", "Hybrid deterministic + LLM agent code review (multi-agent)"),
    ("google/adk-python", "Google's code-first multi-agent toolkit"),
    ("camel-ai/owl", "Optimized Workforce Learning - multi-agent task automation"),
    ("jnMetaCode/agency-agents-zh", "267 expert roles + DAG orchestrator (Chinese, multi-tool)"),
    ("gastownhall/gastown", "Multi-agent workspace manager"),
    ("camel-ai/camel", "First multi-agent framework - scaling laws of agents"),
    ("cft0808/edict", "9-agent multi-agent orchestration with dashboard + audit"),
    ("HKUDS/DeepCode", "Agentic coding - harness, loop engineering, multi-agent orchestration"),
    ("raga-ai-hub/RagaAI-Catalyst", "Observability / monitoring / eval for multi-agent systems"),
    ("QwenLM/Qwen-Agent", "Agent framework (function calling, MCP, RAG)"),
    ("humanlayer/12-factor-agents", "12-factor principles for production LLM software"),
]:
    add(A4, fn, why)

# --- 5. Self-learning ---
A5 = "5. Self-Learning / Self-Improving Agents"
for fn, why in [
    ("thedotmack/claude-mem", "Persistent cross-session agent memory (compress + inject)"),
    ("mem0ai/mem0", "Universal memory layer for AI agents"),
    ("TencentCloud/TencentDB-Agent-Memory", "Team-level memory hub (Chat Memory, Skill, Wiki, Code-Graph)"),
    ("memodb-io/Acontext", "Agent skills as a memory layer (self-evolving)"),
    ("agno-agi/dash", "Self-learning data agent - improves with every query"),
    ("ruvnet/ruflo", "Adaptive memory + self-learning swarm intelligence"),
    ("PrimeIntellect-ai/prime-agent", "Self-improving RLM agent for coding / long-running tasks"),
    ("MervinPraison/PraisonAI", "Self-improving autonomous agents with built-in memory"),
]:
    add(A5, fn, why)

# Verify all classified repos exist in the fetched data
missing = [fn for area in C for fn, _ in C[area] if fn not in repos]
if missing:
    print("MISSING FROM DATA:", missing)

total = sum(len(v) for v in C.values())
print("Total kept repos:", total)

ts = datetime.datetime.utcnow().strftime("%Y-%m-%dT%H-%M-%SZ")
path = f"digests/{ts}.md"

lines = []
lines.append("# AI-Agent Engineering Workflows - GitHub Research Digest\n")
lines.append(f"Generated: {ts} (UTC)")
lines.append("Source: GitHub Search API, 8 queries with `stars:>1000` (spec-driven / TDD / autonomous / multi-agent / self-learning / agent-framework).")
lines.append(f"Deduplicated across queries; {total} relevant repos kept. First run - no prior digest to diff against.\n")

for area in AREA_ORDER:
    items = C.get(area, [])
    # sort by stars desc
    items = sorted(items, key=lambda x: -repos[x[0]]["stars"])
    lines.append(f"## {area} ({len(items)})\n")
    for fn, why in items:
        r = repos[fn]
        stars = f"{r['stars']:,}"
        lang = r["lang"] or "n/a"
        desc = (r["desc"][:160] + "..") if len(r["desc"]) > 160 else r["desc"]
        lines.append(f"- [{fn}]({r['url']}) - **{stars}** stars - {lang} - {desc}")
        lines.append(f"  - *Why relevant:* {why}")
    lines.append("")

with open(path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("Wrote", path, "total repos:", total)
print("Per area:", {a: len(C[a]) for a in AREA_ORDER})
