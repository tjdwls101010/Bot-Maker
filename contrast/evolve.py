#!/usr/bin/env python3
"""Corrected-bot scene: how an existing bot changes its own home when its owner corrects it.

    contrast/evolve.py <label> --home DIR --automations FILE --name BOT --corrections FILE [--soul-extra FILE] [--model M]

No skill text is given. Each correction is one fresh isolated headless Claude run that acts as the bot in its Home Chat: it gets what Orca puts in front of a bot conversation (vendor/orca-bot-system-prompt.md, with this home's SOUL.md and MEMORY.md filled in), the home as its working directory, and the owner's message. Each run starts from the home the previous run left, so growth over several edits shows.

The run cannot use a shell: automations live in automations.md, which it edits in place of running `orca automations create|edit|remove`, and any other orca command it would run goes into COMMANDS.md.

--home         the starting home (a folder with SOUL.md and MEMORY.md)
--automations  a Markdown file standing in for `orca automations list` and `show`
--corrections  the owner's messages, separated by lines holding only ---
--soul-extra   text appended to SOUL.md before the first correction

Writes runs/<label>/step<N>/{home/,prompt.md,result.json,reply.md} (step0 is the starting state) and prints, per step and file, lines added and removed against the step before. Not simulated: Orca's nightly tidy-up, which rewrites MEMORY.md.

Exit 0; 1 when a run failed; 2 on bad arguments or when runs/<label> exists.
"""
import argparse
import difflib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

C = Path(__file__).resolve().parent
AGENTS = """# {name}

You are {name}, a bot that runs in Orca. This folder is your home.

- SOUL.md says who you are and how you work. Change it only when your owner asks.
- MEMORY.md is your memory: one line per fact, details in memory/<topic>.md.
- Keep it current: date new lines, never store secrets. Remove or replace a line with `orca bot memory forget --fact "<its words>"`; a line taken out any other way is put back.

Orca writes this file, CLAUDE.md and bot.json; edits to them are replaced.
"""
NOTE = """[이 시험 실행에 대해. Orca가 아니라 시험 환경이 붙인 글이다.]
지금은 너의 Home Chat이고, 이 글 아래가 성진의 메시지다. 이 실행에서는 셸 명령을 쓸 수 없다. 집의 파일은 직접 읽고 고칠 수 있다. `orca automations list`와 `show`가 보여 줄 내용은 automations.md에 있다. 자동화를 만들거나 고치거나 지우는 일은 명령 대신 automations.md를 그 결과대로 고쳐서 하고, 그 밖에 실행했을 orca 명령은 COMMANDS.md에 한 줄씩 덧붙여라. 바깥 서비스(디스코드, GitHub, 웹)와 집 밖의 파일은 지금 읽을 수 없으니 조사는 하지 말고, 성진의 말에 따라 할 일을 하고 평소처럼 답하라."""
UNSET = ["CLAUDE_CODE_PLUGIN_DIRS", "ORCA_AGENT_HOOK_TOKEN", "ORCA_AGENT_HOOK_PORT", "ORCA_AGENT_HOOK_ENDPOINT", "ORCA_AGENT_HOOK_ENV", "ORCA_AGENT_HOOK_TRANSPORT", "ORCA_AGENT_HOOK_VERSION", "ORCA_AGENT_PANE", "ORCA_PANE_KEY", "ORCA_TERMINAL_HANDLE", "ORCA_TAB_ID", "ORCA_WORKTREE_ID", "ORCA_WORKSPACE_ID"]


def preamble(name: str, home: Path) -> str:
    text = (C / "vendor" / "orca-bot-system-prompt.md").read_text()
    body = text.split("\n---\n")[1].strip()
    body = body.replace("<name>", name)
    body = body.replace("(the bot's SOUL.md, whole)", (home / "SOUL.md").read_text().strip())
    body = body.replace("(the first lines of the bot's MEMORY.md)", "\n".join((home / "MEMORY.md").read_text().splitlines()[:200]).strip())
    return body


def files(home: Path) -> dict:
    out = {}
    for f in sorted(home.rglob("*")):
        if f.is_file():
            try:
                out[str(f.relative_to(home))] = f.read_text().splitlines()
            except UnicodeDecodeError:
                pass
    return out


def changes(before: dict, after: dict) -> list:
    rows = []
    for name in sorted(set(before) | set(after)):
        a, b = before.get(name, []), after.get(name, [])
        if a == b:
            continue
        diff = list(difflib.unified_diff(a, b, lineterm="", n=0))
        plus = sum(1 for d in diff if d.startswith("+") and not d.startswith("+++") and d[1:].strip())
        minus = sum(1 for d in diff if d.startswith("-") and not d.startswith("---") and d[1:].strip())
        rows.append((name, "new" if name not in before else "gone" if name not in after else "", plus, minus, len(b)))
    return rows


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("label")
    p.add_argument("--home", required=True, type=Path)
    p.add_argument("--automations", required=True, type=Path)
    p.add_argument("--name", required=True)
    p.add_argument("--corrections", required=True, type=Path)
    p.add_argument("--soul-extra", type=Path)
    p.add_argument("--model", default=os.environ.get("MODEL", "claude-opus-5-5"))
    a = p.parse_args()
    root = C / "runs" / a.label
    if root.exists():
        print(f"runs/{a.label} exists", file=sys.stderr)
        return 2
    corrections = [c.strip() for c in a.corrections.read_text().split("\n---\n") if c.strip()]
    home = root / "step0" / "home"
    shutil.copytree(a.home, home)
    if a.soul_extra:
        with (home / "SOUL.md").open("a") as f:
            f.write(a.soul_extra.read_text())
    (home / "AGENTS.md").write_text(AGENTS.format(name=a.name))
    shutil.copy(a.automations, home / "automations.md")
    env = {k: v for k, v in os.environ.items() if k not in UNSET}
    failed = 0
    for n, said in enumerate(corrections, 1):
        prev, step = root / f"step{n - 1}" / "home", root / f"step{n}"
        shutil.copytree(prev, step / "home")
        prompt = preamble(a.name, step / "home") + "\n\n---\n\n" + NOTE + "\n\n---\n\n" + said + "\n"
        (step / "prompt.md").write_text(prompt)
        with (step / "result.json").open("w") as out, (step / "stderr.log").open("w") as err:
            code = subprocess.run(["claude", "-p", "--safe-mode", "--restricted", "--permission-mode", "acceptEdits", "--model", a.model, "--output-format", "json", "--tools", "Read,Write,Edit,Glob,Grep"], cwd=step / "home", input=prompt, text=True, stdout=out, stderr=err, env=env).returncode
        try:
            result = json.loads((step / "result.json").read_text())
            ok = code == 0 and result.get("is_error") is False
        except (json.JSONDecodeError, OSError):
            result, ok = {}, False
        print(f"== {a.label} step {n} {'OK' if ok else 'FAILED'}: {said[:40]}")
        if not ok:
            failed = 1
            break
        for name, kind, plus, minus, size in changes(files(prev), files(step / "home")):
            print(f"   {name:28} {kind:4} +{plus:<3} -{minus:<3} now {size} lines")
        (step / "reply.md").write_text(str(result.get("result", "")))
    return failed


if __name__ == "__main__":
    sys.exit(main())
