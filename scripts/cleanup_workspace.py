#!/usr/bin/env python3
"""Safely clean a formal-report-ppt-builder workspace while preserving final output."""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


KEEP_DIRS = {"output"}


def is_safe_workspace(path: Path) -> bool:
    parts = path.resolve().parts
    return "outputs" in parts and "formal-report-ppt-builder" in parts and len(parts) >= 4


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", required=True)
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    workspace = Path(args.workspace).resolve()
    if not is_safe_workspace(workspace):
        raise SystemExit(f"Refusing to clean unsafe workspace: {workspace}")
    removed: list[str] = []
    for child in workspace.iterdir():
        if child.name in KEEP_DIRS:
            continue
        removed.append(str(child))
        if not args.dry_run:
            if child.is_dir():
                shutil.rmtree(child)
            else:
                child.unlink()
    print(json.dumps({"workspace": str(workspace), "dry_run": args.dry_run, "removed": removed}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
