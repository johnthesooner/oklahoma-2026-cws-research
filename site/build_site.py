#!/usr/bin/env python3
"""
Copy the chart the website uses into site/assets/, shrunk for the web.

Run `make site` after `make all` redraws the charts. The original is not changed.
"""
from __future__ import annotations
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
ASSETS = Path(__file__).resolve().parent / "assets"
MAXW = 1100

# (source relative to repo root, destination filename in site/assets/)
PNGS = [
    ("football/charts/03_unit_ranks_over_time.png", "fb_units.png"),
]


def main() -> int:
    ASSETS.mkdir(exist_ok=True)
    total = 0
    for src, dst in PNGS:
        p = ROOT / src
        if not p.exists():
            print(f"  [missing] {src}"); continue
        im = Image.open(p)
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGB")
        if im.width > MAXW:
            h = round(im.height * MAXW / im.width)
            im = im.resize((MAXW, h), Image.LANCZOS)
        out = ASSETS / dst
        im.save(out, optimize=True)
        kb = out.stat().st_size // 1024
        total += kb
        print(f"  {dst:24s} {im.width}x{im.height}  {kb} KB")
    print(f"\nsite/assets/ built — {len(PNGS)} files, ~{total} KB total")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
