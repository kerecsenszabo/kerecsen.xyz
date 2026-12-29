#!/usr/bin/env python3
"""Install or remove the repository-local git hooks.

Run: python3 scripts/install_git_hooks.py          # enable .githooks
     python3 scripts/install_git_hooks.py --remove # restore default hooks path
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOKS_DIR = ROOT / ".githooks"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--remove",
        action="store_true",
        help="Unset core.hooksPath for this clone.",
    )
    args = parser.parse_args(argv)
    if args.remove:
        subprocess.run(
            ["git", "-C", str(ROOT), "config", "--unset", "core.hooksPath"],
            check=False,
        )
        print("Removed repository-local core.hooksPath.")
        return 0
    if not HOOKS_DIR.is_dir():
        print(f"Missing hooks directory: {HOOKS_DIR}")
        return 1
    for hook in HOOKS_DIR.iterdir():
        if hook.is_file():
            hook.chmod(0o755)
    subprocess.run(
        ["git", "-C", str(ROOT), "config", "core.hooksPath", ".githooks"],
        check=True,
    )
    print("Installed hooks from .githooks (Lifemem CV sync after commit/merge/pull).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
