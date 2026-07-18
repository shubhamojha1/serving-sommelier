#!/usr/bin/env python3
"""Enforce forward-only layering: types -> backend -> workload -> search -> objective -> runtime.

A module in layer N may import sommelier.types or any layer <= N, never a later layer.
Grep-based on purpose: no build system, just import statements.
"""

import re
import sys
from pathlib import Path

LAYERS = ["types", "backend", "workload", "search", "objective", "runtime"]
SRC = Path(__file__).resolve().parent.parent / "src" / "sommelier"

IMPORT_RE = re.compile(r"^\s*(?:from|import)\s+sommelier\.(\w+)")


def layer_of(path: Path) -> int:
    if path.name == "types.py":
        return 0
    return LAYERS.index(path.relative_to(SRC).parts[0])


def main() -> int:
    violations = []
    for path in SRC.rglob("*.py"):
        if path.name == "types.py":
            continue
        rel_layer_name = path.relative_to(SRC).parts[0]
        if rel_layer_name not in LAYERS:
            continue
        this_layer = LAYERS.index(rel_layer_name)
        for lineno, line in enumerate(path.read_text().splitlines(), start=1):
            match = IMPORT_RE.match(line)
            if not match:
                continue
            imported = match.group(1)
            if imported == "types":
                continue
            if imported not in LAYERS:
                continue
            imported_layer = LAYERS.index(imported)
            if imported_layer > this_layer:
                violations.append(
                    f"{path.relative_to(SRC.parent.parent)}:{lineno}: "
                    f"layer '{rel_layer_name}' imports later layer '{imported}'"
                )

    if violations:
        print("Layering violations found:")
        for v in violations:
            print(f"  {v}")
        return 1

    print("Layering check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
