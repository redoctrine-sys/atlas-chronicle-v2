#!/usr/bin/env python3
"""Jalur render frame peta produksi (05-video-creator).

Link renderer_opsi_c (03-raw-asset/environment, §1M/§1N)
ke produksi: beat peta dari shot-plan (04) dirender di sini,
bukan script lepas. Assembly (07) mengonsumsi frame/segmen
silent + deklarasi/provenance yang ditulis adapter ini;
gate 08 membaca bukti_piksel dari deklarasi itu.

Beat JSON:
{"kode": "P03", "frame_km": 12000, "base": "path/base.png",
 "areas": [{"negara": "abbasid", "rgb": [196,64,38],
            "mask": "path/mask.png"}],
 "labels": [{"kelas": "negara", "teks": "...", "xy": [x, y]}],
 "sungai_mask": "path/sungai.png" (opsional),
 "transisi": "zoom-kontinu"}
Path relatif terhadap file beat JSON. Level dunia
(frame_km >= 8000) wash tint saja tanpa border [LOCKED
Skipper 2026-12-27 18:41]; zoom dekat border opsi C.

Pakai:
  python3 render_frame_peta.py --beat beat.json --out frame.png
Menulis frame.png + frame.deklarasi.json (deklarasi_wash,
deklarasi_layer, bukti_piksel, provenance) dan menolak
(exit 1) bila gate piksel/deklarasi FAIL.
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image

_HERE = os.path.dirname(os.path.abspath(__file__))
_ENV = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset",
    "environment", "creator", "scripts"))
sys.path.insert(0, _ENV)
from renderer_opsi_c import (buat_label_layer, cek_piksel_opsi_c,
                             render_opsi_c)  # noqa: E402
from wash_warna import cek_deklarasi_wash  # noqa: E402


def render_beat_peta(beat, akar="."):
    """Render satu beat peta; kembalikan (frame, deklarasi)."""
    def path(p):
        return p if os.path.isabs(p) else os.path.join(akar, p)

    base = np.asarray(Image.open(path(beat["base"])).convert("RGB"))
    def mask(path_mask):
        im = Image.open(path(path_mask)).convert("L")
        if im.size != (base.shape[1], base.shape[0]):
            im = im.resize((base.shape[1], base.shape[0]),
                           Image.LANCZOS)
        return np.asarray(im) > 127

    areas = [{"negara": a["negara"], "rgb": a["rgb"],
              "mask": mask(a["mask"])} for a in beat["areas"]]
    sungai = None
    if beat.get("sungai_mask"):
        sungai = mask(beat["sungai_mask"])
    hasil = render_opsi_c(
        base, areas, frame_km=beat["frame_km"],
        transisi=beat.get("transisi", "zoom-kontinu"),
        sungai_mask=sungai, labels=beat.get("labels"))
    label_rgba = None
    if beat.get("labels"):
        label_rgba, _ = buat_label_layer(
            beat["labels"], base.shape[:2], beat["frame_km"])
    galat = cek_piksel_opsi_c(
        hasil["frame"], base, areas, sungai_mask=sungai,
        label_rgba=label_rgba, frame_km=beat["frame_km"])
    galat += cek_deklarasi_wash(
        hasil["deklarasi_wash"],
        [a["negara"] for a in areas],
        frame_km=beat["frame_km"])
    if galat:
        raise ValueError("gate frame peta FAIL: " + "; ".join(galat))
    deklarasi = {
        "kode": beat.get("kode"),
        "frame_km": beat["frame_km"],
        "deklarasi_warna": {"wash": hasil["deklarasi_wash"]},
        "deklarasi_layer": hasil["deklarasi_layer"],
        "bukti_piksel": {
            "frame": None, "base": beat["base"],
            "mask": {a["negara"]: a["mask"]
                     for a in beat["areas"]}},
        "provenance": hasil["provenance"],
        "jalur_render": "05-video-creator/motion/creator/"
                        "scripts/render_frame_peta.py -> "
                        "03-raw-asset/environment/creator/"
                        "scripts/renderer_opsi_c.py",
    }
    return hasil["frame"], deklarasi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beat", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.beat, encoding="utf8") as f:
        beat = json.load(f)
    akar = os.path.dirname(os.path.abspath(a.beat))
    try:
        frame, deklarasi = render_beat_peta(beat, akar)
    except (ValueError, KeyError, OSError) as e:
        print("FAIL render_frame_peta:", e, file=sys.stderr)
        return 1
    Image.fromarray(frame).save(a.out)
    deklarasi["bukti_piksel"]["frame"] = os.path.basename(a.out)
    out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
    with open(out_json, "w", encoding="utf8") as f:
        json.dump(deklarasi, f, indent=1, ensure_ascii=False)
    print("PASS", a.out, out_json,
          deklarasi["provenance"]["border"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
