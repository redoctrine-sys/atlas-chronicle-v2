#!/usr/bin/env python3
"""Mask wilayah Web-Mercator untuk panel peta (R-14).

buat_mask_wilayah.py menghasilkan mask Robinson satu dunia; mask
itu meleset kalau dipakai di panel Mercator. Skrip ini merasterkan
poligon yang sama langsung ke bbox panel, tanpa mengarang poligon.

Sumber poligon (salah satu):
  --poligon   GeoJSON hasil buat_mask_wilayah.py (bawaan: subset
              Baghdad 1258/1264 di result/mask/), atau
  --cliopatria dataset utuh Cliopatria, untuk pihak/tahun lain;
              nama dataset lewat --pihak id="Name".
Bbox (salah satu):
  --panel-meta <panel>.meta.json dari render_panel_dem.py (boleh
              berulang; satu mask per panel), atau
  --bbox=lon0,lat0,lon1,lat1 --ukuran 2560x1440 (pakai = supaya
              bujur negatif terbaca)

Contoh:
  python3 buat_mask_panel.py --pihak abbasid --tahun 1258 \\
      --panel-meta ../../result/base-map/...span24-uji.meta.json \\
      --out-dir /tmp/mask
  python3 buat_mask_panel.py --cliopatria cliopatria.geojson \\
      --pihak "latin=Latin Empire" --tahun 1204 \\
      --bbox=16,34.5,40,46.2 --ukuran 2560x1440 --out-dir /tmp/mask \\
      --episode konstantinopel

Keluaran per panel: PNG mode L + .meta.json. Field `entri_manifest`
di meta siap disalin ke MANIFEST environment: memuat proyeksi+bbox
yang diwajibkan gate 04/adapter/renderer. Status selalu TEST: mask
belum dikunci (vonis 5 Skipper 2026-12-28).

Butuh numpy + PIL. Tepi mask = tepi poligon sumber (tanpa goyangan
cat air skala dunia); renderer sendiri yang menghaluskannya.
"""
import argparse
import datetime
import hashlib
import json
import math
import os
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from buat_mask_wilayah import (KOREKSI, LICENCE, PETA_NAMA,  # noqa: E402
                               PREFIX, fill_part, ll_parts)
from mask_geo import _bbox_sah, _merc  # noqa: E402

RESULT = pathlib.Path(__file__).resolve().parents[2] / "result" / "mask"
POLIGON = RESULT / f"{PREFIX}-poligon-sumber.geojson"
SS = 2
LAT_MAKS = 85.05


def pilih_fitur(features, cid, nama, tahun):
    """Satu fitur untuk pihak+tahun; tidak ada = galat, bukan
    snapshot tahun terdekat diam-diam."""
    def punya(p):
        if p.get("id_kanonik") is not None:  # subset repo
            return p["id_kanonik"] == cid and p["tahun_irisan"] == tahun
        return (p.get("Name") == nama and p.get("Type") == "POLITY"
                and p["FromYear"] <= tahun <= p["ToYear"])
    cocok = [f for f in features if punya(f["properties"])]
    if len(cocok) != 1:
        ada = sorted({
            "%s %s" % (p.get("id_kanonik"), p.get("tahun_irisan"))
            if p.get("id_kanonik") is not None else
            "%s-%s" % (p["FromYear"], p["ToYear"])
            for p in (f["properties"] for f in features)
            if p.get("id_kanonik") == cid or p.get("Name") == nama})
        raise ValueError(
            "%s %d: %d poligon cocok di sumber (tersedia: %s); "
            "poligon tidak dikarang" % (cid, tahun, len(cocok),
                                        ", ".join(ada) or "tidak ada"))
    return cocok[0]


def raster(geometri, bbox, ukuran, potong=None):
    """Poligon lon/lat -> mask L Mercator bbox pada `ukuran`."""
    w, h = ukuran[0] * SS, ukuran[1] * SS
    atas, bawah = _merc(bbox[3]), _merc(bbox[1])

    def px(titik, geser):
        lat = np.clip(titik[:, 1], -LAT_MAKS, LAT_MAKS)
        return np.column_stack([
            (titik[:, 0] + geser - bbox[0]) / (bbox[2] - bbox[0]) * w,
            (atas - np.arcsinh(np.tan(np.radians(lat))))
            / (atas - bawah) * h])

    kanvas = Image.new("L", (w, h), 0)
    for luar, lubang in ll_parts(geometri):
        # poligon yang melewati 180 derajat digambar ulang tergeser
        for geser in (-360.0, 0.0, 360.0):
            if luar[:, 0].max() + geser < bbox[0] \
                    or luar[:, 0].min() + geser > bbox[2]:
                continue
            fill_part(kanvas, px(luar, geser),
                      [px(x, geser) for x in lubang])
    if potong:
        lon, lat = potong
        x, y = px(np.array([[lon, lat]], float), 0.0)[0]
        if x < w and y > 0:
            kanvas.paste(0, (max(0, round(x)), 0, w,
                             min(h, max(0, round(y)))))
    return kanvas.resize(ukuran, Image.BOX)


