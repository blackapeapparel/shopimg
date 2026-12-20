#!/usr/bin/env python3
"""shopimg: batch-resize product photos to square, padded, web-ready images."""
import argparse
from pathlib import Path
from PIL import Image, ImageColor, ImageOps

EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def process(src: Path, dst: Path, size: int, bg, fmt: str, quality: int) -> None:
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im.thumbnail((size, size), Image.LANCZOS)
        canvas = Image.new("RGB", (size, size), bg)
        canvas.paste(im, ((size - im.width) // 2, (size - im.height) // 2))
        canvas.save(dst, fmt.upper(), quality=quality)


def main() -> None:
    p = argparse.ArgumentParser(description="Batch-resize product photos to squares.")
    p.add_argument("input", type=Path, help="folder containing images")
    p.add_argument("-o", "--output", type=Path, default=Path("output"))
    p.add_argument("--size", type=int, default=1000, help="square size in px")
    p.add_argument("--bg", default="#ffffff", help="background color, e.g. #ffffff")
    p.add_argument("--format", choices=["jpeg", "webp"], default="webp")
    p.add_argument("--quality", type=int, default=85)
    args = p.parse_args()

    bg = ImageColor.getrgb(args.bg)
    args.output.mkdir(parents=True, exist_ok=True)
    ext = ".jpg" if args.format == "jpeg" else ".webp"

    files = [f for f in sorted(args.input.iterdir()) if f.suffix.lower() in EXTS]
    for f in files:
        dst = args.output / (f.stem + ext)
        process(f, dst, args.size, bg, args.format, args.quality)
        print(f"{f.name} -> {dst.name}")
    print(f"Done: {len(files)} image(s).")


if __name__ == "__main__":
    main()
