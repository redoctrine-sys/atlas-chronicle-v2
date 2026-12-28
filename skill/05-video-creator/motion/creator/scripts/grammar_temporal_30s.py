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
  langkah coverage luar = 0 (tanpa bingkai pucat). Panel
  berikut TIDAK tampil sebagai inset sepanjang zoom (cacat
  Skipper 2026-12-28 frame 4s bukti prolog, kotak span24
  kanan atas): blend coverage panel berikut hanya jendela
  7/8 frame ujung zoom (full-frame ke panel tetangga utuh)
  dan/atau jendela 8 frame setara sebelum batas langkah
  panel internal (>2 panel) dengan coverage feathered;
  di luar jendela base = warp panel kini saja. Info per
  frame memuat tepi_panel{maks_gradien_coverage,status}
  (qc_tepi_panel warp_cakupan) supaya deklarasi/gate 08
  bisa menolak tepi kotak keras.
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
from model_30s import (BLEND_AKHIR_ZOOM_FRAME,  # noqa: E402
                       BLEND_AWAL_ZOOM_FRAME, FPS_KANONIK,
                       PEMETAAN_SPAN_SAH, RAMP_FURNITURE_30S,
                       RAMP_FURNITURE_LAMA,
                       RAMP_TACTICAL_30S,
                       SPAN_WORLD_ROBINSON_MIN,
                       cek_kontinuitas_zoom,
                       cek_timing_furniture,
                       cek_satu_proyeksi_zoom,
                       cek_flicker_spike,
                       cek_rasio_upscale_zoom,  # noqa: F401
                       SONNET_ATRIBUSI, SONNET_LABEL_PIN_GAP_PX,
                       SONNET_PIN_TINGGI,
                       SONNET_SUBTITLE_GEOMETRI, cek_sonnet_1_9,
                       span_pada_e)
from renderer_opsi_c import (buat_label_layer, render_opsi_c,  # noqa: E402
                             ukuran_label_1h)
from warp_cakupan import (blend_langkah_terukur,  # noqa: E402
                          qc_tepi_panel, warp_panel)

PROYEKSI_PANEL = ("mercator", "robinson1920")
FPS = FPS_KANONIK  # satu rumah model_30s (vonis 1)
SETTLE_AWAL, SETTLE_AKHIR = 6, 7
BLEND_AWAL = BLEND_AWAL_ZOOM_FRAME    # 7, satu rumah model_30s
BLEND_AKHIR = BLEND_AKHIR_ZOOM_FRAME  # 8, satu rumah model_30s
HOLD_NONWASH, REVEAL_DURASI, HOLD_WASH = 0.445, 1.5, 0.5
FADE_HILANG = 0.5
CHIP_POP = 0.6
ALPHA_MIN = 0.02
# Ramp span derajat kurva VISUAL 30s (Skipper 2026-12-28
# 11:08 transisi kota/font seperti klip 30s): hanya
# kota-penting alpha 1 sejak world; negara/geo/sungai/
# kota-cerita/jalan masuk bersama akhir zoom 32->25
# fade-out 17,5->13,5; kota-tambahan 30->24. Ramp lama
# 52->37/56->39/130->75 salah terhadap visual (kota
# terbaca tengah zoom, Baghdad fade-in tengah zoom),
# disimpan RAMP_FURNITURE_LAMA tes negatif. Set tactical
# (label/kota/jalan) 18,5->14; label bersama region/tactical
# alpha = terbesar kedua ramp, posisi/rotasi/diameter pin
# bermorfosis span 19->13,5 (P1-1 review Opus 2026-12-27).
RAMP = RAMP_FURNITURE_30S  # satu rumah model_30s
RAMP_TACTICAL = RAMP_TACTICAL_30S
MORPH_SPAN = (19.0, 13.5)      # region -> tactical §1O
LABEL_KAYA_MIN = 23            # kaya-30s zoom menengah/dekat
FRAME_KM_KAYA = 8000           # di bawah ini kaya wajib §1O
# Sonnet 3/4: kota gelombang tidak boleh kalah cap oleh
# label geo/sungai tambahan; negara tetap pertama.
PRIORITAS = {"negara": 0, "kota-penting": 1,
             "kota-cerita": 2, "kota-tambahan": 3,
             "geografi": 4, "pegunungan": 4,
             "laut": 5, "danau": 5, "sungai": 6,
             "jalan": 7}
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
SUBTITLE_GEOMETRI = dict(SONNET_SUBTITLE_GEOMETRI)  # Sonnet 8 kartu krem besar 30s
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
        a *= max(0.0, (span_deg - habis) / (keluar - habis))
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