def panel_dari_meta(path):
    m = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    return m["bbox"], tuple(m["panel_px"]), m.get("nama") or \
        pathlib.Path(path).name.split(".")[0]


def buat(fitur, cid, tahun, bbox, ukuran, label, out_dir, episode,
         tanggal, sumber):
    # Suriah dilepas dari mamluk 1258 (sama dengan mask Robinson).
    potong = (33.5, 31.6) if (cid, tahun) == ("mamluk", 1258) else None
    im = raster(fitur["geometry"], bbox, ukuran, potong)
    isi = np.asarray(im) > 127
    if not isi.any():
        raise ValueError("%s %d tidak menyentuh panel %s"
                         % (cid, tahun, label))
    nama = "%s-%s-environment-mask-%s-%d-mercator-%s.png" % (
        tanggal, episode, cid, tahun, label)
    path = pathlib.Path(out_dir) / nama
    im.save(path, optimize=True)
    p = fitur["properties"]
    data = path.read_bytes()
    entri = {
        "name": "mask/" + nama, "size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
        "licence": LICENCE,
        "status": "[TEST pending Skipper] mask Mercator per panel; "
                  "belum vonis mata, belum dikunci",
        "status_kunci": "TEST",
        "source": "creator/scripts/buat_mask_panel.py dari " + sumber,
        "proyeksi": "mercator", "bbox": [float(x) for x in bbox]}
    meta = {
        "id_kanonik": cid, "tahun_irisan": tahun,
        "nama_cliopatria": p.get("nama_cliopatria") or p.get("Name"),
        "from_year": p.get("from_year", p.get("FromYear")),
        "to_year": p.get("to_year", p.get("ToYear")),
        "koreksi": KOREKSI.get((cid, tahun), ""),
        "ukuran_px": list(ukuran), "panel": label,
        "px_penuh": int(isi.sum()), "entri_manifest": entri}
    path.with_suffix(".meta.json").write_text(json.dumps(
        meta, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pihak", action="append", required=True,
                    help='id kanonik, atau id="Name" Cliopatria')
    ap.add_argument("--tahun", type=int, required=True)
    ap.add_argument("--poligon", default=str(POLIGON))
    ap.add_argument("--cliopatria")
    ap.add_argument("--panel-meta", action="append", default=[])
    ap.add_argument("--bbox")
    ap.add_argument("--ukuran", default="2560x1440")
    ap.add_argument("--episode", default="baghdad")
    ap.add_argument("--tanggal", default=None,
                    help="YYYYMMDD nama file; bawaan hari ini")
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    try:
        sumber = a.cliopatria or a.poligon
        fitur = json.loads(pathlib.Path(sumber).read_text(
            encoding="utf-8"))["features"]
        panel = [panel_dari_meta(m) for m in a.panel_meta]
        if a.bbox:
            b = [float(x) for x in a.bbox.split(",")]
            uk = tuple(int(x) for x in a.ukuran.lower().split("x"))
            panel.append((b, uk, "bbox-%d" % round(b[2] - b[0])))
        if not panel:
            raise ValueError("beri --panel-meta atau --bbox")
        for b, uk, label in panel:
            if not _bbox_sah(b) or len(uk) != 2 or min(uk) < 16:
                raise ValueError("panel %s bbox/ukuran tidak sah: "
                                 "%r %r" % (label, b, uk))
        os.makedirs(a.out_dir, exist_ok=True)
        tanggal = a.tanggal or datetime.date.today().strftime("%Y%m%d")
        for ph in a.pihak:
            cid, _, nama = ph.partition("=")
            f = pilih_fitur(fitur, cid, nama or PETA_NAMA.get(cid),
                            a.tahun)
            for b, uk, label in panel:
                print("TEST", buat(f, cid, a.tahun, b, uk, label,
                                   a.out_dir, a.episode, tanggal,
                                   pathlib.Path(sumber).name))
    except (ValueError, OSError, KeyError) as e:
        print("FAIL buat_mask_panel:", e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
