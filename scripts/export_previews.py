#!/usr/bin/env python3
"""Export PPTX slide previews via PowerPoint COM or LibreOffice."""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def export_with_powerpoint(pptx: Path, out_dir: Path) -> dict:
    try:
        import win32com.client  # type: ignore
    except Exception as exc:  # pragma: no cover - environment dependent
        return {"ok": False, "method": "powerpoint-com", "error": f"win32com unavailable: {exc}"}
    app = None
    try:  # pragma: no cover - environment dependent
        app = win32com.client.Dispatch("PowerPoint.Application")
        app.Visible = 1
        deck = app.Presentations.Open(str(pptx), WithWindow=False)
        out_dir.mkdir(parents=True, exist_ok=True)
        deck.Export(str(out_dir), "PNG")
        deck.Close()
        images = sorted(out_dir.glob("Slide*.PNG")) + sorted(out_dir.glob("Slide*.png"))
        for idx, image in enumerate(images, 1):
            target = out_dir / f"slide-{idx:02d}.png"
            if image.name != target.name:
                image.replace(target)
        return {"ok": True, "method": "powerpoint-com", "images": [str(p) for p in sorted(out_dir.glob("slide-*.png"))]}
    except Exception as exc:
        return {"ok": False, "method": "powerpoint-com", "error": str(exc)}
    finally:
        if app is not None:
            try:
                app.Quit()
            except Exception:
                pass


def libreoffice_executable() -> str | None:
    for name in ["soffice", "libreoffice"]:
        found = shutil.which(name)
        if found:
            return found
    candidates = [
        r"C:\Program Files\LibreOffice\program\soffice.exe",
        r"C:\Program Files (x86)\LibreOffice\program\soffice.exe",
    ]
    for value in candidates:
        if Path(value).exists():
            return value
    return None


def export_with_libreoffice(pptx: Path, out_dir: Path) -> dict:
    exe = libreoffice_executable()
    if not exe:
        return {"ok": False, "method": "libreoffice", "error": "LibreOffice not found"}
    out_dir.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        [exe, "--headless", "--convert-to", "png", "--outdir", str(out_dir), str(pptx)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    images = sorted(out_dir.glob("*.png"))
    for idx, image in enumerate(images, 1):
        target = out_dir / f"slide-{idx:02d}.png"
        if image.name != target.name:
            image.replace(target)
    return {
        "ok": result.returncode == 0 and bool(list(out_dir.glob("slide-*.png"))),
        "method": "libreoffice",
        "stdout": result.stdout.strip(),
        "stderr": result.stderr.strip(),
        "images": [str(p) for p in sorted(out_dir.glob("slide-*.png"))],
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pptx", required=True)
    parser.add_argument("--out-dir", required=True)
    parser.add_argument("--method", choices=["auto", "powerpoint", "libreoffice"], default="auto")
    parser.add_argument("--json", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    pptx = Path(args.pptx).resolve()
    out_dir = Path(args.out_dir).resolve()
    if not pptx.exists():
        print(f"error: file not found: {pptx}", file=sys.stderr)
        return 2
    reports = []
    if args.method in {"auto", "powerpoint"}:
        reports.append(export_with_powerpoint(pptx, out_dir))
        if reports[-1]["ok"]:
            report = reports[-1]
            print(json.dumps(report, indent=2) if args.json else f"Exported previews with {report['method']}: {out_dir}")
            return 0
    if args.method in {"auto", "libreoffice"}:
        reports.append(export_with_libreoffice(pptx, out_dir))
        if reports[-1]["ok"]:
            report = reports[-1]
            print(json.dumps(report, indent=2) if args.json else f"Exported previews with {report['method']}: {out_dir}")
            return 0
    report = {"ok": False, "attempts": reports}
    print(json.dumps(report, indent=2) if args.json else "Preview export failed; use package-only validation or manual PowerPoint review.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
