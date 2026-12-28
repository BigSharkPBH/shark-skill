---
name: manage-worktree
description: 在 {{PROJECT_NAME}} 并行写入或需要隔离运行环境时创建、配置和回收 Git Worktree。纯只读审查可共享工作区。
---

# 并行工作树管理（Git Worktree）

> 工作树目录约定：统一放在主仓同级集中目录 `../{{PROJECT_SLUG}}.worktrees/<slug>`（禁止建在主仓目录内部）。
> 本项目端口基准段：`{{PORT_BASE}}`（主仓 Slot 0 偏移 `+0`，Worktree Slot `N` 偏移 `+N*10`）。

## 1. 查看现状与分配槽位

仅隔离文件改动时核对工作树和分支后执行第 2 节，跳过端口、环境与服务初始化。运行服务前按需分配槽位。

1. 运行 `git worktree list` 查看已占用的工作树与分支。
2. 选取最小空闲槽位 `N`（从 `1` 起，最多 `9`），计算本槽位各服务宿主机端口：`Slot 0 默认端口 + N * 10`。
3. 检查目标宿主机端口是否被本机其他进程/容器占用（必要时核对 `docker ps` 与 `~/.project-sop/ports.json`）；有冲突则换下一个空闲槽位，不强杀归属不明的进程。

## 2. 创建 Worktree 与短期分支

- 一个 Worktree 绑定一个短期命名分支。

```bash
git worktree add -b feat/<slug> ../{{PROJECT_SLUG}}.worktrees/<slug> main
```

- 如需检出已有远端分支：

```bash
git worktree add ../{{PROJECT_SLUG}}.worktrees/<slug> <branch>
```

## 3. 初始化 Worktree 环境

`git worktree add` 不会复制 Git 忽略的文件与本地依赖，需按以下顺序补齐：

1. **复制并覆写 `.env`（禁止用符号链接共享主仓 `.env`）**：
   - 仅按需加载已授权的本地配置，在工作树 Git 忽略的 `.env` 中按槽位 `N` 覆写差异项：
     - `COMPOSE_PROJECT_NAME={{PROJECT_SLUG}}-wt<N>`
     - 移除或清空 `COMPOSE_PROFILES=infra`（不重复拉起 DB/Redis 容器）
     - 所有应用服务宿主机端口按 `+N*10` 偏移，同步更新前端 `API_BASE_URL`、CORS 白名单等联动地址
     - 数据库连接指向主仓（Slot 0）实例（容器内用 `host.docker.internal:<主仓DB_PORT>`，本机用 `127.0.0.1:<主仓DB_PORT>`），并将数据库名改为独立逻辑库 `{{PROJECT_SLUG}}_wt<N>`（Redis 使用独立 DB index 或 Key 前缀）
2. **数据库逻辑隔离（共享实例策略）**：
   - 确认主仓（Slot 0）基础设施容器已健康运行。
   - 启动会迁移或写库的服务前，创建或核实本槽位的独立逻辑库，按项目约定初始化。
   - 纯前端或只读排查任务可直接复用 Slot 0 后端或只读连接；**严禁两个并行 Worktree 在同一数据库上并发执行不同的 schema migration**。
3. **依赖与启动**：
   - Docker 模式：在工作树目录按 `.agents/skills/start-local-services/SKILL.md` 启动本槽位应用服务（基础镜像层自动复用）。
   - 本机模式：在工作树目录运行包管理器安装依赖（复用 `pnpm` / `uv` / `go` / `cargo` 全局缓存）。
4. **交接文件**：按[跨 Agent 交接](../../../AGENTS.md#跨-agent-交接)判断是否需要更新。

## 4. 合并后“三清”回收

任务分支合入 `main` 后，按顺序完成三项清理：

1. **停服务并释放资源**：只回收本工作树实际创建且已核实归属的资源。未启动服务、未建库时跳过。核对 Compose 项目名后按项目约定停服，按授权回收临时逻辑库，保留共享服务和数据卷。
2. **移除 Worktree**：切回主仓执行 `git worktree remove ../{{PROJECT_SLUG}}.worktrees/<slug>` 与 `git worktree prune`。
3. **删除已合入分支**：执行 `git branch -d <branch>`，远端清理遵循[分支与提交规范](../../../AGENTS.md#分支与提交规范)。