def alpha_item(item, span_deg):
    """Alpha pasangan label-pin gelombang Sonnet 3.

    regional: ramp kelas zoom pertama lalu fade zoom kedua;
    lokal: ramp tactical zoom kedua saja. Baghdad penting
    alpha 1 sejak world. Negara set bersama bertahan.
    """
    gel = item.get("gelombang")
    if gel == "lokal":
        a = _alpha_satu_ramp(RAMP_TACTICAL, span_deg)
    elif gel == "regional":
        a = _alpha_satu_ramp(RAMP[item["kelas"]], span_deg)
    else:
        return alpha_ramp(item["kelas"], span_deg,
                          item.get("set", "region"))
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
    """Span frame log-linear SATU easing utuh beat (30s).

    Bukan log-linear per langkah panel jatah e sama besar:
    kecepatan zoom jatuh 40% satu frame di batas span120
    dan furniture penuh jauh sebelum settle (cacat
    Skipper 2026-12-28 08:59). Panel hanya sumber detail
    piramida satu sumber di bawah kamera yang sama; yang
    berubah mengikuti zoom hanya labeling.
    """
    return span_pada_e([p["span_deg"] for p in panel], e,
                       PEMETAAN_SPAN_SAH)


def posisi_panel(panel, e):
    """(pos, i, frac, span): panel kini dari span frame."""
    spans = [p["span_deg"] for p in panel]
    span = span_frame(panel, e)
    if len(spans) == 1:
        return 0.0, 0, 0.0, span
    turun = spans[0] > spans[-1]
    i = len(spans) - 2
    for k in range(len(spans) - 1):
        if turun:
            if spans[k] >= span >= spans[k + 1]:
                i = k
                break
        elif spans[k] <= span <= spans[k + 1]:
            i = k
            break
    denom = math.log(spans[i + 1]) - math.log(spans[i])
    frac = 0.0 if denom == 0 else min(1.0, max(
        0.0, (math.log(span) - math.log(spans[i])) / denom))
    return i + frac, i, frac, span


def _ease_cubic_inverse(y):
    y = min(1.0, max(0.0, y))
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if ease_cubic(mid) < y:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def faktor_blend_batas_panel(zi, zn, n_panel):
    """Faktor blend jendela batas panel lama (7/8 frame).

    Dipertahankan untuk tes/kompatibilitas; render kini
    blend kontinu frac piramida satu sumber (glip-glip
    Skipper 2026-12-28), bukan jendela ini.
    """
    if n_panel < 3 or zn <= 0:
        return None, None
    for k in range(1, n_panel - 1):
        e_batas = k / (n_panel - 1)
        zi_batas = SETTLE_AWAL + _ease_cubic_inverse(
            e_batas) * (zn - SETTLE_AWAL - SETTLE_AKHIR)
        awal = round(zi_batas) - 8
        if awal <= zi < awal + 8:
            return (zi - awal + 1) / 9, k
    return None, None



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




def _xy_morph(item, e, span_deg, panel=None):
    """Posisi item; xy_panel_tactical bermorfosis 19->13,5.

    Dengan panel: posisi layar relatif anchor tiap panel
    diskala span panel/span frame, di-lerp antar langkah
    — sejajar warp base walau panel perantara berpusat
    geser dari anchor. Tanpa panel: lerp xy_panel lama.
    """
    if panel:
        target = target_anchor_layar(panel, e)
        _pos, i, f, _span = posisi_panel(panel, e)

        def layar(k, xy_k):
            skala = panel[k]["span_deg"] / span_deg
            anch_k = panel[k]["anchor_xy"]
            return (target[0] + (xy_k[0] - anch_k[0]) * skala,
                    target[1] + (xy_k[1] - anch_k[1]) * skala)

        a = layar(i, item["xy_panel"][i])
        b = layar(i + 1, item["xy_panel"][i + 1])
        xy = (a[0] + (b[0] - a[0]) * f,
              a[1] + (b[1] - a[1]) * f)
    else:
        xy = _lerp_xy(item["xy_panel"], e)
    if item.get("xy_panel_tactical"):
        xt = _xy_morph(
            dict(item, xy_panel=item["xy_panel_tactical"],
                 xy_panel_tactical=None),
            e, span_deg, panel)
        m = faktor_morph(span_deg)
        xy = (xy[0] + (xt[0] - xy[0]) * m,
              xy[1] + (xt[1] - xy[1]) * m)
    return xy


def _merc(lat):
    return math.asinh(math.tan(math.radians(lat)))


_ROBINSON_RX = (1.0000, 0.9986, 0.9954, 0.9900, 0.9822,
                0.9730, 0.9600, 0.9427, 0.9216, 0.8962,
                0.8679, 0.8350, 0.7986, 0.7597, 0.7186,
                0.6732, 0.6213, 0.5722, 0.5322)
_ROBINSON_RY = (0.0000, 0.0620, 0.1240, 0.1860, 0.2480,
                0.3100, 0.3720, 0.4340, 0.4958, 0.5571,
                0.6176, 0.6769, 0.7346, 0.7903, 0.8435,
                0.8936, 0.9394, 0.9761, 1.0000)


