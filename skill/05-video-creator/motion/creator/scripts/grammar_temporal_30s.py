#!/usr/bin/env python3
"""Grammar temporal model 30s — IMPLEMENTASI renderer/assembly.

Skipper 2026-12-27 20:10 WIB "Lah kenapa ga diterapkan?":
aturan §1O sebelumnya hanya deklarasi+gate; modul ini yang
menjalankannya per frame di jalur produksi
(render_frame_peta --beat beat.json --out segmen.mp4,
beat berisi "sekuens"), bukan script manual lepas.

Yang dijalankan (vonis 1-15 + analisa deep §1O):
- kamera zoom: ease cubic-in-out, skala log-linear, settle
  6 frame awal + 7 frame akhir diam, blend 7 frame awal zoom
  + 8 frame akhir zoom ke panel langkah tetangga, warp panel
  langkah coverage luar = 0 (tanpa bingkai pucat).
- wash opsi C: alpha 0 selama kamera bergerak; reveal cubic
  1,5 dtk mulai sesudah settle + hold non-wash 0,445 dtk;
  area yang disebut VO bergantian, hilang (fade 0,5 dtk)
  hilang_setelah_detik dihitung sejak wash PENUH
  (penuh_detik), bukan sejak mulai muncul [LOCKED Skipper
  2026-12-28 07:03 "Kunci kelimanya sesuai saranmu" vonis
  4]; dunia tint saja.
- label/pin/jalan: alpha ramp linear terhadap span derajat
  per kelas (bukan pop/fade waktu), alpha<=0,02 tidak
  digambar, prioritas tabrakan negara>geo>laut/sungai>
  penting>cerita>tambahan, pad 4px, kepadatan kaya maks 24
  di zoom menengah/dekat, furniture digambar segar per frame.
- chip tahun code 30s: merah blip teks putih-krem tepat
  0,6 dtk saat angka tahun berganti, selain itu parchment.
- subtitle: kartu detik tetap shot-plan, TIDAK dibakar di
  segmen 05 (burn-in pemilik assembly 07); hanya pratinjau
  mode_uji eksplisit yang membakar [LOCKED 2026-12-28
  07:03 vonis 3]. FPS ep2+ 24 terkunci (FPS_KANONIK
  model_30s, vonis 1); jalur sah render_frame_peta.py
  (vonis 2), engine v1 riwayat/ep1 saja.
- SFX menempel momen: cue wash = reveal+0,05, marker =
  reveal+0,35, zoom/chip = momen+0,05 (assembly mengonsumsi
  daftar cue dari deklarasi sekuens).

Beat sekuens JSON (di render_frame_peta):
{"kode": "P03", "fps": 24,
 "panel": [{"base": "world.png", "span_deg": 360,
            "frame_km": 12000, "anchor_xy": [1174, 348]},
           {"base": "menengah.png", "span_deg": 24,
            "frame_km": 2600, "anchor_xy": [960, 540]}],
 "areas": [{"negara": "abbasid", "rgb": [196,64,38],
            "mask": "mask-abbasid.png",
            "disebut_vo_detik": 4.2,
            "hilang_setelah_detik": 3}],
 "labels": [{"kelas": "negara", "teks": "ABBASID",
             "xy_panel": [[x0,y0],[x1,y1]]}],
 "pin": [{"aset": "skill/.../pin-besar.png", "tinggi": 40,
          "kelas": "kota-penting",
          "xy_panel": [[x0,y0],[x1,y1]]}],
 "jalan": {"aset": "skill/.../road-tactical-alpha.png",
           "bbox": [38.0, 30.0, 50.0, 36.5]},
Panel boleh membawa "bbox": [lon0, lat0, lon1, lat1]
georeferensi panel; pin/label boleh membawa "lonlat":
[lon, lat] + "offset_xy": [dx, dy] (label saja).
QC georeferensi (cek_georeferensi_beat, temuan Skipper
2026-12-28 pin/label/jalan kegeser): jalan WAJIB bbox
aset + bbox tiap panel dan di-warp per frame mengikuti
bbox frame — aset jalan tidak pernah ditempel statis
full-frame; xy_panel pin/label ber-lonlat wajib cocok
proyeksi Mercator bbox panel + offset_xy (pin <=12px,
label <=24px pada 1920x1080); label kota-penting
offset anchor maks 240px.
 "chip": [{"detik": 0, "teks": "1258", "tahun_berubah": true}],
 "subtitle": [{"detik": 0, "teks": "..."}],
 "zoom": {"mulai_detik": 0.6, "durasi_detik": 3.0},
 "durasi_detik": 12.0}
xy_panel = posisi di tiap panel langkah (sepanjang panel);
posisi antar panel di-lerp mengikuti e zoom (anchor lerp).
Mask area sejajar panel terakhir; mask panel lain opsional
lewat "mask_panel": [path|null, ...].
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

_HERE = os.path.dirname(os.path.abspath(__file__))
_ENV = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset",
    "environment", "creator", "scripts"))
sys.path.insert(0, _ENV)
from model_30s import FPS_KANONIK  # noqa: E402
from renderer_opsi_c import (buat_label_layer, render_opsi_c,  # noqa: E402
                             ukuran_label_1h)
from warp_cakupan import blend_langkah, warp_panel  # noqa: E402

FPS = FPS_KANONIK  # satu rumah model_30s (vonis 1)
SETTLE_AWAL, SETTLE_AKHIR = 6, 7
BLEND_AWAL, BLEND_AKHIR = 7, 8
HOLD_NONWASH, REVEAL_DURASI, HOLD_WASH = 0.445, 1.5, 0.5
FADE_HILANG = 0.5
CHIP_POP = 0.6
ALPHA_MIN = 0.02
# Ramp span derajat §1O persis (masuk_dari, masuk_penuh,
# keluar_mulai, keluar_habis); None = tidak fade-out.
# Wilayah/sungai/laut/geo region 52->37 fade-out 17,5->13,5;
# kota penting 130->75; cerita 56->39; tambahan 35->27;
# jalan region 42->31 fade-out 17,5->13,5. Set tactical
# (label/kota/jalan) 18,5->14; label bersama region/tactical
# alpha = terbesar kedua ramp, posisi/rotasi/diameter pin
# bermorfosis span 19->13,5 (P1-1 review Opus 2026-12-27).
RAMP = {
    "negara": (52.0, 37.0, 17.5, 13.5),
    "geografi": (52.0, 37.0, 17.5, 13.5),
    "pegunungan": (52.0, 37.0, 17.5, 13.5),
    "laut": (52.0, 37.0, 17.5, 13.5),
    "danau": (52.0, 37.0, 17.5, 13.5),
    "sungai": (52.0, 37.0, 17.5, 13.5),
    "kota-penting": (130.0, 75.0, None, None),
    "kota-cerita": (56.0, 39.0, 17.5, 13.5),
    "kota-tambahan": (35.0, 27.0, 17.5, 13.5),
    "jalan": (42.0, 31.0, 17.5, 13.5),
}
RAMP_TACTICAL = (18.5, 14.0, None, None)
MORPH_SPAN = (19.0, 13.5)      # region -> tactical §1O
LABEL_KAYA_MIN = 23            # kaya-30s zoom menengah/dekat
FRAME_KM_KAYA = 8000           # di bawah ini kaya wajib §1O
PRIORITAS = {"negara": 0, "geografi": 1, "pegunungan": 1,
             "laut": 2, "danau": 2, "sungai": 2,
             "kota-penting": 3, "kota-cerita": 4,
             "kota-tambahan": 5, "jalan": 6}
INK = (62, 44, 28)
# Chip code 30s §1O vonis 12: AlegreyaSans-Bold 38, x96 y84
# h60 r6, outline (138,106,59) w2, shadow offset 4/5.
CHIP_MERAH, CHIP_TEKS_MERAH = (179, 38, 30), (255, 243, 214)
CHIP_PARCH, CHIP_TEKS = (248, 235, 203, 242), INK
CHIP_OUTLINE = (138, 106, 59)
CHIP_GEOMETRI = {"x": 96, "y": 84, "h": 60, "r": 6,
                 "font_px": 38, "outline_w": 2,
                 "shadow_offset": (4, 5)}
# Plakat subtitle satu baris §1O vonis 11: Alegreya 24,
# tinggi 48, radius 10, lebar teks+52, y981 (pada 1920x1080).
SUBTITLE_GEOMETRI = {"font_px": 24, "h": 48, "r": 10,
                     "lebar_tambah": 52, "y": 981}
_ROOT = os.path.normpath(os.path.join(_HERE, "..", "..", "..",
                                      "..", ".."))
# Font chip dikembalikan 2026-12-28 atas perintah Skipper
# "Unduh font chip dari LFS, render ulang buktinya": objek
# LFS dari history (dihapus 00310cb, oid a3055a18...,
# 266856 byte, sha256 file = oid) + LICENSE-Alegreya.txt
# OFL 1.1 di folder yang sama. Chip tetap GAGAL JELAS bila
# font ini tidak ada; tidak fallback diam-diam ke font lain
# sambil mengklaim sesuai §1O (P1-2 review Opus).
FONT_CHIP = os.path.join(
    _ROOT, "skill/03-raw-asset/typography/result/font",
    "alegreya-sans", "AlegreyaSans-Bold.ttf")
FONT_SUBTITLE = os.path.join(
    _ROOT, "skill/03-raw-asset/typography/result/font/alegreya",
    "Alegreya.ttf")


def ease_cubic(t):
    t = min(1.0, max(0.0, t))
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def _alpha_satu_ramp(ramp, span_deg):
    dari, penuh, keluar, habis = ramp
    if span_deg >= dari:
        a = 0.0
    elif span_deg <= penuh:
        a = 1.0
    else:
        a = (dari - span_deg) / (dari - penuh)
    if keluar is not None and span_deg < keluar:
        a *= max(0.0, (span_deg - habis) / (keluar - habis)) \
            if span_deg > habis else 0.0
    return a


def alpha_ramp(kelas, span_deg, set_label="region"):
    """Alpha label/pin/jalan dari span derajat frame (§1O).

    set_label: "region" (ramp kelas), "tactical" (18,5->14),
    atau "bersama" (terbesar kedua ramp; kota cerita bersama
    tidak fade-out karena ramp tactical menahannya).
    """
    if set_label == "tactical":
        a = _alpha_satu_ramp(RAMP_TACTICAL, span_deg)
    elif set_label == "bersama":
        a = max(_alpha_satu_ramp(RAMP[kelas], span_deg),
                _alpha_satu_ramp(RAMP_TACTICAL, span_deg))
    elif set_label == "region":
        a = _alpha_satu_ramp(RAMP[kelas], span_deg)
    else:
        raise ValueError("set label %r tidak dikenal; wajib "
                         "region/tactical/bersama (§1O)"
                         % (set_label,))
    return a if a > ALPHA_MIN else 0.0


def faktor_morph(span_deg):
    """0 di span>=19 (set region), 1 di span<=13,5 (tactical)."""
    dari, ke = MORPH_SPAN
    return min(1.0, max(0.0, (dari - span_deg) / (dari - ke)))


def kamera_zoom(zoom, t):
    """(e, bergerak, settle_selesai_detik) pada waktu t.

    e 0..1 cubic-in-out dengan settle diam 6 frame awal +
    7 frame akhir di dalam durasi zoom.
    """
    mulai, dur = zoom["mulai_detik"], zoom["durasi_detik"]
    n = max(2, round(dur * FPS))
    i = round((t - mulai) * FPS)
    settle = mulai + dur
    if i <= 0:
        return 0.0, False, settle
    if i >= n:
        return 1.0, False, settle
    if i < SETTLE_AWAL:
        return 0.0, False, settle
    if i >= n - SETTLE_AKHIR:
        return 1.0, False, settle
    return ease_cubic((i - SETTLE_AWAL) / (n - SETTLE_AWAL
                                           - SETTLE_AKHIR)), \
        True, settle


def jendela_blend(zn):
    """(awal_mulai, awal_n, akhir_mulai, akhir_n) indeks frame.

    Blend 7/8 §1O dijalankan SESUDAH settle awal dan SEBELUM
    settle akhir (P1-5): jendela lama di dalam settle mencampur
    gambar yang sama (e=0/e=1) sehingga hampir tidak berefek.
    Zoom terlalu pendek untuk settle+blend penuh: panjang
    blend menyusut sama rata, settle tidak digeser.
    """
    ruang = zn - SETTLE_AWAL - SETTLE_AKHIR
    awal_n, akhir_n = BLEND_AWAL, BLEND_AKHIR
    if ruang < awal_n + akhir_n:
        awal_n = max(0, ruang // 2)
        akhir_n = max(0, ruang - awal_n)
    return (SETTLE_AWAL, awal_n,
            zn - SETTLE_AKHIR - akhir_n, akhir_n)


def span_frame(panel, e):
    """Span derajat log-linear antar panel langkah."""
    spans = [p["span_deg"] for p in panel]
    pos = e * (len(spans) - 1)
    i = min(int(pos), len(spans) - 2)
    f = pos - i
    return math.exp(math.log(spans[i])
                    + f * (math.log(spans[i + 1])
                           - math.log(spans[i])))


def timing_wash(area, settle_detik):
    """Timing wash satu area (vonis 4, 2026-12-28).

    mulai reveal = max(sebutan VO, settle+hold non-wash);
    penuh_detik = mulai + durasi reveal; hilang_mulai_detik
    = penuh_detik + hilang_setelah_detik — dihitung sejak
    wash penuh, bukan sejak mulai muncul/disebut VO.
    Hold wash penuh 0,5 dtk (§1O) di dalam hilang_setelah
    (minimum 2 dtk), bukan ditambah di atasnya."""
    mulai = max(area["disebut_vo_detik"],
                settle_detik + HOLD_NONWASH)
    penuh = mulai + REVEAL_DURASI
    return {"negara": area.get("negara"),
            "mulai_detik": round(mulai, 3),
            "penuh_detik": round(penuh, 3),
            "hilang_mulai_detik": round(
                penuh + area.get("hilang_setelah_detik", 3), 3)}


def envelope_wash(area, t, settle_detik):
    """Alpha wash satu area: reveal sesudah settle, hilang.

    Reveal mulai max(sebutan VO, settle+hold non-wash);
    sebutan VO saat kamera masih bergerak menunggu settle —
    wash tidak pernah muncul di tengah gerak kamera. Fade
    hilang mulai hilang_mulai_detik timing_wash (sejak
    wash penuh, vonis 4)."""
    tw = timing_wash(area, settle_detik)
    mulai, penuh = tw["mulai_detik"], tw["penuh_detik"]
    hilang_mulai = tw["hilang_mulai_detik"]
    if t < mulai:
        return 0.0, mulai
    if t < penuh:
        return ease_cubic((t - mulai) / REVEAL_DURASI), mulai
    if t < hilang_mulai:
        return 1.0, mulai
    if t < hilang_mulai + FADE_HILANG:
        return 1.0 - (t - hilang_mulai) / FADE_HILANG, mulai
    return 0.0, mulai


def chip_pada(chip_list, t):
    """(teks, merah) chip tahun; merah tepat 0,6 dtk."""
    aktif = None
    for c in chip_list or []:
        if c["detik"] <= t:
            aktif = c
    if aktif is None:
        return None, False
    merah = bool(aktif.get("tahun_berubah")) and \
        t - aktif["detik"] < CHIP_POP
    return aktif["teks"], merah


def subtitle_pada(sub_list, t):
    """Kartu subtitle detik tetap shot-plan (bukan bobot teks)."""
    aktif = None
    for s in sub_list or []:
        if s["detik"] <= t:
            aktif = s
    return aktif["teks"] if aktif else None


def cue_sfx(beat, settle_detik):
    """Cue SFX menempel momen visual (§1O offset +0,05)."""
    cues = []
    z = beat["zoom"]
    cues.append({"detik": round(z["mulai_detik"] + 0.05, 3),
                 "jenis": "zoom-peta", "momen": "zoom-mulai"})
    for a in beat.get("areas", []):
        _al, mulai = envelope_wash(a, 0.0, settle_detik)
        cues.append({"detik": round(mulai + 0.05, 3),
                     "jenis": "wash-sapu",
                     "momen": "wash-reveal-%s" % a["negara"]})
        cues.append({"detik": round(mulai + 0.35, 3),
                     "jenis": "marker-titik",
                     "momen": "wash-marker-%s" % a["negara"]})
    for c in beat.get("chip", []):
        if c.get("tahun_berubah"):
            cues.append({"detik": round(c["detik"] + 0.05, 3),
                         "jenis": "marker-titik",
                         "momen": "chip-tahun-berubah"})
    return sorted(cues, key=lambda c: c["detik"])


def _lerp_xy(xy_panel, e):
    pos = e * (len(xy_panel) - 1)
    i = min(int(pos), len(xy_panel) - 2)
    f = pos - i
    return (xy_panel[i][0] + (xy_panel[i + 1][0]
                              - xy_panel[i][0]) * f,
            xy_panel[i][1] + (xy_panel[i + 1][1]
                              - xy_panel[i][1]) * f)


def _xy_morph(item, e, span_deg):
    """Posisi item; xy_panel_tactical bermorfosis 19->13,5."""
    xy = _lerp_xy(item["xy_panel"], e)
    if item.get("xy_panel_tactical"):
        xt = _lerp_xy(item["xy_panel_tactical"], e)
        m = faktor_morph(span_deg)
        xy = (xy[0] + (xt[0] - xy[0]) * m,
              xy[1] + (xt[1] - xy[1]) * m)
    return xy


def _merc(lat):
    return math.log(math.tan(math.pi / 4
                             + math.radians(lat) / 2))


def xy_dari_lonlat(lon, lat, bbox, ukuran=(1920, 1080)):
    """Proyeksi panel: lon linear, lat Mercator (terbukti
    baghdad_px panel P03/P04 cocok <1px, audit 2026-12-28).
    Proyeksi lat linear menggeser pin 10-17px ke utara."""
    w, h = ukuran
    return ((lon - bbox[0]) / (bbox[2] - bbox[0]) * w,
            (_merc(bbox[3]) - _merc(lat))
            / (_merc(bbox[3]) - _merc(bbox[1])) * h)


def _bbox_sah(b):
    return (isinstance(b, (list, tuple)) and len(b) == 4
            and b[2] > b[0] and b[3] > b[1]
            and -180 <= b[0] < b[2] <= 180
            and -85 < b[1] < b[3] < 85)


def cek_georeferensi_beat(beat, ukuran=(1920, 1080)):
    """[pesan FAIL] pin/label/jalan vs georeferensi panel.

    Angka toleransi = angka checker, bukan aturan Skipper.
    Jalan tanpa bbox = aset ditempel statis full-frame
    sementara base zoom: node jalan bergeser terhadap
    kota (audit 2026-12-28: +80px timur di settle akhir,
    +116/-170px di settle awal) — FAIL, bukan peringatan.
    """
    gagal = []
    panel = beat.get("panel", [])
    jalan = beat.get("jalan")
    if jalan:
        if not _bbox_sah(jalan.get("bbox")):
            gagal.append(
                "jalan tanpa bbox georeferensi aset; aset "
                "jalan wajib bbox [lon0,lat0,lon1,lat1] "
                "supaya di-warp mengikuti panel, bukan "
                "ditempel statis full-frame")
        for i, p in enumerate(panel):
            if not _bbox_sah(p.get("bbox")):
                gagal.append(
                    "panel %d tanpa bbox georeferensi; "
                    "jalan ber-bbox tidak bisa dijajarkan"
                    % i)
    skala = ukuran[0] / 1920.0
    for jenis, items, tol in (("pin", beat.get("pin", []), 12),
                              ("label", beat.get("labels", []),
                               24)):
        for it in items:
            if not it.get("lonlat"):
                continue
            lon, lat = it["lonlat"]
            off = it.get("offset_xy", [0, 0])
            if jenis == "label" and it.get("kelas") == \
                    "kota-penting" and math.hypot(
                        off[0], off[1]) > 240:
                gagal.append(
                    "label kota-penting %r offset anchor "
                    "%.0fpx > 240px dari pin/kotanya"
                    % (it.get("teks"), math.hypot(*off)))
            for i, p in enumerate(panel):
                if not _bbox_sah(p.get("bbox")):
                    gagal.append(
                        "%s %r ber-lonlat tapi panel %d "
                        "tanpa bbox" % (jenis,
                                        it.get("teks", ""),
                                        i))
                    continue
                ex, ey = xy_dari_lonlat(lon, lat, p["bbox"],
                                        ukuran)
                ex, ey = ex + off[0] * skala, ey + off[1] * skala
                gx, gy = it["xy_panel"][i]
                geser = math.hypot(gx - ex, gy - ey)
                if geser > tol * skala:
                    gagal.append(
                        "%s %r panel %d kegeser %.0fpx dari "
                        "proyeksi Mercator lonlat+offset "
                        "(%.0f,%.0f) vs xy_panel (%.0f,%.0f); "
                        "pin/label wajib dari koordinat "
                        "daftar kota, bukan aproksimasi"
                        % (jenis, it.get("teks", ""), i,
                           geser, ex, ey, gx, gy))
    return gagal


def _bbox_frame(panel, e):
    """Bbox frame pada posisi zoom e (lerp tepi antar panel;
    persis bbox panel pada settle e=0/1)."""
    pos = e * (len(panel) - 1)
    i = min(int(pos), len(panel) - 2)
    f = pos - i
    a, b = panel[i]["bbox"], panel[i + 1]["bbox"]
    return [a[j] + (b[j] - a[j]) * f for j in range(4)]


def _warp_jalan(jalan_im, bbox_aset, bbox_frame, ukuran):
    """Aset jalan ber-bbox -> layer frame sejajar panel.

    Aset digambar pada kanvas bbox-nya sendiri (lon linear,
    lat Mercator); pemetaan ke frame affine dari kedua
    bbox. Node jalan yang di aset menempel kota tetap
    menempel kota itu di semua frame zoom."""
    w, h = ukuran
    x0, y0 = xy_dari_lonlat(bbox_aset[0], bbox_aset[3],
                            bbox_frame, ukuran)
    x1, y1 = xy_dari_lonlat(bbox_aset[2], bbox_aset[1],
                            bbox_frame, ukuran)
    lebar, tinggi = max(1, round(x1 - x0)), max(1, round(y1 - y0))
    lapisan = Image.new("RGBA", ukuran)
    lapisan.alpha_composite(
        jalan_im.resize((lebar, tinggi), Image.LANCZOS),
        (round(x0), round(y0)))
    return lapisan


def _pilih_label(labels, span_deg, frame_km):
    """Ramp + prioritas tabrakan pad 4px + kepadatan kaya."""
    calon = []
    for lab in labels or []:
        a = alpha_ramp(lab["kelas"], span_deg,
                       lab.get("set", "region"))
        if a > 0:
            calon.append((PRIORITAS[lab["kelas"]], a, lab))
    calon.sort(key=lambda c: c[0])
    terpilih, kotak = [], []
    for _p, a, lab in calon:
        x, y = lab["_xy"]
        w = max(60, len(lab["teks"]) * 16) * 0.94
        h = 48 * 0.58
        box = (x - w / 2 - 4, y - h / 2 - 4,
               x + w / 2 + 4, y + h / 2 + 4)
        if any(box[0] < b[2] and box[2] > b[0]
               and box[1] < b[3] and box[3] > b[1]
               for b in kotak):
            continue
        kotak.append(box)
        terpilih.append((a, lab))
    if frame_km < 8000:
        terpilih = terpilih[:24]
    return terpilih


_SPRITE_CACHE = {}


def _sprite_label(kelas, teks, frame_km):
    """Sprite label §1H ter-cache per kelas/teks/ukuran."""
    ukuran = ukuran_label_1h(kelas, frame_km)
    kunci = (kelas, teks, ukuran)
    if kunci not in _SPRITE_CACHE:
        layer, _audit = buat_label_layer(
            [{"kelas": kelas, "teks": teks, "xy": (400, 80)}],
            (160, 800), frame_km)
        im = Image.fromarray(layer)
        bbox = im.split()[3].getbbox()
        _SPRITE_CACHE[kunci] = im.crop(bbox) if bbox else im
    return _SPRITE_CACHE[kunci]


def _font_wajib(path, nama):
    """Font §1O atau gagal jelas; tidak ada fallback diam-diam."""
    if not os.path.isfile(path):
        raise ValueError(
            "[BELUM ADA] font %s tidak ada di repo: %s; "
            "render chip/subtitle §1O ditolak, bukan diganti "
            "font lain sambil mengklaim sesuai §1O"
            % (nama, os.path.relpath(path, _ROOT)))
    with open(path, "rb") as fh:
        if fh.read(20).startswith(b"version https://git-lfs"):
            raise ValueError(
                "[BELUM ADA] font %s masih pointer Git LFS: %s; "
                "objek font belum ada lokal" % (nama, path))
    return path


def _gambar_chip_subtitle(frame, beat, t, mode_uji=False):
    im = Image.fromarray(frame).convert("RGB")
    d = ImageDraw.Draw(im, "RGBA")
    s = im.height / 1080.0      # geometri §1O pada 1920x1080
    teks, merah = chip_pada(beat.get("chip"), t)
    if teks:
        font = ImageFont.truetype(
            _font_wajib(FONT_CHIP, "chip AlegreyaSans-Bold"),
            round(CHIP_GEOMETRI["font_px"] * s))
        x, y = CHIP_GEOMETRI["x"] * s, CHIP_GEOMETRI["y"] * s
        h, r = CHIP_GEOMETRI["h"] * s, CHIP_GEOMETRI["r"] * s
        lebar = d.textlength(teks, font=font) + 44 * s
        dx, dy = CHIP_GEOMETRI["shadow_offset"]
        d.rounded_rectangle(
            [x + dx * s, y + dy * s, x + dx * s + lebar,
             y + dy * s + h], r, fill=(62, 44, 28, 80))
        fill = CHIP_MERAH if merah else CHIP_PARCH
        d.rounded_rectangle(
            [x, y, x + lebar, y + h], r, fill=fill,
            outline=CHIP_OUTLINE,
            width=max(1, round(CHIP_GEOMETRI["outline_w"] * s)))
        d.text((x + lebar / 2, y + h / 2), teks, font=font,
               fill=CHIP_TEKS_MERAH if merah else CHIP_TEKS,
               anchor="mm")
    # Subtitle TIDAK dibakar default (vonis 3): burn-in
    # pemilik assembly 07; hanya pratinjau mode_uji.
    sub = subtitle_pada(beat.get("subtitle"), t) \
        if mode_uji else None
    if sub:
        g = SUBTITLE_GEOMETRI
        font = ImageFont.truetype(
            _font_wajib(FONT_SUBTITLE, "subtitle Alegreya"),
            round(g["font_px"] * s))
        lebar = d.textlength(sub, font=font) \
            + g["lebar_tambah"] * s
        x0 = (im.width - lebar) / 2
        y0 = g["y"] * s
        d.rounded_rectangle([x0, y0, x0 + lebar, y0 + g["h"] * s],
                            g["r"] * s,
                            fill=(248, 235, 203, 225))
        d.text((im.width / 2, y0 + g["h"] * s / 2), sub,
               font=font, fill=INK, anchor="mm")
    return np.asarray(im)


def _warp_membesar(im, anchor, scale, target, ukuran):
    """Warp membesar tanpa resize raksasa: crop sumber dulu.

    Coverage luar panel = 0 (kanvas transparan di atas
    parchment netral frame hanya bila crop keluar panel;
    piksel luar tidak ditarik warna kanvas berwarna).
    """
    if scale <= 1.01:
        return warp_panel(im, anchor, scale, target,
                          ukuran).convert("RGB")
    w, h = ukuran
    cw, ch = w / scale, h / scale
    x0 = anchor[0] - target[0] / scale
    y0 = anchor[1] - target[1] / scale
    crop = im.crop((round(x0), round(y0),
                    round(x0 + cw), round(y0 + ch)))
    return crop.resize(ukuran, Image.LANCZOS)


def _frame_km_panel(panel, e):
    pos = e * (len(panel) - 1)
    i = min(int(pos), len(panel) - 2)
    frac = pos - i
    return math.exp(math.log(panel[i]["frame_km"]) + frac * (
        math.log(panel[i + 1]["frame_km"])
        - math.log(panel[i]["frame_km"])))


def jumlah_label_tergambar(beat, e):
    """Label benar-benar tergambar pada posisi zoom e.

    Dihitung dari ramp+tabrakan+cap yang sama dengan jalur
    render, bukan dari deklarasi jumlah_label shot-plan.
    """
    panel = beat["panel"]
    span = span_frame(panel, e)
    labels = []
    for lab in beat.get("labels", []):
        lab = dict(lab)
        lab["_xy"] = _xy_morph(lab, e, span)
        labels.append(lab)
    return len(_pilih_label(labels, span,
                            _frame_km_panel(panel, e)))


def cek_kepadatan_label(beat):
    """FAIL bila frame settle kaya-30s labelnya <23 (§1O).

    Kaya wajib pada zoom menengah/dekat (frame_km<8000) saat
    kamera diam (sebelum/settle awal e=0, settle akhir/
    sesudah e=1); frame transit ramp masuk tidak dihakimi.
    Ujung e=1 hanya dicek bila benar-benar tercapai settle
    di dalam durasi beat.
    """
    panel, zoom = beat["panel"], beat["zoom"]
    ujung = [(0.0, "awal")]
    t_terakhir = (round(beat["durasi_detik"] * FPS) - 1) / FPS
    if t_terakhir >= zoom["mulai_detik"] + zoom["durasi_detik"] \
            - SETTLE_AKHIR / FPS:
        ujung.append((1.0, "akhir"))
    for e, nama in ujung:
        frame_km = _frame_km_panel(panel, e)
        if frame_km >= FRAME_KM_KAYA:
            continue
        n = jumlah_label_tergambar(beat, e)
        if n < LABEL_KAYA_MIN:
            raise ValueError(
                "kepadatan label kaya-30s FAIL §1O: frame "
                "settle %s frame_km %.0f label tergambar %d "
                "< %d; tambah label wilayah/kota/sungai/"
                "geografi set region/tactical, bukan deklarasi"
                % (nama, frame_km, n, LABEL_KAYA_MIN))


def render_sekuens(beat, akar=".", ukuran=(1920, 1080),
                   mode_uji=None):
    """Generator (t, frame_rgb, info) grammar temporal 30s.

    Panel langkah di-warp coverage-nol antar langkah;
    furniture (label/pin/jalan) digambar segar tiap frame
    di atas hasil warp, wash lewat renderer opsi C dengan
    alpha envelope per area.
    """
    def path(p):
        if os.path.isabs(p):
            return p
        if p.startswith("skill/"):
            return os.path.join(_ROOT, p)
        return os.path.join(akar, p)

    if mode_uji is None:
        mode_uji = beat.get("mode_uji") is True
    if beat.get("fps", FPS) != FPS:
        raise ValueError(
            "fps %r bukan %d: FPS ep2+ terkunci 24 "
            "[LOCKED Skipper 2026-12-28 07:03 vonis 1]"
            % (beat.get("fps"), FPS))
    if beat.get("subtitle_terbakar") is True and not mode_uji:
        raise ValueError(
            "subtitle_terbakar true tanpa mode_uji: segmen "
            "05 bersih, burn-in di 07-assembly [LOCKED "
            "Skipper 2026-12-28 07:03 vonis 3]")
    cek_kepadatan_label(beat)
    gagal_geo = cek_georeferensi_beat(beat, ukuran)
    if gagal_geo:
        raise ValueError("QC georeferensi FAIL: "
                         + "; ".join(gagal_geo))
    panel = beat["panel"]
    bases = [Image.open(path(p["base"])).convert("RGB")
             .resize(ukuran, Image.LANCZOS) for p in panel]
    masks = []
    for a in beat.get("areas", []):
        per = a.get("mask_panel") or [None] * (len(panel) - 1) \
            + [a["mask"]]
        masks.append([None if m is None else
                      np.asarray(Image.open(path(m))
                                 .convert("L").resize(
                                     ukuran, Image.LANCZOS)) > 127
                      for m in per])
    jalan_im = None
    if beat.get("jalan"):
        # aset jalan apa adanya; penjajaran per frame dari
        # bbox aset vs bbox frame (_warp_jalan), bukan
        # resize statis full-frame (kegeser, audit
        # 2026-12-28).
        jalan_im = Image.open(path(beat["jalan"]["aset"])) \
            .convert("RGBA")
    pin_ims = [(Image.open(path(p["aset"])).convert("RGBA"), p)
               for p in beat.get("pin", [])]
    zoom = beat["zoom"]
    settle = zoom["mulai_detik"] + zoom["durasi_detik"]
    n_frame = round(beat["durasi_detik"] * FPS)
    for fi in range(n_frame):
        t = fi / FPS
        e, bergerak, _s = kamera_zoom(zoom, t)
        span = span_frame(panel, e)
        pos = e * (len(panel) - 1)
        i = min(int(pos), len(panel) - 2)
        frac = pos - i
        frame_km = math.exp(
            math.log(panel[i]["frame_km"]) + frac * (
                math.log(panel[i + 1]["frame_km"])
                - math.log(panel[i]["frame_km"])))
        # base langkah: warp panel berikut coverage-nol
        anch_i = panel[i]["anchor_xy"]
        anch_j = panel[i + 1]["anchor_xy"]
        anch = (anch_i[0] + (anch_j[0] - anch_i[0]) * frac,
                anch_i[1] + (anch_j[1] - anch_i[1]) * frac)
        # panel kini di-warp membesar mengikuti span, panel
        # langkah berikut masuk blend coverage-nol
        base_im = _warp_membesar(bases[i], anch_i,
                                 panel[i]["span_deg"] / span,
                                 anch, ukuran)
        if frac > 0:
            skala_b = panel[i + 1]["span_deg"] / span
            warped = warp_panel(bases[i + 1], anch_j, skala_b,
                                anch, ukuran)
            base_im = blend_langkah(base_im, warped, frac)
        # Blend ujung zoom 7/8 frame ke panel tetangga utuh,
        # sesudah settle awal + sebelum settle akhir (P1-5);
        # di dalam settle e=0/1 gambarnya sama, blend sia-sia.
        zi = round((t - zoom["mulai_detik"]) * FPS)
        zn = round(zoom["durasi_detik"] * FPS)
        b_awal, b_awal_n, b_akhir, b_akhir_n = jendela_blend(zn)
        blend_faktor = None
        if b_awal_n and b_awal <= zi < b_awal + b_awal_n:
            blend_faktor = (zi - b_awal + 1) / (b_awal_n + 1)
            base_im = Image.blend(bases[0], base_im,
                                  blend_faktor)
        elif b_akhir_n and b_akhir <= zi < b_akhir + b_akhir_n:
            blend_faktor = (zi - b_akhir + 1) / (b_akhir_n + 1)
            base_im = Image.blend(base_im, bases[-1],
                                  blend_faktor)
        # wash envelope per area (bergantian sesuai VO)
        areas, alpha_wash = [], {}
        for ai, a in enumerate(beat.get("areas", [])):
            al, _m = envelope_wash(a, t, settle)
            alpha_wash[a["negara"]] = round(al, 3)
            mask = masks[ai][i + 1] if frac >= 0.5 \
                else masks[ai][i]
            if mask is None:
                mask = masks[ai][-1]
            tw = timing_wash(a, settle)
            areas.append({"negara": a["negara"], "rgb": a["rgb"],
                          "mask": mask, "alpha": al,
                          "hilang_setelah_detik":
                              a.get("hilang_setelah_detik", 3),
                          "penuh_detik": tw["penuh_detik"],
                          "hilang_mulai_detik":
                              tw["hilang_mulai_detik"]})
        # furniture segar: label ramp + pin + jalan
        labels = []
        for lab in beat.get("labels", []):
            lab = dict(lab)
            lab["_xy"] = _xy_morph(lab, e, span)
            labels.append(lab)
        terpilih = _pilih_label(labels, span, frame_km)
        if not bergerak and frame_km < FRAME_KM_KAYA \
                and len(terpilih) < LABEL_KAYA_MIN:
            raise ValueError(
                "kepadatan label kaya-30s FAIL §1O: t=%.3f "
                "frame_km %.0f label tergambar %d < %d"
                % (t, frame_km, len(terpilih), LABEL_KAYA_MIN))
        label_im = Image.new("RGBA", ukuran)
        for al, lab in terpilih:
            sprite = _sprite_label(lab["kelas"], lab["teks"],
                                   frame_km)
            sudut = lab.get("sudut", 0) + (
                lab.get("sudut_tactical", lab.get("sudut", 0))
                - lab.get("sudut", 0)) * faktor_morph(span)
            if sudut:
                sprite = sprite.rotate(
                    -sudut, expand=True,
                    resample=Image.BICUBIC)
            if al < 1:
                sprite = sprite.copy()
                sprite.putalpha(sprite.split()[3].point(
                    lambda v: int(v * al)))
            x, y = lab["_xy"]
            label_im.alpha_composite(
                sprite, (round(x - sprite.width / 2),
                         round(y - sprite.height / 2)))
        label_layer = np.asarray(label_im)
        pin_layer = Image.new("RGBA", ukuran)
        n_pin = 0
        for im, p in pin_ims:
            # pin penting sejak world (vonis 14); ramp untuk
            # labelnya, marker tidak hilang di level dunia.
            # Pin set tactical/bersama ikut ramp set-nya.
            set_pin = p.get("set", "region")
            al = 1.0 if set_pin == "region" and \
                p.get("kelas", "kota-penting") == \
                "kota-penting" else alpha_ramp(
                    p.get("kelas", "kota-penting"), span, set_pin)
            if al <= 0:
                continue
            # diameter pin bermorfosis region->tactical §1O
            tinggi = p.get("tinggi", 40) + (
                p.get("tinggi_tactical", p.get("tinggi", 40))
                - p.get("tinggi", 40)) * faktor_morph(span)
            tinggi = max(1, int(round(tinggi)))
            pin = im.resize((max(1, round(
                im.width * tinggi / im.height)), tinggi),
                Image.LANCZOS)
            if al < 1:
                a_ch = pin.split()[3].point(
                    lambda v: int(v * al))
                pin.putalpha(a_ch)
            x, y = _xy_morph(p, e, span)
            pin_layer.alpha_composite(
                pin, (round(x - pin.width / 2),
                      round(y - pin.height / 2)))
            n_pin += 1
        # Jalan: ramp region fade-out 17,5->13,5, set tactical/
        # bersama 18,5->14 menahannya di zoom dekat (§1O).
        jalan_alpha = alpha_ramp(
            "jalan", span,
            (beat.get("jalan") or {}).get("set", "region")) \
            if jalan_im is not None else 0.0
        jalan_layer = None
        if jalan_alpha > 0:
            jl = _warp_jalan(jalan_im, beat["jalan"]["bbox"],
                             _bbox_frame(panel, e), ukuran)
            jl.putalpha(jl.split()[3].point(
                lambda v: int(v * jalan_alpha)))
            jalan_layer = np.asarray(jl)
        # Satu jalur komposit §1N ada/tidak ada wash (P1-4):
        # jalan di layer sungai-jalan, bukan troop-banner.
        hasil = render_opsi_c(
            np.asarray(base_im), areas, frame_km=frame_km,
            jalan_rgba=jalan_layer, label_rgba=label_layer,
            pin_rgba=np.asarray(pin_layer))
        frame = hasil["frame"]
        frame = _gambar_chip_subtitle(frame, beat, t,
                                      mode_uji=mode_uji)
        yield t, frame, {
            "e": round(e, 4), "bergerak": bergerak,
            "span_deg": round(span, 2),
            "frame_km": round(frame_km),
            "alpha_wash": alpha_wash,
            "jumlah_label": len(terpilih),
            "jumlah_pin": n_pin,
            "alpha_jalan": round(jalan_alpha, 3),
            "blend_faktor": None if blend_faktor is None
                            else round(blend_faktor, 3),
            "chip": chip_pada(beat.get("chip"), t),
            "fps": FPS,
            "mode_uji": bool(mode_uji),
            "subtitle_terbakar": bool(
                mode_uji and subtitle_pada(
                    beat.get("subtitle"), t)),
        }
