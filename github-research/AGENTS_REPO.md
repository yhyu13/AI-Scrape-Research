# AGENTS_REPO.md — GitHub Agent Skills & Repos Research

> Source: GitHub Search API (`stars:>1000`), fetched 2026-08-30 (live snapshot).
> Focus areas: spec-driven development, test-driven development, autonomous/scheduled ("night-run") agents, multi-agent orchestration, self-learning/self-improving agents.
> Star counts are point-in-time values from the fetch. Relevance is curated — ML "self-supervised learning" papers, UI kits, commerce platforms, and other off-topic hits were filtered out.

---

## 1. Spec-Driven Development

- **[github/spec-kit](https://github.com/github/spec-kit)** — ⭐ 132,220 · Python
  GitHub's official toolkit for Spec-Driven Development: `/specify` → `/plan` → `/tasks` → `/implement` workflow with a canonical constitution of spec commands.
  **Why it matters:** the first-party, default starting point for spec-first coding with AI agents; the de facto standard the rest of the ecosystem copies.

- **[Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)** — ⭐ 66,659 · TypeScript
  Spec-driven development (SDD) for AI coding assistants.
  **Why it matters:** mainstreams SDD beyond Claude Code — agent-agnostic spec workflow with wide editor support.

- **[gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done)** — ⭐ 64,626 · JavaScript
  Lightweight meta-prompting, context-engineering, and spec-driven development system for Claude Code (by TÂCHES).
  **Why it matters:** one of the most-adopted "vibe-coding → disciplined SDD" harnesses; pairs meta-prompts with spec gates.

- **[gsd-build/gsd-2](https://github.com/gsd-build/gsd-2)** — ⭐ 7,770 · TypeScript
  Meta-prompting + spec-driven system that lets agents work autonomously for long periods without losing context.
  **Why it matters:** the "long-autonomy" successor to get-shit-done; focused on agents that run unattended.

- **[buildermethods/agent-os](https://github.com/buildermethods/agent-os)** — ⭐ 5,348 · Shell
  System for injecting codebase standards and writing better specs for spec-driven development.
  **Why it matters:** closes the loop between a repo's existing conventions and the specs you feed agents.

- **[Pimzino/spec-workflow-mcp](https://github.com/Pimzino/spec-workflow-mcp)** — ⭐ 4,293 · TypeScript
  MCP server exposing structured spec-driven workflow tools (real-time spec state) for AI-assisted development.
  **Why it matters:** turns SDD into an MCP tool any agent can call, rather than a prompt convention.

- **[Pimzino/claude-code-spec-workflow](https://github.com/Pimzino/claude-code-spec-workflow)** — ⭐ 3,854 · TypeScript
  Automated Claude Code workflows: Requirements → Design → Tasks → Implementation, plus streamlined bug-fix flow.
  **Why it matters:** the clearest reference implementation of the 4-stage spec pipeline.

- **[gemini-cli-extensions/conductor](https://github.com/gemini-cli-extensions/conductor)** — ⭐ 3,714 · Python
  Plugin enabling Spec-Driven Development to specify, plan, and implement features in Antigravity / Claude Code.
  **Why it matters:** brings SDD to Gemini/Antigravity, not just Claude.

- **[sdi2200262/agentic-project-management](https://github.com/sdi2200262/agentic-project-management)** — ⭐ 2,397 · JavaScript
  Framework for managing complex projects with spec-driven multi-agent workflows.
  **Why it matters:** SDD at the *project* level with multiple agents, not just single-feature loops.

- **[maxritter/pilot-shell](https://github.com/maxritter/pilot-shell)** — ⭐ 2,059 · JavaScript
  How real engineers run Claude Code and Codex: spec-driven planning, enforced TDD, persistent memory, quality enforcement.
  **Why it matters:** combines spec-driven + enforced TDD + memory in one opinionated workflow — directly on your topic.

- **[Priivacy-ai/spec-kitty](https://github.com/Priivacy-ai/spec-kitty)** — ⭐ 1,573 · Python
  Spec-driven development with Kanban dashboard, git worktrees, and auto-merge for Claude/Cursor/Gemini/Codex.
  **Why it matters:** adds project-management (Kanban + worktrees + auto-merge) on top of specs.

- **[Gentleman-Programming/agent-teams-lite](https://github.com/Gentleman-Programming/agent-teams-lite)** — ⭐ 1,249 · Shell
  Spec-driven development with an orchestrator + 9 specialized sub-agents; zero dependencies, pure Markdown.
  **Why it matters:** minimal-dependency multi-agent SDD you can actually inspect end-to-end.

- **[ChristopherKahler/paul](https://github.com/ChristopherKahler/paul)** — ⭐ 1,206 · JavaScript
  Plan-Apply-Unify loop — structured AI-assisted development for Claude Code, prioritizing quality over speed.
  **Why it matters:** a clean, opinionated spec loop emphasizing reviewable diffs.

- **[modu-ai/moai-adk](https://github.com/modu-ai/moai-adk)** — ⭐ 1,191 · Go
  Agentic dev harness for Claude Code — SPEC-driven plan/run/sync, TRUST 5 quality gates, model+effort routing, Claude×GLM cost control.
  **Why it matters:** SDD fused with quality gates and cost routing — production-minded.

- **[withkynam/vibecode-pro-max-kit](https://github.com/withkynam/vibecode-pro-max-kit)** — ⭐ 1,102 · JavaScript
  Spec-driven harness with self-improving context memory, 15 agents, 33 skills, autopilot loops with zero human gates.
  **Why it matters:** spec-driven + self-improving memory + multi-agent, explicitly targeting unattended autopilot runs.

- **[zino-rs/zino](https://github.com/zino-rs/zino)** — ⭐ 1,145 · Rust
  Spec-driven framework for composable applications in Rust.
  **Why it matters:** SDD applied at the framework level (Rust), useful if your stack is Rust-native.

---

## 2. Test-Driven Development

- **[quii/learn-go-with-tests](https://github.com/quii/learn-go-with-tests)** — ⭐ 23,843 · Go
  Learn Go with test-driven development.
  **Why it matters:** the canonical free book for TDD-as-a-discipline; the reference for red-green-refactor done right.

- **[mockito/mockito](https://github.com/mockito/mockito)** — ⭐ 15,447 · Java
  The most popular mocking framework for Java unit tests.
  **Why it matters:** essential dependency-isolation tool for TDD on the JVM.

- **[sinonjs/sinon](https://github.com/sinonjs/sinon)** — ⭐ 9,759 · JavaScript
  Test spies, stubs, and mocks for JavaScript.
  **Why it matters:** standard JS mocking layer — necessary for fast, isolated unit tests.

- **[onsi/ginkgo](https://github.com/onsi/ginkgo)** — ⭐ 9,044 · Go
  A modern testing framework for Go (BDD-style).
  **Why it matters:** the BDD-style companion to Go's testing stdlib, widely used in spec-oriented Go shops.

- **[cweill/gotests](https://github.com/cweill/gotests)** — ⭐ 5,330 · Go
  Automatically generate Go test boilerplate from source code.
  **Why it matters:** lowers the TDD entry cost by generating table-driven test scaffolds.

- **[Behat/Behat](https://github.com/Behat/Behat)** — ⭐ 3,968 · PHP
  Behavior-driven development (BDD) in PHP.
  **Why it matters:** the PHP standard for turning specs (Gherkin) into executable tests.

- **[nunit/nunit](https://github.com/nunit/nunit)** — ⭐ 2,622 · C#
  NUnit framework for .NET unit testing.
  **Why it matters:** foundational .NET test framework underpinning most C# TDD.

- **[mjhea0/flaskr-tdd](https://github.com/mjhea0/flaskr-tdd)** — ⭐ 2,343 · Python
  Flaskr: intro to Flask, TDD, and JavaScript.
  **Why it matters:** approachable walkthrough for learning TDD in a real Python web app.

- **[cpputest/cpputest](https://github.com/cpputest/cpputest)** — ⭐ 1,481 · C++
  Unit testing and mocking framework for C/C++.
  **Why it matters:** the go-to for TDD on embedded/systems C/C++ codebases.

- **[open-source-labs/Spearmint](https://github.com/open-source-labs/Spearmint)** — ⭐ 1,279 · TypeScript
  Accessibility-first GUI for generating clean JavaScript tests in a few clicks.
  **Why it matters:** lowers the barrier to writing (not just running) tests.

---

## 3. Autonomous / Scheduled Agents ("night runs")

- **[cline/cline](https://github.com/cline/cline)** — ⭐ 67,150 · TypeScript
  Autonomous coding agent as an SDK, IDE extension, or CLI assistant.
  **Why it matters:** the most popular autonomous coding agent; CLI/SDK forms are directly scriptable for unattended runs.

- **[crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)** — ⭐ 57,814 · Python
  Framework for orchestrating role-playing autonomous AI agents (crews + flows).
  **Why it matters:** production multi-agent "crews" with Flows — designed for scheduled, deterministic agent pipelines.

- **[CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio)** — ⭐ 51,245 · TypeScript
  AI productivity studio with smart chat, autonomous agents, and 300+ assistants.
  **Why it matters:** desktop layer for running autonomous agents against any frontier model.

- **[khoj-ai/khoj](https://github.com/khoj-ai/khoj)** — ⭐ 36,792 · Python
  Self-hostable AI second brain: build custom agents, schedule automations, do deep research.
  **Why it matters:** explicitly supports *scheduling* automations — a true self-hosted night-runner.

- **[reworkd/AgentGPT](https://github.com/reworkd/AgentGPT)** — ⭐ 36,299 · TypeScript
  Assemble, configure, and deploy autonomous AI agents in your browser.
  **Why it matters:** the classic "give it a goal, let it run" autonomous agent (goal → task → execution loop).

- **[zeroclaw-labs/zeroclaw](https://github.com/zeroclaw-labs/zeroclaw)** — ⭐ 32,677 · Rust
  Fast, small, fully autonomous AI personal-assistant infrastructure — deploy anywhere.
  **Why it matters:** lightweight always-on personal agent you can run continuously on cheap hardware.

- **[e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)** — ⭐ 29,750 · —
  A curated list of AI autonomous agents.
  **Why it matters:** the discovery index — scan it for new autonomous-agent projects each cycle.

- **[assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher)** — ⭐ 29,203 · Python
  Autonomous agent that conducts deep research on any topic with any LLM provider.
  **Why it matters:** battle-tested autonomous research loop — the template for "fire overnight, read in the morning".

- **[virattt/dexter](https://github.com/virattt/dexter)** — ⭐ 27,552 · TypeScript
  An autonomous agent for deep financial research.
  **Why it matters:** a focused, high-quality example of a single-domain autonomous researcher.

- **[Fosowl/agenticSeek](https://github.com/Fosowl/agenticSeek)** — ⭐ 27,066 · Python
  Fully local "Manus-like" autonomous agent — thinks, browses, and codes for the cost of electricity.
  **Why it matters:** fully-local autonomous agent (no API bills) — cheap to run 24/7.

- **[openai/symphony](https://github.com/openai/symphony)** — ⭐ 26,933 · Elixir
  Turns project work into isolated, autonomous implementation runs; teams manage work instead of supervising agents.
  **Why it matters:** OpenAI's answer to "agents run the work overnight" — the exact night-run pattern, from a first-party.

- **[snarktank/ralph](https://github.com/snarktank/ralph)** — ⭐ 21,659 · TypeScript
  Autonomous AI agent loop that runs repeatedly until all PRD items are complete.
  **Why it matters:** the purest "set a spec, walk away, it loops till done" autonomous runner.

- **[vxcontrol/pentagi](https://github.com/vxcontrol/pentagi)** — ⭐ 22,171 · Go
  Fully autonomous AI agent system for complex penetration-testing tasks.
  **Why it matters:** autonomous agents applied to security testing — unattended recon and validation.

- **[Tencent/WeKnora](https://github.com/Tencent/WeKnora)** — ⭐ 20,914 · Go
  LLM knowledge platform: documents → RAG, autonomous reasoning agent, self-maintaining wiki.
  **Why it matters:** autonomous knowledge agent that self-maintains — a durable background job.

- **[elizaOS/eliza](https://github.com/elizaOS/eliza)** — ⭐ 19,209 · TypeScript
  Open-source agentic operating system.
  **Why it matters:** runtime/OS layer for always-on agents with plugins and memory.

- **[PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent)** — ⭐ 19,102 · TypeScript
  Self-improving RLM agent for coding workflows and long-running autonomous tasks.
  **Why it matters:** "self-improving + long-running autonomous" — hits both your night-run and self-learning themes.

- **[agent0ai/agent-zero](https://github.com/agent0ai/agent-zero)** — ⭐ 19,019 · Python
  Agent Zero AI framework — general-purpose, extensible autonomous agent.
  **Why it matters:** open, agent-agnostic autonomous-agent framework with a big skills ecosystem.

- **[TransformerOptimus/SuperAGI](https://github.com/TransformerOptimus/SuperAGI)** — ⭐ 17,670 · Python
  Dev-first open-source autonomous AI agent framework: build, manage, run agents quickly.
  **Why it matters:** mature framework with a full lifecycle (build → manage → run) for autonomous agents.

- **[wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)** — ⭐ 15,450 · Python
  ARIS — Auto-Research-In-Sleep: lightweight Markdown-only skills for autonomous ML research (cross-model review loops, idea discovery, experiment automation).
  **Why it matters:** literally named "in sleep" — a purpose-built night-run research loop.

- **[0x4m4/hexstrike-ai](https://github.com/0x4m4/hexstrike-ai)** — ⭐ 11,441 · Python
  MCP server letting agents autonomously run 150+ cybersecurity tools for automated pentesting.
  **Why it matters:** security tooling as autonomous agent skills.

- **[Untrivial-ai/agent-orchestrator](https://github.com/Untrivial-ai/agent-orchestrator)** — ⭐ 10,575 · Go
  Agent IDE to manage fleets of coding agents; orchestrator plans tasks, spawns agents, autonomously handles CI.
  **Why it matters:** fleet management + autonomous CI — the operational layer for night runs.

- **[ntegrals/openbrowser](https://github.com/ntegrals/openbrowser)** — ⭐ 9,516 · TypeScript
  Autonomous toolkit for browser-based AI agents.
  **Why it matters:** lets a night-run agent actually use a browser without supervision.

- **[MervinPraison/PraisonAI](https://github.com/MervinPraison/PraisonAI)** — ⭐ 8,988 · Python
  "Hire a 24/7 AI workforce" — autonomous self-improving agents that research, plan, code, and execute.
  **Why it matters:** 24/7 autonomous + self-improving framing — squarely on theme.

- **[OpenBMB/XAgent](https://github.com/OpenBMB/XAgent)** — ⭐ 8,544 · Python
  Autonomous LLM agent for complex task solving.
  **Why it matters:** research-grade autonomous agent that plans, dispatches tools, and self-corrects.

- **[NVIDIA/OpenShell](https://github.com/NVIDIA/OpenShell)** — ⭐ 8,420 · Rust
  Safe, private runtime for autonomous AI agents.
  **Why it matters:** sandboxed runtime — the safety layer you need before letting agents run unattended.

- **[Upsonic/Upsonic](https://github.com/Upsonic/Upsonic)** — ⭐ 7,948 · Python
  Build autonomous AI agents in Python.
  **Why it matters:** pragmatic Python API for wiring agents into your own scheduled jobs.

- **[osaurus-ai/osaurus](https://github.com/osaurus-ai/osaurus)** — ⭐ 7,738 · Swift
  Native macOS harness for AI agents: any model, persistent memory, autonomous execution, cryptographic identity.
  **Why it matters:** local, always-on macOS agent with persistent memory — a desktop night-runner.

---

## 4. Multi-Agent Orchestration

- **[TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)** — ⭐ 101,758 · Python
  Multi-agent LLM financial trading framework.
  **Why it matters:** large-scale, battle-tested multi-agent system (analysts → researchers → traders → risk) — a strong orchestration reference.

- **[bytedance/deer-flow](https://github.com/bytedance/deer-flow)** — ⭐ 81,114 · Python
  Long-horizon SuperAgent harness: researches, codes, creates via sandboxes, memories, tools, skills, subagents, message gateway; tasks from minutes to hours.
  **Why it matters:** first-party (ByteDance) long-horizon agent with subagent decomposition — built for hours-long unattended tasks.

- **[FoundationAgents/MetaGPT](https://github.com/FoundationAgents/MetaGPT)** — ⭐ 70,096 · Python
  "The Multi-Agent Framework: First AI Software Company" — multi-agent toward natural-language programming.
  **Why it matters:** canonical SOP-driven multi-agent software company (PM/architect/engineer roles).

- **[ruvnet/ruflo](https://github.com/ruvnet/ruflo)** — ⭐ 69,759 · TypeScript
  Agent meta-harness: multi-player swarms, autonomous workflow coordination, adaptive memory, self-learning intelligence, RAG, native Claude/Codex/Hermes integration.
  **Why it matters:** swarm orchestration + self-learning + multi-harness in one meta-harness.

- **[microsoft/autogen](https://github.com/microsoft/autogen)** — ⭐ 60,697 · Python
  Programming framework for agentic AI.
  **Why it matters:** Microsoft's multi-agent framework — the enterprise default for agent conversations/groups.

- **[stablyai/orca](https://github.com/stablyai/orca)** — ⭐ 56,932 · TypeScript
  "The ADE for a fleet of parallel agents" — run any coding agent with your own subscription, desktop/mobile/VPS.
  **Why it matters:** fleet-of-parallel-agents control plane — run many agents side by side.

- **[HKUDS/nanobot](https://github.com/HKUDS/nanobot)** — ⭐ 47,529 · Python
  Ultra-lightweight self-hosted agent framework: WebUI, tools, memory, MCP, multi-agent workflows, automation.
  **Why it matters:** lightweight multi-agent with automation + MCP — good self-hosted base.

- **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** — ⭐ 46,721 · Python
  Open-source super assistant & agent harness: plans tasks, runs tools/skills, self-evolves with memory and knowledge; multi-model, multi-channel.
  **Why it matters:** multi-agent harness with self-evolution via memory — bridges orchestration and self-learning.

- **[danny-avila/LibreChat](https://github.com/danny-avila/LibreChat)** — ⭐ 42,608 · TypeScript
  Enhanced ChatGPT clone with Agents, MCP, Skills, multi-provider (DeepSeek/Anthropic/OpenAI/etc.).
  **Why it matters:** self-hosted multi-agent chat platform with skills/MCP — a full stack for agent teams.

- **[langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)** — ⭐ 40,690 · Python
  Build resilient agents (graph-based state machines).
  **Why it matters:** the graph/state-machine approach to multi-agent control flow — most controllable orchestration primitive.

- **[wshobson/agents](https://github.com/wshobson/agents)** — ⭐ 39,253 · Python
  Multi-harness agentic plugin marketplace for Claude Code, Codex, Cursor, OpenCode, Copilot, Antigravity.
  **Why it matters:** cross-harness agent/plugin ecosystem — write once, run everywhere.

- **[Yeachan-Heo/oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode)** — ⭐ 38,888 · TypeScript
  Teams-first multi-agent orchestration for Claude Code.
  **Why it matters:** team-of-agents orchestration directly inside Claude Code.

- **[OpenBMB/ChatDev](https://github.com/OpenBMB/ChatDev)** — ⭐ 34,153 · Python
  Dev "all through LLM-powered multi-agent collaboration" — software company simulation.
  **Why it matters:** influential multi-agent software-dev simulation (ChatDev 2.0).

- **[agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope)** — ⭐ 30,078 · Python
  Build and run agents you can see, understand, and trust.
  **Why it matters:** observability-first multi-agent framework — trust/auditability built in.

- **[openai/openai-agents-python](https://github.com/openai/openai-agents-python)** — ⭐ 29,067 · Python
  Lightweight, powerful framework for multi-agent workflows.
  **Why it matters:** OpenAI's first-party multi-agent SDK (handoffs, guardrails, tracing).

- **[deepset-ai/haystack](https://github.com/deepset-ai/haystack)** — ⭐ 26,362 · Python
  Open-source orchestration framework for context-engineered, production-ready LLM apps and agent pipelines.
  **Why it matters:** production-grade pipeline/orchestration — modular agent workflows.

- **[THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC)** — ⭐ 22,609 · TypeScript
  Open Multi-Agent Interactive Classroom.
  **Why it matters:** multi-agent teaching/role-play system — useful for training and eval of agent teams.

- **[openai/swarm](https://github.com/openai/swarm)** — ⭐ 21,930 · Python
  Educational framework for ergonomic, lightweight multi-agent orchestration (handoffs/routines).
  **Why it matters:** the clearest minimal example of agent handoffs — great for learning orchestration patterns.

- **[alibaba/open-code-review](https://github.com/alibaba/open-code-review)** — ⭐ 21,636 · Go
  Hybrid code review: deterministic pipelines + LLM agent, precise line-level comments (battle-tested at Alibaba scale).
  **Why it matters:** multi-agent code review at scale — a real production orchestration pattern.

- **[google/adk-python](https://github.com/google/adk-python)** — ⭐ 21,328 · Python
  Code-first Python toolkit for building, evaluating, and deploying sophisticated agents.
  **Why it matters:** Google's agent-dev kit — workflow, eval, and deployment in one.

- **[camel-ai/owl](https://github.com/camel-ai/owl)** — ⭐ 20,112 · Python
  Optimized Workforce Learning for general multi-agent assistance in real-world task automation.
  **Why it matters:** multi-agent task automation framework (CAMEL's flagship).

- **[jnMetaCode/agency-agents-zh](https://github.com/jnMetaCode/agency-agents-zh)** — ⭐ 20,094 · Shell
  267 plug-and-play AI expert roles across 18 tools (Hermes/Claude Code/Cursor/Copilot…) + 52 China-market agents, with an orchestrator.
  **Why it matters:** a large ready-made agent-role library — instant multi-agent teams.

- **[muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering)** — ⭐ 17,866 · Python
  Collection of agent skills for context engineering, multi-agent architectures, and production agent systems.
  **Why it matters:** directly reusable skill library for multi-agent/context work.

- **[gastownhall/gastown](https://github.com/gastownhall/gastown)** — ⭐ 17,844 · Go
  Multi-agent workspace manager.
  **Why it matters:** workspace-level coordination for parallel agent teams.

- **[camel-ai/camel](https://github.com/camel-ai/camel)** — ⭐ 17,651 · Python
  "The first multi-agent framework — Finding the Scaling Law of Agents."
  **Why it matters:** foundational multi-agent research framework (role-playing, society of minds).

- **[cft0808/edict](https://github.com/cft0808/edict)** — ⭐ 16,744 · Python
  OpenClaw multi-agent orchestration system — 9 specialized agents, real-time dashboard, audit trails.
  **Why it matters:** opinionated "9-agents" orchestration with full audit trails.

- **[HKUDS/DeepCode](https://github.com/HKUDS/DeepCode)** — ⭐ 16,450 · Python
  Open agentic coding: agent harness + loop engineering + multi-agent orchestration.
  **Why it matters:** loop engineering + multi-agent orchestration in one repo.

- **[raga-ai-hub/RagaAI-Catalyst](https://github.com/raga-ai-hub/RagaAI-Catalyst)** — ⭐ 16,151 · Python
  Python SDK for agent observability, monitoring, and evaluation (tracing, debugging multi-agent systems).
  **Why it matters:** observability/eval for multi-agent systems — essential once you run them unattended.

- **[NirDiamant/GenAI_Agents](https://github.com/NirDiamant/GenAI_Agents)** — ⭐ 24,036 · Jupyter Notebook
  50+ tutorials/implementations for GenAI agent techniques, up to complex multi-agent systems.
  **Why it matters:** the best learning corpus for multi-agent patterns.

---

## 5. Self-Learning / Self-Improving Agents

- **[thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)** — ⭐ 92,604 · JavaScript
  Persistent context across sessions: captures everything an agent does, compresses with AI, injects relevant context into future sessions (Claude Code/Codex/Gemini/Hermes/Copilot/OpenCode…).
  **Why it matters:** the practical "self-learning" primitive — agents that remember and get better across sessions.

- **[mem0ai/mem0](https://github.com/mem0ai/mem0)** — ⭐ 64,337 · Python
  Universal memory layer for AI agents.
  **Why it matters:** the standard programmable long-term memory backend for self-improving agents.

- **[TencentCloud/TencentDB-Agent-Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory)** — ⭐ 25,204 · TypeScript
  Team-level memory hub: conversations/docs/code → four reusable memory assets (chat memory, skills, LLM…).
  **Why it matters:** team/org-scale agent memory — shared learning across agents.

- **[PrimeIntellect-ai/prime-agent](https://github.com/PrimeIntellect-ai/prime-agent)** — ⭐ 19,102 · TypeScript
  Self-improving RLM agent for coding workflows and long-running autonomous tasks.
  **Why it matters:** explicit self-improvement loop (RLM) for agents.

- **[PraisonAI](https://github.com/MervinPraison/PraisonAI)** — ⭐ 8,988 · Python
  Self-improving agents that research, plan, code, execute (see §3).
  **Why it matters:** self-improving autonomous agents as a "workforce".

- **[zhayujie/CowAgent](https://github.com/zhayujie/CowAgent)** — ⭐ 46,721 · Python
  Self-evolves with memory and knowledge (see §4).
  **Why it matters:** memory-driven self-evolution in an agent harness.

- **[memodb-io/Acontext](https://github.com/memodb-io/Acontext)** — ⭐ 3,679 · JavaScript
  Agent Skills as a memory layer.
  **Why it matters:** treats skills themselves as a memory layer — skills that accumulate and improve.

- **[AkariAsai/self-rag](https://github.com/AkariAsai/self-rag)** — ⭐ 2,421 · Python
  SELF-RAG: learning to retrieve, generate, and critique through self-reflection.
  **Why it matters:** reference implementation of the self-reflection/critique loop that underlies self-correcting agents.

- **[agno-agi/dash](https://github.com/agno-agi/dash)** — ⭐ 2,257 · Python
  Self-learning data agent grounded in 6 layers of context; improves with every query.
  **Why it matters:** a concrete "improves with every query" agent — a working self-learning loop.

---

## 6. Agent Skills, Harnesses & Core Frameworks

- **[obra/superpowers](https://github.com/obra/superpowers)** — ⭐ 279,459 · Shell
  An agentic skills framework & software development methodology.
  **Why it matters:** the dominant skills-based agent framework — the "skills" paradigm your own AgentSkillsVault mirrors.

- **[affaan-m/ECC](https://github.com/affaan-m/ECC)** — ⭐ 244,371 · JavaScript
  Agent-harness performance optimization: skills, instincts, memory, security, research-first development for Claude Code/Codex/Opencode/Cursor.
  **Why it matters:** optimizing *harness performance* (context/instincts/memory) — the meta-layer on top of any agent.

- **[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent)** — ⭐ 238,230 · Python
  "The agent that grows with you."
  **Why it matters:** the agent runtime you're on — persistent memory, skills, cron, delegation.

- **[deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)** — ⭐ 203,810 · TypeScript
  DeepSeek Harness — "Everything is a Plugin."
  **Why it matters:** plugin-first agent harness — composable everything.

- **[firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)** — ⭐ 174,174 · TypeScript
  Context API to search, scrape, and interact with the web at scale.
  **Why it matters:** the web-context layer most agents depend on for grounded research.

- **[langchain-ai/langchain](https://github.com/langchain-ai/langchain)** — ⭐ 145,261 · Python
  The agent engineering platform.
  **Why it matters:** the broadest agent/tool/RAG integration surface — the default for most agent stacks.

- **[DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail)** — ⭐ 116,571 · JavaScript
  "Makes your AI agent think like the laziest senior dev — the best code is the code you never wrote."
  **Why it matters:** a strong opinionated prompt/skill set for minimal-diff, reviewable agent output.

- **[Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify)** — ⭐ 112,383 · Python
  Turn any codebase (docs, SQL schemas, configs, PDFs) into a queryable knowledge graph; a /graphify skill for Claude Code/Cursor/Codex/Gemini.
  **Why it matters:** codebase → knowledge-graph grounding — deep context for large-repo agent work.

- **[browser-use/browser-use](https://github.com/browser-use/browser-use)** — ⭐ 111,692 · Python
  Make websites accessible for AI agents; automate tasks online.
  **Why it matters:** the standard agent-browser bridge — lets agents act on the real web.

- **[google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)** — ⭐ 106,746 · TypeScript
  Open-source AI agent bringing Gemini into the terminal.
  **Why it matters:** first-party terminal agent (Gemini) — scriptable for headless runs.

- **[infiniflow/ragflow](https://github.com/infiniflow/ragflow)** — ⭐ 89,615 · Go
  Leading open-source RAG engine fused with agent capabilities.
  **Why it matters:** enterprise RAG+agent context layer.

- **[dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)** — ⭐ 77,888 · MDX
  Guides/papers/notebooks for prompt, context engineering, RAG, and AI agents.
  **Why it matters:** the reference for prompt/context engineering fundamentals.

- **[ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills)** — ⭐ 73,992 · Python
  Curated list of Claude Skills and tools for customizing Claude workflows.
  **Why it matters:** the canonical skills index — a direct input for your skills vault.

- **[microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)** — ⭐ 73,493 · Jupyter Notebook
  18 lessons to start building AI agents.
  **Why it matters:** Microsoft's structured agent curriculum — grounding for agent architecture.

- **[daytonaio/daytona](https://github.com/daytonaio/daytona)** — ⭐ 71,860 · —
  Secure, elastic infrastructure for running AI-generated code.
  **Why it matters:** sandboxed code-execution infra — the "where do agents run their code" answer.

- **[code-yeongyu/oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent)** — ⭐ 68,513 · TypeScript
  tomo/lazycodex: coding agent for tokenmaxxers; an agent harness for complex codebases (Codex/OpenCode).
  **Why it matters:** harness tuned for complex codebases + token efficiency.

- **[Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)** — ⭐ 65,375 · JavaScript
  "Own your intelligence" — local-first agent experience.
  **Why it matters:** self-hosted local-first agent stack (privacy).

- **[shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)** — ⭐ 65,371 · HTML
  From vibe coding to agentic engineering — practice makes Claude perfect.
  **Why it matters:** curated best practices for turning vibes into disciplined agentic engineering.

- **[aaif-goose/goose](https://github.com/aaif-goose/goose)** — ⭐ 53,674 · Rust
  Extensible AI agent beyond code suggestions — install, execute, edit, test with any LLM.
  **Why it matters:** extensible, self-hostable agent (MCP-native) from Block.

- **[run-llama/llama_index](https://github.com/run-llama/llama_index)** — ⭐ 51,917 · Python
  Leading document-agent and OCR platform.
  **Why it matters:** document/OCR agent platform — the data-ingestion side of agent stacks.

- **[Hmbown/CodeWhale](https://github.com/Hmbown/CodeWhale)** — ⭐ 40,861 · Rust
  Open-source coding agent for the terminal, in Rust.
  **Why it matters:** fast, dependency-light terminal coding agent.

- **[mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills)** — ⭐ 31,648 · Python
  817 structured cybersecurity skills for agents, mapped to MITRE ATT&CK / NIST CSF / ATLAS / D3FEND.
  **Why it matters:** the largest domain-specific skill set — a model for structured skill libraries.

- **[mastra-ai/mastra](https://github.com/mastra-ai/mastra)** — ⭐ 27,565 · TypeScript
  Modern TypeScript framework for AI-powered applications and agents.
  **Why it matters:** TS-native agent framework with eval + observability built in.

- **[humanlayer/12-factor-agents](https://github.com/humanlayer/12-factor-agents)** — ⭐ 25,589 · TypeScript
  Principles for building LLM-powered software good enough for production customers.
  **Why it matters:** the "12-factor app" analog for agents — production-readiness principles.

- **[QwenLM/Qwen-Agent](https://github.com/QwenLM/Qwen-Agent)** — ⭐ 17,040 · Python
  Agent framework on Qwen≥3.0: function calling, MCP, code interpreter, RAG, Chrome extension.
  **Why it matters:** Alibaba's agent framework — strong for Chinese/GLM/Qwen ecosystems.

- **[GreyDGL/PentestGPT](https://github.com/GreyDGL/PentestGPT)** — ⭐ 15,139 · Python
  Automated penetration-testing agentic framework powered by LLMs.
  **Why it matters:** agentic security testing reference implementation.
