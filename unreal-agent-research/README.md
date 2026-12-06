# UE5 / UE6 的 Agent 开发：版本、操作入口与验收

查证日：2026-12-06。两个独立 Agent 分查 UE5 和 UE6/UEFN，通过 Cindy Web Search 找原站，再读可访问的官方版本页。两篇 Epic 新闻页直连受限；日期和措辞用官方 Feed 与官方页面搜索索引交叉核对。复用以前的 5.8.0 样本复算。本轮没有运行 UE/UEFN、审计 UE6 源码或测本机工具总量。

| 任务 | Agent 怎么接入 | 交付门 |
| --- | --- | --- |
| UE5 或 UE6 仓库里的 C++ / 引擎源码 | 给 Agent 可用仓库、构建命令、测试和改动边界；不为纯文本改动接编辑器 | 小 diff、构建目标、退出码、调用方测试；依赖编辑器或资产的行为另跑 |
| UE 5.8/5.9 的关卡、蓝图和资产 | 在明确的副本启用 Epic MCP；外部 Agent 直连，或在 5.9 面板以 ACP 启动兼容 Agent | 核对实例与地图后才写；编译、指定包保存重开、PIE，交付包另验 |
| UE6 暂无目标构建 | 交迁移设计；经单独授权才在 UEFN 用 Verse + Scene Graph 重演一个行为 | UEFN 编译、客户端会话只验证 UEFN；UE6 未验证 |
| 已有授权的 UE6 目标构建 | 记录引擎版本/CL、项目副本、受支持的接口；对该实例重新发现，不搬 UE5 清单 | 用同一验收用例在目标构建重跑，按需验证联机、打包和性能 |

## UE5：接入是起点，不是验收

1. **先看发布状态。** Epic 5.8.4 热修复公告为 2026-10-20，5.9 Preview 2 为 2026-11-19（CL 60738873）。本轮没找到 5.9 正式发布证据。相关 MCP/Unreal Assistant 文档标为 Experimental；试 Preview 用副本。[S1–S5]
2. **区分两段连接。** Epic MCP 文档给出本机 Streamable HTTP（示例 `http://127.0.0.1:8000/mcp`）及 SSE，不是 `stdio`。5.9 的 Unreal Assistant 以 ACP 启动兼容 Agent；ACP 的 `stdio` 是面板到 Agent 进程，Agent 操作编辑器仍走 MCP。查实际日志、启用工具集与授权；无认证 MCP 不向外暴露。[S3–S6]
3. **先核对身份。** 对照日志、项目副本和加载地图做无写入核对。5.9 文档给出初始化 `_meta` 的实例对象，不能推定 5.8 有同样字段。握手后分页 `tools/list`，按实际参数 schema 选最小工具。端口监听不证明选中了正确副本。[S3–S4]
4. **把计数分三层。** 默认 Tool Search 下，5.8 为 3 个元工具（`list_toolsets`、`describe_toolset`、`call_tool`），5.9 为 4 个（`list_toolsets`、`describe_toolsets`、`describe_tools`、`call_tool`）。它们不是实际工具总数。较早一次 5.8.0 公开样本复算为 52 个工具集、830 个去重工具；只代表该捕获，不外推其他工程、补丁、客户端权限或 5.9。[S3–S4、S9]
5. **分别证明落盘与行为。** C++ 走项目 UBT/CI；反射、模块、构建规则变更不以 Live Coding 成功代替完整构建。蓝图验编译、获准资产包保存重开、PIE。发布前按项目配方另验目标包；截图不证明落盘，编译不证明玩法。[S7–S8]

## UE6：先移植验收用例，再移植玩法

1. **路线图：11 月改变了兼容前提。** 6 月 22 日曾描述新旧玩法框架并存；11 月 20 日更新为 UE6 从 Early Access 起不含 Blueprint 与旧 Actor Gameplay Framework，玩法用 Verse + Scene Graph。2027 年底是 EA 目标，不是发布承诺。Fortnite 内部移植原型不是通用转换器，移除旧玩法框架也不等于引擎 C++ 被替换。[S10–S11]
2. **开发流、安装包、MCP 清单分别验。** 6 月路线图提到 GitHub 上的 UE6 开发流，本轮没找到公开 UE6 安装版或绑定具体 UE6 构建的官方 MCP 清单。5.9 Preview 从 UE6 分支回移 AI 工具不能替代它。自有目标构建要记录提交/CL、启动结果、项目/会话和该构建实际支持的接口。[S2、S10]
3. **UEFN 有自己的 Agent 接入。** 42.00 发布说明记录 UEFN MCP；文档列出 Verse、Scene Graph/设备、会话等入口。44.00 文档列出 Unreal Assistant 的外部 Agent 入口，并改变部分工具的内部归属。按安装版本与项目实际能力发现工具，别搬 UE5 清单；没有对应工具便用原生编辑器或交人工。[S12–S14]
4. **编译、会话、多人各有证据。** `Build Verse Code → Launch Session → Start Game`，分别留诊断和 Fortnite 客户端行为；不是 UE5 PIE。Scene Graph 组件可在编辑与试玩模式运行，初始化顺序须查对应版本。Test Players 近似空闲玩家，不代替两个可控客户端；分享私人测试版本或测试码要单独获准。[S15–S16]

试点：需要钥匙的门。先抽取输入、状态、依赖、失败和取消条件。无钥匙不开；两名合格玩家在同一测试窗口确实进入处理流程，只开启一次且总共扣一把钥匙；重置后旧任务不能改变下一局。记录会话、两次触发、权威状态和前后钥匙数。Verse 的失败上下文只能回滚可回滚的效果；异步取消不撤销已提交效果，也不保证跨客户端恰好一次。[S17]

