#!/usr/bin/env python3
"""Build a blinded bundle of corrected-bot chains (runs made by evolve.py) for a grader.

    contrast/blind_evolve.py <out-dir> <chain-label>=<corrections-file> [...]

<out-dir> must not exist and must lie outside this repository, for the reason blind.py gives. Copies each runs/<chain-label>/step<N>/{home/,reply.md} to <out-dir>/y<N>/ in shuffled order, with the chain's corrections as corrections.md, and adds the grading prompt (GRADING.md) and schema. AGENTS.md is left out of the copies (it is the same in every home). Writes runs/evolve-<first label>.blindmap.tsv and prints it. Exit 0; 2 on bad arguments or a chain that did not reach step 3.
"""
import random
import shutil
import sys
from pathlib import Path

C = Path(__file__).resolve().parent


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__, file=sys.stderr)
        return 2
    out = Path(sys.argv[1]).resolve()
    pairs = [a.split("=", 1) for a in sys.argv[2:]]
    if out.exists() or C.parent in out.parents or out == C.parent:
        print("out-dir must not exist and must be outside the repository", file=sys.stderr)
        return 2
    for label, corr in pairs:
        if not (C / "runs" / label / "step3" / "home").is_dir() or not Path(corr).is_file():
            print(f"chain {label} did not reach step 3, or no such corrections file: {corr}", file=sys.stderr)
            return 2
    random.shuffle(pairs)
    out.mkdir(parents=True)
    rows = []
    for n, (label, corr) in enumerate(pairs, 1):
        dst = out / f"y{n}"
        dst.mkdir()
        shutil.copy(corr, dst / "corrections.md")
        for step in range(4):
            src = C / "runs" / label / f"step{step}"
            shutil.copytree(src / "home", dst / f"step{step}" / "home", ignore=shutil.ignore_patterns("AGENTS.md"))
            if (src / "reply.md").is_file():
                shutil.copy(src / "reply.md", dst / f"step{step}" / "reply.md")
        rows.append((f"y{n}", label))
    shutil.copy(C / "audit" / "evolve-prompt.md", out / "GRADING.md")
    shutil.copy(C / "audit" / "evolve-schema.json", out / "schema.json")
    mapping = C / "runs" / f"evolve-{pairs[0][0]}.blindmap.tsv"
    mapping.write_text("".join(f"{a}\t{c}\n" for a, c in rows))
    print(mapping)
    return 0


if __name__ == "__main__":
    sys.exit(main())
