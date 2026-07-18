#!/usr/bin/env python3
"""Single entry point: pytest + layering check. Run before every commit."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    steps = [
        [sys.executable, "-m", "pytest"],
        [sys.executable, str(ROOT / "scripts" / "check_layering.py")],
    ]
    for step in steps:
        result = subprocess.run(step, cwd=ROOT)
        if result.returncode != 0:
            return result.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
