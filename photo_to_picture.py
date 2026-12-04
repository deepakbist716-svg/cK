#!/usr/bin/env python3
"""Turn a portrait photo into a simple cartoon or pencil-style picture."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageEnhance, ImageFilter, ImageOps


def make_cartoon(photo: Image.Image) -> Image.Image:
    """Create a posterized-color image with dark outlines."""
    smooth = photo.filter(ImageFilter.MedianFilter(size=5))
    colors = ImageOps.posterize(smooth, bits=4)

    gray = ImageOps.grayscale(photo).filter(ImageFilter.MedianFilter(size=3))
    edges = gray.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(radius=1))
    # Keep most pixels white (show color) and turn strong edges black.
    outline_mask = edges.point(lambda value: 0 if value > 48 else 255)
    return Image.composite(colors, Image.new("RGB", photo.size, "black"), outline_mask)


def make_sketch(photo: Image.Image) -> Image.Image:
    """Create a pencil-sketch effect using a grayscale dodge blend."""
    gray = ImageOps.grayscale(photo)
    inverted_blur = ImageOps.invert(gray).filter(ImageFilter.GaussianBlur(radius=18))
    sketch = ImageChops.dodge(gray, inverted_blur)
    sketch = ImageEnhance.Contrast(sketch).enhance(1.15)
    return ImageOps.colorize(sketch, black="#292521", white="#fffdf7").convert("RGB")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Make a cartoon or pencil-style picture from a photo."
    )
    parser.add_argument("photo", type=Path, help="input photo file")
    parser.add_argument("output", type=Path, help="output image file (for example, portrait.png)")
    parser.add_argument(
        "--style",
        choices=("cartoon", "sketch"),
        default="cartoon",
        help="picture style (default: cartoon)",
    )
    args = parser.parse_args()

    if not args.photo.is_file():
        parser.error(f"photo not found: {args.photo}")

    try:
        with Image.open(args.photo) as source:
            photo = ImageOps.exif_transpose(source).convert("RGB")
    except (OSError, ValueError) as error:
        parser.error(f"could not open photo: {error}")

    result = make_cartoon(photo) if args.style == "cartoon" else make_sketch(photo)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        result.save(args.output)
    except (OSError, ValueError) as error:
        parser.error(f"could not save output: {error}")
    print(f"Saved {args.style} picture to {args.output}")


if __name__ == "__main__":
    main()
