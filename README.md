# shark-skill

一套可以一起安装、分别使用的 AI 开发 Skill。不知道用哪个时，可以直接问 [Ask Shark](plugins/shark-skill/skills/ask-shark/SKILL.md)。它会根据包内各个 Skill 的 `description` 选择适合当前目标的能力。你也可以直接使用专项入口。

## 在 Codex 中使用

在仓库根目录执行以下命令。需要提供 `codex plugin` 命令的 Codex CLI。

```powershell
codex plugin marketplace add .
codex plugin add shark-skill@shark-local
codex plugin list --marketplace shark-local
```

在新对话里选择 `shark-skill:ask-shark`。只想知道该用哪个 Skill 时，可以这样问。

```text
$shark-skill:ask-shark 最近打开首页很慢，我该用哪个 Skill？
```

想让它直接处理时，说清希望拿到的结果和范围即可。

```text
$shark-skill:ask-shark 帮我查一下首页变慢的原因，先别改代码。
```

第一种问法只会得到建议。第二种会让助手读取选中 Skill 的指导，直接开展诊断。后续可以接着说“根据刚才的发现给我一个修复计划”，不用重新选择专项入口。

也可以告诉 Ask Shark 你经常重复做的事，或指定一个值得借鉴的外部 Skill。它会对照包内已有能力，建议补充现有 Skill 或新增独立入口。日常使用中遇到值得复用的做法，它会在处理完请求后简短提醒。只有明确要求改包时才修改，日常选择始终限于本包。

想直接了解一个陌生项目，可以在项目目录里单独使用 `how`。它会从当前源码追踪具体操作，在对话里解释结果。

```text
$shark-skill:how 我点发送以后，消息经过哪些地方？什么时候才算保存成功？
```

## 选择入口与整理需求

| 入口 | 适合的请求 |
| --- | --- |
| [ask-shark](plugins/shark-skill/skills/ask-shark/SKILL.md) | 推荐适合的 Skill，或直接选择并按需使用 |
| [recall](plugins/shark-skill/skills/recall/SKILL.md) | 上次做到哪里了，还有什么没验证 |
| [in-your-own-words](plugins/shark-skill/skills/in-your-own-words/SKILL.md) | 用你的话说说我想解决什么问题 |
| [brainstorming](plugins/shark-skill/skills/brainstorming/SKILL.md) | 我还没想清楚，陪我一次聊一个问题 |
| [sharpen](plugins/shark-skill/skills/sharpen/SKILL.md) | 把这段话整理成能直接交给另一个 AI 的提示词 |
| [planning](plugins/shark-skill/skills/planning/SKILL.md) | 把聊过的内容整理成分阶段、能验收的计划 |

## 理解与改造系统

| 入口 | 适合的请求 |
| --- | --- |
| [how](plugins/shark-skill/skills/how/SKILL.md) | 从一次操作讲清现有功能怎么运行、数据存在哪里、哪个模块负责 |
| [why](plugins/shark-skill/skills/why/SKILL.md) | 查提交和决策记录，解释当初为什么这样设计 |
| [architect](plugins/shark-skill/skills/architect/SKILL.md) | 比较两种模块划分，判断状态由谁负责 |
| [state-model](plugins/shark-skill/skills/state-model/SKILL.md) | 画出订单的状态变化，找出取消和支付同时发生时的冲突 |
| [refactor](plugins/shark-skill/skills/refactor/SKILL.md) | 保持对外行为不变，合并重复逻辑或迁移旧接口 |
| [blast-radius](plugins/shark-skill/skills/blast-radius/SKILL.md) | 改掉这个默认值会影响哪些旧客户端 |
| [diagnosing-bugs](plugins/shark-skill/skills/diagnosing-bugs/SKILL.md) | 定位这次变慢的原因，按要求修复并复测 |

## 评估与验收

