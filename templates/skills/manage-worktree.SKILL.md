---
name: manage-worktree
description: 在 {{PROJECT_NAME}} 并行写入或需要隔离运行环境时，创建、配置和回收 Git Worktree。纯只读审查可共享工作区。
---

# 并行工作树管理

仅隔离文件改动时执行工作树创建即可，无需初始化端口、数据库或服务。

## 创建工作树

运行 `git worktree list` 核对已有工作树与分支。一个工作树绑定一个短期命名分支。

```bash
# 创建新分支
git worktree add -b feat/<slug> ../{{PROJECT_SLUG}}.worktrees/<slug> main

# 检出已有分支
git worktree add ../{{PROJECT_SLUG}}.worktrees/<slug> <branch>
```

分支类型按[项目约定](../../../AGENTS.md#分支与提交规范)选择。

## 隔离运行环境

- 主仓为 Slot 0，端口基准为 {{PORT_BASE}}。运行服务时从 1–9 选择最小空闲槽位 N，各应用宿主机端口按主仓默认值加 N × 10，核对端口台账、容器与本机进程，冲突时更换槽位。
- 按需补齐本地依赖和授权配置。使用 Git 忽略的独立 .env，不用符号链接共享主仓配置。同步更新端口、API 地址与跨域允许范围。
- 使用 Compose 时设置项目名 `{{PROJECT_SLUG}}-wt<N>`，清空 COMPOSE_PROFILES，不重复启动主仓基础设施。
- 共享数据库实例时，容器经 host.docker.internal、本机经 127.0.0.1 连接主仓端口。启动会写入或迁移的服务前创建或核实独立逻辑库 `{{PROJECT_SLUG}}_wt<N>`，Redis 使用独立 DB 或键前缀。纯前端或只读排查可复用主仓后端或只读连接。
- 使用项目已有服务入口，启动后从宿主机核对就绪状态。

## 合并后回收

按[项目授权](../../../AGENTS.md#分支与提交规范)回收前，确认远端主干已包含本次成果。推送失败或尚未确认时保留现场。无远端项目按本地主干核对。只回收本任务已核实归属的资源。

1. 核对工作树进程或 Compose 项目名，按项目约定停止本槽位服务，按授权回收独立临时逻辑库。未启动服务或未建库时跳过对应操作，保留主仓容器、数据库及数据卷。
2. 确认没有待保留的改动和本地资料后，在主仓执行 `git worktree remove ../{{PROJECT_SLUG}}.worktrees/<slug>` 和 git worktree prune。
3. 执行 `git branch -d <branch>`，远端清理遵循[分支与提交规范](../../../AGENTS.md#分支与提交规范)。