## 多 Agent 的任务单

- 人指定目标构建、项目副本、允许写的路径、禁区与可观察的通过条件；Agent 先读再做一个可回退的小改动。
- 实现 Agent 管源码，内容 Agent 管有明确归属的资产包，独立验证 Agent 在干净副本复跑；同一共享 `.uasset`/`.umap` 一个写入者，不用不同端口冒充隔离。
- 集成者按接口、内容、回归顺序合并。交付版本、变更清单、验证日志和复现步骤、未验证项及回滚方法。把描述、等待、审查和返工都计入耗时。

## 可复查来源

| ID | 来源 | 证据对象 |
| --- | --- | --- |
| S1 | [Epic：5.8.4 Hotfix Released](https://forums.unrealengine.com/t/5-8-4-hotfix-released/2842775) | 正式热修复公告 |
| S2 | [Epic：UE 5.9 Preview 2](https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840/42) | Preview、CL 与 UE6 分支工具回移 |
| S3 | [Unreal MCP in Unreal Editor 5.8](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.8&lang=en-US) | 配置与 Tool Search |
| S4 | [Unreal MCP in Unreal Editor 5.9](https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.9&lang=en-US) | Tool Search、Debug 实例信息 |
| S5 | [Run External AI Agents in the Unreal Assistant Panel 5.9](https://dev.epicgames.com/documentation/unreal-engine/run-external-ai-agents-in-the-unreal-assistant-panel-in-unreal-engine?application_version=5.9&lang=en-US) | ACP 入口与授权 |
| S6 | [ACP：Transports](https://agentclientprotocol.com/protocol/v1/transports.md) | ACP 传输；不描述 Unreal MCP |
| S7 | [Compiling Game Projects](https://dev.epicgames.com/documentation/unreal-engine/compiling-game-projects-in-unreal-engine-using-cplusplus?application_version=5.8&lang=en-US) / [Live Coding](https://dev.epicgames.com/documentation/unreal-engine/using-live-coding-to-recompile-unreal-engine-applications-at-runtime?application_version=5.8&lang=en-US) | 构建与运行时补丁 |
| S8 | [Blueprint Editor Cheat Sheet](https://dev.epicgames.com/documentation/unreal-engine/blueprint-editor-cheat-sheet-in-unreal-engine?application_version=5.8&lang=en-US) / [Play and Simulate](https://dev.epicgames.com/documentation/unreal-engine/ineditor-testing-play-and-simulate-in-unreal-engine?application_version=5.8&lang=en-US) | 编译、保存与 PIE |
| S9 | [公开 5.8.0 捕获](https://raw.githubusercontent.com/tc-imba/ue-official-mcp/main/probes/5.8.0.json)，已重算输入 SHA-256 `2b2c42504a9d45115c5140a87ea3237cbf46635458141be3442547f5fc725147` | 第三方捕获；原站文件可变，先核对摘要 |
| S10 | [Epic：The road to Unreal Engine 6](https://www.unrealengine.com/news/the-road-to-ue-6)，2026-06-22 | 发布目标、开发分支、旧路线 |
| S11 | [Epic：An update on Blueprints and the path to UE6](https://www.unrealengine.com/news/an-update-on-blueprints-and-the-path-to-ue6)，[官方 Feed](https://www.unrealengine.com/feed?categories=all&lang=en-US&page=8&tags=news) 标 2026-11-20 | 最新框架路线；含 Early Access |
| S12 | [Epic：42.00 Fortnite Ecosystem Updates](https://dev.epicgames.com/documentation/fortnite/42-00-fortnite-ecosystem-updates-and-release-notes) | UEFN MCP 发布记录 |
| S13 | [Epic：UEFN MCP](https://dev.epicgames.com/documentation/fortnite/uefn-mcp) | UEFN 本机接口和能力 |
| S14 | [Epic：44.00 Fortnite Ecosystem Updates](https://dev.epicgames.com/documentation/fortnite/44-00-fortnite-ecosystem-updates-and-release-notes) | UEFN Assistant 与工具变更 |
| S15 | [Run Your First Verse Program](https://dev.epicgames.com/documentation/fortnite/modify-and-run-your-first-verse-program-in-unreal-editor-for-fortnite) / [Scene Graph Known Issues](https://dev.epicgames.com/documentation/fortnite/scene-graph-known-issues-in-fortnite) | 编译、会话及组件生命周期 |
| S16 | [Multiplayer Previewing](https://dev.epicgames.com/documentation/fortnite/multiplayer-previewing-in-unreal-editor-for-fortnite) / [Adding Playtesters](https://dev.epicgames.com/documentation/fortnite/adding-playtesters-in-fortnite-creative) | 模拟玩家和真客户端的边界 |
| S17 | [Epic：Verse Glossary](https://dev.epicgames.com/documentation/fortnite/verse-glossary) / [Book of Verse：Concurrency](https://verselang.github.io/book/14_concurrency/) | failure、回滚与任务取消 |

复查先看对应版本及更新日期，再查后续公告。查询示例：`site:dev.epicgames.com unreal mcp 5.9 Tool Search`、`site:unrealengine.com update Blueprints path UE6`、`site:dev.epicgames.com UEFN MCP multiplayer previewing`。若官网、公开样本和本机冲突，分别记录，不合成一个总数。
