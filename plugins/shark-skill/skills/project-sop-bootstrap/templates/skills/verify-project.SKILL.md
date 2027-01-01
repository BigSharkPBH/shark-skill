---
name: verify-{{PROJECT_SLUG}}
description: 在 {{PROJECT_NAME}} 的实际入口重复验证{{BEHAVIOR}}，核对操作结果与失败后的状态。
---

# 验证{{BEHAVIOR}}

## 环境与入口

{{ENTRY_AND_PREREQUISITES}}

{{ISOLATION_AND_DATA_BOUNDARY}}

## 操作与判断

| 场景 | 输入与初始状态 | 真实操作或已有测试入口 | 可观察的结果与副作用 |
| --- | --- | --- | --- |
| {{SCENARIO}} | {{SETUP}} | {{ACTION}} | {{EXPECTED_RESULT}} |

## 重复验证

{{SAFE_CLEANUP_AND_RERUN}}

结果与预期不符时，区分环境问题、步骤过期和功能回退。按已确认的需求判定，保留未通过或无法验证的场景。
