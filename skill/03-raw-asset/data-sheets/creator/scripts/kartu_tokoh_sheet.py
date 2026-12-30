#!/usr/bin/env python3
"""Rebuild and check the locked kartu tokoh two-variation contact sheet.

Rules: creator/data-sheets-rules.md §9 [LOCKED Skipper 2026-12-26
20:34 WIB] "Oke kunci keduanya sebagai variasi". The two locked
specimens (same figure, Qutuz) live in result/kartu-tokoh/; this
script rebuilds the proof sheet there from those repo
PNGs only, using the typography fonts (Cormorant SC), and checks
that both inputs exist at their locked pixel sizes.

Paths are resolved relative to this script, so the script runs
from any working directory inside a clone of the repo.

Usage: python3 creator/scripts/kartu_tokoh_sheet.py [--check]
  default   rebuild the contact sheet, then check inputs + output
  --check   check inputs + existing sheet only, write nothing
Exit 0 = PASS, 1 = FAIL.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent          # creator/scripts
DATA_SHEETS = HERE.parent.parent                # data-sheets/
RAW_ASSET = DATA_SHEETS.parent                  # 03-raw-asset/
FONT_DIR = RAW_ASSET / "typography" / "result" / "font"

# (path relative to data-sheets/, label, locked (width, height))
VARIATIONS = [
    ("result/kartu-tokoh/20261226-baghdad-data-sheets-t3-kartu-tokoh-panel-lengkung.png",
     "A · OUTLINE TIPIS, WARNA SEDIKIT", (740, 2448)),
    ("result/kartu-tokoh/20261226-baghdad-data-sheets-t3-kartu-tokoh-sketsa-sepia-samping.png",
     "B · AGAK SAMPING, WAJAH LEBIH JELAS", (1216, 1904)),
]
SHEET_REL = ("result/kartu-tokoh/"
             "20261226-umum-data-sheets-contact-sheet-kartu-tokoh-dua-variasi.png")
SHEET_SIZE = (1920, 2210)
TITLE = "KARTU TOKOH — REVISI OUTLINE, WARNA, DAN ARAH WAJAH"


def load_variations():
    """Open both locked PNGs; raise SystemExit(1) on any mismatch."""
    images = []
    for rel, label, expected in VARIATIONS:
        path = DATA_SHEETS / rel
        if not path.is_file():
            print(f"FAIL missing {rel}")
            raise SystemExit(1)
        img = Image.open(path).convert("RGB")
        if img.size != expected:
            print(f"FAIL {rel} is {img.size}, locked size is {expected}")
            raise SystemExit(1)
        print(f"ok {rel} {img.size[0]}x{img.size[1]}")
        images.append((img, label))
    return images


def build_sheet(images):
    """Compose the proof sheet exactly as locked (1920x2210)."""
    width, card_h = 1920, 1980
    height = 170 + card_h + 60
    sheet = Image.new("RGB", (width, height), (243, 234, 216))
    draw = ImageDraw.Draw(sheet)
    font_title = ImageFont.truetype(
        str(FONT_DIR / "cormorant-sc" / "CormorantSC-SemiBold.ttf"), 52)
    font_label = ImageFont.truetype(
        str(FONT_DIR / "cormorant-sc" / "CormorantSC-SemiBold.ttf"), 38)
    draw.text((width // 2, 58), TITLE, font=font_title,
              fill=(59, 44, 30), anchor="mm")
    widths = [int(card_h * img.width / img.height) for img, _ in images]
    x = (width - sum(widths) - 60) // 2
    for (img, label), w in zip(images, widths):
        draw.text((x + w // 2, 138), label, font=font_label,
                  fill=(90, 64, 40), anchor="mm")
        sheet.paste(img.resize((w, card_h), Image.LANCZOS), (x, 170))
        x += w + 60
    return sheet


def main():
    check_only = "--check" in sys.argv[1:]
    images = load_variations()
    sheet_path = DATA_SHEETS / SHEET_REL
    if not check_only:
        sheet = build_sheet(images)
        if sheet.size != SHEET_SIZE:
            print(f"FAIL rebuilt sheet is {sheet.size}, locked {SHEET_SIZE}")
            return 1
        sheet_path.parent.mkdir(parents=True, exist_ok=True)
        sheet.save(sheet_path)
        print(f"wrote {SHEET_REL} {sheet.size[0]}x{sheet.size[1]}")
    if not sheet_path.is_file():
        print(f"FAIL missing {SHEET_REL}")
        return 1
    with Image.open(sheet_path) as sheet:
        if sheet.size != SHEET_SIZE:
            print(f"FAIL {SHEET_REL} is {sheet.size}, locked {SHEET_SIZE}")
            return 1
    print(f"ok {SHEET_REL} {SHEET_SIZE[0]}x{SHEET_SIZE[1]}")
    print("PASS kartu tokoh dua variasi (§9): 2/2 variations + sheet")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
