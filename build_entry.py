#!/usr/bin/env python3
"""Rebuild entry.png (1024x1024, <=1 MiB) from source.webp deterministically.

Local build step (Pillow). The submitted program is main.ts, which copies
the committed entry.png to the output directory.
"""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
SIZE = 1024
MAX_BYTES = 1_048_576

def main() -> None:
    im = Image.open(HERE / "source.webp").convert("RGBA")
    w, h = im.size
    side = min(w, h)
    im = im.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))
    im = im.resize((SIZE, SIZE), Image.LANCZOS)
    dst = HERE / "entry.png"
    for colors in (256, 192, 128, 96, 64):
        im.quantize(colors=colors, method=Image.FASTOCTREE,
                    dither=Image.FLOYDSTEINBERG).save(dst, format="PNG", optimize=True)
        if dst.stat().st_size <= 900_000:
            break
    check = Image.open(dst); check.verify()
    assert Image.open(dst).size == (SIZE, SIZE)
    assert dst.stat().st_size <= MAX_BYTES
    print(f"entry.png {SIZE}x{SIZE} {dst.stat().st_size} bytes")

if __name__ == "__main__":
    main()
