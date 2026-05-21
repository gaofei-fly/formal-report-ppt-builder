#!/usr/bin/env python3
"""Classify task mode, formal profile, and input roles for hybrid PPT work."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


EXT_ROLES = {
    ".ppt": "source deck",
    ".pptx": "source deck",
    ".pdf": "source deck",
    ".png": "background/style/source image",
    ".jpg": "background/style/source image",
    ".jpeg": "background/style/source image",
    ".svg": "svg asset",
    ".xlsx": "data source",
    ".xls": "data source",
    ".csv": "data source",
    ".tsv": "data source",
    ".md": "content manuscript",
    ".txt": "content manuscript",
    ".docx": "content manuscript",
}


PROFILE_KEYWORDS = [
    ("academic-defense", ["defense", "thesis", "dissertation", "答辩", "论文", "开题"]),
    ("research-report", ["research", "paper", "experiment", "lab", "grant", "研究", "实验", "课题"]),
    ("engineering-review", ["architecture", "system", "algorithm", "design review", "engineering", "架构", "算法", "工程", "技术评审"]),
    ("industrial-project-report", ["industrial", "operation", "manufacturing", "training", "acceptance", "project", "工业", "生产", "运维", "培训", "验收", "项目"]),
]


def classify_mode(prompt: str, files: list[Path]) -> str:
    text = prompt.lower()
    if any(word in text for word in ["rebuild", "convert", "screenshot", "preserve background", "重制", "转换", "截图", "保留背景"]):
        return "rebuild-from-existing"
    if any(word in text for word in ["revise", "edit", "modify", "update", "修改", "调整", "编辑"]):
        return "revise-formal-deck"
    if any(file.suffix.lower() in {".md", ".txt", ".docx"} for file in files) or any(word in text for word in ["manuscript", "article", "speech", "draft", "稿件", "文章", "报告文本"]):
        return "manuscript-to-report"
    return "create-from-brief"


def classify_profile(prompt: str) -> str:
    text = prompt.lower()
    best_profile = "engineering-review"
    best_score = 0
    for profile, keywords in PROFILE_KEYWORDS:
        score = sum(1 for keyword in keywords if keyword.lower() in text)
        if score > best_score:
            best_profile = profile
            best_score = score
    return best_profile


def role_for(path: Path) -> str:
    return EXT_ROLES.get(path.suffix.lower(), "supporting asset")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt", default="", help="User request or task summary.")
    parser.add_argument("--input", nargs="*", default=[], help="Input files or folders.")
    parser.add_argument("--json", action="store_true", help="Print JSON only.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    files = [Path(value) for value in args.input]
    report = {
        "task_mode": classify_mode(args.prompt, files),
        "profile": classify_profile(args.prompt),
        "inputs": [
            {
                "path": str(path),
                "exists": path.exists(),
                "role": role_for(path),
            }
            for path in files
        ],
        "gate_hint": {
            "gate_1_background": bool(re.search(r"background|style|imagegen|背景|风格", args.prompt, re.I)),
            "gate_2_visual_sample": bool(re.search(r"new|create|manuscript|新|生成|稿件|制作|做成", args.prompt, re.I)),
        },
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Task mode: {report['task_mode']}")
        print(f"Profile: {report['profile']}")
        for item in report["inputs"]:
            print(f"- {item['role']}: {item['path']} exists={item['exists']}")
        print(f"Gate 1 background: {report['gate_hint']['gate_1_background']}")
        print(f"Gate 2 visual sample: {report['gate_hint']['gate_2_visual_sample']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
