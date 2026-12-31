#!/usr/bin/env python3
"""Fixture renderer opsi C + gate piksel (§1M/§1N).

Positif: dua area berdampingan render -> cek_piksel PASS.
Negatif terbukti FAIL: fill motif D kuat, garis temu dua
tinta, label tertimpa wash, pigmen biru laut, crossfade,
api, scale bar, frame_km hilang, resep bukan palet-v4.
Jalankan: python3 test_renderer_opsi_c.py (exit 1 bila FAIL)
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..",
    "creator", "scripts"))
from renderer_opsi_c import (buat_label_layer,
                             cek_cakupan_tint_mask,
                             cek_piksel_opsi_c,
                             render_opsi_c)

H, W = 540, 960
base = np.zeros((H, W, 3), np.uint8)
base[:] = (238, 208, 157)          # ramp darat palet v4
base[:, :120] = (204, 195, 169)    # sea hangat v4
yy, xx = np.mgrid[0:H, 0:W]
mask_a = (xx >= 200) & (xx < 520) & (yy >= 100) & (yy < 440)
mask_b = (xx >= 520) & (xx < 840) & (yy >= 100) & (yy < 440)
areas = [{"negara": "abbasid", "rgb": [196, 64, 38],
          "mask": mask_a},
         {"negara": "mongol", "rgb": [110, 40, 120],
          "mask": mask_b}]
sungai = (np.abs(xx - yy - 180) <= 2) & mask_a
label = np.zeros((H, W, 4), np.uint8)
label[250:275, 300:430] = (62, 44, 28, 255)

fails = []


def cek(nama, cond, detail=""):
    print("[%s] %s%s" % ("PASS" if cond else "FAIL", nama,
                         (" -- " + detail) if detail and not cond
                         else ""))
    if not cond:
        fails.append(nama)


hasil = render_opsi_c(base, areas, frame_km=1800,
                      sungai_mask=sungai, label_rgba=label)
galat = cek_piksel_opsi_c(hasil["frame"], base, areas,
                          sungai_mask=sungai, label_rgba=label)
cek("render opsi C dua area berdampingan lolos gate piksel",
    galat == [], "; ".join(galat))
cek("deklarasi renderer = kontrak gate opsi C",
    all(e["model"] == "opsi-c" and e["tint"] == 0.20
        and e["garis_temu"].startswith("satu-border")
        and e["reveal"] == "sesudah-kamera-settle"
        for e in hasil["deklarasi_wash"]))
cek("garis temu bersama terukur ada",
    hasil["provenance"]["piksel_garis_temu"] > 100)

# Negatif 1: fill motif D kuat (tint 0,8) bukan opsi C.
kuat = base.astype(np.float32)
for a in areas:
    kuat[a["mask"]] = kuat[a["mask"]] * 0.2 \
        + np.array(a["rgb"], np.float32) * 0.8
galat = cek_piksel_opsi_c(kuat.astype(np.uint8), base, areas)
cek("fill motif D kuat FAIL gate piksel",
    any("tint 0,20" in g for g in galat), "; ".join(galat))

# Negatif 2: garis temu dua tinta warna area berdampingan.
dua = hasil["frame"].copy()
temu = hasil["garis_temu_mask"]
dua[temu & (xx < 520)] = (108, 35, 21)
dua[temu & (xx >= 520)] = (61, 22, 66)
galat = cek_piksel_opsi_c(dua, base, areas, sungai_mask=sungai,
                          label_rgba=label)
cek("garis temu dua tinta FAIL gate piksel",
    any("garis temu" in g for g in galat), "; ".join(galat))

# Negatif 3: label digambar sebelum wash (tertimpa tint).
bawah = render_opsi_c(base, areas, frame_km=1800,
                      sungai_mask=sungai)["frame"]
galat = cek_piksel_opsi_c(bawah, base, areas,
                          sungai_mask=sungai, label_rgba=label)
cek("label tertimpa wash FAIL gate piksel",
    any("label tertimpa" in g for g in galat), "; ".join(galat))


def tolak(nama, needle, **kw):
    try:
        render_opsi_c(base, kw.pop("areas", areas),
                      kw.pop("frame_km", 1800), **kw)
        cek(nama, False, "tidak ditolak")
    except ValueError as e:
        cek(nama, needle in str(e), str(e))


tolak("pigmen biru laut ditolak renderer", "biru laut",
      areas=[{"negara": "x", "rgb": [45, 105, 185],
              "mask": mask_a}])
tolak("crossfade ditolak renderer", "crossfade",
      transisi="crossfade")
tolak("api ditolak renderer", "api dihapus", api=True)
tolak("scale bar ditolak renderer", "scale bar", scale_bar=True)
tolak("frame_km hilang ditolak renderer", "frame_km",
      frame_km=None)
tolak("resep bukan palet-v4 ditolak renderer", "palet-v4",
      resep="opsi-b")

# Label terkunci §1H: font typography + kota data terkunci.
_rgba, audit = buat_label_layer([
    {"kelas": "negara", "teks": "Abbasid Caliphate", "xy": (480, 120)},
    {"kelas": "kota-penting", "teks": "Baghdad", "xy": (480, 270)},
    {"kelas": "kota-cerita", "teks": "Kirkuk", "xy": (650, 200)},
    {"kelas": "sungai", "teks": "Tigris R.", "xy": (560, 330)}],
    (H, W), 1800)
cek("label §1H font terkunci Cormorant SC+Italianno",
    [a["font"] for a in audit] == ["cormorant-sc", "cormorant-sc",
                                   "italianno", "italianno"]
    and all("typography/result/font" in a["sumber_font"]
            for a in audit), str(audit))
for nama, lab in (
        ("kota peran salah ditolak", {"kelas": "kota-penting",
                                      "teks": "Kirkuk", "xy": (0, 0)}),
        ("kota karangan ditolak", {"kelas": "kota-cerita",
                                   "teks": "Kota Karangan",
                                   "xy": (0, 0)}),
        ("sungai tanpa R. ditolak", {"kelas": "sungai",
                                     "teks": "Tigris", "xy": (0, 0)})):
    try:
        buat_label_layer([lab], (H, W), 1800)
        cek(nama, False, "tidak ditolak")
    except ValueError:
        cek(nama, True)

# Level dunia tint saja tanpa border [LOCKED 18:41].
dunia = render_opsi_c(base, areas, frame_km=12000)
cek("dunia tint saja lolos gate piksel",
    cek_piksel_opsi_c(dunia["frame"], base, areas,
                      frame_km=12000) == [])
cek("deklarasi dunia tanpa border",
    all(e["border"] == "tanpa-border-tint-saja"
        and e["garis_temu"] == "tanpa-border-tint-saja"
        for e in dunia["deklarasi_wash"]))
cek("frame dunia berborder FAIL gate piksel",
    any("level dunia" in g for g in cek_piksel_opsi_c(
        hasil["frame"], base, areas, frame_km=12000)))

# P1-4: jalan di layer sungai-jalan (§1N #4), di atas wash,
# di bawah pin; urutan sama ada/tidak ada wash (satu komposit).
jalan = np.zeros((H, W, 4), np.uint8)
jalan[260:270, 200:700] = (30, 90, 160, 255)   # garis jalan
jalan[288:298, 200:700] = (30, 90, 160, 255)
pin = np.zeros((H, W, 4), np.uint8)
pin[250:300, 350:385] = (200, 30, 30, 255)     # pin menimpa jalan
for nama, ar in (("wash", areas), ("non-wash", [])):
    fr = render_opsi_c(base, ar, frame_km=1800,
                       jalan_rgba=jalan, pin_rgba=pin,
                       label_rgba=label)["frame"]
    cek("jalan di atas base/wash, %s" % nama,
        tuple(fr[265, 600]) == (30, 90, 160),
        str(tuple(fr[265, 600])))
    cek("pin di atas jalan (bukan sebaliknya), %s" % nama,
        tuple(fr[293, 365]) == (200, 30, 30),
        str(tuple(fr[293, 365])))
    cek("label di atas pin+jalan, %s" % nama,
        tuple(fr[262, 365]) == (62, 44, 28),
        str(tuple(fr[262, 365])))
cek("gate piksel non-wash areas=[] lolos, jalan dikecualikan",
    cek_piksel_opsi_c(
        render_opsi_c(base, [], frame_km=1800,
                      jalan_rgba=jalan)["frame"],
        base, [], jalan_rgba=jalan) == [])

# Tint penuh interior (Skipper 2026-12-28): mask berlubang
# tertutup FAIL cakupan tint + gate piksel; mask utuh lolos.
mask_lubang = mask_a.copy()
mask_lubang[220:280, 320:400] = False
cek("mask berlubang FAIL cakupan tint",
    any("tint tidak penuh" in g for g in
        cek_cakupan_tint_mask(mask_lubang, "abbasid")))
cek("mask utuh lolos cakupan tint",
    cek_cakupan_tint_mask(mask_a, "abbasid") == [])
areas_lubang = [dict(areas[0], mask=mask_lubang), areas[1]]
cek("gate piksel mask berlubang FAIL tint tidak penuh",
    any("tint tidak penuh" in g for g in cek_piksel_opsi_c(
        render_opsi_c(base, areas_lubang,
                      frame_km=1800)["frame"],
        base, areas_lubang, frame_km=1800)))

# Lima vonis 2026-12-28: subtitle tidak dibakar default
# (milik 07), mode_uji saja; mask TEST; timing wash penuh.
sub_layer = np.zeros((H, W, 4), np.uint8)
sub_layer[480:520, 300:660] = (248, 235, 203, 255)
try:
    render_opsi_c(base, areas, frame_km=1800,
                  subtitle_rgba=sub_layer)
    cek("subtitle dibakar tanpa mode_uji FAIL", False)
except ValueError as e:
    cek("subtitle dibakar tanpa mode_uji FAIL",
        "07-assembly" in str(e), str(e))
uji = render_opsi_c(base, areas, frame_km=1800,
                    subtitle_rgba=sub_layer, mode_uji=True)
cek("pratinjau mode_uji membakar subtitle + deklarasi",
    uji["provenance"]["subtitle_terbakar"] is True
    and uji["provenance"]["subtitle_dibakar_di"]
    == "07-assembly"
    and uji["provenance"]["mask_status_kunci"] == "TEST")
cek("default provenance subtitle bersih",
    hasil["provenance"]["subtitle_terbakar"] is False)
areas_timing = [dict(areas[0], penuh_detik=5.545,
                     hilang_setelah_detik=3), areas[1]]
dek_t = render_opsi_c(base, areas_timing,
                      frame_km=1800)["deklarasi_wash"][0]
cek("deklarasi wash penuh+hilang sejak penuh",
    dek_t["penuh_detik"] == 5.545
    and abs(dek_t["hilang_mulai_detik"] - 8.545) < 1e-9,
    str(dek_t))
try:
    render_opsi_c(base, [dict(areas[0],
                              status_kunci="terkunci")],
                  frame_km=1800)
    cek("klaim mask terkunci FAIL", False)
except ValueError as e:
    cek("klaim mask terkunci FAIL", "TEST" in str(e), str(e))

# cache geometri tidak boleh tertukar antarnama negara
lain = [dict(areas[0], negara="kilikia"), dict(areas[1], negara="antiokhia")]
render_opsi_c(base, areas, frame_km=1800)
try:
    render_opsi_c(base, lain, frame_km=1800)
    cek("mask sama nama beda tidak KeyError", True)
except KeyError as e:
    cek("mask sama nama beda tidak KeyError", False, str(e))

# satu area alpha 0 tidak menghapus garis temu pasangan lain
mask_c = (xx >= 200) & (xx < 840) & (yy >= 440) & (yy < 520)
tiga = [dict(areas[0], alpha=1.0), dict(areas[1], alpha=1.0),
        {"negara": "ayyubid", "rgb": [40, 90, 60], "mask": mask_c,
         "alpha": 0.0}]
dua = render_opsi_c(base, tiga[:2], frame_km=1800)["frame"]
tri = render_opsi_c(base, tiga, frame_km=1800)["frame"]
cek("garis temu tetap ada saat area ketiga alpha 0",
    np.array_equal(dua[200:300, 516:524], tri[200:300, 516:524]))

print("FAILURES:", fails if fails else "none")
sys.exit(1 if fails else 0)
