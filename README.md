# project-sop-bootstrap

为新项目建立开发约定，也可升级或精简已有项目的 AGENTS.md、专项 Skills、文档和质量门禁。换机时可单独[同步全局约定](SKILL.md#同步全局约定)。

## 如何选择

按[分档指南](references/tier-guide.md)选用需要的能力。已有项目保留已确认的决策和有效入口，优先复用现有工具。

- **L1 基础治理**适合小项目。明确项目边界、可执行的检查和实际验收入口。
- **L2 工程协作**适合多模块联调。按需补充模块规则、架构与契约、服务启停、并行工作树及跨端验证。
- **L3 长期演进**适合持续交付。按需维护架构决策、验收基线和存量巡检。

进度文档、交接提醒、Docker、CI 和各专项 Skill 均可独立选用。文档检查使用 Python 标准库，覆盖相对链接、跨页 Markdown 章节、引用路径和 Skill 元数据。

新项目默认推荐[分级交付](references/tier-guide.md#分级交付)，任务分支留在本地。按需启用[提交与合入检查](references/quality-gates.md#提交与合入检查)、[多目标同步](templates/skills/manage-worktree.SKILL.md#主干同步)和[发布与回退](templates/skills/release.SKILL.md)。沿用个人全局授权，仅需单独确认项目新增的权限。

## 安装与使用

### 安装

按你使用的 AI 编码工具，将本仓库克隆或复制到对应的 `skills/project-sop-bootstrap` 目录：

```bash
git clone https://github.com/BigSharkPBH/project-sop-bootstrap.git
```

常见路径示例：
- 项目级：`<your-project>/.agents/skills/project-sop-bootstrap`
- 全局（例如 Antigravity / Gemini / Codex / Claude Code / `cc-switch`）：放入对应工具的全局 `skills/` 目录，或通过 `cc-switch` 直接从本 GitHub 仓库安装与更新。

### 在对话中触发

安装完成后，在目标项目仓库中对 Agent 说：
- “帮我用 `project-sop-bootstrap` 给这个新项目初始化 L1 开发与文档治理骨架”
- “按 `project-sop-bootstrap` 把当前仓库的治理体系从 L1 升级到 L2”
- “用 `project-sop-bootstrap` 精简现有治理规则，保留项目决策和有效门禁，合并重复内容并修复引用。”
- “用 `project-sop-bootstrap` 把我的全局 Agent 约定同步到这台新电脑”
- “用 `project-sop-bootstrap` 对照这个项目最新的协作规则和工程门禁，把通用做法补回 SOP Skill。”

## 许可证

本项目基于 [MIT License](LICENSE) 开源。
