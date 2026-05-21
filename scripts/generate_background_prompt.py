#!/usr/bin/env python3
"""Generate an imagegen-safe background-only prompt for formal report decks."""

from __future__ import annotations

import argparse


PROFILE_CUES = {
    "academic-defense": "subtle university research cues, clean theorem/method zones, restrained scholarly rhythm",
    "research-report": "subtle lab, experiment, data, and evidence cues with open chart/table zones",
    "engineering-review": "subtle architecture grid, system lines, and technical diagram cues near edges",
    "industrial-project-report": "subtle industrial process, equipment, operations, and timeline cues near edges",
}


def build_prompt(profile: str, topic: str, palette: str, language: str) -> str:
    cues = PROFILE_CUES.get(profile, PROFILE_CUES["engineering-review"])
    topic_line = f"Topic context: {topic}" if topic else "Topic context: formal technical report"
    palette_line = f"Color palette: {palette}" if palette else "Color palette: light canvas, blue-gray accents, charcoal text-safe contrast"
    return "\n".join(
        [
            "Use case: productivity-visual",
            "Asset type: 16:9 academic or industrial formal report PPT background",
            "Primary request: create a restrained background-only slide master for a formal report",
            topic_line,
            f"Scene/backdrop: {cues}",
            "Composition/framing: 16:9, clean title/body/chart/table safe zones, stronger detail near edges/header/footer, quiet center reading area",
            "Style/medium: polished formal report background, precise, restrained, not decorative marketing",
            palette_line,
            f"Language context: {language}",
            "Constraints: no slide-specific claims, no dense text, no labels, no fake charts, no fake UI, no logos unless provided, no watermark",
            "Avoid: busy body zones, heavy shadows, saturated gradients, poster composition, foreground-like diagrams, decorative clutter",
        ]
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", default="engineering-review")
    parser.add_argument("--topic", default="")
    parser.add_argument("--palette", default="")
    parser.add_argument("--language", default="Chinese or English formal report")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    print(build_prompt(args.profile, args.topic, args.palette, args.language))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
