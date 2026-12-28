# 通用代码质量门禁参考

在落地根 `AGENTS.md`、子目录 `AGENTS.md` 或 CI 工作流时，按目标项目实际技术栈选取对应命令，确保每个项目只有一套权威命令入口。

## 1. 常见技术栈标准门禁命令映射

| 技术栈 | Format / Lint | Typecheck | Unit / Integration Test | Build |
| --- | --- | --- | --- | --- |
| **Python (uv / ruff / pytest)** | `ruff check .` / `ruff format --check .` | `mypy .` 或 `pyright` | `pytest` | `python -m build`（如发包） |
| **TypeScript / Node (npm / pnpm)** | `pnpm lint`（ESLint / Biome） | `pnpm typecheck`（`tsc --noEmit`） | `pnpm test`（Vitest / Jest） | `pnpm build` |
| **Go** | `gofmt -l .` / `golangci-lint run` | `go vet ./...` | `go test ./...` | `go build ./...` |
| **Rust** | `cargo fmt --check` / `cargo clippy -- -D warnings` | （含在 clippy/check） | `cargo test` | `cargo build --release` |
| **Java (Maven / Gradle)** | `mvn spotless:check` / `./gradlew checkstyleMain` | （编译期检查） | `mvn test` / `./gradlew test` | `mvn package -DskipTests` |

若项目尚未引入某类工具，落地时先填现有命令，缺失项记为 `待配置` 并列入 `docs/开发进度.md`，不虚构不可执行的命令。

## 2. 分层验证策略

以项目根目录确认的门禁为准。开发时优先使用能暴露问题的定向验证，提交前补足对应门禁，CI 按既有工作流运行。条件未变时复用有效结果。

- 局部逻辑用单元测试覆盖关键规则、边界和可复发缺陷。
- 接口、数据读写、权限或外部依赖变化时，覆盖真实或隔离环境中的主路径和相关失败路径。
- 界面或关键用户流程变化时，从实际入口核对可见结果。
- 独立设计审查按全局和项目规则触发，核对原始需求、原生能力、异常与回退路径及验收依据。

## 3. 交付与提交前自检

- 核对暂存区改动归属，保留工作区的无关修改。确认无残留调试输出、临时文件或敏感数据进入提交。
- 按影响核对输入校验、失败处理、已确认替换的旧实现、验证结果和受影响文档。仅在符合项目文档规则时更新近期进展。
