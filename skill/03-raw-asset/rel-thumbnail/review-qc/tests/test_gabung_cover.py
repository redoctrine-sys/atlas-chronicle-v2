#!/usr/bin/env python3
"""Uji sintetis gabung_cover: multiply, guard --timpa, cek sha256."""
import hashlib
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "creator/scripts"))
import gabung_cover as gc  # noqa: E402


def main():
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        isi = []
        for nama, warna in ((gc.BG, (200, 180, 160)), (gc.WASH, (255, 128, 255))):
            p = d / nama
            p.parent.mkdir()
            Image.new("RGB", gc.KANVAS, warna).save(p, lossless=True)
            isi.append({"name": nama, "sha256": hashlib.sha256(p.read_bytes()).hexdigest()})
        (d / "MANIFEST.json").write_text(json.dumps(isi), encoding="utf-8")
        font, out = d / "font.png", d / "cover.png"
        Image.new("RGB", (200, 100), (0, 0, 0)).save(font)
        arg = ["--font", str(font), "--out", str(out), "--result", str(d)]
        assert gc.main(arg) == 0
        im = Image.open(out)
        assert im.size == gc.KANVAS
        assert im.getpixel((0, 0)) == (200, 90, 160)
        assert im.getpixel((174, 111)) == (0, 0, 0)
        assert im.getpixel((1873, 960)) == (0, 0, 0)
        assert im.getpixel((173, 111)) == im.getpixel((174, 961)) == (200, 90, 160)
        lama = out.read_bytes()
        assert gc.main(arg) == 1 and out.read_bytes() == lama
        assert gc.main(arg + ["--timpa"]) == 0
        isi[0]["sha256"] = "0" * 64
        (d / "MANIFEST.json").write_text(json.dumps(isi), encoding="utf-8")
        assert gc.main(arg + ["--timpa"]) == 1
    print("PASS gabung_cover")


if __name__ == "__main__":
    main()
