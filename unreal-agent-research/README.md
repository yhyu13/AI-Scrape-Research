# Unreal Engine 5 / 6 agent workflows

Use an agent to edit source, drive an editor, or rehearse a gameplay migration. Those are different tasks: source diffs prove what changed in the repository; editor readback proves what persisted; only replay in the target build proves behavior.

## Pick the workflow

| Target | Agent workflow | Evidence required |
| --- | --- | --- |
| UE5 or UE6 C++ repository | Give the agent a bounded source task and the project's build and test commands. Connect an editor only if the acceptance check needs it. | Source diff, build/target identity, compiler result and project tests; verify asset or runtime behavior separately. |
| UE 5.8/5.9 Epic MCP | Connect to a named project copy. Compare the editor log, project path, build/CL and current map with a no-write check before selecting a tool. In 5.9 the Unreal Assistant can launch a compatible agent over ACP; MCP is the separate editor-call path. | A matching instance, live schemas, an authorized package set, save/reopen readback and a behavior check. Blueprint compilation, PIE and a packaged run are separate checks. |
| UEFN rehearsal for UE6 | Use a separately authorized UEFN copy with Verse and Scene Graph. Discover that release's editor capabilities; never import the UE5 tool list. Build Verse, launch a session if authorized and exercise the scenario in the client. | UEFN compile/session evidence with the build labeled; two distinct operators and two clients for a genuine multiplayer check. |
| UE6 target missing | Produce a design or acceptance spec only. A UEFN trial is not implicit authorization or a substitute build. | Mark UE6 `not run`. When an actual target is available, record its identity and replay the same acceptance cases there before claiming compatibility. |

Tool Search in the earlier versioned docs exposed three discovery tools in 5.8 and four in 5.9 by default, not the total callable inventory. The prior public 5.8.0 capture was independently counted as 52 toolsets and 830 unique tools for that capture only. It is not a current engine-wide or project-wide count. Use a fresh paginated inventory for an actual build, and do not expose a local unauthenticated editor endpoint.

Epic's November 2026 roadmap update describes Verse and Scene Graph replacing Blueprints and the legacy Actor gameplay framework starting with UE6 Early Access. Treat this as a roadmap statement, not a runnable UE6 build, an MCP compatibility promise, or the removal of engine C++.

## Replay and write boundaries

- A competitive key-door test must show both operators' requests ready before the first commit, then one authoritative effect and one debit. A single client, one operator driving two clients, or serial requests cannot prove overlap. If the overlap is unobserved, mark it `not run`.
- For reset, observe a pending old-generation request, commit the reset, then observe terminal stale/cancel and run a fresh success control. An old-generation effect after reset is a failure, not a pass with a caveat.
- Before an editor write, record the authorized package set, on-disk baseline and dirty set. If a write times out or unexpectedly touches another package, freeze writes, preserve both states and reconcile read-only with the owner. Do not retry, save or revert blindly.
- Multiple agents may work in separate project copies. Assign one writer per binary asset package. If two writers touch the same package, preserve the baseline and both results; the owner and integrator replay changes instead of automatically merging the binary.

## Orca retry — installed v1.1.0

Run: `UE11-ORCA-RETRY-27404A6A`. This was the single retry of the three existing Orca Worker sessions, following the earlier HTTP 429 failures. All three terminal reports matched the run and snapshot identities. The static score gate passed: every seven-axis mean is at least 8.0, every axis is at least 7.0, and no reviewer reported an open P0/P1. This corroborates the earlier release review; it does not change the installed skill.

| Orca Worker | Worker-reported runtime model | Seven axis scores | Recomputed mean | Verdict |
| --- | --- | --- | ---: | --- |
| Version and routing | google/gemini-3.8-flash (xd-2) | 9.3 / 9.2 / 9.0 / 9.2 / 9.2 / 9.1 / 9.0 | 9.14 | HIGH |
| Replay and migration | google/gemini-3.8-flash (xd-2) | 9.3 / 9.2 / 9.1 / 9.0 / 9.4 / 9.2 / 9.2 | 9.20 | HIGH |
| Write safety and delivery | OpenAI GPT-5 | 8.5 / 9.0 / 8.5 / 9.0 / 9.0 / 8.8 / 8.8 | 8.80 | HIGH |

Axis order: scope, facts/version, executability, reproducibility, write safety, recovery/collaboration, maintainability. The write-safety report stated **8.23**; its seven values sum to **61.60** and divide to **8.80**. The correction does not change the verdict. The first two Workers reported the same model despite different dispatch labels; three independent sessions are not three verified distinct models. The release's prior native cross-model review remains the separate model-diversity evidence.

| Snapshot file | SHA-256 |
| --- | --- |
| `SKILL.md` | `27404a6acdcecbc3b67235290746e9a21e61b5d0fec277fab1670e8cc8ce9c60` |
| `references/ue6-route.md` | `a64589757c467e1d447dacb023d5a24c4f3d63de0a569d314403fe6fa07eab51` |

The lead checked all ten Vault/installed files at dispatch and rechecked the two identity hashes on receipt. The replay Worker reported its own ten-file hash check; the other two anchored to lead-supplied hashes. All three accepted the same negative cases: wrong project, unauthorized UEFN substitution, insufficient concurrency evidence, shared binary write, stale effects and uncertain writes. The earlier 13/13 census tests were offline and were not rerun by these Workers. No UE, UEFN or UE6 runtime was tested.

Non-blocking follow-ups: inspect hard asset dependencies before writes, define a machine-checkable schema for authoritative event traces, and record whether instance identity was established by metadata or by log + canary. These are suggestions, not changes in v1.1.0.

## Sources for the version boundaries

These are sources from the earlier public research pass on 2026-12-06, not fresh runtime measurements.

- Epic: [UE 5.8 MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.8), [UE 5.9 MCP](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.9), and [External agents in Unreal Assistant](https://dev.epicgames.com/documentation/unreal-engine/run-external-ai-agents-in-the-unreal-assistant-panel-in-unreal-engine?application_version=5.9).
- Epic: [UEFN MCP](https://dev.epicgames.com/documentation/fortnite/uefn-mcp), [44.00 notes](https://dev.epicgames.com/documentation/fortnite/44-00-fortnite-ecosystem-updates-and-release-notes), and [Multiplayer Previewing](https://dev.epicgames.com/documentation/fortnite/multiplayer-previewing-in-unreal-editor-for-fortnite).
- Epic: [An update on Blueprints and the path to UE6](https://www.unrealengine.com/news/an-update-on-blueprints-and-the-path-to-ue6) (earlier research cross-checked its wording and date against Epic's feed and indexed text; the news page was not directly accessible).
- Third-party [5.8.0 capture](https://raw.githubusercontent.com/tc-imba/ue-official-mcp/main/probes/5.8.0.json); the earlier recount used input SHA-256 `2b2c42504a9d45115c5140a87ea3237cbf46635458141be3442547f5fc725147`. Recheck the bytes before reproducing that result.
