# shark-skill

一套可以一起安装、分别使用的 AI 开发 Skill。用 [shark](plugins/shark-skill/skills/shark/SKILL.md) 接续一段从想法到交付的对话，也可以直接选择某个专项入口。全局约定保存个人偏好和授权，项目约定保存业务边界和工程门禁。

## 在 Codex 中使用

在仓库根目录执行以下命令。需要提供 `codex plugin` 命令的 Codex CLI。

```powershell
codex plugin marketplace add .
codex plugin add shark-skill@shark-local
codex plugin list --marketplace shark-local
```

在新对话里自然描述需求，或从 Skill 列表中选择带有 `shark-skill:` 前缀的入口。例如可以这样开场。

```text
$shark-skill:shark 我想做个自己用的待办工具，每天打开就知道先做什么。先聊聊。
```

聊清楚后可以说“按刚才定的范围，给我看第一版计划”，或直接说“按刚才定的第一版实现并验证”。只讨论时方案留在对话里。清晰的小任务可以直接完成。

## 按需选择

| 入口 | 适合的请求 |
| --- | --- |
| [shark](plugins/shark-skill/skills/shark/SKILL.md) | 从当前进展选择下一步，串起需要的专项能力 |
| [in-your-own-words](plugins/shark-skill/skills/in-your-own-words/SKILL.md) | 用你的话说说我想解决什么问题 |
| [brainstorming](plugins/shark-skill/skills/brainstorming/SKILL.md) | 我还没想清楚，陪我一次聊一个问题 |
| [planning](plugins/shark-skill/skills/planning/SKILL.md) | 把聊过的内容整理成分阶段、能验收的计划 |
| [project-sop-bootstrap](plugins/shark-skill/skills/project-sop-bootstrap/SKILL.md) | 初始化项目、升级或精简协作规则、同步全局约定 |
| [architect](plugins/shark-skill/skills/architect/SKILL.md) | 比较两种模块划分，判断状态由谁负责 |
| [blast-radius](plugins/shark-skill/skills/blast-radius/SKILL.md) | 改掉这个默认值会影响哪些旧客户端 |
| [diagnosing-bugs](plugins/shark-skill/skills/diagnosing-bugs/SKILL.md) | 定位这次变慢的原因，按要求修复并复测 |
| [code-review](plugins/shark-skill/skills/code-review/SKILL.md) | 只读审查本次改动，指出有证据的回归风险 |
| [verification](plugins/shark-skill/skills/verification/SKILL.md) | 从用户实际使用入口检查结果 |

## 单独使用项目 SOP

原有入口名 `project-sop-bootstrap` 保持不变。只安装这个 Skill 时，将 [project-sop-bootstrap 整个目录](plugins/shark-skill/skills/project-sop-bootstrap) 放进目标工具的 skills 目录，保留同级的 references 和 templates。已通过 cc-switch 等工具安装独立版时，可以用 `shark-skill:project-sop-bootstrap` 明确选择插件版。两种安装方式各自更新。

[分档指南](plugins/shark-skill/skills/project-sop-bootstrap/references/tier-guide.md) 覆盖 L1 基础治理、L2 工程协作、L3 长期演进。按需选用[质量门禁](plugins/shark-skill/skills/project-sop-bootstrap/references/quality-gates.md)、[分级交付](plugins/shark-skill/skills/project-sop-bootstrap/references/tier-guide.md#分级交付)、[多目标同步](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/manage-worktree.SKILL.md#主干同步)和[发布与回退](plugins/shark-skill/skills/project-sop-bootstrap/templates/skills/release.SKILL.md)。同步[全局约定](plugins/shark-skill/skills/project-sop-bootstrap/templates/AGENTS.global.md)是单独任务，安装插件时不会自动覆盖个人设置。

## 维护

- [本地市场清单](.agents/plugins/marketplace.json) 指向 [插件目录](plugins/shark-skill)。每个 Skill 的正文只维护一份。新增入口时，在 [skills](plugins/shark-skill/skills) 下建同名子目录和 SKILL.md，写清适用场景，按需更新总入口和上表。
- 其他支持独立 Skill 的工具可以一起复制所有 Skill 子目录。保留目录之间的相对位置，方便按需读取。不要编辑安装缓存。
- 修改后用 `python scripts/check_plugin.py` 在临时 Codex 环境验证安装。更新本机版本时递增 [插件版本](plugins/shark-skill/plugin.json)，再执行安装插件的命令。本地市场指向登记时的仓库路径，保持该路径可用。

## 许可与来源

项目采用 [MIT 许可](LICENSE)。复述、架构设计、影响分析、排错与验证等做法参考或改编自 [pstack](https://github.com/cursor/plugins/tree/af458a9b16b38f5777f6961c27cd628910380dfa/pstack) 及其本地 Codex 适配版。分发时保留[插件随附的版权与许可声明](plugins/shark-skill/LICENSE)。
