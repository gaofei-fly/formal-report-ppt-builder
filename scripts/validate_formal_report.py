#!/usr/bin/env python3
"""Validate a formal-report PPTX against editability and delivery gates."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from inspect_pptx import inspect_pptx


def collect_previews(preview_dir: Path | None) -> list[Path]:
    if not preview_dir or not preview_dir.exists():
        return []
    seen: set[str] = set()
    previews: list[Path] = []
    for path in sorted(list(preview_dir.glob("slide-*.png")) + list(preview_dir.glob("Slide*.PNG"))):
        key = str(path.resolve()).lower()
        if key not in seen:
            seen.add(key)
            previews.append(path)
    return previews


def required_term_failures(report: dict, terms: list[str]) -> list[str]:
    text = " ".join(str(slide.get("native_text_preview", "")) for slide in report["slides"])
    return [term for term in terms if term and term not in text]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pptx", required=True)
    parser.add_argument("--qa-dir", required=True)
    parser.add_argument("--preview-dir")
    parser.add_argument("--contact-sheet")
    parser.add_argument("--expect-slides", type=int)
    parser.add_argument("--min-native-objects", type=int, default=3)
    parser.add_argument("--require-native-text", action="store_true", default=True)
    parser.add_argument("--required-term", action="append", default=[])
    parser.add_argument("--allow-missing-previews", action="store_true")
    parser.add_argument("--json", action="store_true")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    pptx = Path(args.pptx).resolve()
    qa_dir = Path(args.qa_dir).resolve()
    qa_dir.mkdir(parents=True, exist_ok=True)
    preview_dir = Path(args.preview_dir).resolve() if args.preview_dir else None
    contact_sheet = Path(args.contact_sheet).resolve() if args.contact_sheet else None

    failures: list[str] = []
    warnings: list[str] = []
    package_report = inspect_pptx(pptx)
    previews = collect_previews(preview_dir)

    if args.expect_slides is not None and package_report["slide_count"] != args.expect_slides:
        failures.append(f"expected {args.expect_slides} slides, found {package_report['slide_count']}")
    if not package_report["is_16_9"]:
        failures.append("deck is not 16:9")
    for slide in package_report["slides"]:
        if slide["native_objects"] < args.min_native_objects:
            failures.append(f"slide {slide['slide']} has only {slide['native_objects']} native objects")
        if args.require_native_text and slide["native_text_runs"] == 0:
            failures.append(f"slide {slide['slide']} has no native text")
        if slide["pictures"] >= 2 and slide["native_objects"] <= 3:
            failures.append(f"slide {slide['slide']} looks like flattened foreground")

    missing_terms = required_term_failures(package_report, args.required_term)
    for term in missing_terms:
        failures.append(f"required term not found as native text: {term}")

    if not previews:
        message = "no preview PNGs found"
        if args.allow_missing_previews:
            warnings.append(message + "; package-only validation used")
        else:
            failures.append(message)
    elif args.expect_slides is not None and len(previews) != args.expect_slides:
        failures.append(f"preview count {len(previews)} does not match expected slide count {args.expect_slides}")

    if contact_sheet and not contact_sheet.exists():
        warnings.append(f"contact sheet not found: {contact_sheet}")

    warnings.extend(package_report.get("warnings", []))
    report = {
        "ok": not failures,
        "pptx": str(pptx),
        "package": package_report,
        "previews": [str(path) for path in previews],
        "contact_sheet": str(contact_sheet) if contact_sheet else None,
        "failures": failures,
        "warnings": warnings,
    }
    report_path = qa_dir / "qa-report.json"
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    summary_path = qa_dir / "qa-summary.md"
    failure_lines = [f"- {item}" for item in failures] if failures else ["- none"]
    warning_lines = [f"- {item}" for item in warnings] if warnings else ["- none"]
    summary_lines = [
        "# QA Summary",
        "",
        f"Status: {'PASS' if report['ok'] else 'FAIL'}",
        f"PPTX: {pptx}",
        f"Slides: {package_report['slide_count']}",
        f"16:9: {package_report['is_16_9']}",
        f"Previews: {len(previews)}",
        f"Contact sheet: {contact_sheet if contact_sheet else 'not provided'}",
        "",
        "## Failures",
        *failure_lines,
        "",
        "## Warnings",
        *warning_lines,
    ]
    summary_path.write_text("\n".join(summary_lines), encoding="utf-8")

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"QA report: {report_path}")
        print(f"QA summary: {summary_path}")
        print(f"Status: {'PASS' if report['ok'] else 'FAIL'}")
        for failure in failures:
            print(f"FAIL: {failure}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
