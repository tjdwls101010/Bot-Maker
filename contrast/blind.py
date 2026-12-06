#!/usr/bin/env python3
"""Build a blinded bundle of one label's contrast runs for a grader or a reader.

    contrast/blind.py <label> <out-dir>

<out-dir> must not exist and must lie outside this repository: a read-only grader can read anything under its working directory's tree, and the repository holds prompt.md (its first line names the arm), both skill bodies and the alias map.

Copies, for every OK cell in runs/<label>.done, only work/home/, work/PLAN.md and work/QUESTIONS.md into <out-dir>/x<N>/ in shuffled order, with the cell's task text as TASK.md. Adds vendor/, facts/orca-facts.md, the grading prompt and its schema. Words that would name the arm (audit/mask-terms.txt, one per line, matched without case) are replaced with [masked] in the copies only.

Writes runs/<label>.blindmap.tsv (alias, cell, masked-word count), which stays out of <out-dir>. Prints that path and the aliases. Exit 0; 2 on bad arguments or when a cell in the label FAILED.
"""
import random
import re
import shutil
import sys
from pathlib import Path

C = Path(__file__).resolve().parent


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2
    label, out = sys.argv[1], Path(sys.argv[2]).resolve()
    done = C / "runs" / f"{label}.done"
    if not done.is_file():
        print(f"no runs/{label}.done", file=sys.stderr)
        return 2
    if out.exists() or C.parent in out.parents or out == C.parent:
        print("out-dir must not exist and must be outside the repository", file=sys.stderr)
        return 2
    cells = []
    for line in done.read_text().splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[1] == "FAILED":
            print(f"cell FAILED, rerun it under a new label first: {parts[0]}", file=sys.stderr)
            return 2
        if len(parts) >= 2 and parts[1] == "OK":
            cells.append(parts[0])
    if not cells:
        print("no OK cells", file=sys.stderr)
        return 2
    terms = [t for t in (C / "audit" / "mask-terms.txt").read_text().splitlines() if t.strip()]
    mask = re.compile("|".join(re.escape(t) for t in sorted(terms, key=len, reverse=True)), re.I)
    tasks = sorted((p.stem for p in (C / "tasks").glob("*.md") if p.stem != "common"), key=len, reverse=True)
    common = (C / "tasks" / "common.md").read_text()
    random.shuffle(cells)
    out.mkdir(parents=True)
    rows = []
    for n, cell in enumerate(cells, 1):
        rest = cell[len(label) + 1:]
        task = next(t for t in tasks if rest.startswith(t + "-"))
        src, dst = C / "runs" / cell / "work", out / f"x{n}"
        dst.mkdir()
        shutil.copytree(src / "home", dst / "home")
        for name in ("PLAN.md", "QUESTIONS.md"):
            if (src / name).is_file():
                shutil.copy(src / name, dst / name)
        hits = 0
        for f in dst.rglob("*"):
            if not f.is_file():
                continue
            try:
                text = f.read_text()
            except UnicodeDecodeError:
                continue
            new, k = mask.subn("[masked]", text)
            if k:
                f.write_text(new)
                hits += k
        (dst / "TASK.md").write_text((C / "tasks" / f"{task}.md").read_text().rstrip("\n") + "\n\n" + common)
        rows.append((f"x{n}", cell, hits))
    shutil.copytree(C / "vendor", out / "vendor")
    shutil.copy(C / "facts" / "orca-facts.md", out / "orca-facts.md")
    shutil.copy(C / "audit" / "prompt.md", out / "GRADING.md")
    shutil.copy(C / "audit" / "schema.json", out / "schema.json")
    mapping = C / "runs" / f"{label}.blindmap.tsv"
    mapping.write_text("".join(f"{a}\t{c}\t{h}\n" for a, c, h in rows))
    print(mapping)
    print(" ".join(a for a, _, _ in rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
