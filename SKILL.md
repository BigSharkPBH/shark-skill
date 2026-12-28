---
name: project-sop-bootstrap
description: 为新项目从零搭建开发流程、文档治理与代码质量 SOP 骨架，或为已有项目补齐并升级（L1→L2→L3）治理体系，同时支持在新电脑同步全局 Agent 约束。在初始化新仓库规范、搭建 AGENTS.md 与文档防漂移机制、升级项目工程治理或新机恢复全局规则时使用。
---

# 项目 SOP 脚手架与治理升级

在目标仓库落地一套轻重相宜、可机检的 AI-Native 开发、文档治理与代码质量体系，同时内置跨项目**全局 Agent 约束模板**以便换机直接继承协作经验。所有模板均与具体业务解耦，落地时按目标项目的技术栈和阶段裁剪。

## 0. 全局 Agent 约定同步（新机恢复 / 独立入口）

当用户要求在新电脑恢复或同步全局 Agent 约束，或在探测阶段发现本机尚未配置全局规则时，可基于 [AGENTS.global.md](templates/AGENTS.global.md) 同步到本机对应工具的全局规则位置：

- **Codex**：`~/.codex/AGENTS.md`
- **Antigravity / Gemini CLI**：探测用户已配置的规则入口（如 `~/.gemini/AGENTS.md` 或 `~/.gemini/GEMINI.md`），沿用实际路径，不创建双份规则。
- **Claude Code**：`~/.claude/CLAUDE.md`

**同步原则**：
- 先探测工具及规则路径，仅在授权范围内写入。已有硬链接时原位更新，核对各入口的文件身份和内容，避免替换文件导致链接断开。
- 目标文件已存在时默认**增量合并或展示差异**，不粗暴覆盖本机既有个人条款。
- 全局规则（用户级协作边界、验证哲学、沟通偏好等）与项目规则（仓库级 `AGENTS.md`）职责分离，不将全局条款重复拷贝进业务仓库。

## 1. 探测目标仓库

先只读检查目标仓库现状，再提问，避免询问已可从文件判断的事实：

- 检查 `git status --short`、根目录结构、包管理或构建文件（如 `package.json`、`pyproject.toml`、`Cargo.toml`、`go.mod`、`pom.xml`）、容器编排（`compose.dev.yml`、`docker-compose*.yml`、`Dockerfile`）及 `.github/workflows/`。
- 检查是否已存在 `AGENTS.md`、`docs/`、`.agents/skills/`、`.agents/hooks.json`、`.codex/hooks.json`、`scripts/docs-check/` 或 `.gitignore`，判断本次是 **新建初始化** 还是 **存量增量升级**。
- 若目标项目包含本地服务/端口需求，只读检查本机端口台账 `~/.project-sop/ports.json`（若存在）及当前活跃 Docker 容器端口，提前掌握已分配的项目端口段（含当前已停机的历史项目）；若台账中某条记录的 `path` 已不存在，记录为“可回收”供访谈时提示，不擅自删除。

**完成标准**：明确目标仓库的语言/框架、单仓或多端形态，以及已存在的治理文件清单。

## 2. 建前轻量访谈

按[分档指南](references/tier-guide.md)和仓库现状复用已确认的决定，仅就仍需用户拍板的事项给出推荐、依据及影响。

1. **治理档位**：默认推荐 **L1（Day 0 最小骨架）**；若已进入多端联调选 **L2**；若需长期演进与巡检选 **L3**。
2. **代码质量门禁**：确认本项目的标准命令入口（Format / Lint / Typecheck / Unit Test / Build），以及是否需要生成最小 CI workflow（`.github/workflows/quality-ci.yml`）。常见技术栈映射见 [质量门禁参考](references/quality-gates.md)。
3. **收尾交接 Hook**（L1 默认推荐）：确认是否启用 Stop Hook 按需提醒核对交接需求，可选 **Codex + Antigravity 双端（推荐）** / 仅 Codex / 仅 Antigravity / 暂不配置。
4. **本地服务运行方式与端口基准段**（L2 必选；L1 若探测到有服务端/前端启动需求可按需选配）：
   - 运行方式默认推荐 **Docker Compose（`compose.dev.yml`）**，便于在 Docker Desktop 中一眼查看运行状态与健康度；桌面端/移动端/纯本地脚本选 **本机直启** 或 **混合模式**（后端与中间件进 Docker，原生端走本机）。
   - **项目端口基准段**：基于 `~/.project-sop/ports.json`（静态台账）与本机活体端口探测，推荐下一个空闲的百位基准段（从 `20100` 起按 `+100` 递增，如 `20100`、`20200`；本项目内 Worktree 槽位默认按 `+10` 偏移），并确认是否将本项目端口段登记到用户本机 `~/.project-sop/ports.json`（默认推荐，便于单机多项目查重）。
5. **已有文件处理**（仅存量仓库）：已有 `AGENTS.md`、`.gitignore`、`hooks.json` 或 `docs/` 时，默认**增量合并、保留有效内容**，不粗暴覆盖。

**完成标准**：目标档位、质量门禁、Hook 范围、运行方式和存量合并方式均已明确。

## 3. 按档位落地骨架

按确认的档位，从 `templates/` 选取对应文件写入目标仓库，并用项目真实信息替换所有 `{{...}}` 占位符。详细文件清单与升级规则见 [分档指南](references/tier-guide.md)。

