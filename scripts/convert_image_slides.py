#!/usr/bin/env python3
"""Delegate PNG slide reconstruction to an editable image-slide converter."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def default_converter() -> Path | None:
    env = os.environ.get("IMAGE_PPT_CONVERTER")
    candidates = []
    if env:
        candidates.append(Path(env))
    home = Path.home()
    candidates.append(home / ".codex" / "skills" / "image-ppt-to-editable-ppt" / "scripts" / "convert_image_ppt.py")
    candidates.append(Path.cwd() / "scripts" / "convert_image_ppt.py")
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", nargs="+", required=True, help="PNG file(s) or folders.")
    parser.add_argument("--output", required=True, help="Output .pptx path.")
    parser.add_argument("--converter-script", help="Explicit convert_image_ppt.py path.")
    parser.add_argument("--foreground-mode", choices=["auto", "svg", "native"], default="auto")
    parser.add_argument("--background-policy", choices=["auto", "shared", "per-slide"], default="auto")
    parser.add_argument("--extra", nargs=argparse.REMAINDER, help="Extra args passed to converter.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    converter = Path(args.converter_script).resolve() if args.converter_script else default_converter()
    if not converter or not converter.exists():
        print(
            "error: editable image-slide converter not found. Set IMAGE_PPT_CONVERTER or pass --converter-script.",
            file=sys.stderr,
        )
        return 2
    command = [
        sys.executable,
        str(converter),
        "--input",
        *args.input,
        "--output",
        args.output,
        "--foreground-mode",
        args.foreground_mode,
        "--background-policy",
        args.background_policy,
    ]
    if args.extra:
        command.extend(args.extra)
    return subprocess.call(command)


if __name__ == "__main__":
    raise SystemExit(main())
