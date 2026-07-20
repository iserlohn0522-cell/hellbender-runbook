#!/usr/bin/env python3
"""Create a project-root Hellbender memory file if it does not already exist."""

from __future__ import annotations

import argparse
from pathlib import Path


TEMPLATE = """# Hellbender Project Memory

## Project Scope

- project name:
- main workload families:
- expected partitions or hardware classes:

## Stable Submission Rules

-

## Resource Heuristics

-

## Failure Patterns and Fixes

-

## Exclusions

- Do not store job IDs, exact timestamps, raw logs, or one-off details.
"""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="Project root directory.")
    parser.add_argument(
        "--filename",
        default=".hellbender-project-memory.md",
        help="Project memory filename.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    root = Path(args.root)

    if not root.exists():
        raise SystemExit(f"Project root does not exist: {root}")
    if not root.is_dir():
        raise SystemExit(f"Project root is not a directory: {root}")

    target = root / args.filename

    if target.exists():
        print(f"Project memory already exists: {target}")
        return

    target.write_text(TEMPLATE, encoding="utf-8")
    print(f"Created project memory: {target}")


if __name__ == "__main__":
    main()