def _interp_tabel(tabel, lat_abs):
    x = min(18.0, lat_abs / 5.0)
    i = min(17, int(x))
    f = x - i
    return tabel[i] + f * (tabel[i + 1] - tabel[i])


def xy_robinson1920(lon, lat, ukuran=(1920, 1080)):
    """XY panel world Robinson 1920x1080 (base terkunci)."""
    s1 = (2440.0 * 1920 / 2560.0) / (2 * 0.8487 * math.pi)
    xr = 0.8487 * math.radians(lon) * _interp_tabel(
        _ROBINSON_RX, abs(lat))
    yr = 1.3523 * _interp_tabel(_ROBINSON_RY, abs(lat)) \
        * (1 if lat >= 0 else -1)
    return (ukuran[0] / 2 + xr * s1 * ukuran[0] / 1920,
            ukuran[1] / 2 - yr * s1 * ukuran[1] / 1080)


def xy_dari_lonlat(lon, lat, bbox, ukuran=(1920, 1080)):
    """XY Mercator lonlat dalam bbox panel."""
    x = (lon - bbox[0]) / (bbox[2] - bbox[0]) * ukuran[0]
    y = ((_merc(bbox[3]) - _merc(lat))
         / (_merc(bbox[3]) - _merc(bbox[1])) * ukuran[1])
    return x, y


def xy_dari_lonlat_panel(lon, lat, panel,
                         ukuran=(1920, 1080)):
    """XY lonlat menurut proyeksi panelnya sendiri."""
    if panel.get("proyeksi") == "robinson1920":
        return xy_robinson1920(lon, lat, ukuran)
    return xy_dari_lonlat(lon, lat, panel["bbox"], ukuran)


def target_anchor_layar(panel, e):
    """Posisi layar anchor tujuan geografis pada progres e.

    Pusat kamera lerp pusat panel awal -> anchor_lonlat
    menurut e, span log-utuh: warp tiap panel (anchor
    panel -> target, skala span panel/span frame) sejajar
    geografis antar panel satu proyeksi. Lerp anchor_xy
    antar panel menggeser geografi panel perantara
    (ghost/seam glip-glip) dan lerp lurus awal->akhir
    sama salahnya; anchor layar memang menjauh dulu dari
    tengah saat zoom dari world (geografi), lalu kembali.
    """
    span = span_frame(panel, e)
    anch = panel[-1]["anchor_lonlat"]
    bbox0 = panel[0]["bbox"]
    clon0 = (bbox0[0] + bbox0[2]) / 2
    cmerc0 = (_merc(bbox0[1]) + _merc(bbox0[3])) / 2
    clon = clon0 + e * (anch[0] - clon0)
    cmerc = cmerc0 + e * (_merc(anch[1]) - cmerc0)
    af = panel[-1]["anchor_xy"]
    return (af[0] + (anch[0] - clon) / span * 1920.0
            * af[0] / 960.0,
            af[1] - (_merc(anch[1]) - cmerc)
            / math.radians(span) * 1920.0 * af[1] / 540.0)


