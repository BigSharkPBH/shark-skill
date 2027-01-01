# shark-skill

**[0.5.0](plugins/shark-skill/plugin.json) · 22 个 Skill · MIT**

shark-skill 是一个面向 Codex 的开发协作插件。你可以从一个模糊的想法开始，逐步聊清需求、制定计划，再让 Codex 实现、审查和验收。接手已有项目时，也可以直接追踪一次操作、排查故障或回顾上次的进度。

日常只需记住 [Ask Shark](plugins/shark-skill/skills/ask-shark/SKILL.md)。它根据包内各个 Skill 的描述选择合适的入口。你问“该用哪个”，它就给建议。你说“帮我做”，它就在授权范围内处理。

[安装插件](#安装插件) · [第一次使用](#第一次使用) · [全部入口](#全部入口) · [更新插件](#更新插件) · [单独使用项目 SOP](#单独使用项目-sop)

## 安装插件

需要 Git 和支持 `codex plugin` 命令的 Codex CLI。在准备长期保留仓库的目录中执行以下命令。

```powershell
git clone https://github.com/BigSharkPBH/shark-skill.git
cd shark-skill
codex plugin marketplace add .
codex plugin add shark-skill@shark-local
codex plugin list --marketplace shark-local
```

最后一条命令应显示 `shark-skill@shark-local` 和 `installed, enabled`。本地市场 `shark-local` 会记录仓库路径，安装后请保留该目录。安装插件不会自动覆盖你的全局约定或项目文件。

已经克隆了本仓库的用户可以在仓库根目录从 `codex plugin marketplace add .` 开始。原来只安装了 `project-sop-bootstrap` 的用户请先看[旧版迁移说明](#单独使用项目-sop)。

## 第一次使用

在要开发的项目里新开 Codex 对话，试着请 Ask Shark 推荐入口。

```text
$shark-skill:ask-shark 最近打开首页很慢，我该用哪个 Skill？
```

想直接排查问题时，可以限定这次只做诊断。

```text
$shark-skill:ask-shark 帮我查一下首页变慢的原因，先别改代码。
```

后续可以接着说“根据刚才的发现给我一个修复计划”，不用重新选择入口。

想直接了解一个陌生项目，可以在项目目录里单独使用 `how`。它会从当前源码追踪具体操作，在对话里解释结果。

```text
$shark-skill:how 我点发送以后，消息经过哪些地方？什么时候才算保存成功？
```

## 全部入口

下表使用短名称。直接调用时加上插件前缀，例如 `$shark-skill:recall`。点击名称可查看每个 Skill 的完整说明。

### 选择入口与整理需求

| 入口 | 适合的请求 |
| --- | --- |
| [ask-shark](plugins/shark-skill/skills/ask-shark/SKILL.md) | 推荐适合的 Skill，或直接选择并按需使用 |
| [recall](plugins/shark-skill/skills/recall/SKILL.md) | 上次做到哪里了，还有什么没验证 |
| [in-your-own-words](plugins/shark-skill/skills/in-your-own-words/SKILL.md) | 用你的话说说我想解决什么问题 |
| [brainstorming](plugins/shark-skill/skills/brainstorming/SKILL.md) | 我还没想清楚，陪我一次聊一个问题 |
| [sharpen](plugins/shark-skill/skills/sharpen/SKILL.md) | 把这段话整理成能直接交给另一个 AI 的提示词 |
| [planning](plugins/shark-skill/skills/planning/SKILL.md) | 把聊过的内容整理成分阶段、能验收的计划 |

### 理解与改造系统

| 入口 | 适合的请求 |
| --- | --- |
| [how](plugins/shark-skill/skills/how/SKILL.md) | 从一次操作讲清现有功能怎么运行、数据存在哪里、哪个模块负责 |
| [why](plugins/shark-skill/skills/why/SKILL.md) | 查提交和决策记录，解释当初为什么这样设计 |
| [architect](plugins/shark-skill/skills/architect/SKILL.md) | 比较两种模块划分，判断状态由谁负责 |
| [state-model](plugins/shark-skill/skills/state-model/SKILL.md) | 画出订单的状态变化，找出取消和支付同时发生时的冲突 |
| [refactor](plugins/shark-skill/skills/refactor/SKILL.md) | 保持对外行为不变，合并重复逻辑或迁移旧接口 |
| [blast-radius](plugins/shark-skill/skills/blast-radius/SKILL.md) | 改掉这个默认值会影响哪些旧客户端 |
| [diagnosing-bugs](plugins/shark-skill/skills/diagnosing-bugs/SKILL.md) | 定位这次变慢的原因，按要求修复并复测 |

### 评估与验收

| 入口 | 适合的请求 |
| --- | --- |
| [benchmark](plugins/shark-skill/skills/benchmark/SKILL.md) | 公平比较两个方案的性能，判断提速结论是否可信 |
| [test-design](plugins/shark-skill/skills/test-design/SKILL.md) | 设计测试用例，检查测试能否发现目标错误 |
| [code-review](plugins/shark-skill/skills/code-review/SKILL.md) | 只读审查本次改动，指出有证据的回归风险 |
| [verification](plugins/shark-skill/skills/verification/SKILL.md) | 从用户实际使用入口检查结果 |

### 协作与长期维护

| 入口 | 适合的请求 |
| --- | --- |
| [parallel-work](plugins/shark-skill/skills/parallel-work/SKILL.md) | 明确要求多 Agent 分工，或让多个候选独立完成同一任务后择优 |
| [reflect](plugins/shark-skill/skills/reflect/SKILL.md) | 复盘反复纠正的问题，找出可以防止下次重犯的改进 |
| [technical-writing](plugins/shark-skill/skills/technical-writing/SKILL.md) | 为新同事编写上手教程，或检查已有操作指南能否照着做 |
| [project-sop-bootstrap](plugins/shark-skill/skills/project-sop-bootstrap/SKILL.md) | 初始化项目、维护验收流程、升级或精简协作规则、同步全局约定 |
| [maintain-shark](plugins/shark-skill/skills/maintain-shark/SKILL.md) | 整理本插件的职责，借鉴外部 Skill 或按要求调整插件 |

## 更新插件

在已登记到本地市场的仓库根目录执行。先确认当前位于 `main` 分支。如果拉取失败，请先解决 Git 提示的问题，再继续安装。

```powershell
git pull --ff-only origin main
codex plugin add shark-skill@shark-local
codex plugin list --marketplace shark-local --json
```

确认返回的 `version` 与本地[插件清单](plugins/shark-skill/plugin.json)一致，且 `enabled` 为 `true`。在新对话里使用更新后的入口。

## 单独使用项目 SOP

原仓库 `project-sop-bootstrap` 已更名为 `shark-skill`。项目 SOP 保留原名，入口移到 [plugins/shark-skill/skills/project-sop-bootstrap](plugins/shark-skill/skills/project-sop-bootstrap)。仓库根目录现在用于安装整套插件。

- **从旧版迁移到完整插件**。如果旧仓库直接放在工具的 skills 目录里，建议先保留旧副本，在该目录外按[安装插件](#安装插件)的步骤克隆新仓库。两者共存时，用 `$shark-skill:project-sop-bootstrap` 明确选用插件版。
- **只使用项目 SOP**。将上面的子目录完整复制到目标工具的 skills 目录，保留其中的 `SKILL.md`、`references` 和 `templates`。如果通过 cc-switch 等工具管理独立版，请核对其安装来源。独立副本需要单独更新。

只验收当前版本时使用 `verification`。需要让后续接手的人重复验收同一条业务流程时，用 `project-sop-bootstrap` 核对项目已有脚本和文档，按需裁剪[项目验收模板](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/verify-project.SKILL.md)。

[分档指南](plugins/shark-skill/skills/project-sop-bootstrap/references/tier-guide.md) 覆盖 L1 基础治理、L2 工程协作、L3 长期演进。按需选用[质量门禁](plugins/shark-skill/skills/project-sop-bootstrap/references/quality-gates.md)、[分级交付](plugins/shark-skill/skills/project-sop-bootstrap/references/tier-guide.md#分级交付)、[多目标同步](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/manage-worktree.SKILL.md#主干同步)和[发布与回退](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/release.SKILL.md)。同步[全局约定](plugins/shark-skill/skills/project-sop-bootstrap/templates/AGENTS.global.md)是单独任务，安装插件时不会自动覆盖个人设置。

## 维护与验证

- 各入口按需引用[共用证据标准](plugins/shark-skill/skills/verification/references/evidence.md)。只需要判断证据时，直接读取这份参考，避免启动整套验收流程。
- [本地市场清单](.agents/plugins/marketplace.json) 指向 [插件目录](plugins/shark-skill)。新增 Skill 时，在 [skills](plugins/shark-skill/skills) 下建立同名子目录和 SKILL.md。在文件顶部用 `name` 标明名称，用 `description` 写清适用场景与边界。更新安装后，Ask Shark 即可按描述选择，无需修改总入口。上表仅供读者查阅。
- 其他支持独立 Skill 的工具可以一起复制所有 Skill 子目录。保留目录之间的相对位置，方便按需读取。修改源文件后递增[插件版本](plugins/shark-skill/plugin.json)，不要编辑安装缓存。

在仓库根目录用 Python 3 运行[安装检查](scripts/check_plugin.py)。

```powershell
python scripts/check_plugin.py
```

脚本通过临时 `CODEX_HOME` 安装插件，逐文件比对安装副本，并核对 Codex 实际启用的 Skill 名单。检查新入口的选择效果时，再分别用一条应当选中和一条容易误选的请求试用。

## 许可与来源

项目采用 [MIT 许可](LICENSE)。需求整理、代码讲解、工程设计、协作复盘、技术写作与验证等做法参考或改编自 [pstack](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack) 及其本地 Codex 适配版。分发时保留[插件随附的版权与许可声明](plugins/shark-skill/LICENSE)。
