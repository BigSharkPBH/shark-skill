# 按需选择治理能力

档位用于推荐，按项目现状跨档选用，无需凑齐文件。已具备等效入口时沿用。只为实际启用的内容建立引用。

| 档位 | 适用场景 | 建议重点 |
| --- | --- | --- |
| L1 基础治理 | 新项目、小工具 | 根约定、可执行的检查和实际验收 |
| L2 工程协作 | 多模块、跨端联调 | 模块特例、架构与契约、跨工程验证、运行隔离 |
| L3 长期演进 | 持续交付与维护 | 重大取舍、验收基线、长期回归与存量巡检 |

## 分级交付

新项目默认推荐以下方案。根模板已说明分级判断条件，本身不授予合入权限。仅将用户明确同意长期执行且根模板尚未覆盖的授权条款填入根模板的 `{{CONFIRMED_DELIVERY_POLICY}}`，未确认时省去该段。新旧项目均继承全局授权，不重复询问或复制已授权条款。保留项目特有的合入条件，不将单次指令转为长期授权。

按实际主干、目标仓库和保护规则裁剪。无远端时省去同步步骤。必须走 PR 时明确允许推送的分支和目标，沿用审批流程。先核对推送或合入会否触发部署，未经发布授权不得触发。多目标同步可选用[主干同步](../templates/skills/manage-worktree.SKILL.md#主干同步)。

```markdown
以下为本项目长期授权，当前会话另有要求时以当次要求为准。

- 完成任务并通过必要验证后，在本地任务分支自主提交。验证不完整、问题未解决或待验收时保留分支，不合入。
- 任务分支默认只保留在本地。实施、验收、合入或发布授权均不包含推送任务分支。临时备份或创建 PR 涉及推送时，须获该分支和目标仓库的明确授权。
- 架构、权限、数据库等高风险变更须用户明确确认合入。其他新功能、业务逻辑、界面或交互变更，用户明确认可实际成果即授权合入，仅认可方案不算验收。
- 其余低风险任务（如文档、注释、无业务行为变化的工程优化及小修复），用户已批准实施、标准明确且自动验证完整通过时，自动合入并同步主干。
- 本地合入通过检查的候选后，自动且仅将本地主干推送到约定的主干目标。不得用任务分支直接更新远端主干或附带推送标签。逐仓回读一致且必跑检查通过后，回收本任务工作树、临时资源及已合入的本地任务分支。远端删除另按授权处理。
- 推送与合入不含发布授权。部署和发布须在当前会话单独授权。仅在用户已明确授权自动回退且满足全部条件时可直接回退，其他回退须另行确认。
```

## 项目规则与文档

- [根约定](../templates/AGENTS.root.md)保留有依据的项目决策、适用的工程规则、质量门禁和验收要求。按实际入口链接相关文档与项目 Skills。模块有独有约束时才加[模块约定](../templates/AGENTS.module.md)。
- 有正式文档需要治理时使用 [docs/AGENTS.md](../templates/docs/AGENTS.md)。需要跟踪现状或阶段成果时分别选用[开发进度](../templates/docs/progress.md)和[近期进展](../templates/docs/recent-progress.md)，可各自独立。重大架构取舍沿用现有记录或在 docs/架构决策/ 记录背景、选择、依据、代价与取代关系。
- 有文档或项目 Skill 时可将[检查脚本](../templates/scripts/check_docs.py)放入 scripts/docs-check/，在项目根目录执行 `python scripts/docs-check/check_docs.py`。核对相对链接、跨页标题、路径和 Skill 元数据。按[提交与合入检查](quality-gates.md#提交与合入检查)选择检查范围，已有项目按需扩展契约或配置检查。
- 合并 Git 忽略项时保留已有规则，按需追加 `temp/`、`logs/`、`handoff.md`、`.env`、`.env.*`、`*.local` 和 `compose.override.yml`，保留示例文件如 `!.env.example`。区分个人与共享编辑器配置。先查已跟踪文件，不自动取消跟踪。
- 本地私密索引沿用项目位置，新建时默认忽略 `/docs/密码/`，写入前核实忽略生效。检查脚本默认跳过该目录和根目录 handoff.md，路径不同时同步调整。只登记环境、用途、配置路径和准确键名。共享文档链接到正式配置说明，示例只列键名和用途。沿用既有凭据加载方式。

## 专项操作

有重复执行且需要特殊步骤的任务时，在 .agents/skills/ 下按目录名创建 SKILL.md。需要导航时使用[索引模板](../templates/skills/README.md)，只列实际入口。

| 触发条件 | 模板与裁剪 |
| --- | --- |
| 需要追踪模块边界、调用链或状态归属 | [架构](../templates/skills/architecture.SKILL.md) |
| 有跨端、跨服务或公开协议 | [接口契约](../templates/skills/api-contract.SKILL.md) |
| 需要管理本地服务 | [服务启停](../templates/skills/start-local-services.SKILL.md) |
| 并行写入、隔离运行或多目标同步 | [工作树管理](../templates/skills/manage-worktree.SKILL.md)，仅保留适用步骤 |
| 长期核对正式文档和 Skill | [存量巡检](../templates/skills/audit-project-docs.SKILL.md) |
| 反复执行特定业务验收 | 复用现有入口，必要时按[项目验收模板](../templates/skills/verify-project.SKILL.md)补齐可重复执行的步骤 |
| 重复发布、回退或现场核对 | [发布与回退](../templates/skills/release.SKILL.md)，填入实际操作入口，省去未使用的数据库或外部编排步骤 |

架构与契约优先链接现有正文，必要时补对应分册。启停与工作树可独立选用，同时启用时互链，端口与服务清单只维护一处。

## 可选自动化

- **交接提醒**。按授权选择 Codex、Antigravity 或双端。将[共享脚本](../templates/scripts/check_handoff_stop.py)放入 scripts/hooks/，把 [Codex 配置](../templates/hooks/codex.hooks.json)合入 .codex/hooks.json、[Antigravity 配置](../templates/hooks/antigravity.hooks.json)合入 .agents/hooks.json。核对 JSON、脚本相对路径及所选端空输入和重复提醒保护。Hook 仅提醒，是否交接由项目决定。
- **CI**。需要 GitHub Actions 时按[工作流模板](../templates/ci/quality-ci.yml)选取已配置的检查，调整触发分支、工作目录、运行环境和依赖安装步骤，移除未启用的作业。模板默认全量运行，按路径筛选时按[作业选择规则](quality-gates.md#按改动选择作业)补齐比较基线和所需历史。

## 本地运行与端口

- 根据项目沿用 Docker Compose、本机直启或混合模式。新建多服务环境优先推荐 Compose。保留现有项目名、数据卷及可访问范围，不擅自变更暴露面。
- 分配新端口前核对本机进程、Docker 和 `~/.project-sop/ports.json`（如有），包含已停机项目。从 20100 起按 100 选择空闲段，工作树默认按 10 偏移。路径失效只提示可回收。
- 经确认才增量登记本机台账。沿用 UTF-8 JSON 中的 projects 列表或按 slug 映射，记录project、slug、path、port_base、slot_step、services（偏移与默认端口）及 updated_at，核对 JSON 与归属。
- Docker 或混合模式可用[开发编排](../templates/docker/compose.dev.yml)。端口变量化，不固定 container_name，主仓用 infra profile 管理共享基础设施。需要宿主机访问的服务在容器内监听 0.0.0.0，使用 ports 显式映射，按已确认的访问范围选择宿主机绑定地址。执行 `docker compose -f compose.dev.yml config --quiet`。实际启动后从宿主机核对就绪情况。