def cek_jalur_kamera(beat, ukuran=(1920, 1080)):
    """[pesan FAIL] jalur kamera zoom berlabuh anchor.

    Tiap panel wajib anchor_lonlat + anchor_xy cocok
    proyeksi panelnya (<=12px, angka checker): anchor
    Mercator pada panel Robinson menunjuk Madagaskar
    (cacat Skipper 2026-12-28). World Mercator sah
    (vonis "Gapapa" 2026-12-28, supersedes wajib
    Robinson) asal anchor cocok dan leg satu proyeksi.
    Posisi layar anchor wajib monoton mendekati anchor
    panel akhir.
    """
    gagal = []
    panel = beat.get("panel") or []
    if len(panel) < 2:
        return gagal
    skala = ukuran[0] / 1920.0
    for i, p in enumerate(panel):
        proy = p.get("proyeksi", "mercator")
        if proy not in PROYEKSI_PANEL:
            gagal.append(
                "panel %d proyeksi %r tidak dikenal; wajib %r"
                % (i, proy, PROYEKSI_PANEL))
            continue
        anch_ll, anch_xy = p.get("anchor_lonlat"), p.get("anchor_xy")
        if not (isinstance(anch_ll, (list, tuple))
                and len(anch_ll) == 2):
            if p.get("bbox") is not None or p.get("span_deg", 0) >= SPAN_WORLD_ROBINSON_MIN:
                gagal.append(
                    "panel %d tanpa anchor_lonlat: jalur kamera "
                    "zoom wajib anchor tujuan terdeklarasi" % i)
            continue
        if not (isinstance(anch_xy, (list, tuple))
                and len(anch_xy) == 2):
            gagal.append("panel %d tanpa anchor_xy" % i)
            continue
        if proy == "mercator" and not _bbox_sah(p.get("bbox")):
            gagal.append(
                "panel %d proyeksi mercator tanpa bbox sah: "
                "anchor tidak bisa diverifikasi" % i)
            continue
        ex, ey = xy_dari_lonlat_panel(anch_ll[0], anch_ll[1],
                                      p, ukuran)
        geser = math.hypot(anch_xy[0] - ex, anch_xy[1] - ey)
        if geser > 12 * skala:
            gagal.append(
                "panel %d anchor_xy (%.0f,%.0f) kegeser %.0fpx "
                "dari proyeksi %s anchor_lonlat %r "
                "(%.0f,%.0f); zoom berlabuh titik salah "
                "(detour Madagaskar, cacat Skipper 2026-12-28)"
                % (i, anch_xy[0], anch_xy[1], geser, proy,
                   list(anch_ll), ex, ey))
    if gagal:
        return gagal
    # Jalur anchor geografis: kontinu, tanpa lompat/detour
    # diskontinu (jarak ke tengah boleh naik dulu, itu
    # geografi zoom dari world, bukan detour Madagaskar;
    # detour tertangkap cek anchor_xy vs proyeksi di atas).
    prev = None
    for j in range(41):
        e = j / 40
        xy = target_anchor_layar(panel, e)
        if prev is not None and math.hypot(
                xy[0] - prev[0], xy[1] - prev[1]) > 120 * skala:
            gagal.append(
                "jalur kamera e=%.2f lompat %.0fpx: zoom "
                "wajib kontinu tanpa detour diskontinu"
                % (e, math.hypot(xy[0] - prev[0],
                                 xy[1] - prev[1])))
            break
        prev = xy
    return gagal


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
                ex, ey = xy_dari_lonlat_panel(lon, lat, p,
                                              ukuran)
                ex, ey = ex + off[0] * skala, ey + off[1] * skala
                gx, gy = it["xy_panel"][i]
                geser = math.hypot(gx - ex, gy - ey)
                if geser > tol * skala:
                    gagal.append(
                        "%s %r panel %d kegeser %.0fpx dari "
                        "proyeksi panel lonlat+offset "
                        "(%.0f,%.0f) vs xy_panel (%.0f,%.0f); "
                        "pin/label wajib dari koordinat "
                        "daftar kota, bukan aproksimasi"
                        % (jenis, it.get("teks", ""), i,
                           geser, ex, ey, gx, gy))
    return gagal


def _bbox_frame(panel, e):
    """Bbox frame pada posisi zoom e (lerp tepi antar panel;
    persis bbox panel pada settle e=0/1)."""
    _pos, i, f, _span = posisi_panel(panel, e)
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
        a = alpha_item(lab, span_deg)
        if a > 0:
            calon.append((PRIORITAS[lab["kelas"]], a, lab))
    calon.sort(key=lambda c: c[0])
    terpilih, kotak = [], []
    for _p, a, lab in calon:
        x, y = lab["_xy"]
        if not (-80 <= x <= 2000 and -60 <= y <= 1140):
            continue
        w = _sprite_label(lab["kelas"], lab["teks"],
                          frame_km).width * 0.72
        # Sonnet 1: nama menempel kiri/kanan pin, sejajar
        # tengah; _xy kota = titik pin, bukan pusat label.
        if lab["kelas"].startswith("kota-"):
            arah = -1 if lab.get("sisi_label") == "kiri" else 1
            x = x + arah * (w / 2 + 18 + SONNET_LABEL_PIN_GAP_PX)
        h = _sprite_label(lab["kelas"], lab["teks"],
                          frame_km).height * 0.42
        box = (x - w / 2 - 4, y - h / 2 - 4,
               x + w / 2 + 4, y + h / 2 + 4)
        if lab["teks"] != "Baghdad" and box[0] < 380 \
                and box[2] > 80 and box[1] < 160 and box[3] > 70:
            continue  # jangan terpotong chip tahun (Sonnet 1)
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
        dx, dy = g.get("shadow_offset", (5, 6))
        d.rounded_rectangle([x0 + dx * s, y0 + dy * s,
                             x0 + lebar + dx * s,
                             y0 + g["h"] * s + dy * s],
                            g["r"] * s, fill=(62, 44, 28, 90))
        d.rounded_rectangle([x0, y0, x0 + lebar, y0 + g["h"] * s],
                            g["r"] * s,
                            fill=(248, 235, 203, 242),
                            outline=(138, 106, 59, 255),
                            width=max(1, round(g.get("outline_w", 2) * s)))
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
                          ukuran)
    # Panel resolusi NATIVE (im boleh lebih lebar dari
    # frame; anchor/target koordinat frame): crop di
    # piksel native supaya detail panel perantara tidak
    # dibuang resize turun sebelum warp (penajaman
    # tengah zoom Skipper 2026-12-28).
    w, h = ukuran
    r = im.width / w
    cw, ch = w / scale * r, h / scale * r
    x0 = anchor[0] * r - target[0] / scale * r
    y0 = anchor[1] * r - target[1] / scale * r
    kotak = (round(x0), round(y0),
             round(x0 + cw), round(y0 + ch))
    crop = im.crop(kotak).resize(ukuran, Image.LANCZOS)
    # Coverage: crop keluar panel = alpha 0, BUKAN padding
    # hitam PIL (bar hitam tepi frame saat panel perantara
    # berpusat geser tidak menutup frame, terlihat contact
    # sheet 10-11s). Pemanggil mengomposit di atas warp
    # panel awal sebagai pengisi.
    alpha = Image.new("L", im.size, 255).crop(kotak) \
        .resize(ukuran, Image.LANCZOS)
    hasil = crop.convert("RGBA")
    hasil.putalpha(alpha)
    return hasil


