#!/usr/bin/env python3
"""SUPERSEDED 2026-12-28 — jangan jalankan; riwayat saja.

Panel world Mercator palet v4 (vonis Skipper 2026-12-28 "Gapapa")
kini DEM Terrarium murni via render_panel_dem.py:
  render_panel_dem.py --bbox=-180,-58,180,78.37908294932043
      --lebar 2560 --izinkan-unduh --kompat-world-mercator
(vonis Skipper 2026-12-28 09:56: unduh tile DEM world ter-scope
panel world Mercator bukti prolog paket 1; 160 tile z4 x0-15,y2-11.)

File ini jalur lama reproyeksi base world palet v4 terkunci
(NE+SR) Robinson->Mercator, dipakai hanya saat tile DEM z4 belum
ada di cache. Reproyeksi BUKAN lagi jalur panel world; main()
menolak jalan supaya tidak menimpa panel DEM murni bernama sama.
"""
import hashlib, json, math, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
ENV = os.path.join(ROOT, "skill/03-raw-asset/environment/result")
SRC = os.path.join(
    ENV, "base-map/20261227-baghdad-environment-base-map-"
    "palet-v4-world.png")
OUT = os.path.join(
    ENV, "base-map/20261228-baghdad-environment-base-map-"
    "world-mercator-uji.png")
BBOX = [-180.0, -58.0, 180.0, 78.37908294932043]
W, H = 2560, 1440
RX = np.array([1.0000, 0.9986, 0.9954, 0.9900, 0.9822, 0.9730,
               0.9600, 0.9427, 0.9216, 0.8962, 0.8679, 0.8350,
               0.7986, 0.7597, 0.7186, 0.6732, 0.6213, 0.5722,
               0.5322])
RY = np.array([0.0000, 0.0620, 0.1240, 0.1860, 0.2480, 0.3100,
               0.3720, 0.4340, 0.4958, 0.5571, 0.6176, 0.6769,
               0.7346, 0.7903, 0.8435, 0.8936, 0.9394, 0.9761,
               1.0000])
S1 = (2440.0 * 1920 / 2560.0) / (2 * 0.8487 * math.pi)


def merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


def main():
    print("SUPERSEDED: reproyeksi bukan lagi jalur panel world; "
          "pakai render_panel_dem.py --bbox=-180,-58,180,"
          "78.37908294932043 --lebar 2560 --izinkan-unduh "
          "--kompat-world-mercator (DEM Terrarium murni)",
          file=sys.stderr)
    return 2
    src = np.asarray(Image.open(SRC).convert("RGB")).astype(
        np.float32)
    sh, sw = src.shape[:2]
    lon = BBOX[0] + (np.arange(W) + 0.5) / W * (BBOX[2] - BBOX[0])
    mtop, mbot = merc(BBOX[3]), merc(BBOX[1])
    mm = mtop - (np.arange(H) + 0.5) / H * (mtop - mbot)
    lat = np.degrees(np.arctan(np.sinh(mm)))
    # lonlat -> Robinson -> px base world terkunci
    rx = np.interp(np.abs(lat), np.arange(19) * 5.0, RX)
    ry = np.interp(np.abs(lat), np.arange(19) * 5.0, RY)
    xr = 0.8487 * np.radians(lon)[None, :] * rx[:, None]
    yr = 1.3523 * ry * np.sign(lat)
    px = 960.0 + xr * S1
    py = 540.0 - yr[:, None] * S1
    # bilinear sample
    x0 = np.clip(np.floor(px).astype(int), 0, sw - 2)
    y0 = np.clip(np.floor(py).astype(int), 0, sh - 2)
    fx = np.clip(px - x0, 0, 1)[..., None]
    fy = np.clip(py - y0, 0, 1)[..., None]
    out = (src[y0, x0] * (1 - fx) * (1 - fy)
           + src[y0, x0 + 1] * fx * (1 - fy)
           + src[y0 + 1, x0] * (1 - fx) * fy
           + src[y0 + 1, x0 + 1] * fx * fy)
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
    im.save(OUT)
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    meta = {
        "skema": "panel-world-mercator/1", "status": "UJI",
        "bbox_aktual": BBOX, "span_deg": 360.0,
        "panel_px": [W, H], "proyeksi": "mercator",
        "resep": "palet-v4",
        "sumber": "SUPERSEDED: reproyeksi base world palet v4 "
                  "terkunci (NE+SR) Robinson->Mercator; jalur sah "
                  "kini DEM Terrarium murni render_panel_dem.py "
                  "--kompat-world-mercator",
        "vonis": "Skipper 2026-12-28 09:32 Gapapa panel "
                 "world DEM Mercator",
        "sha256": sha,
        "anchor_baghdad_xy": [
            (44.36 - BBOX[0]) / 360.0 * W,
            (mtop - merc(33.31)) / (mtop - mbot) * H],
    }
    with open(OUT.replace(".png", ".meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, indent=1)
    print(OUT, sha, meta["anchor_baghdad_xy"])
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
