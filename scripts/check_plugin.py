"""在独立的 CODEX_HOME 中检查本地市场、安装内容和 Codex 实际识别的 Skill。"""

import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "plugins" / "shark-skill"
PLUGIN_ID = "shark-skill@shark-local"


def list_skills(env):
    with subprocess.Popen(
        ["codex", "app-server"], cwd=ROOT, env=env,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, encoding="utf-8",
    ) as server:
        def send(method, params, request_id=None):
            message = {"method": method, "params": params}
            if request_id is not None:
                message["id"] = request_id
            print(json.dumps(message), file=server.stdin, flush=True)
            if request_id is None:
                return
            for line in server.stdout:
                reply = json.loads(line)
                if reply.get("id") == request_id:
                    if "error" in reply:
                        raise RuntimeError(reply["error"])
                    return reply["result"]
            raise RuntimeError(f"Codex 未返回 {method} 的结果")

        send("initialize", {"clientInfo": {"name": "shark_check", "version": "1.0"}}, 1)
        send("initialized", {})
        result = send("skills/list", {"cwds": [str(ROOT)], "forceReload": True}, 2)
        server.stdin.close()
        return result["data"][0]


def main():
    with TemporaryDirectory(prefix="shark-check-") as home:
        env = dict(os.environ, CODEX_HOME=home)

        def plugin(*args):
            output = subprocess.check_output(
                ["codex", "plugin", *args, "--json"], cwd=ROOT, env=env, encoding="utf-8"
            )
            return json.loads(output)

        plugin("marketplace", "add", ".")
        installed = Path(plugin("add", PLUGIN_ID)["installedPath"])
        for source in PACKAGE.rglob("*"):
            if source.is_file():
                relative = source.relative_to(PACKAGE)
                if (installed / relative).read_bytes() != source.read_bytes():
                    raise RuntimeError(f"安装内容不一致，文件为 {relative}")

        data = list_skills(env)
        if data["errors"]:
            raise RuntimeError(data["errors"])
        actual = {
            skill["name"] for skill in data["skills"]
            if skill.get("pluginId") == PLUGIN_ID and skill["enabled"]
        }
        expected = {
            f"shark-skill:{folder.name}" for folder in (PACKAGE / "skills").iterdir()
            if folder.is_dir() and not folder.name.startswith(".")
        }
        if not expected or actual != expected:
            raise RuntimeError(f"目录与已启用 Skill 不一致，差异为 {sorted(actual ^ expected)}")
        print(f"插件安装内容一致，Codex 已识别并启用 {len(actual)} 个 Skill。")


if __name__ == "__main__":
    main()