def _frame_km_panel(panel, e):
    """frame_km frame model 30s = span_deg x 93.

    Untuk ukuran font dinamis + level wash/kaya: nominal
    beat (12000->2000) membuat font label besar jauh
    sebelum settle; 30s memakai span x 93 (font mengikuti
    span nyata kamera). Nominal beat tetap deklarasi plan.
    """
    return span_frame(panel, e) * 93.0


def _frame_km_nominal(panel, e):
    """frame_km nominal beat log-linear utuh e (kaya gate).

    Definisi nominal integrasi paket 1: panel[0].frame_km
    = dari_km, panel[-1] = ke_km beat; kepadatan kaya
    dinilai nominal ini, bukan span x 93.
    """
    a, b = panel[0]["frame_km"], panel[-1]["frame_km"]
    return math.exp(math.log(a) + e * (math.log(b)
                                       - math.log(a)))


def jumlah_label_tergambar(beat, e):
    """Label benar-benar tergambar pada posisi zoom e.

    Dihitung dari ramp+tabrakan+cap yang sama dengan jalur
    render, bukan dari deklarasi jumlah_label shot-plan.
    """
    if beat.get("cek_sonnet_1_9"):
        gagal_sonnet = cek_sonnet_1_9(
            labels=beat.get("labels"), pins=beat.get("pin"),
            panel=beat.get("panel"),
            wash=[dict(a, tint=0.20) for a in beat.get("areas", [])],
            subtitle_kartu=beat.get("subtitle_kartu"),
            chip=beat.get("chip"),
            world_furniture=beat.get("world_furniture"),
            wajib_tanggal=bool(beat.get("chip_tanggal_wajib")))
        if gagal_sonnet:
            raise ValueError("QC Sonnet 1-9 FAIL: "
                             + "; ".join(gagal_sonnet))
    panel = beat["panel"]
    span = span_frame(panel, e)
    labels = []
    for lab in beat.get("labels", []):
        lab = dict(lab)
        lab["_xy"] = _xy_morph(lab, e, span, panel)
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
        frame_km = _frame_km_nominal(panel, e)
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


