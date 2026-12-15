#!/usr/bin/env python3
"""Copy the vendored drawio-skill into the three assistant skill trees.

Source : vendor/drawio-skill/skills/drawio-skill/   (git subtree of the fork)
Targets: .claude/skills/drawio-skill/, .agents/skills/drawio-skill/, .dsh/skills/drawio-skill/

The copy is verbatim (MIT third-party code): never edit the targets, edit the
fork or vendor/ and run this script again.

Usage:
  python3 scripts/sync_drawio.py           # write the three copies
  python3 scripts/sync_drawio.py --check   # exit 1 when a copy differs from vendor/

Update flow:
  git subtree pull --prefix=vendor/drawio-skill drawio <branch> --squash
  python3 scripts/sync_drawio.py
"""
import argparse
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "vendor" / "drawio-skill" / "skills" / "drawio-skill"
TREES = (".claude", ".agents", ".dsh")
NAME = "drawio-skill"
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def files(base):
    out = set()
    for p in base.rglob("*"):
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc" and p.name != ".DS_Store":
            out.add(p.relative_to(base))
    return out


def differences(target):
    if not target.is_dir():
        return ["missing folder"]
    src, dst = files(SOURCE), files(target)
    problems = ["only in vendor: %s" % p for p in sorted(src - dst)]
    problems += ["only in copy: %s" % p for p in sorted(dst - src)]
    problems += ["differs: %s" % p for p in sorted(src & dst)
                 if not filecmp.cmp(SOURCE / p, target / p, shallow=False)]
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="compare only, write nothing")
    args = ap.parse_args()
    if not (SOURCE / "SKILL.md").is_file():
        sys.exit("error: %s/SKILL.md not found; run git subtree add first" % SOURCE.relative_to(ROOT))
    failed = False
    for tree in TREES:
        target = ROOT / tree / "skills" / NAME
        rel = target.relative_to(ROOT)
        if args.check:
            problems = differences(target)
            if problems:
                failed = True
                print("OUT OF SYNC %s (%d)" % (rel, len(problems)))
                for line in problems[:20]:
                    print("  " + line)
            else:
                print("in sync     %s" % rel)
            continue
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(SOURCE, target, ignore=IGNORE)
        print("synced      %s (%d files)" % (rel, len(files(target))))
    if failed:
        print("run: python3 scripts/sync_drawio.py")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