| 入口 | 适合的请求 |
| --- | --- |
| [benchmark](plugins/shark-skill/skills/benchmark/SKILL.md) | 公平比较两个方案的性能，判断提速结论是否可信 |
| [test-design](plugins/shark-skill/skills/test-design/SKILL.md) | 设计测试用例，检查测试能否发现目标错误 |
| [code-review](plugins/shark-skill/skills/code-review/SKILL.md) | 只读审查本次改动，指出有证据的回归风险 |
| [verification](plugins/shark-skill/skills/verification/SKILL.md) | 从用户实际使用入口检查结果 |

## 协作与长期维护

| 入口 | 适合的请求 |
| --- | --- |
| [parallel-work](plugins/shark-skill/skills/parallel-work/SKILL.md) | 明确要求多 Agent 分工，或让多个候选独立完成同一任务后择优 |
| [reflect](plugins/shark-skill/skills/reflect/SKILL.md) | 复盘反复纠正的问题，找出可以防止下次重犯的改进 |
| [technical-writing](plugins/shark-skill/skills/technical-writing/SKILL.md) | 为新同事编写上手教程，或检查已有操作指南能否照着做 |
| [project-sop-bootstrap](plugins/shark-skill/skills/project-sop-bootstrap/SKILL.md) | 初始化项目、维护验收流程、升级或精简协作规则、同步全局约定 |
| [maintain-shark](plugins/shark-skill/skills/maintain-shark/SKILL.md) | 整理本插件的职责，借鉴外部 Skill 或按要求调整插件 |

## 单独使用项目 SOP

只验收当前版本时使用 `verification`。需要让后续接手的人重复验收同一条业务流程时，用 `project-sop-bootstrap` 核对项目已有脚本和文档，按需裁剪[项目验收模板](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/verify-project.SKILL.md)。

原有入口名 `project-sop-bootstrap` 保持不变。只安装这个 Skill 时，将 [project-sop-bootstrap 整个目录](plugins/shark-skill/skills/project-sop-bootstrap) 放进目标工具的 skills 目录，保留同级的 references 和 templates。已通过 cc-switch 等工具安装独立版时，可以用 `shark-skill:project-sop-bootstrap` 明确选择插件版。两种安装方式各自更新。

[分档指南](plugins/shark-skill/skills/project-sop-bootstrap/references/tier-guide.md) 覆盖 L1 基础治理、L2 工程协作、L3 长期演进。按需选用[质量门禁](plugins/shark-skill/skills/project-sop-bootstrap/references/quality-gates.md)、[分级交付](plugins/shark-skill/skills/project-sop-bootstrap/references/tier-guide.md#分级交付)、[多目标同步](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/manage-worktree.SKILL.md#主干同步)和[发布与回退](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/release.SKILL.md)。同步[全局约定](plugins/shark-skill/skills/project-sop-bootstrap/templates/AGENTS.global.md)是单独任务，安装插件时不会自动覆盖个人设置。

## 维护

- 各入口按需引用[共用证据标准](plugins/shark-skill/skills/verification/references/evidence.md)。只需要判断证据时，直接读取这份参考，避免启动整套验收流程。
- [本地市场清单](.agents/plugins/marketplace.json) 指向 [插件目录](plugins/shark-skill)。新增 Skill 时，在 [skills](plugins/shark-skill/skills) 下建立同名子目录和 SKILL.md。在文件顶部用 `name` 标明名称，用 `description` 写清适用场景与边界。更新安装后，Ask Shark 即可按描述选择，无需修改总入口。上表仅供读者查阅。
- 其他支持独立 Skill 的工具可以一起复制所有 Skill 子目录。保留目录之间的相对位置，方便按需读取。不要编辑安装缓存。
- 修改后用 `python scripts/check_plugin.py` 在临时 Codex 环境验证安装。更新本机版本时递增 [插件版本](plugins/shark-skill/plugin.json)，再执行安装插件的命令。本地市场指向登记时的仓库路径，保持该路径可用。

## 许可与来源

项目采用 [MIT 许可](LICENSE)。需求整理、代码讲解、工程设计、协作复盘、技术写作与验证等做法参考或改编自 [pstack](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack) 及其本地 Codex 适配版。分发时保留[插件随附的版权与许可声明](plugins/shark-skill/LICENSE)。