def _layer_world_furniture(beat, panel, e, span, ukuran, path):
    """Sonnet 9: graticule+samudra+kompas+atribusi world.

    Alpha penuh di world, fade span 120->40; atribusi
    Cliopatria tetap terbaca selama wash/mask tampil.
    """
    wf = beat.get("world_furniture") or {}
    if not wf:
        return None, 0.0
    a = 1.0 if span >= 120 else max(0.0, (span - 40) / 80)
    if a <= 0 and not wf.get("atribusi"):
        return None, 0.0
    im = Image.new("RGBA", ukuran)
    d = ImageDraw.Draw(im, "RGBA")
    bbox = _bbox_frame(panel, e)
    if a > 0:
        for lon in range(-180, 181, 30):
            if bbox[0] <= lon <= bbox[2]:
                x, _ = xy_dari_lonlat(lon, bbox[3], bbox, ukuran)
                d.line([(x, 0), (x, ukuran[1])],
                       fill=(92, 96, 82, int(76 * a)), width=1)
        for lat in range(-60, 81, 30):
            if bbox[1] <= lat <= bbox[3]:
                _, y = xy_dari_lonlat(bbox[0], lat, bbox, ukuran)
                d.line([(0, y), (ukuran[0], y)],
                       fill=(92, 96, 82, int(76 * a)), width=1)
        for teks, lon, lat in wf.get("label_samudra") or []:
            if bbox[0] <= lon <= bbox[2] and bbox[1] <= lat <= bbox[3]:
                x, y = xy_dari_lonlat(lon, lat, bbox, ukuran)
                spr = _sprite_label("laut", teks, span * 93.0)
                spr = spr.copy(); spr.putalpha(
                    spr.split()[3].point(lambda v: int(v * a)))
                im.alpha_composite(spr, (round(x - spr.width / 2),
                                         round(y - spr.height / 2)))
        if wf.get("kompas"):
            kom = Image.open(path(wf["kompas"])).convert("RGBA")
            kom.thumbnail((150, 150), Image.LANCZOS)
            if a < 1:
                kom.putalpha(kom.split()[3].point(
                    lambda v: int(v * a)))
            im.alpha_composite(kom, (ukuran[0] - kom.width - 54,
                                     54))
    if wf.get("atribusi"):
        font = ImageFont.truetype(_font_wajib(
            FONT_SUBTITLE, "atribusi Alegreya"), 19)
        teks = str(wf["atribusi"])
        lebar = d.textlength(teks, font=font)
        d.rectangle([ukuran[0] - lebar - 28, ukuran[1] - 38,
                     ukuran[0] - 12, ukuran[1] - 10],
                    fill=(248, 235, 203, 205))
        d.text((ukuran[0] - 20, ukuran[1] - 24), teks,
               font=font, fill=(62, 44, 28, 235), anchor="rm")
    return np.asarray(im), round(a, 3)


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
    gagal_jalur = cek_jalur_kamera(beat, ukuran)
    if gagal_jalur:
        raise ValueError("QC jalur kamera FAIL: "
                         + "; ".join(gagal_jalur))
    gagal_upscale = cek_rasio_upscale_zoom(beat["panel"])
    if gagal_upscale:
        raise ValueError("QC rasio upscale zoom FAIL: "
                         + "; ".join(gagal_upscale))
    # Smoothness + timing furniture 30s: beat yang
    # mendeklarasikan pemetaan lama ditolak; renderer
    # sendiri menjalankan log-utuh (span_frame).
    pemetaan = beat.get("pemetaan_span", PEMETAAN_SPAN_SAH)
    gagal_smooth = cek_kontinuitas_zoom(beat["panel"],
                                        pemetaan) \
        + cek_satu_proyeksi_zoom(beat["panel"]) \
        + cek_timing_furniture(beat["panel"], pemetaan,
            (beat.get("zoom") or {}).get("durasi_detik"))
    if gagal_smooth:
        raise ValueError("QC smoothness/timing furniture "
                         "FAIL: " + "; ".join(gagal_smooth))
    if beat.get("cek_sonnet_1_9"):
        gagal_sonnet = cek_sonnet_1_9(
            labels=beat.get("labels"), pins=beat.get("pin"),
            panel=beat.get("panel"),
            wash=[dict(a, tint=0.20) for a in beat.get("areas", [])],
            subtitle_kartu=beat.get("subtitle_kartu"),
            chip=beat.get("chip"),
            world_furniture=beat.get("world_furniture"),
            wajib_tanggal=bool(beat.get("chip_tanggal_wajib")))
        if gagal_sonnet:
            raise ValueError("QC Sonnet 1-9 FAIL: "
                             + "; ".join(gagal_sonnet))
    panel = beat["panel"]
    # Panel resolusi native, TIDAK resize turun ke frame:
    # detail panel perantara dipakai warp apa adanya
    # (tengah zoom tajam dari sumber, Skipper 2026-12-28).
    bases = [Image.open(path(p["base"])).convert("RGB")
             for p in panel]
    bases_frame = [b if b.size == ukuran else
                   b.resize(ukuran, Image.LANCZOS)
                   for b in bases]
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
    sungai_ims = [None if not p.get("sungai") else
                  Image.open(path(p["sungai"])).convert("RGBA")
                  for p in panel]
    zoom = beat["zoom"]
    settle = zoom["mulai_detik"] + zoom["durasi_detik"]
    n_frame = round(beat["durasi_detik"] * FPS)
    for fi in range(n_frame):
        t = fi / FPS
        e, bergerak, _s = kamera_zoom(zoom, t)
        pos, i, frac, span = posisi_panel(panel, e)
        frame_km = span * 93.0
        # Base langkah: warp panel KINI saja di luar jendela
        # blend. Panel berikut tidak pernah di-blend
        # sepanjang frac zoom (inset kotak bertepi keras,
        # cacat Skipper 2026-12-28 frame 4s bukti prolog).
        anch_i = panel[i]["anchor_xy"]
        anch_j = panel[i + 1]["anchor_xy"]
        anch = target_anchor_layar(panel, e)
        zi = round((t - zoom["mulai_detik"]) * FPS)
        zn = round(zoom["durasi_detik"] * FPS)
        tepi_panel = dict(qc_tepi_panel(np.zeros((2, 2),
                                                 np.float32)),
                          jendela=None, batas_panel=None)
        blend_panel_faktor = None
        if e <= 0.0:
            base_im = bases_frame[0].copy()
        elif e >= 1.0:
            # Settle akhir/sesudah zoom: panel terakhir utuh,
            # bukan warp membesar panel sebelumnya.
            base_im = bases_frame[-1].copy()
        else:
            base_rgba = _warp_membesar(
                bases[i], anch_i,
                panel[i]["span_deg"] / span, anch, ukuran)
            if base_rgba.split()[3].getextrema()[0] < 255:
                # Panel kini tidak menutup frame (pusat
                # geser): pengisi warp panel awal pada
                # kamera yang sama, bukan bar hitam.
                # Sonnet 6: pengisi panel berikut sejajar
                # kamera, bukan world jauh (strip buram).
                pengisi = _warp_membesar(
                    bases[0], panel[0]["anchor_xy"],
                    panel[0]["span_deg"] / span, anch,
                    ukuran).convert("RGB")
                berikut = warp_panel(
                    bases[i + 1], anch_j,
                    panel[i + 1]["span_deg"] / span, anch,
                    ukuran)
                pengisi.paste(berikut, (0, 0), berikut)
                pengisi.paste(base_rgba, (0, 0), base_rgba)
                base_im = pengisi
            else:
                base_im = base_rgba.convert("RGB")
            # Jendela setara batas langkah panel internal
            # (>2 panel): 8 frame sebelum batas, panel
            # berikut masuk coverage FEATHERED (tanpa tepi
            # kotak); sesudah batas ia jadi panel kini.
            # Blend kontinu piramida satu sumber: panel
            # berikut masuk sebanding frac sepanjang
            # langkah, bukan jendela 8 frame lalu pop
            # (glip-glip Skipper 2026-12-28). Satu
            # proyeksi Mercator -> sejajar, coverage
            # feathered, detail morph bertahap; yang
            # berubah tajam hanya labeling ramp 30s.
            if frac > 0.001 and i + 1 < len(panel):
                skala_b = panel[i + 1]["span_deg"] / span
                warped = warp_panel(bases[i + 1], anch_j,
                                    skala_b, anch, ukuran)
                _smooth = frac * frac * (3 - 2 * frac)
                base_im, tepi_panel = blend_langkah_terukur(
                    base_im, warped, _smooth,
                    feather_px=28.0)
                tepi_panel = dict(tepi_panel,
                                  jendela="kontinu-satu-sumber",
                                  batas_panel=i + 1)
                blend_panel_faktor = round(frac, 3)
        # Blend ujung zoom 7/8 frame ke panel tetangga utuh
        # (full-frame, tanpa coverage inset), sesudah settle
        # awal + sebelum settle akhir (P1-5); di dalam settle
        # e=0/1 gambarnya sama, blend sia-sia.
        b_awal, b_awal_n, b_akhir, b_akhir_n = jendela_blend(zn)
        blend_faktor = None
        if b_awal_n and b_awal <= zi < b_awal + b_awal_n:
            blend_faktor = (zi - b_awal + 1) / (b_awal_n + 1)
            base_im = Image.blend(bases_frame[0], base_im,
                                  blend_faktor)
            if tepi_panel["jendela"] is None:
                tepi_panel = dict(tepi_panel, jendela="awal")
        elif b_akhir_n and b_akhir <= zi < b_akhir + b_akhir_n:
            blend_faktor = (zi - b_akhir + 1) / (b_akhir_n + 1)
            base_im = Image.blend(base_im, bases_frame[-1],
                                  blend_faktor)
            if tepi_panel["jendela"] is None:
                tepi_panel = dict(tepi_panel, jendela="akhir")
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
            lab["_xy"] = _xy_morph(lab, e, span, panel)
            labels.append(lab)
        terpilih = _pilih_label(labels, span, frame_km)
        if not bergerak and _frame_km_nominal(panel, e) \
                < FRAME_KM_KAYA \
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
            if lab.get("gelombang") == "regional" and \
                    lab["kelas"].startswith("kota-"):
                # Sonnet 7: regional penting nama gelap,
                # lokal sekunder abu pudar.
                sprite = sprite.copy()
                px = sprite.load()
                for yy in range(sprite.height):
                    for xx in range(sprite.width):
                        r, g, b, a = px[xx, yy]
                        if a and r > 90:
                            px[xx, yy] = (62, 44, 28, a)
            if al < 1:
                sprite = sprite.copy()
                sprite.putalpha(sprite.split()[3].point(
                    lambda v: int(v * al)))
            x, y = lab["_xy"]
            # Default kota di samping pin, baseline sejajar
            # pusat pin (30s: Antioch/Mosul/Basra kanan pin);
            # offset eksplisit shot-plan dihormati apa adanya.
            if lab["kelas"].startswith("kota-") and not any(
                    lab.get("offset_xy") or (0, 0)):
                x = x + sprite.width / 2 + 14
            label_im.alpha_composite(
                sprite, (round(x - sprite.width / 2),
                         round(y - sprite.height / 2)))
        label_layer = np.asarray(label_im)
        pin_layer = Image.new("RGBA", ukuran)
        n_pin = 0
        terpilih_kota = {lab["teks"]: al
                         for al, lab in terpilih
                         if lab["kelas"].startswith("kota-")}
        for im, p in pin_ims:
            # Sonnet 1: pin hanya bersama label terpilih,
            # alpha persis sama; Baghdad sejak world.
            nama = p.get("teks") or p.get("nama")
            if nama == "Baghdad":
                al = 1.0
            elif nama in terpilih_kota:
                al = terpilih_kota[nama]
            elif p.get("gelombang"):
                continue
            else:
                al = alpha_item(p, span)
            if al <= 0:
                continue
            # diameter pin bermorfosis region->tactical §1O
            tinggi = p.get("tinggi", 40) + (
                p.get("tinggi_tactical", p.get("tinggi", 40))
                - p.get("tinggi", 40)) * faktor_morph(span)
            # Skala pin 30s: pin kota-penting ring kecil
            # sejak world membesar bertahap ke settle
            # ((span_akhir/span)^0,35 lantai 0,28; world
            # span360 tinggi 53 -> +-21px), pin sekunder
            # ikut ramp akhir + skala ^0,18 lantai 0,5.
            if nama == "Baghdad":
                prog = min(1.0, max(0.0, math.log(360 / span)
                                    / math.log(360 / 24)))
                tinggi = (SONNET_PIN_TINGGI["baghdad_world"]
                          + (SONNET_PIN_TINGGI["baghdad"]
                             - SONNET_PIN_TINGGI["baghdad_world"])
                          * prog)
            elif span > panel[-1]["span_deg"]:
                tinggi *= min(1.0, max(
                    0.72, (panel[-1]["span_deg"] / span) ** 0.12))
            tinggi = max(1, int(round(tinggi)))
            pin = im.resize((max(1, round(
                im.width * tinggi / im.height)), tinggi),
                Image.LANCZOS)
            if al < 1:
                a_ch = pin.split()[3].point(
                    lambda v: int(v * al))
                pin.putalpha(a_ch)
            x, y = _xy_morph(p, e, span, panel)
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
        # Sonnet 2: sungai panel di-warp kamera sama, blend
        # panel berikut smoothstep; alpha ramp sungai.
        sungai_alpha = max(alpha_ramp("sungai", span, "region"),
                           alpha_ramp("sungai", span, "tactical"))
        sungai_layer = None
        if sungai_alpha > 0 and any(sungai_ims):
            if e >= 1.0:
                sungai_im = sungai_ims[-1].resize(
                    ukuran, Image.LANCZOS)
            else:
                sungai_im = _warp_membesar(
                    sungai_ims[i], anch_i,
                    panel[i]["span_deg"] / span, anch, ukuran)
                if frac > 0.001 and sungai_ims[i + 1] is not None:
                    berikut = warp_panel(
                        sungai_ims[i + 1], anch_j,
                        panel[i + 1]["span_deg"] / span, anch,
                        ukuran)
                    sm = frac * frac * (3 - 2 * frac)
                    sungai_im = Image.blend(sungai_im, berikut, sm)
            # Recolor alpha ke garis air abu-cokelat v4 gelap
            # supaya terbaca di atas wash (Sonnet 2).
            alpha_s = sungai_im.split()[3].point(
                lambda v: int(v * sungai_alpha))
            sungai_im = Image.new("RGBA", ukuran,
                                  (104, 116, 112, 255))
            sungai_im.putalpha(alpha_s)
            sungai_layer = np.asarray(sungai_im)
        furniture_layer, world_alpha = _layer_world_furniture(
            beat, panel, e, span, ukuran, path)
        hasil = render_opsi_c(
            np.asarray(base_im), areas, frame_km=frame_km,
            sungai_rgba=sungai_layer,
            jalan_rgba=jalan_layer, label_rgba=label_layer,
            pin_rgba=np.asarray(pin_layer),
            furniture_rgba=furniture_layer)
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
            "pasangan_label_pin": sum(
                1 for _al, _lab in terpilih
                if _lab["kelas"].startswith("kota-")),
            "alpha_sungai": round(sungai_alpha, 3),
            "alpha_world_furniture": world_alpha,
            "alpha_jalan": round(jalan_alpha, 3),
            "pemetaan_span": PEMETAAN_SPAN_SAH,
            "alpha_furniture": {
                k: round(alpha_ramp(k, span, "bersama"), 3)
                for k in ("negara", "kota-penting",
                          "kota-cerita", "kota-tambahan",
                          "jalan")},
            "anchor_layar": [round(anch[0], 1),
                             round(anch[1], 1)],
            "blend_faktor": None if blend_faktor is None
                            else round(blend_faktor, 3),
            # Blend coverage panel berikut hanya jendela
            # batas panel; None di luar jendela (tanpa inset).
            "blend_panel_berikut_faktor":
                None if blend_panel_faktor is None
                else round(blend_panel_faktor, 3),
            # Metrik tepi panel untuk deklarasi/gate 08:
            # status FAIL = tepi kotak keras, wajib ditolak.
            "tepi_panel": tepi_panel,
            "chip": chip_pada(beat.get("chip"), t),
            "fps": FPS,
            "mode_uji": bool(mode_uji),
            "subtitle_terbakar": bool(
                mode_uji and subtitle_pada(
                    beat.get("subtitle"), t)),
        }
