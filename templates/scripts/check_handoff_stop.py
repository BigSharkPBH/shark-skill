#!/usr/bin/env python3
"""双端 Stop Hook 仅提示核对交接需求，是否写入由根目录 AGENTS.md 决定。"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

IGNORED_STATUS_PREFIXES = ("temp/", "logs/")
IGNORED_STATUS_FILES = {"handoff.md"}


def emit(agent: str, *, should_continue: bool, reason: str = "") -> int:
    if agent == "antigravity":
        payload = {"decision": "continue", "reason": reason} if should_continue else {"decision": "allow"}
    else:
        payload = {"decision": "block", "reason": reason} if should_continue else {}
    print(json.dumps(payload, ensure_ascii=False))
    return 0


def read_stdin_payload() -> dict:
    raw = sys.stdin.read().strip()
    if not raw:
        return {}
    try:
        data = json.loads(raw)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def run_git(repo_root: Path, *args: str) -> str | None:
    try:
        proc = subprocess.run(
            ["git", *args],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=5,
            check=False,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    if proc.returncode != 0:
        return None
    return proc.stdout


def resolve_repo_root(payload: dict) -> Path | None:
    candidates: list[Path] = []
    cwd = payload.get("cwd")
    if isinstance(cwd, str) and cwd.strip():
        candidates.append(Path(cwd))
    workspace_paths = payload.get("workspacePaths")
    if isinstance(workspace_paths, list):
        for item in workspace_paths:
            if isinstance(item, str) and item.strip():
                candidates.append(Path(item))
    candidates.append(Path(__file__).resolve().parents[2])

    for cand in candidates:
        if not cand.exists():
            continue
        top = run_git(cand, "rev-parse", "--show-toplevel")
        if top:
            return Path(top.strip())
    return None


def has_recent_changes(repo_root: Path, cutoff: float) -> bool:
    # 已提交的 HEAD 可能来自其他任务。只检查当前工作树，使用 NUL 分隔保留中文路径。
    status = run_git(repo_root, "status", "--porcelain=v1", "-z", "--no-renames", "--untracked-files=normal")
    for record in (status or "").split("\0"):
        path = record[3:]
        if not path or path in IGNORED_STATUS_FILES or path.startswith(IGNORED_STATUS_PREFIXES):
            continue
        target = repo_root / path
        try:
            # 删除的文件没有时间戳，使用所在目录的变动时间。
            if not target.exists():
                target = target.parent
            if target.stat().st_mtime > cutoff:
                return True
        except OSError:
            continue
    return False


def check_handoff(agent: str, payload: dict, recent_minutes: int) -> int:
    # 防止无限循环或非正常结束误拦
    if agent == "antigravity":
        if payload.get("continuationActive"):
            return emit(agent, should_continue=False)
        reason_code = payload.get("terminationReason")
        if reason_code and reason_code != "NO_TOOL_CALL":
            return emit(agent, should_continue=False)
    else:
        if payload.get("stop_hook_active"):
            return emit(agent, should_continue=False)

    repo_root = resolve_repo_root(payload)
    if repo_root is None:
        return emit(agent, should_continue=False)

    cutoff = time.time() - recent_minutes * 60
    handoff_path = repo_root / "handoff.md"
    try:
        # 允许两秒文件系统时间戳误差。
        cutoff = max(cutoff, handoff_path.stat().st_mtime + 2.0)
    except FileNotFoundError:
        pass
    except OSError:
        return emit(agent, should_continue=False)

    if not has_recent_changes(repo_root, cutoff):
        return emit(agent, should_continue=False)

    reminder = (
        "工作树近期有未提交改动，可能来自其他任务。请按 `AGENTS.md` 的「跨 Agent 交接」判断。"
        "仅在本任务需要交接时更新 `handoff.md`。只读、无关改动或无后续事项可直接结束，无需解释。"
    )
    return emit(agent, should_continue=True, reason=reminder)


def main() -> int:
    parser = argparse.ArgumentParser(description="Stop Hook 按需提醒核对交接")
    parser.add_argument(
        "--agent",
        choices=("antigravity", "codex"),
        required=True,
        help="调用方 Agent 类型，决定解析与输出协议",
    )
    parser.add_argument(
        "--recent-minutes",
        type=int,
        default=60,
        help="仅检查最近 N 分钟内的未提交改动（默认 60）",
    )
    args = parser.parse_args()

    try:
        payload = read_stdin_payload()
        return check_handoff(args.agent, payload, args.recent_minutes)
    except Exception:
        # 任何异常均 fail-open，绝不阻断用户正常会话
        return emit(args.agent, should_continue=False)


if __name__ == "__main__":
    sys.exit(main())
