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

按改动范围、工作目录和已有命令填写根目录门禁，写明哪些改动会触发跨模块检查。子模块只补特有要求。省去不适用项，确有需要但尚未配置的检查标明缺口，不把占位文字当作 CI 命令。

## 2. 实际验收

从项目的真实入口、测试与已确认口径提取可观察的成功条件。只选与项目相关的场景，写明验收入口和预期行为。

| 改动 | 验证重点 |
| --- | --- |
| 局部逻辑 | 定向测试覆盖关键规则、边界和已修复问题 |
| UI 与交互 | 在实际页面操作，展示结果截图或放入已有验收记录 |
| 接口、查询与外部集成 | 从服务入口核对实际请求、返回数据、业务口径和失败行为。外部联调限授权环境 |
| 登录与权限 | 验证身份归属、允许和拒绝路径、最终数据范围 |
| 持久化 | 在隔离环境核对真实读写结果与数据归属 |
| AI 与多轮交互 | 从用户入口用真实模型验证，修复后按原问题与条件复验。连续会话覆盖继承、切换、纠正与失效 |
| 架构调整 | 核对模块职责、调用链、状态归属和最终业务结果 |

已有综合检查覆盖相同范围且条件未变时复用。模拟结果注明边界，真实入口不可用时说明阻塞及未验项。工程检查、业务效果和用户验收分别判断。