- **L1（必选基线）**：
  - 根 `AGENTS.md`（基于 [AGENTS.root.md](templates/AGENTS.root.md)）
  - `docs/AGENTS.md`（基于 [docs/AGENTS.md](templates/docs/AGENTS.md)）
  - `docs/开发进度.md`（基于 [progress.md](templates/docs/progress.md)）与 `docs/近期进展.md`（基于 [recent-progress.md](templates/docs/recent-progress.md)）
  - `scripts/docs-check/check_docs.py`（基于 [check_docs.py](templates/scripts/check_docs.py)）
  - 收尾交接 Stop Hook（按确认范围落地）：共享脚本 `scripts/hooks/check_handoff_stop.py`（基于 [check_handoff_stop.py](templates/scripts/check_handoff_stop.py)）+ `.agents/hooks.json`（基于 [antigravity.hooks.json](templates/hooks/antigravity.hooks.json)）和/或 `.codex/hooks.json`（基于 [codex.hooks.json](templates/hooks/codex.hooks.json)）
  - `.gitignore`（追加屏蔽 `temp/`、`logs/`、`handoff.md`、`.env`、`*.local`，启用 Docker 时一并追加 `compose.override.yml`，保留原有条目）与 `.env.example`（缺失时按需列出运行配置键名与用途，不含真实凭据）
  - 按需生成 `.github/workflows/quality-ci.yml`（基于 [quality-ci.yml](templates/ci/quality-ci.yml)）；若 L1 已选配服务启动，同步落地 `start-local-services` 与 `manage-worktree`，仅 Docker 或混合模式生成 `compose.dev.yml`
- **L2（多端/联调成型期）**：
  - 在各子工程/核心模块落地子目录 `AGENTS.md`（基于 [AGENTS.module.md](templates/AGENTS.module.md)）
  - 在 `.agents/skills/` 落地项目专属 Skill 骨架：`<project>-architecture`、`<project>-api-contract`、`start-local-services`、`manage-worktree`（模板在 `templates/skills/`）。按实际场景维护 Skill 索引，补齐引用的架构及契约分册或链接已有正文，删除不适用的示例链接
  - 若选择 Docker Compose 或混合模式，落地开发环境编排 `compose.dev.yml`（基于 [compose.dev.yml](templates/docker/compose.dev.yml)），默认端口变量化、不写死 `container_name`、有状态中间件用 `profiles: ["infra"]` 隔离，天然支持多项目与多 Worktree 并行；同时确保所有需要宿主机访问或调试的服务/中间件在容器内监听 `0.0.0.0` 且通过 `ports:` 显式对外映射宿主机端口（默认 `0.0.0.0`，不用 `expose:` 替代）
  - 按需在 `scripts/docs-check/check_docs.py` 扩展契约或配置键检查
- **本机端口台账登记（用户确认启用时）**：
  - 在用户主目录创建或更新 `~/.project-sop/ports.json`（UTF-8 JSON），以 `projects` 列表或按 `slug` 映射记录 `project`、`slug`、`path`、`port_base`、`slot_step`（默认 `10`）、`services`（各服务相对偏移与默认端口）及 `updated_at`，确保其他项目停机时新项目也不会分配冲突端口段。
- **L3（长期演进/高频交付期）**：
  - 创建 `docs/架构决策/README.md`（ADR 记录规范）与多环境私密索引（`docs/密码/README.md`，只记用途、路径与键名，不存真实值）
  - 落地 `audit-project-docs` 巡检 Skill（基于 [audit-project-docs.SKILL.md](templates/skills/audit-project-docs.SKILL.md)）

**写入原则**：
- 跨项目协作由全局规则维护。未配置全局约定时先核实本地决策与授权边界。根目录统一维护项目边界、质量门禁与按需交接条件，模块只补充特例。
- 只使用实际存在的目录和命令，按目录深度调整相对链接。根规则引用已生成的专项入口。缺失的门禁标明 `待配置` 并记入 `docs/开发进度.md`，不虚构命令。

**完成标准**：选定档位的全部文件已落盘，且所有生成文件中无残留 `{{...}}` 占位符。

## 4. 验收与交付

在目标仓库根目录运行以下核验：

1. 检查是否有未替换的模板变量，保留目标工具自身的表达式。
2. 运行文档防漂移脚本：`python scripts/docs-check/check_docs.py`（退出码必须为 0）。
3. 若启用了 Stop Hook，验证 `scripts/hooks/check_handoff_stop.py` 可正常执行（例如传空 JSON 测试 `--agent antigravity` / `--agent codex` 返回合法 JSON 且退出码为 0），并确认 `hooks.json` 语法无误。
4. 若启用了 Docker Compose，运行 `docker compose -f compose.dev.yml config --quiet` 校验编排语法（若本机未启动 Docker 则做静态核对并说明），并核对所有需宿主机访问/调试的服务启动命令已绑定 `0.0.0.0` 且通过 `ports:` 显式映射宿主机端口；若启用了本机端口台账，确认 `~/.project-sop/ports.json` JSON 语法有效且包含本项目记录。
5. 若已配置 Lint / Test 命令，确认命令入口可执行或明确标注尚未初始化。
6. 若目标仓库托管在 GitHub / GitLab，提醒在仓库设置中开启 PR 合并后自动删除源分支（**Automatically delete head branches**），并建议本地开启 `git config --global fetch.prune true`。
7. 若目标仓库是 Git 仓库且处于命名分支，按项目既有约定执行提交，合入与推送遵循会话授权。

交付遵循全局沟通约定，简述实际生效范围、验证结论和开发入口，说明未启用或待决定事项。
