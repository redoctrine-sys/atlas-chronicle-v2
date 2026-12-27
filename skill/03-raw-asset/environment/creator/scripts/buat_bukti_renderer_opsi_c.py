#!/usr/bin/env python3
"""Bukti frame renderer opsi C + label terkunci §1H.

Base palet v4 world + mask Cliopatria Abbasid/Mongol 1258
dari result/, label spesifikasi §1H (font typography
terkunci, kota data terkunci). Gate piksel wajib PASS.
Keluar: ~/workspace/your_files/20261227-renderer-opsi-c-bukti-frame.png
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from renderer_opsi_c import (buat_label_layer, cek_piksel_opsi_c,
                             render_opsi_c)

SKILL = os.path.normpath(os.path.join(HERE, "..", "..", "..", ".."))
ENV = os.path.join(SKILL, "03-raw-asset", "environment", "result")
base = np.asarray(Image.open(os.path.join(
    ENV, "base-map",
    "20261227-baghdad-environment-base-map-palet-v4-world.png")
).convert("RGB"))


def mask(nama):
    return np.asarray(Image.open(os.path.join(
        ENV, "mask",
        "20261226-baghdad-environment-mask-%s-1258.png" % nama)
    ).convert("L").resize((1920, 1080))) > 127


areas = [{"negara": "abbasid", "rgb": [196, 64, 38],
          "mask": mask("abbasid")},
         {"negara": "mongol", "rgb": [110, 40, 120],
          "mask": mask("mongol")}]


def px(lon, lat):
    return ((lon + 180) / 360 * 1920, (90 - lat) / 180 * 1080)


labels = [
    {"kelas": "negara", "teks": "Abbasid Caliphate",
     "xy": (1120, 430)},
    {"kelas": "negara", "teks": "Mongol Empire", "xy": (1330, 300)},
    {"kelas": "kota-penting", "teks": "Baghdad",
     "xy": px(44.36, 33.31)},
    {"kelas": "kota-cerita", "teks": "Kirkuk",
     "xy": px(44.39, 35.47)},
    {"kelas": "sungai", "teks": "Tigris R.", "xy": (1215, 385)},
]
hasil = render_opsi_c(base, areas, frame_km=12000, labels=labels)
print(json.dumps(hasil["provenance"], indent=1))
label_rgba, _ = buat_label_layer(labels, (1080, 1920), 12000)
galat = cek_piksel_opsi_c(hasil["frame"], base, areas,
                          label_rgba=label_rgba)
print("gate piksel:", galat or "PASS")
if galat:
    sys.exit(1)
sheet = Image.new("RGB", (2000, 1330), (248, 235, 203))
d = ImageDraw.Draw(sheet)
ft = ImageFont.truetype(os.path.join(
    SKILL, "03-raw-asset", "typography", "result", "font",
    "cormorant-sc", "CormorantSC-Bold.ttf"), 44)
d.text((40, 28), "RENDERER OPSI C - BUKTI FRAME + LABEL TERKUNCI",
       font=ft, fill=(62, 44, 28))
d.text((40, 86), "Font Cormorant SC + Italianno raw-asset, kota "
       "daftar terkunci, gate piksel PASS", font=ft,
       fill=(150, 40, 26))
sheet.paste(Image.fromarray(hasil["frame"]), (40, 150))
out = os.path.expanduser(
    "~/workspace/your_files/20261227-renderer-opsi-c-bukti-frame.png")
sheet.save(out)
print(out)
