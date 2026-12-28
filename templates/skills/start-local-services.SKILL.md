---
name: start-local-services
description: 启动、重启或停止 {{PROJECT_NAME}} 本地服务，核实工作区归属和宿主机可达性。点名服务只操作该服务。
---

# 本地服务启停

运行方式为 {{RUNTIME_MODE}}。默认以主仓 Slot 0 为准，工作树槽位与端口按[工作树管理](../manage-worktree/SKILL.md)配置。

## 服务清单与默认端口（Slot 0 主仓）

| 服务 | 运行方式 | Compose 服务名 / 目录 | 端口变量（Slot 0 默认） | 启动 / 重启入口 | 就绪检查 |
| --- | --- | --- | --- | --- | --- |
| {{SERVICE_1_NAME}} | {{SERVICE_1_MODE}} | `{{SERVICE_1_TARGET}}` | `{{SERVICE_1_PORT_VAR}}`（`{{SERVICE_1_PORT}}`） | `{{SERVICE_1_CMD}}` | `{{SERVICE_1_HEALTH}}` |

## 环境与操作

- 核对目标工作区、运行配置和端口。端口冲突时查本机进程、容器和端口台账（如有），禁止强杀其他项目、其他工作树或归属不明的进程。
- 使用共享基础设施时确认主仓实例健康，写入或迁移前核对槽位独立逻辑库。
- Docker 服务使用 `compose.dev.yml`。确认 Docker 在线、Compose 项目名（主仓默认 {{PROJECT_SLUG}}）和 profiles。Docker 不可用时说明阻塞，不自动改用本机进程。
- 单个容器服务使用 `up -d --no-deps <service>`、`restart --no-deps <service>` 或 `stop <service>`。Dockerfile 或依赖变化时按需为 `up` 添加 `--build`。本机服务按表中入口操作，仅操作目标工作区进程。

## 就绪与交付

- 容器启动后核对健康状态和端口映射。容器健康但无法访问时优先检查容器内监听地址 `0.0.0.0`、`ports` 映射和服务日志。
- 所有模式均从宿主机实测目标端口或健康端点，停止后核对实际状态。回复说明结果及实际访问地址，异常时说明阻塞与影响。
