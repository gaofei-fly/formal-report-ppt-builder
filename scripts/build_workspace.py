#!/usr/bin/env python3
"""Create a thread-scoped workspace for formal report PPT work."""

from __future__ import annotations

import argparse
import json
import os
import re
import time
from pathlib import Path


DIRS = [
    "input",
    "assets",
    "backgrounds",
    "slides",
    "previews",
    "qa",
    "output",
]


def safe_slug(value: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9._-]+", "-", value.strip()).strip(".-").lower()
    return slug or "formal-report"


def thread_id() -> str:
    raw = os.environ.get("CODEX_THREAD_ID", "").strip()
    if re.fullmatch(r"[A-Za-z0-9._-]+", raw):
        return raw
    return f"manual-{time.strftime('%Y%m%d-%H%M%S')}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-slug", required=True, help="Short task slug.")
    parser.add_argument("--root", default="outputs", help="Workspace root. Default: outputs")
    parser.add_argument("--task-mode", default="", help="create-from-brief, manuscript-to-report, rebuild-from-existing, or revise-formal-deck")
    parser.add_argument("--profile", default="", help="academic-defense, research-report, engineering-review, or industrial-project-report")
    parser.add_argument("--title", default="", help="Human-readable deck title.")
    parser.add_argument("--json", action="store_true", help="Print JSON only.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    base = Path(args.root).resolve() / thread_id() / "formal-report-ppt-builder" / safe_slug(args.task_slug)
    paths = {name: base / name for name in DIRS}
    for path in paths.values():
        path.mkdir(parents=True, exist_ok=True)

    manifest = {
        "workspace": str(base),
        "task_slug": safe_slug(args.task_slug),
        "task_mode": args.task_mode,
        "profile": args.profile,
        "title": args.title,
        "paths": {name: str(path) for name, path in paths.items()},
    }
    manifest_path = base / "workspace-manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    if args.json:
        print(json.dumps(manifest, ensure_ascii=False, indent=2))
    else:
        print(f"Workspace: {base}")
        print(f"Manifest: {manifest_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
