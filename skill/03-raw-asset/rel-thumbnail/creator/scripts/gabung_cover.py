#!/usr/bin/env python3
"""Komposit cover Rel Thumbnail: background x wash x font (multiply).

Geometri font diambil dari cover terkunci 2026-12-26, bukan pilihan
baru: layer font 2:1 diubah BICUBIC ke 1700x850, di tengah, naik
40 px (pojok kiri atas 174,111). Dengan tiga layer terkunci hasilnya
sama piksel demi piksel dengan cover di result/gabungan/.

  python3 gabung_cover.py --font LAYER_FONT --out COVER.png [--timpa]

Menulis juga COVER.png.sha256.json (catatan sha256 layer vs MANIFEST).
Background dan wash harus sama sha256 dengan MANIFEST.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

from PIL import Image, ImageChops

RESULT = Path(__file__).resolve().parents[2] / "result"
BG = "background/20261226-umum-rel-thumbnail-background-parchment-polos.webp"
WASH = "wash/20261226-umum-rel-thumbnail-wash-map-kuas-kabur-terkunci.webp"
KANVAS = (2048, 1152)
FONT_UKURAN = (1700, 850)
FONT_POSISI = (174, 111)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def gabung(bg, wash, font):
    """Kembalikan cover RGB dari tiga gambar PIL."""
    for nama, im in (("background", bg), ("wash", wash)):
        if im.size != KANVAS:
            raise ValueError(f"{nama} harus {KANVAS}, bukan {im.size}")
    if font.width != 2 * font.height:
        raise ValueError(f"layer font harus 2:1, bukan {font.size}")
    if "A" in font.getbands() or "transparency" in font.info:
        if font.convert("RGBA").getextrema()[3][0] < 255:
            raise ValueError("layer font harus di atas putih, bukan alpha")
    putih = Image.new("RGB", KANVAS, "white")
    putih.paste(font.convert("RGB").resize(FONT_UKURAN, Image.BICUBIC),
                FONT_POSISI)
    dasar = ImageChops.multiply(bg.convert("RGB"), wash.convert("RGB"))
    return ImageChops.multiply(dasar, putih)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--font", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--timpa", action="store_true")
    ap.add_argument("--result", default=str(RESULT),
                    help="folder layer terkunci + MANIFEST.json")
    a = ap.parse_args(argv)
    out = Path(a.out)
    catatan = out.with_name(out.name + ".sha256.json")
    if out.suffix.lower() != ".png":
        print("FAIL: --out harus .png", file=sys.stderr)
        return 1
    ada = [str(p) for p in (out, catatan) if p.exists()]
    if ada and not a.timpa:
        print("FAIL: sudah ada (pakai --timpa): " + ", ".join(ada),
              file=sys.stderr)
        return 1
    result = Path(a.result)
    manifest = {e["name"]: e["sha256"] for e in json.loads(
        (result / "MANIFEST.json").read_text(encoding="utf-8"))}
    layer = {"background": result / BG, "wash": result / WASH,
             "font": Path(a.font)}
    rekam = {k: {"file": p.name, "sha256": sha(p)} for k, p in layer.items()}
    for k, nama in (("background", BG), ("wash", WASH)):
        if rekam[k]["sha256"] != manifest.get(nama):
            print(f"FAIL: sha256 {k} beda dari MANIFEST", file=sys.stderr)
            return 1
        rekam[k]["cocok_manifest"] = True
    try:
        cover = gabung(*(Image.open(layer[k])
                         for k in ("background", "wash", "font")))
    except ValueError as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1
    cover.save(out)
    rekam["cover"] = {"file": out.name, "sha256": sha(out)}
    catatan.write_text(json.dumps(rekam, indent=1) + "\n", encoding="utf-8")
    print(f"ditulis: {out} + {catatan.name}")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
