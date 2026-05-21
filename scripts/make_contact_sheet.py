#!/usr/bin/env python3
"""Create a contact sheet from slide preview images."""

from __future__ import annotations

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", help="Preview images to include.")
    parser.add_argument("--output", required=True, help="Output PNG path.")
    parser.add_argument("--cols", type=int, default=3)
    parser.add_argument("--thumb-width", type=int, default=480)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    paths = [Path(value).resolve() for value in args.images]
    for path in paths:
        if not path.exists():
            raise FileNotFoundError(path)

    thumbs = []
    for path in paths:
        image = Image.open(path).convert("RGB")
        scale = args.thumb_width / image.width
        thumbs.append(image.resize((args.thumb_width, max(1, round(image.height * scale))), Image.Resampling.LANCZOS))

    tile_w = max(image.width for image in thumbs)
    tile_h = max(image.height for image in thumbs)
    label_h = 42
    pad = 18
    cols = max(1, args.cols)
    rows = math.ceil(len(thumbs) / cols)
    sheet = Image.new("RGB", (cols * tile_w + (cols + 1) * pad, rows * (tile_h + label_h) + (rows + 1) * pad), "white")
    draw = ImageDraw.Draw(sheet)

    for idx, image in enumerate(thumbs):
        row, col = divmod(idx, cols)
        x = pad + col * (tile_w + pad)
        y = pad + row * (tile_h + label_h + pad)
        sheet.paste(image, (x, y))
        draw.text((x + 8, y + tile_h + 12), f"Slide {idx + 1:02d}", fill=(20, 30, 50))

    output = Path(args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(output)
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
