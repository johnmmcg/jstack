#!/usr/bin/env python3
"""Numbered contact sheet from a folder of images, so someone can pick by number.

Usage: sheet.py FOLDER sheet.jpg [--columns 5] [--cell 360] [--background "#f3efe6"]
"""
import argparse
import pathlib

from PIL import Image, ImageDraw, ImageFont

ap = argparse.ArgumentParser()
ap.add_argument("folder", type=pathlib.Path)
ap.add_argument("sheet", type=pathlib.Path)
ap.add_argument("--columns", type=int, default=5)
ap.add_argument("--cell", type=int, default=360)
ap.add_argument("--background", default="#f3efe6")
a = ap.parse_args()

files = sorted(p for p in a.folder.iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"} and p.resolve() != a.sheet.resolve())
if not files:
    raise SystemExit(f"no images in {a.folder}")

label = 44
columns = min(a.columns, len(files))
rows = -(-len(files) // columns)
sheet = Image.new("RGB", (columns * a.cell, rows * (a.cell + label)), a.background)
draw = ImageDraw.Draw(sheet)
font = ImageFont.load_default(size=22)
for i, path in enumerate(files):
    x, y = i % columns * a.cell, i // columns * (a.cell + label)
    picture = Image.open(path).convert("RGBA")
    picture.thumbnail((a.cell - 16, a.cell - 16))
    sheet.paste(picture, (x + (a.cell - picture.width) // 2, y + (a.cell - picture.height) // 2), picture)
    draw.text((x + 12, y + a.cell + 6), f"{i + 1}. {path.stem}", fill="#1c1a17", font=font)
sheet.save(a.sheet, quality=90)
print(f"{len(files)} images in {a.sheet}")
