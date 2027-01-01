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
- banner kain + jejak dotted [TERKUNCI Skipper 2026-12-28
  16:42 "Nice kunci"; tersambung renderer lane B
  2026-12-28 review Sonnet B1]: beat["banner"] digambar
  per frame di layer troop-banner §1N (di atas pin, di
  bawah label) lewat jejak_banner.gambar_jejak (radius
  9/jarak 31/lengkung 0,12 pada 1920, diskala ukuran
  frame) + composite layer1/layer2 banner UJI; banner
  mengikuti ujung jejak, draw-on ease dari mulai_detik
  (kata pemicu VO, dihitung adapter plan_ke_beat) selama
  durasi_detik jejak atau sampai akhir beat. Jangkar
  banner = tengah-bawah sprite pada titik posisi/ujung
  jejak; tinggi px layar tetap sesuai deklarasi (skala
  damped §1A belum berangka terkunci). Banner tanpa
  jejak = unit belum bergerak, diam di posisi.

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
 "jalan": {"aset": "skill/.../road-zoom-dekat-alpha.png",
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
 "banner": [{"pihak": "mongol", "unit_id": "mongol-1",
             "layer1": "skill/.../layer1....png",
             "layer2": "skill/.../layer2....png",
             "lonlat": [48.51, 34.80], "tinggi": 260,
             "coa_centered": true, "margin_px": 29,
             "coa_id": "...", "checklist_coa": true,
             "sumber_coa": "coa", "status_kunci": "UJI",
             "jejak": {"dari": {"jenis": "kota-utama",
                                "nama": "Hamadan",
                                "lonlat": [48.51, 34.80]},
                       "ke": {"jenis": "kota-utama",
                              "nama": "Baghdad",
                              "lonlat": [44.36, 33.31]},
                       "kata_pemicu": "marched",
                       "mulai_detik": 1.2,
                       "durasi_detik": 2.5,
                       "warna_rgb": [168, 52, 42]}}],
 "chip": [{"detik": 0, "teks": "1258", "tahun_berubah": true}],
 "subtitle": [{"detik": 0, "teks": "..."}],
 "zoom": {"mulai_detik": 0.6, "durasi_detik": 3.0},
 "durasi_detik": 12.0}
xy_panel = posisi di tiap panel langkah (sepanjang panel);
posisi antar panel di-lerp mengikuti e zoom (anchor lerp).
Mask area sejajar panel terakhir; mask panel lain opsional
lewat "mask_panel": [path|null, ...]. Tiap mask wajib
"mask_geo" / "mask_panel_geo" {"proyeksi": "mercator",
"bbox"}: mask ditempel menurut koordinatnya (mask_geo.py).
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
                       cek_jalan_sejajar, cek_kontinuitas_zoom,
                       cek_lapisan_sungai, cek_tata_label,
                       peran_pin, MASK_HALUS_SIGMA_PX_1920,
                       cek_timing_furniture,
                       cek_satu_proyeksi_zoom,
                       cek_flicker_spike,
                       upscale_wilayah_maks, cek_upscale_wilayah,
                       SONNET_WILAYAH_SPAN_MIN,
                       cek_rasio_upscale_zoom,  # noqa: F401
                       SONNET_ATRIBUSI, SONNET_LABEL_PIN_GAP_PX,
                       SONNET_PIN_TINGGI,
                       SONNET_SUBTITLE_GEOMETRI, cek_sonnet_1_9,
                       SOROT_KOTA, kota_disorot, cek_sorot_kota,
                       span_pada_e)
from renderer_opsi_c import (buat_label_layer, render_opsi_c,  # noqa: E402
                             ukuran_label_1h)
from mask_geo import cek_geo, warp_mask  # noqa: E402
from warp_cakupan import (coverage_taper_dalam,  # noqa: E402
                          qc_tepi_panel, rect_panel, taper_sumbu,
                          warp_panel)
_BANNER_NAMA = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset",
    "banner-label", "creator", "scripts"))
sys.path.insert(0, _BANNER_NAMA)
from banner_name import compose as _compose_banner_nama  # noqa: E402
from banner_layers import (bentuk_dari_nama,  # noqa: E402
                           cek_tabrakan_kain)
from tier_render import canonical_negara  # noqa: E402
_SHIELD = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset", "shield",
    "creator", "scripts"))
sys.path.insert(0, _SHIELD)
from shield_flag_coa import validasi_coa_party, validasi_tanpa_lambang  # noqa: E402
sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
    "03-raw-asset", "flag", "creator", "scripts")))
from flag_izin import tolak_flag  # noqa: E402
sys.path.insert(0, os.path.join(_ENV, "..", "..", "..", "data-sheets",
                                "creator", "scripts"))
import kartu_tokoh  # noqa: E402
sys.path.insert(0, _HERE)
from jejak_banner import gambar_jejak, validasi_jejak  # noqa: E402
import ikon_gambar  # noqa: E402
import label_alam  # noqa: E402

# Hanya Mercator: Robinson superseded, panel robinson1920
# ditolak apa pun (Skipper 2026-12-28 19:41).
PROYEKSI_PANEL = ("mercator",)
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
LABEL_KAYA_MIN = 12            # kaya-30s zoom menengah/dekat
FRAME_KM_KAYA = 8000           # di bawah ini kaya wajib §1O
# Sonnet 3/4: kota gelombang tidak boleh kalah cap oleh
# label geo/sungai tambahan; negara tetap pertama.
PRIORITAS = {"negara": 0, "kota-penting": 1,
             "kota-cerita": 2, "kota-tambahan": 3,
             "geografi": 4, "pegunungan": 4,
             # laut/danau setara geografi: Persian Gulf tidak boleh
    # tergusur cap 24 oleh geo tambahan (frame 30s 17 dtk).
    "laut": 4, "danau": 4, "sungai": 6,
             "jalan": 7}
# Prioritas nama label (mis. sungai utama didahulukan saat
# cap 24) tinggal di data_blok.prioritas_label beat ini
# (lingkup L), bukan daftar nama di engine.
INK = (62, 44, 28)
# Chip code 30s §1O vonis 12: AlegreyaSans-Bold 38, x96 y84
# h60 r6, outline (138,106,59) w2, shadow offset 4/5.
CHIP_MERAH, CHIP_TEKS_MERAH = (179, 38, 30), (255, 243, 214)
CHIP_PARCH, CHIP_TEKS = (248, 235, 203, 242), INK
CHIP_OUTLINE = (138, 106, 59)
CHIP_GEOMETRI = {"x": 96, "y": 84, "h": 60, "r": 6,
                 "font_px": 38, "outline_w": 2,
                 "shadow_offset": (4, 5)}
# Plakat subtitle satu baris: angka satu rumah model_30s
# (vonis 2026-12-28 13:27: Alegreya 28, h56, y973).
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


def laju_rata(t, tepi=0.15):
    """Jalan barisan jauh: naik dan turun pelan di `tepi` pertama dan
    terakhir, selebihnya kecepatan tetap. Dipakai jejak `laju: rata`,
    supaya banner terlihat berangkat tepat di katanya dan tidak
    berhenti lama sebelum kalimat selesai."""
    t = min(1.0, max(0.0, t))
    v = 1 / (1 - tepi)
    if t < tepi:
        return v * t * t / (2 * tepi)
    if t > 1 - tepi:
        return 1 - v * (1 - t) ** 2 / (2 * tepi)
    return v * (t - tepi / 2)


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
    sejak = item.get("tampil_sejak_span")
    if sejak and span_deg < sejak + 10:
        # Kota yang harus terbaca sejak zoom menengah (mis. dunia
        # Islam di prolog): muncul 10 derajat sebelum span itu.
        return max(0.0, min(1.0, (sejak + 10 - span_deg) / 10))
    if item.get("bertahan"):
        # Kota regional yang juga simpul jalan tactical
        # (Kermanshah): nama+pin tidak padam di zoom kedua.
        a = max(_alpha_satu_ramp(RAMP[item["kelas"]], span_deg),
                _alpha_satu_ramp(RAMP_TACTICAL, span_deg))
    elif gel == "lokal":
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
    total = zoom.get("hanyut_sampai_detik")
    if total:  # peta tidak pernah diam: hanyut pelan sebelum dan sesudah zoom
        d = 0.06
        if i < SETTLE_AWAL:
            return d * max(0.0, t) / max(1e-6, mulai + SETTLE_AWAL / FPS), False, settle
        if i >= n - SETTLE_AKHIR:
            t1 = mulai + (n - SETTLE_AKHIR) / FPS
            return min(1.0, 1 - d + d * (t - t1) / max(1e-6, total - 1 / FPS - t1)), False, settle
        return d + (1 - 2 * d) * ease_cubic((i - SETTLE_AWAL) / (n - SETTLE_AWAL - SETTLE_AKHIR)), True, settle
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
    if denom == 0:
        # Pan: span panel sama, posisi dari kemajuan kamera.
        pos = min(max(e, 0.0), 1.0) * (len(spans) - 1)
        i = min(int(pos), len(spans) - 2)
        return pos, i, pos - i, span
    frac = min(1.0, max(
        0.0, (math.log(span) - math.log(spans[i])) / denom))
    return i + frac, i, frac, span


def bobot_panel(panel, i, frac):
    """[(indeks panel, bobot)] urut span kasar -> halus.

    Panel yang span-nya >= panel kasar langkah ini jadi dasar
    berbobot 1; panel halus tetangganya masuk sebobot
    smoothstep. Berlaku sama untuk zoom-in, zoom-out (urutan
    plan terbalik), dan pan (span sama: semuanya dasar), jadi
    dasar frame tidak pernah panel terhalus.
    """
    s = [p["span_deg"] for p in panel]
    urut = sorted(range(len(s)), key=lambda k: -s[k])
    if len(s) == 1:
        return [(0, 1.0)]
    kasar, halus, f = i, i + 1, frac
    if s[halus] > s[kasar]:
        kasar, halus, f = halus, kasar, 1.0 - frac
    hasil = [(k, 1.0) for k in urut if s[k] >= s[kasar]]
    if s[halus] < s[kasar] and f > 0.001:
        hasil.append((halus, f * f * (3 - 2 * f)))
    return hasil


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
    (minimum 2 dtk), bukan ditambah di atasnya.

    `lanjutan` = wash yang sudah penuh di beat sebelumnya: menyala
    sejak frame pertama; batas tampil 2-5 detik tetap berlaku."""
    if area.get("lanjutan"):
        return {"negara": area.get("negara"), "mulai_detik": 0.0,
                "penuh_detik": 0.0, "hilang_mulai_detik": round(
                    area.get("hilang_setelah_detik", 3), 3)}
    mulai = max(area["disebut_vo_detik"],
                settle_detik + HOLD_NONWASH)
    penuh = mulai + REVEAL_DURASI
    return {"negara": area.get("negara"),
            "mulai_detik": round(mulai, 3),
            "penuh_detik": round(penuh, 3),
            "hilang_mulai_detik": round(
                penuh + area.get("hilang_setelah_detik", 3), 3)}


def sisa_banner(areas, lab, t, settle_detik):
    """1..0: banner pihak yang jatuh di tengah kalimat ikut padam
    bersama wash-nya (`padam_di_kata`), supaya nama kekhalifahan tidak
    tinggal sesudah VO berkata ia menyerah. Banner lain tetap 1."""
    party = (lab.get("banner_nama") or {}).get("party")
    for a in areas or []:
        if party and a.get("padam_di_kata") \
                and a.get("negara") == party:
            mulai = timing_wash(a, settle_detik)["hilang_mulai_detik"]
            return min(1.0, max(0.0, 1 - (t - mulai) / FADE_HILANG))
    return 1.0


def envelope_wash(area, t, settle_detik):
    """Alpha wash satu area: reveal sesudah settle, hilang.

    Reveal mulai max(sebutan VO, settle+hold non-wash);
    sebutan VO saat kamera masih bergerak menunggu settle —
    wash tidak pernah muncul di tengah gerak kamera. Fade
    hilang mulai hilang_mulai_detik timing_wash (sejak
    wash penuh, vonis 4).

    Wash `lanjutan` {sisa, turun_detik}: tersambung penuh dari beat
    sebelumnya, menipis ke `sisa`, bertahan, lalu padam pelan (1,2 detik)."""
    tw = timing_wash(area, settle_detik)
    lanjut = area.get("lanjutan")
    if lanjut:
        turun = ease_cubic(t / lanjut["turun_detik"])
        padam = 1.0 - ease_cubic((t - tw["hilang_mulai_detik"]) / 1.2)
        return (1.0 - (1.0 - lanjut["sisa"]) * turun) * padam, 0.0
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
    if z.get("gerak") != "tahan":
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
    for b in beat.get("banner", []) or []:
        j = b.get("jejak") if isinstance(b, dict) else None
        if isinstance(j, dict) and isinstance(
                j.get("mulai_detik"), (int, float)):
            cues.append({
                "detik": round(j["mulai_detik"] + 0.05, 3),
                "jenis": "marker-titik",
                "momen": "jejak-banner-%s" % b.get("pihak")})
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
    """XY Robinson 1920x1080 — LEGACY aset lama saja,
    bukan jalur panel (panel robinson1920 ditolak)."""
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
    """XY lonlat panel Mercator; proyeksi lain ditolak.

    Robinson superseded (Skipper 2026-12-28 19:41):
    xy_robinson1920 tinggal legacy aset lama, tidak
    dipakai jalur panel.
    """
    proy = panel.get("proyeksi", "mercator")
    if proy not in PROYEKSI_PANEL:
        raise ValueError(
            "proyeksi panel %r ditolak; jalur panel hanya "
            "%r (Robinson superseded)" % (proy, PROYEKSI_PANEL))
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
    af = panel[-1]["anchor_xy"]
    clon0, cmerc0 = _pusat_panel(panel[0]["bbox"])
    clon1, cmerc1 = anch[0], _merc(anch[1])
    w, h = 2.0 * af[0], 2.0 * af[1]
    b1 = panel[-1].get("bbox")
    if b1:
        # Anchor boleh tidak di tengah panel akhir: kamera
        # berlabuh ke PUSAT panel itu, dan ukuran frame dihitung
        # dari letak anchor di bbox. Menganggap anchor = pusat
        # membuat awal zoom melompat dari panel pertama.
        fx = (anch[0] - b1[0]) / (b1[2] - b1[0])
        fy = (_merc(b1[3]) - _merc(anch[1])) \
            / (_merc(b1[3]) - _merc(b1[1]))
        if 0.01 < fx < 0.99 and 0.01 < fy < 0.99:
            w, h = af[0] / fx, af[1] / fy
            clon1, cmerc1 = _pusat_panel(b1)
    def di(e, span):
        clon = clon0 + e * (clon1 - clon0)
        cmerc = cmerc0 + e * (cmerc1 - cmerc0)
        return (w / 2 + (anch[0] - clon) / span * w,
                h / 2 - (_merc(anch[1]) - cmerc)
                / math.radians(span) * w)
    # Kota jauh dari tengah peta dunia (Delhi, Dali): rumus di atas
    # melempar kota tujuan ke luar layar, atau melompat lebih dari
    # batas cek_jalur_kamera. Hanya untuk jalur seperti itu, kotanya
    # berjalan lurus dari tempatnya di frame awal ke tempatnya di
    # frame akhir. Baghdad dan jalur lain yang sah tidak berubah.
    jalur = [di(j / 40, span_frame(panel, j / 40)) for j in range(41)]
    awal, akhir = jalur[0], jalur[-1]
    if 0 < awal[0] < w and 0 < awal[1] < h and (
            any(not (0.03 * w < x < 0.97 * w
                     and 0.03 * h < y < 0.97 * h) for x, y in jalur)
            or any(math.dist(a, b) > w / 16
                   for a, b in zip(jalur, jalur[1:]))):
        return (awal[0] + e * (akhir[0] - awal[0]),
                awal[1] + e * (akhir[1] - awal[1]))
    return di(e, span)


def panel_satu_anchor(panel, ukuran=(1920, 1080)):
    """Panel dengan anchor dinyatakan di SATU titik geografis
    (anchor panel akhir). Kontrak 04 meminta anchor tiap panel di
    dalam bbox-nya sendiri, jadi pada pan titiknya beda; rumus
    kamera menganggap titiknya sama, dan tanpa ini panel lain
    ditempel di tempat salah. Anchor yang sudah sama tidak
    disentuh."""
    tuju = panel[-1].get("anchor_lonlat") if panel else None
    if not tuju:
        return panel
    out = []
    for p in panel:
        a = p.get("anchor_lonlat")
        if a and p.get("bbox") and max(
                abs(a[0] - tuju[0]), abs(a[1] - tuju[1])) > 1e-6:
            p = dict(p, anchor_lonlat=list(tuju), anchor_xy=list(
                xy_dari_lonlat_panel(tuju[0], tuju[1], p, ukuran)))
        out.append(p)
    return out


def _pusat_panel(bbox):
    """(lon, merc) pusat bbox Mercator."""
    return ((bbox[0] + bbox[2]) / 2,
            (_merc(bbox[1]) + _merc(bbox[3])) / 2)


def rect_pada(panel, k, span, target, ukuran):
    """Rect panel k di frame; panel world menutup lebar penuh
    karena komposit mengulangnya horizontal."""
    r = rect_panel(panel[k]["anchor_xy"],
                   panel[k]["span_deg"] / span, target, ukuran)
    if panel[k]["span_deg"] >= 359:
        r = (0.0, r[1], float(ukuran[0]), r[3])
    return r


def lubang_frame(panel, e, ukuran=(1920, 1080)):
    """Fraksi frame yang tidak tertutup panel mana pun (hitam)
    pada progres e, dari bobot+rect yang sama dengan
    komposit_panel. Titik uji tiap 8 px."""
    if e <= 0.0 or e >= 1.0 or len(panel) < 2:
        return 0.0
    _pos, i, frac, span = posisi_panel(panel, e)
    target = target_anchor_layar(panel, e)
    xs, ys = np.arange(4, ukuran[0], 8), np.arange(4, ukuran[1], 8)
    kosong = np.ones((len(ys), len(xs)), np.float32)
    for n, (k, b) in enumerate(bobot_panel(panel, i, frac)):
        r = rect_pada(panel, k, span, target, ukuran)
        if n == 0:
            # dasar tanpa taper; 1,5 px = pembulatan warp
            cy = (ys >= r[1] - 1.5) & (ys <= r[3] + 1.5)
            cx = (xs >= r[0] - 1.5) & (xs <= r[2] + 1.5)
        else:
            cy, cx = (c[s] for c, s in zip(
                taper_sumbu(ukuran, r), (ys, xs)))
        kosong *= 1.0 - b * np.outer(cy, cx)
    return float((kosong > 0.02).mean())


def cek_jalur_kamera(beat, ukuran=(1920, 1080)):
    """[pesan FAIL] jalur kamera zoom berlabuh anchor.

    Tiap panel wajib anchor_lonlat + anchor_xy cocok
    proyeksi panelnya (<=12px, angka checker): anchor
    salah proyeksi menunjuk Madagaskar (cacat Skipper
    2026-12-28). Hanya panel Mercator sah (world DEM
    Mercator vonis "Gapapa" 2026-12-28; Robinson
    superseded, panel robinson1920 FAIL apa pun —
    Skipper 2026-12-28 19:41).
    Posisi layar anchor wajib monoton mendekati anchor
    panel akhir.
    """
    gagal = []
    panel = beat.get("panel") or []
    if len(panel) < 2:
        # Panel tunggal pun: robinson1920 tetap FAIL.
        return cek_satu_proyeksi_zoom(panel)
    skala = ukuran[0] / 1920.0
    for i, p in enumerate(panel):
        proy = p.get("proyeksi", "mercator")
        if proy not in PROYEKSI_PANEL:
            gagal.append(
                "panel %d proyeksi %r ditolak; jalur panel "
                "hanya %r (Robinson superseded)"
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
    panel = panel_satu_anchor(panel, ukuran)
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
    if gagal:
        return gagal
    # Frame hitam: tiap titik frame wajib tertutup panel di
    # sepanjang jalur (zoom-out/pan/anchor pinggir).
    lubang, e_buruk = max((lubang_frame(panel, j / 40, ukuran),
                           j / 40) for j in range(41))
    if lubang > 0:
        gagal.append(
            "jalur kamera e=%.2f: %.1f%% frame di luar semua "
            "panel (tampil hitam); tambah panel yang menutup "
            "jalur itu: panel lebih lebar, atau panel perantara "
            "yang saling tumpang" % (e_buruk, lubang * 100))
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
                if p.get("proyeksi", "mercator") \
                        not in PROYEKSI_PANEL:
                    gagal.append(
                        "%s %r panel %d proyeksi %r "
                        "ditolak; jalur panel hanya %r "
                        "(Robinson superseded)"
                        % (jenis, it.get("teks", ""), i,
                           p.get("proyeksi"), PROYEKSI_PANEL))
                    continue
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


def _merc_balik(y):
    return math.degrees(math.atan(math.sinh(y)))


def bbox_kamera(panel, e, ukuran=(1920, 1080)):
    """Bbox geografis frame dari kamera yang sama dengan
    base dan pin (target anchor + span log).

    Lerp linear tepi bbox antar panel (lama) tidak sejalan
    span log: node jalan bergeser dari pin kota yang sama
    di tengah zoom (cacat Skipper 2026-12-28 detik 24).
    """
    span = span_frame(panel, e)
    lon_a, lat_a = panel[-1]["anchor_lonlat"]
    tx, ty = target_anchor_layar(panel, e)
    lon0 = lon_a - tx / ukuran[0] * span
    per_px = math.radians(span) / ukuran[0]
    atas = _merc(lat_a) + ty * per_px
    return [lon0, _merc_balik(atas - ukuran[1] * per_px),
            lon0 + span, _merc_balik(atas)]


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


def tinggi_pin(nama, dasar, tactical, span, span_akhir,
               subjek=None):
    """Diameter pin frame ini (satu rumus untuk gambar pin
    dan jarak nama, supaya nama tidak menimpa medali).
    Kota subjek data_blok membesar dari pin world kecil."""
    if subjek and nama == subjek:
        prog = min(1.0, max(0.0, math.log(360 / span)
                            / math.log(360 / 24)))
        t = (SONNET_PIN_TINGGI["subjek_world"]
             + (SONNET_PIN_TINGGI["subjek"]
                - SONNET_PIN_TINGGI["subjek_world"]) * prog)
    else:
        t = dasar + (tactical - dasar) * faktor_morph(span)
        if span > span_akhir:
            t *= min(1.0, max(0.72, (span_akhir / span) ** 0.12))
    return max(1, int(round(t)))


def _tinggi_pin_item(p, nama, span, span_akhir, subjek=None):
    if p is None:
        dasar = SONNET_PIN_TINGGI[
            "subjek" if subjek and nama == subjek else "penting"]
        return tinggi_pin(nama, dasar, dasar, span, span_akhir,
                          subjek)
    dasar = p.get("tinggi", 40)
    return tinggi_pin(nama, dasar, p.get("tinggi_tactical", dasar),
                      span, span_akhir, subjek)
    dasar = p.get("tinggi", 40)
    return tinggi_pin(nama, dasar, p.get("tinggi_tactical", dasar),
                      span, span_akhir)


# Peta okupansi tata label pada 1/4 resolusi frame.
_SEL = 4
_GESER_WILAYAH = ((0, 0), (0, -36), (0, 36), (-70, 0), (70, 0),
                  (-70, -36), (70, -36), (-70, 36), (70, 36),
                  (0, -72), (0, 72), (-140, 0), (140, 0),
                  (-140, -36), (140, -36), (-140, 36), (140, 36),
                  (0, -110), (0, 110), (-210, 0), (210, 0),
                  (70, -110), (70, 110), (-140, -72), (140, -72),
                  (-140, 72), (140, 72), (0, -150), (0, 150),
                  (-210, -72), (210, -72), (-210, 72), (210, 72),
                  (-280, 0), (280, 0), (-70, -150), (70, -150),
                  (-70, 150), (70, 150))


def _jejak(alpha_im):
    """Jejak boolean sprite pada grid okupansi (+1 sel)."""
    w = max(1, math.ceil(alpha_im.width / _SEL))
    h = max(1, math.ceil(alpha_im.height / _SEL))
    kecil = np.asarray(alpha_im.resize((w, h), Image.BOX)) > 24
    out = np.zeros((h + 2, w + 2), bool)
    for dy in (0, 1, 2):
        for dx in (0, 1, 2):
            out[dy:dy + h, dx:dx + w] |= kecil
    return out


def _potong(peta, jejak, cx, cy):
    """(irisan peta, irisan jejak) untuk jejak berpusat."""
    h, w = jejak.shape
    x0, y0 = int(round(cx / _SEL - w / 2)), \
        int(round(cy / _SEL - h / 2))
    xa, ya = max(x0, 0), max(y0, 0)
    xb, yb = min(x0 + w, peta.shape[1]), min(y0 + h, peta.shape[0])
    if xa >= xb or ya >= yb:
        return None, None
    return peta[ya:yb, xa:xb], jejak[ya - y0:yb - y0,
                                     xa - x0:xb - x0]


def _tumpang(peta, jejak, cx, cy):
    p, j = _potong(peta, jejak, cx, cy)
    return 0 if p is None else int((p & j).sum())


def _isi_kotak(peta, x0, y0, x1, y1):
    peta[max(0, int(y0 // _SEL)):max(0, int(y1 // _SEL) + 1),
         max(0, int(x0 // _SEL)):max(0, int(x1 // _SEL) + 1)] = True


def _calon_kota(sisi, r, w, h):
    """Posisi pusat nama relatif pin, urut preferensi."""
    g = SONNET_LABEL_PIN_GAP_PX
    a = -1 if sisi == "kiri" else 1
    dx = r + g + w / 2
    naik = 0.55 * h
    # Calon jauh ditambah Kowalski auto 2027-01-01: frame padat
    # (Mesir/Anatolia) nama kota hilang karena 8 posisi dekat
    # semua tabrakan; posisi jauh tetap menempel arah pin.
    return [(a * dx, 0), (-a * dx, 0),
            (a * dx, -naik), (a * dx, naik),
            (0, -(r + g + h / 2)), (0, r + g + h / 2),
            (-a * dx, -naik), (-a * dx, naik),
            (a * dx, -2 * naik), (a * dx, 2 * naik),
            (-a * dx, -2 * naik), (-a * dx, 2 * naik),
            (a * (dx + 36), -naik), (a * (dx + 36), naik),
            (-a * (dx + 36), -naik), (-a * (dx + 36), naik),
            (0, -(r + g + 1.5 * h)), (0, r + g + 1.5 * h),
            (a * dx, -3 * naik), (a * dx, 3 * naik),
            (-a * dx, -3 * naik), (-a * dx, 3 * naik),
            (a * (dx + 72), 0), (-a * (dx + 72), 0),
            (a * (dx + 72), -2 * naik), (a * (dx + 72), 2 * naik),
            (-a * (dx + 72), -2 * naik), (-a * (dx + 72), 2 * naik),
            (0, -(r + g + 2.5 * h)), (0, r + g + 2.5 * h)]


def tata_furniture(labels, span_deg, frame_km, pins=None,
                   span_akhir=None, ingatan=None,
                   ukuran=(1920, 1080), sudut_morph=0.0,
                   cadangan=(), jalan_alpha_frame=None,
                   data_blok=None, rintangan=()):
    """Tata nama + pin satu frame (satu sumber keduanya).

    Kota dulu (nama menempel pinnya: sisi shot-plan, lalu
    sisi lain/diagonal/atas/bawah), lalu label wilayah/
    geografi/sungai digeser menghindari pin dan nama.
    Semua pin kota tampil jadi penghalang sejak awal.
    Kota tanpa tempat disembunyikan BERSAMA pinnya dan
    dicatat. ingatan (dict) menahan pilihan posisi antar
    frame supaya nama tidak melompat-lompat. rintangan =
    kotak banner kain, terpenting dulu: nama dan plakat
    menghindarinya selama ada tempat lain, tidak pernah
    hilang karenanya (penghalang lunak, seperti jalan).
    """
    _db = data_blok or {}
    subjek = _db.get("subjek_kota")
    wilayah_wajib = set(_db.get("label_wilayah_wajib") or ())
    prioritas_nama = _db.get("prioritas_label") or {}
    pin_nama = {}
    for p in pins or []:
        pin_nama[p.get("teks") or p.get("nama")] = p
    span_akhir = span_akhir or span_deg
    ingatan = {} if ingatan is None else ingatan
    calon = []
    for urut, lab in enumerate(labels or []):
        a = alpha_item(lab, span_deg)
        if a <= 0:
            continue
        x, y = lab["_xy"]
        if not (-80 <= x <= 2000 and -60 <= y <= 1140):
            continue
        # label wilayah wajib mendahului label tambahan (cap 24
        # tidak dinaikkan; yang tambahan yang mengalah).
        calon.append(((0 if lab["teks"] in wilayah_wajib
                       else 1, prioritas_nama.get(
            lab["teks"], PRIORITAS[lab["kelas"]])), urut, a, lab))
    calon.sort(key=lambda c: (c[0], c[1]))
    gw, gh = ukuran[0] // _SEL, ukuran[1] // _SEL
    peta_pin = np.zeros((gh, gw), bool)
    peta_nama = np.zeros((gh, gw), bool)
    for kotak in cadangan:
        _isi_kotak(peta_nama, *kotak)
    # peta_banner[n] = n kotak terpenting; [0] kosong.
    peta_banner = [np.zeros((gh, gw), bool)]
    for kotak in rintangan:
        peta_banner.append(peta_banner[-1].copy())
        _isi_kotak(peta_banner[-1], *kotak)
    # Garis jalan = penghalang LUNAK: dihindari bila ada
    # posisi lain, tidak pernah membuat nama hilang.
    peta_jalan = np.zeros((gh, gw), bool)
    if jalan_alpha_frame is not None:
        peta_jalan = np.asarray(Image.fromarray(
            jalan_alpha_frame).resize((gw, gh), Image.BOX)) > 40
    kota, lain, disc = [], [], {}
    for c in calon:
        (kota if c[3]["kelas"].startswith("kota-")
         else lain).append(c)
    for _p, _u, a, lab in kota:
        nama = lab["teks"]
        dia = _tinggi_pin_item(pin_nama.get(nama), nama,
                               span_deg, span_akhir, subjek)
        x, y = lab["_xy"]
        disc[nama] = dia
        r = dia / 2
        _isi_kotak(peta_pin, x - r, y - r, x + r, y + r)
    terpilih, sembunyi = [], []
    tabrak_pin, tabrak_nama = [], []

    def pasang(a, lab, sprite, jejak, cx, cy, dia):
        nama = lab["teks"]
        if _tumpang(peta_pin, jejak, cx, cy):
            tabrak_pin.append(nama)
        if _tumpang(peta_nama, jejak, cx, cy):
            tabrak_nama.append(nama)
        p, j = _potong(peta_nama, jejak, cx, cy)
        if p is not None:
            p |= j
        terpilih.append({"alpha": a, "lab": lab, "sprite": sprite,
                         "sorot": kota_disorot(
                             nama, lab.get("gelombang"), lab["kelas"],
                             subjek, lab.get("sorot")),
                         "pusat": (cx, cy), "pin_dia": dia})

    # Urutan prioritas calon: wilayah wajib + kota disebut VO
    # mendahului kota pengisi (Kowalski auto 2027-01-01, koreksi
    # Skipper fail pratinjau diperbaiki bukan dilewati).
    for _p, _u, a, lab in calon:
        kelas, nama = lab["kelas"], lab["teks"]
        sprite = _sprite_label(
            kelas, nama, frame_km, lab.get("tinta") or (
                "gelap" if kelas == "kota-cerita" else None),
            sorot=kota_disorot(nama, lab.get("gelombang"), kelas,
                               subjek, lab.get("sorot")),
            banner_nama=lab.get("banner_nama"))
        if lab.get("skala"):   # kota yang disebut narasi
            sprite = sprite.resize((round(sprite.width * lab["skala"]),
                                    round(sprite.height * lab["skala"])),
                                   Image.LANCZOS)
        elif kelas == "kota-penting" and nama != subjek \
                and prioritas_nama.get(nama, 1) >= 1:
            # kota pengisi peran penting: sprite lebih kecil supaya
            # muat di frame padat, kota VO tetap ukuran penuh
            sprite = sprite.resize((round(sprite.width * 0.82),
                                    round(sprite.height * 0.82)),
                                   Image.LANCZOS)
        sudut = lab.get("sudut", 0) + (
            lab.get("sudut_tactical", lab.get("sudut", 0))
            - lab.get("sudut", 0)) * sudut_morph
        if sudut:
            sprite = sprite.rotate(-sudut, expand=True,
                                   resample=Image.BICUBIC)
        jejak = _jejak(sprite.split()[3])
        x, y = lab["_xy"]
        if kelas.startswith("kota-"):
            dia = disc[nama]
            pilihan = _calon_kota(lab.get("sisi_label"), dia / 2,
                                  sprite.width, sprite.height)
        else:
            dia = 0
            pilihan = list(_GESER_WILAYAH)
        urutan = list(range(len(pilihan)))
        lama = ingatan.get(nama)
        if subjek and nama == subjek:
            # sisi shot-plan bertahan: geser turun/naik di sisi
            # yang sama dulu, kembali sejajar begitu bebas (kotak
            # highlighter menyenggol pin Ilam lalu nama pindah
            # sisi permanen, 2026-12-28).
            urutan = [0, 3, 2] + [k for k in urutan
                                  if k not in (0, 3, 2)]
        elif lama is not None:
            urutan.remove(lama)
            urutan.insert(0, lama)
        dapat = None
        pin_di_frame = True
        if kelas.startswith("kota-"):
            r = dia / 2
            pin_di_frame = -r < x < ukuran[0] + r \
                and -r < y < ukuran[1] + r
            # pin di luar layar / di bawah chip tahun: pasangan
            # tidak digambar, bukan pin yatim di tepi.
            if nama != subjek and (not pin_di_frame or any(
                    b[0] - r < x < b[2] + r
                    and b[1] - r < y < b[3] + r
                    for b in cadangan)):
                continue
        # Nama kota wajib utuh di layar (pin tampil tanpa nama
        # terbaca = cacat); label wilayah boleh terpotong tepi.
        lintasan = (True,) if (kelas.startswith("kota-")
            and nama != subjek) \
            or nama in wilayah_wajib else (True, False)
        # Posisi yang sudah dipakai bertahan walau menyentuh
        # banner: nama yang melompat lebih buruk. Kota subjek
        # tetap di sisi shot-plan-nya, tidak digeser banner.
        kain = peta_banner[:1] if nama == subjek \
            else peta_banner[::-1]
        tetap = [] if lama is None or not rintangan \
            or nama == subjek else [
                (u, peta_banner[0], None, [lama]) for u in lintasan]
        # Retry sprite mengecil (Kowalski auto 2027-01-01): nama
        # kota wajib tampil; lebih kecil lebih baik daripada hilang
        # atau menimpa pin (Tbilisi/Nicomedia frame padat).
        sprite_asli = sprite
        for skala_coba in ((1.0, 0.78, 0.62, 0.5, 0.42, 0.36)
                           if kelas.startswith("kota-") else (1.0,)):
            if skala_coba != 1.0:
                sprite = sprite_asli.resize(
                    (max(8, round(sprite_asli.width * skala_coba)),
                     max(8, round(sprite_asli.height * skala_coba))),
                    Image.LANCZOS)
                jejak = _jejak(sprite.split()[3])
                pilihan = _calon_kota(lab.get("sisi_label"), dia / 2,
                                      sprite.width, sprite.height)
                urutan = list(range(len(pilihan)))
                if subjek and nama == subjek:
                    urutan = [0, 3, 2] + [k for k in urutan
                                          if k not in (0, 3, 2)]
            for utuh, banner, batas_jalan, coba in tetap + [
                    (u, pb, bj, urutan) for u in lintasan
                    for pb in kain
                    for bj in ((6, None) if kelas == "kota-tambahan"
                               else (None,))]:
                for k in coba:
                    if k >= len(pilihan):
                        continue
                    cx, cy = x + pilihan[k][0], y + pilihan[k][1]
                    if utuh and not (
                            sprite.width / 2 <= cx
                            <= ukuran[0] - sprite.width / 2
                            and sprite.height / 2 <= cy
                            <= ukuran[1] - sprite.height / 2):
                        continue
                    if _tumpang(peta_pin, jejak, cx, cy) or \
                            _tumpang(peta_nama, jejak, cx, cy) or \
                            _tumpang(banner, jejak, cx, cy):
                        continue
                    if batas_jalan is not None and _tumpang(
                            peta_jalan, jejak, cx, cy) > batas_jalan:
                        continue
                    dapat = (k, cx, cy)
                    break
                if dapat:
                    break
            if dapat:
                break
        if dapat is None:
            if kelas.startswith("kota-"):
                if nama != subjek:
                    if a >= 0.999 and pin_di_frame:
                        sembunyi.append(nama)
                    continue
                dapat = (0, x + pilihan[0][0], y + pilihan[0][1])
            else:
                continue
        ingatan[nama] = dapat[0]
        pasang(a, lab, sprite, jejak, dapat[1], dapat[2], dia)
    if frame_km < 8000 and not _db.get("label_alam"):
        terpilih = terpilih[:24]
    tata = {"tabrak_label_pin": tabrak_pin,
            "tabrak_label_label": tabrak_nama,
            "pin_tanpa_nama": [], "nama_tanpa_pin": [],
            "kota_disembunyikan": sembunyi,
            "wilayah_hilang": [] if span_deg < SONNET_WILAYAH_SPAN_MIN
            else [l["teks"] for l in labels or []
                  if l["teks"] in wilayah_wajib
                  and alpha_item(l, span_deg) >= 0.999
                  and l["teks"] not in {t["lab"]["teks"]
                                        for t in terpilih}]}
    return terpilih, tata


_SPRITE_CACHE = {}
_BUKA_CACHE = {}

def _buka_rgba(path):
    if path not in _BUKA_CACHE:
        _BUKA_CACHE[path] = Image.open(path).convert("RGBA")
    return _BUKA_CACHE[path].copy()


def _sorot(im):
    """Nama di atas highlighter gaya chip tahun; satu sprite
    supaya ikut tata tabrakan dan fade bersama nama/pin."""
    g = SOROT_KOTA
    dx, dy = g["shadow_offset"]
    w, h = im.width + 2 * g["pad_x"], im.height + 2 * g["pad_y"]
    dasar = Image.new("RGBA", (w + dx, h + dy))
    ImageDraw.Draw(dasar).rounded_rectangle(
        [dx, dy, dx + w - 1, dy + h - 1], g["r"], fill=g["bayangan"])
    kotak = Image.new("RGBA", dasar.size)
    ImageDraw.Draw(kotak).rounded_rectangle(
        [0, 0, w - 1, h - 1], g["r"], fill=g["fill"],
        outline=g["outline"], width=g["outline_w"])
    dasar.alpha_composite(kotak)
    dasar.alpha_composite(im.convert("RGBA"), (g["pad_x"], g["pad_y"]))
    return dasar


def _sprite_banner_nama(teks, banner_nama, frame_km):
    """Plakat banner-nama raw asset terkunci sebagai country
    label world map zoom (vonis Skipper 2026-12-28 17:06:
    "Besarkan 20%. Ini nanti kamu mengganti font sebelumnya
    kan? Jadi tinggal kamu link raw asset banner ini ke
    positioning nama negara sebelumnya kan?").

    Ya: positioning = lonlat label kelas negara yang sudah
    ada di shot-plan (tata_furniture menaruh sprite di
    _xy label itu), yang diganti hanya wujudnya: font teks
    polos negara -> plakat banner-nama (base generatif
    terkunci + CoA shield terkunci + font Cormorant SC,
    banner_name.compose). Label wilayah/laut/geografi
    tetap teks polos, tidak lewat jalur ini.
    lebar_px = lebar plakat pada frame_km acuan label
    negara 2000 (ukuran 40px); ukuran mengikuti ramp
    ukuran label negara yang sama. Angka prolog: contoh
    awal 560/450/560 -> 50% (vonis 16:59) -> +20%
    (vonis 17:06) = 336/270/336, disimpan di data
    shot-plan per label, bukan di engine (anti-overfit).
    """
    bn = banner_nama or {}
    party = bn.get("party")
    netral = bn.get("tanpa_lambang") is True
    if netral:
        _err = validasi_tanpa_lambang(bn, teks)
        if _err:
            raise ValueError("banner_nama label negara %r %s" % (teks, _err))
        party = None
    elif not party or bn.get("checklist_coa") is not True \
            or not bn.get("coa_id") \
            or bn.get("sumber_coa") not in ("coa", "flag"):
        raise ValueError(
            "banner_nama label negara %r wajib party + "
            "coa_id + checklist_coa true + sumber_coa "
            "coa|flag (aturan banner-CoA "
            "Skipper 2026-12-28 16:44); plakat tanpa CoA "
            "terchecklist ditolak" % teks)
    _err = None if netral else validasi_coa_party(party, bn.get("coa_id"),
                              bn.get("sumber_coa"))
    if _err:
        raise ValueError(
            "banner_nama label negara %r %s (B4/C1 review "
            "Sonnet raw1-5, vonis Skipper 2026-12-28 18:42)"
            % (teks, _err))
    lebar = bn.get("lebar_px")
    if not isinstance(lebar, (int, float)) or lebar <= 0:
        raise ValueError(
            "banner_nama label negara %r lebar_px %r wajib "
            "angka > 0 dari data shot-plan" % (teks, lebar))
    skala = ukuran_label_1h("negara", frame_km) / 40.0
    target = max(40, int(round(lebar * skala)))
    line = bn.get("line")
    line = tuple(line) if line else None
    # Compose besar lalu turunkan: font layer banner_name
    # punya lantai ukuran untuk plakat perkenalan besar;
    # skala turun menjaga proporsi terkunci apa adanya.
    im = _compose_banner_nama(teks.upper(), party, line, w=1200)
    faktor = target / 1200.0
    im = im.resize((max(1, int(round(im.width * faktor))),
                    max(1, int(round(im.height * faktor)))),
                   Image.LANCZOS)
    return im


def _sprite_label(kelas, teks, frame_km, tinta=None, sorot=False,
                  banner_nama=None):
    """Sprite label §1H ter-cache per kelas/teks/ukuran.

    tinta "gelap" mengganti HANYA warna huruf (halo krem
    tetap); recolor piksel lama ikut menggelapkan halo
    sehingga nama tampak tebal (review 2026-12-28)."""
    if banner_nama is not None and kelas != "negara":
        raise ValueError(
            "banner_nama hanya untuk label kelas negara "
            "(country label world map zoom); label %r kelas "
            "%r tetap teks polos (wilayah/laut/geografi "
            "tidak jadi plakat)" % (teks, kelas))
    ukuran = ukuran_label_1h(kelas, frame_km)
    kunci = (kelas, teks, ukuran, tinta, sorot,
             repr(sorted((banner_nama or {}).items()))
             if banner_nama else None)
    if kunci not in _SPRITE_CACHE and kelas == "negara" \
            and banner_nama:
        _SPRITE_CACHE[kunci] = _sprite_banner_nama(
            teks, banner_nama, frame_km)
    if kunci not in _SPRITE_CACHE:
        layer, _audit = buat_label_layer(
            [{"kelas": kelas, "teks": teks, "xy": (400, 80),
              "tinta": tinta}], (160, 800), frame_km)
        im = Image.fromarray(layer)
        bbox = im.split()[3].getbbox()
        im = im.crop(bbox) if bbox else im
        _SPRITE_CACHE[kunci] = _sorot(im) if sorot else im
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


def _kotak_gambar(sprite, x, y, alpha=1.0):
    """Kotak piksel yang benar-benar tertempel (alpha > 0) bila sprite
    ditempel di (x, y) dengan alpha; None bila tidak ada."""
    a = sprite.getchannel("A")
    if alpha < 1:
        a = a.point(lambda v: int(v * alpha))
    b = a.getbbox()
    return None if b is None else [x + b[0], y + b[1], x + b[2], y + b[3]]


def _metadata_piksel(label, atribusi, chip, banner, sungai, lengkap,
                     merah):
    """Deklarasi satu frame untuk QC piksel (skema docstring
    pixel_qc). Kunci yang daftarnya tidak lengkap tidak ditulis.

    judul tidak digambar di sini dan bisa ditempel tahap lain: tidak
    dinyatakan."""
    elemen = {"inset": None, "legend": None, "scale_bar": None,
              "kompas": atribusi.get("kompas"),
              "tahun_pojok": chip.get("tahun_pojok"),
              "subtitle": chip.get("subtitle")}
    furniture = {"inset": None, "legend": None}
    for nama, r in (("tahun_pojok", chip.get("tahun_pojok")),
                    ("subtitle", chip.get("subtitle")),
                    ("atribusi", atribusi.get("atribusi"))):
        if r:
            furniture[nama] = r
    out = {"furniture": furniture, "elemen": elemen,
           "banner_rects": banner}
    if lengkap:
        out["label_rects"] = label
    if sungai is not None:
        out["sungai"] = sungai
    if merah:
        out["tahun_berganti"] = True
    return out


def _sungai_sorot_tergambar(sorot, t, bbox, ukuran):
    """Polyline sungai_sorot yang tergambar pada t; None bila ada titik
    di luar frame (daftar tidak bisa dinyatakan utuh)."""
    out = []
    for s in sorot:
        if s.get("padam_detik") is not None \
                and t >= s["padam_detik"] + s["padam_durasi"]:
            continue
        p = _titik_sorot(s, t, bbox, ukuran)
        if len(p) < 2:
            continue
        if not all(0 <= x < ukuran[0] and 0 <= y < ukuran[1]
                   for x, y in p):
            return None
        out.append({"nama": s.get("nama") or "", "lebar_px":
                    WARNA_SOROT["sungai"][3],
                    "titik": [[round(x, 1), round(y, 1)] for x, y in p]})
    return out


def _gambar_chip_subtitle(frame, beat, t, mode_uji=False, kotak=None):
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
        if kotak is not None:
            kotak["tahun_pojok"] = [
                math.floor(x), math.floor(y),
                math.ceil(x + lebar + max(0, dx * s)) + 1,
                math.ceil(y + h + max(0, dy * s)) + 1]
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
        if kotak is not None:
            kotak["subtitle"] = [
                math.floor(x0), math.floor(y0),
                math.ceil(x0 + lebar + max(0, dx * s)) + 1,
                math.ceil(y0 + g["h"] * s + max(0, dy * s)) + 1]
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
    crop = im.crop(kotak).resize(ukuran, Image.BILINEAR)  # Kowalski auto: Lanczos per frame terlalu lambat render penuh
    sumber = im.getchannel("A") if im.mode == "RGBA" \
        else Image.new("L", im.size, 255)
    # Coverage: crop keluar panel = alpha 0, BUKAN padding
    # hitam PIL (bar hitam tepi frame saat panel perantara
    # berpusat geser tidak menutup frame, terlihat contact
    # sheet 10-11s). Pemanggil mengomposit di atas warp
    # panel awal sebagai pengisi.
    # Alpha sumber DIPERTAHANKAN (garis sungai); menimpanya
    # dengan cakupan = layer penuh selayar (frame abu-biru
    # detik 23, cacat Skipper 2026-12-28).
    alpha = sumber.crop(kotak).resize(ukuran, Image.BILINEAR)
    hasil = crop.convert("RGBA")
    hasil.putalpha(alpha)
    return hasil


def muat_mask(file, geo, bbox_panel, ukuran, negara):
    """Mask -> kanvas panel lewat koordinatnya (mask_geo). Mask
    tanpa proyeksi+bbox, atau panel tanpa bbox, ditolak: letak
    wash tidak boleh ditebak dari ukuran gambar."""
    galat = cek_geo(geo, repr(negara))
    if not galat and not bbox_panel:
        galat = ["panel tanpa bbox: mask %r tidak bisa "
                 "ditempatkan" % negara]
    if galat:
        raise ValueError("QC mask FAIL: " + "; ".join(galat))
    return warp_mask(Image.open(file), geo["bbox"], bbox_panel,
                     ukuran, "mask %r" % negara)


def haluskan_mask(im, ukuran):
    """Mask wash tanpa gerigi raster: blur lalu ambang tengah
    (batas bergeser hanya beberapa px; tint tidak diubah)."""
    m = im.convert("L").resize(ukuran, Image.LANCZOS)
    m = m.filter(ImageFilter.GaussianBlur(
        MASK_HALUS_SIGMA_PX_1920 * ukuran[0] / 1920.0))
    return np.asarray(m) > 127


def mask_lunak(im, ukuran):
    """Mask luas perkiraan apa adanya (tepi lembut), 0..1."""
    m = np.asarray(im.convert("L").resize(ukuran, Image.LANCZOS),
                   np.float32) / 255.0
    # isi penuh, hanya pinggirnya yang lembut: wilayah kecil tidak pudar
    return np.clip(m * 1.6, 0.0, 1.0)


def komposit_panel(sumber, panel, i, frac, span, target,
                   ukuran=(1920, 1080)):
    """(gambar RGBA-float, tepi) komposit panel kasar->halus.

    sumber: list image RGB/RGBA per panel (None = lewati).
    Urutan dan bobot dari bobot_panel (span kasar -> halus);
    tiap panel di atas dasar di-taper ke dalam rectnya;
    panel world 360 derajat diulang horizontal. Menggantikan
    pengisi/feather-meluber lama (strip buram, bingkai).
    Hasil: array HxWx4 0..255.
    """
    w, h = ukuran
    bobot = bobot_panel(panel, i, frac)
    skala = [p["span_deg"] / span for p in panel]
    rect = [rect_panel(p["anchor_xy"], skala[k], target, ukuran)
            for k, p in enumerate(panel)]
    # lewati dasar yang tertutup penuh panel lebih halus
    mulai = 0
    for n, (k, b) in enumerate(bobot):
        r = rect[k]
        if b >= 1.0 and r[0] <= 0.5 and r[1] <= 0.5 \
                and r[2] >= w - 0.5 and r[3] >= h - 0.5:
            mulai = n
    hasil = np.zeros((h, w, 4), np.float32)
    tepi = qc_tepi_panel(np.zeros((2, 2), np.float32))
    for n, (k, b) in enumerate(bobot[mulai:]):
        if sumber[k] is None:
            continue
        ulang = (0.0,)
        if panel[k]["span_deg"] >= 359:
            ulang = (-w * skala[0], w * skala[0], 0.0)
        lapis = None
        for dx in ulang:
            r = (rect[k][0] + dx, rect[k][1],
                 rect[k][2] + dx, rect[k][3])
            if r[2] <= 0 or r[0] >= w:
                continue
            im = _warp_membesar(
                sumber[k], panel[k]["anchor_xy"], skala[k],
                (target[0] + dx, target[1]), ukuran)
            im = im.convert("RGBA")
            if lapis is None:
                lapis = im
            else:
                lapis.alpha_composite(im)
        if lapis is None:
            continue
        arr = np.asarray(lapis, np.float32)
        rgba_sumber = sumber[k].mode == "RGBA"
        if n == 0:
            cov = np.ones((h, w), np.float32) * b
        else:
            cov = coverage_taper_dalam(ukuran, rect[k]) * b
            tepi = qc_tepi_panel(cov)
        al = cov[..., None]
        if rgba_sumber:
            hasil *= (1 - al); hasil += arr * al
        else:
            a = al * (arr[..., 3:4] / 255.0)
            hasil[..., :3] *= (1 - a)
            hasil[..., :3] += arr[..., :3] * a
            hasil[..., 3:4] = 255.0
    return hasil, tepi


def upscale_frame(panel, lebar_sumber, e, ukuran=(1920, 1080)):
    """Upscale efektif wilayah terburuk frame pada progres e,
    dari rect panel yang sama dengan komposit_panel."""
    _pos, i, frac, span = posisi_panel(panel, e)
    if e <= 0.0:
        return ukuran[0] / lebar_sumber[0]
    if e >= 1.0:
        return ukuran[0] / lebar_sumber[-1]
    target = target_anchor_layar(panel, e)
    rects = [(rect_pada(panel, k, span, target, ukuran),
              panel[k]["span_deg"] / span * ukuran[0]
              / lebar_sumber[k], b)
             for k, b in bobot_panel(panel, i, frac)]
    return upscale_wilayah_maks(rects, ukuran)


def cek_upscale_wilayah_beat(beat, lebar_sumber, ukuran=(1920, 1080)):
    """[FAIL] frame zoom dengan sisi ter-upscale di atas ambang."""
    zoom = beat["zoom"]
    for zi in range(round(zoom["durasi_detik"] * FPS) + 1):
        t = zoom["mulai_detik"] + zi / FPS
        e = kamera_zoom(zoom, t)[0]
        gagal = cek_upscale_wilayah(
            upscale_frame(beat["panel"], lebar_sumber, e, ukuran))
        if gagal:
            return ["t=%.3f: %s" % (t, gagal[0])]
    return []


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


def _cadangan_frame():
    """Kotak yang dipakai furniture layar (bukan untuk nama):
    chip tahun + cap UJI, kartu subtitle 07, atribusi."""
    return ((0, 0, 320, 156), (600, 936, 1320, 1040),
            (1380, 1036, 1920, 1080))


def rencana_sisi_pan(beat, panel, ukuran=(1920, 1080),
                     banners=()):
    """{nama kota: posisi nama} yang utuh sepanjang pan dan,
    selama bisa, tidak di atas banner kain.

    Tanpa ini nama memakai sisi shot-plan, lalu melompat ke sisi
    lain begitu tepi layar memotongnya di tengah gerak (render
    uji 2026-12-29, Adrianople). Hanya pan (span panel awal =
    akhir): sisi nama pada zoom, termasuk prolog terkunci, tidak
    diubah. Nama yang tidak punya sisi utuh dibiarkan ke
    tata_furniture.
    """
    if len(panel) < 2 or abs(panel[0]["span_deg"]
                             - panel[-1]["span_deg"]) > 1e-6:
        return {}
    subjek = (beat.get("data_blok") or {}).get("subjek_kota")
    pin = {p.get("teks") or p.get("nama"): p
           for p in beat.get("pin") or []}
    hasil = {}
    for lab in beat.get("labels") or []:
        nama = lab["teks"]
        if not lab["kelas"].startswith("kota-") or nama == subjek:
            continue
        sprite = _sprite_label(
            lab["kelas"], nama, _frame_km_panel(panel, 0.0),
            lab.get("tinta") or ("gelap" if lab["kelas"]
                                 == "kota-cerita" else None),
            sorot=kota_disorot(nama, lab.get("gelombang"),
                               lab["kelas"], subjek, lab.get("sorot")))
        w, h = (round(v * lab.get("skala", 1)) for v in sprite.size)
        jalur = []
        for n in range(21):
            span = span_frame(panel, n / 20)
            r = _tinggi_pin_item(pin.get(nama), nama, span,
                                 panel[-1]["span_deg"], subjek) / 2
            x, y = _xy_morph(lab, n / 20, span, panel)
            if -r < x < ukuran[0] + r and -r < y < ukuran[1] + r:
                jalur.append((x, y, r, kotak_banner(
                    banners, panel, n / 20, span)))

        def utuh(k, hindari=True):
            for x, y, r, kain in jalur:
                dx, dy = _calon_kota(lab.get("sisi_label"), r,
                                     w, h)[k]
                x0, y0 = x + dx - w / 2, y + dy - h / 2
                if x0 < 0 or y0 < 0 or x0 + w > ukuran[0] \
                        or y0 + h > ukuran[1] or hindari and any(
                            x0 < c and y0 < d and x0 + w > a
                            and y0 + h > b for a, b, c, d in kain):
                    return False
            return True

        if jalur and not utuh(0):
            k = next((k for hindari in (True, False)
                      for k in range(8) if utuh(k, hindari)), None)
            if k is not None:
                hasil[nama] = k
    return hasil


def kotak_banner(banners, panel, e, span):
    """Kotak layar banner kain, terpenting dulu: tempat akhirnya,
    lalu titik berangkat. Tetap sepanjang beat (ikut kamera),
    bukan posisi berjalan: nama akan melompat mengikuti banner."""
    akhir = [b if b["jejak"] is None else b["jejak"]["ke"]
             for b in banners]
    awal = [(b, b["jejak"]["dari"]) for b in banners if b["jejak"]]
    out = []
    for b, titik in [*zip(banners, akhir), *awal]:
        w, h = b["sprite"].size
        x, y = _xy_morph(titik, e, span, panel)
        out.append((x - w / 2, y - h, x + w / 2, y))
    return out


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
            wajib_tanggal=bool(beat.get("chip_tanggal_wajib")),
            data_blok=beat.get("data_blok"))
        if gagal_sonnet:
            raise ValueError("QC Sonnet 1-9 FAIL: "
                             + "; ".join(gagal_sonnet))
    panel = panel_satu_anchor(beat["panel"])
    span = span_frame(panel, e)
    labels = []
    for lab in beat.get("labels", []):
        lab = dict(lab)
        lab["_xy"] = _xy_morph(lab, e, span, panel)
        labels.append(lab)
    terpilih, _tata = tata_furniture(
        labels, span, _frame_km_panel(panel, e), beat.get("pin"),
        panel[-1]["span_deg"], sudut_morph=faktor_morph(span),
        cadangan=_cadangan_frame(),
        data_blok=beat.get("data_blok"))
    return len(terpilih)


def cek_kepadatan_label(beat):
    """FAIL bila frame settle kaya-30s labelnya < LABEL_KAYA_MIN (§1O).

    Kaya wajib pada zoom menengah/dekat (frame_km<8000) saat
    kamera diam (sebelum/settle awal e=0, settle akhir/
    sesudah e=1); frame transit ramp masuk tidak dihakimi.
    Ujung e=1 hanya dicek bila benar-benar tercapai settle
    di dalam durasi beat.
    """
    panel, zoom = beat["panel"], beat["zoom"]
    if (beat.get("data_blok") or {}).get("label_alam"):
        return  # diisi nama alam, bukan kota tambahan demi jumlah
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


def _layer_world_furniture(beat, panel, e, span, ukuran, path,
                           kotak=None, alam=None):
    """Sonnet 9: graticule+samudra+kompas+atribusi world.

    Alpha penuh di world, fade span 120->40; atribusi
    Cliopatria tetap terbaca selama wash/mask tampil.

    alam = {NAMA: alpha} label alam frame ini: nama samudra yang
    sama memudar sebanding, supaya tidak ditulis dua kali.
    """
    wf = beat.get("world_furniture") or {}
    if not wf:
        return None, 0.0
    a = 1.0 if span >= 120 else max(0.0, (span - 40) / 80)
    if a <= 0 and not wf.get("atribusi"):
        return None, 0.0
    im = Image.new("RGBA", ukuran)
    d = ImageDraw.Draw(im, "RGBA")
    bbox = bbox_kamera(panel, e, ukuran)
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
            a_nama = a * (1 - (alam or {}).get(teks.upper(), 0.0))
            if a_nama > 0.02 and bbox[0] <= lon <= bbox[2] \
                    and bbox[1] <= lat <= bbox[3]:
                x, y = xy_dari_lonlat(lon, lat, bbox, ukuran)
                spr = _sprite_label("laut", teks, span * 93.0)
                spr = spr.copy(); spr.putalpha(
                    spr.split()[3].point(lambda v: int(v * a_nama)))
                di = (round(x - spr.width / 2),
                      round(y - spr.height / 2))
                im.alpha_composite(spr, di)
                r = _kotak_gambar(spr, *di)
                if kotak is not None and r:
                    kotak.setdefault("label", []).append(
                        {"nama": teks, "jenis": "laut", "rect": r})
        if wf.get("kompas"):
            kom = _buka_rgba(path(wf["kompas"]))
            kom.thumbnail((150, 150), Image.LANCZOS)
            if a < 1:
                kom.putalpha(kom.split()[3].point(
                    lambda v: int(v * a)))
            di = (ukuran[0] - kom.width - 54, 54)
            im.alpha_composite(kom, di)
            if kotak is not None:
                kotak["kompas"] = _kotak_gambar(kom, *di)
    if wf.get("atribusi"):
        font = ImageFont.truetype(_font_wajib(
            FONT_SUBTITLE, "atribusi Alegreya"), 19)
        teks = str(wf["atribusi"])
        lebar = d.textlength(teks, font=font)
        d.rectangle([ukuran[0] - lebar - 28, ukuran[1] - 38,
                     ukuran[0] - 12, ukuran[1] - 10],
                    fill=(248, 235, 203, 205))
        if kotak is not None:
            kotak["atribusi"] = [math.floor(ukuran[0] - lebar - 28),
                                 ukuran[1] - 38, ukuran[0] - 11,
                                 ukuran[1] - 9]
        d.text((ukuran[0] - 20, ukuran[1] - 24), teks,
               font=font, fill=(62, 44, 28, 235), anchor="rm")
    return np.asarray(im), round(a, 3)


def _angka_banner(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def _xy_panel_banner(item, panel, ukuran, label):
    """xy_panel per panel dari xy_panel deklarasi / lonlat."""
    xy = item.get("xy_panel")
    if xy is not None:
        if not (isinstance(xy, list) and len(xy) == len(panel)
                and all(isinstance(v, (list, tuple))
                        and len(v) == 2
                        and all(_angka_banner(c) for c in v)
                        for v in xy)):
            raise ValueError(
                "%s xy_panel wajib %d pasang [x,y] sepanjang "
                "panel[]" % (label, len(panel)))
        return [list(v) for v in xy]
    lonlat = item.get("lonlat")
    if not (isinstance(lonlat, (list, tuple))
            and len(lonlat) == 2
            and all(_angka_banner(c) for c in lonlat)):
        raise ValueError(
            "%s wajib xy_panel per panel atau lonlat[2]; "
            "posisi banner tidak dikarang" % label)
    return [list(xy_dari_lonlat_panel(lonlat[0], lonlat[1],
                                      pn, ukuran))
            for pn in panel]


def _validasi_banner_sekuens(beat, panel, path, ukuran):
    """Banner kain sekuens -> daftar siap gambar per frame.

    Fail-closed: layer1/layer2 dua layer UJI, CoA centered
    margin>=8, checklist CoA + sumber_coa (16:44/17:26),
    tinggi dinyatakan, jejak dua jenis vonis Skipper +
    mulai_detik/warna_rgb dinyatakan. Tidak ada yang
    dikarang renderer. Banner kain juga dicocokkan
    PARTIES coa_id/sumber_coa (Mamluk berlabel coa FAIL)
    dan anti-tabrakan warna kain vs CoA dijalankan di
    sini (England bertabrakan FAIL render), bukan hanya
    build_layers (review ulang Sonnet 2026-12-28 B2/R5).
    """
    out = []
    for b in beat.get("banner") or []:
        if not isinstance(b, dict) or not b.get("pihak"):
            raise ValueError("banner sekuens wajib objek "
                             "ber-pihak")
        pihak = b["pihak"]
        if b.get("status_kunci") not in (None, "UJI"):
            raise ValueError(
                "banner %r status_kunci %r ditolak: set "
                "banner UJI belum dikunci [vonis 5]"
                % (pihak, b.get("status_kunci")))
        if b.get("coa_centered") is not True or not \
                _angka_banner(b.get("margin_px")) or \
                b["margin_px"] < 8:
            raise ValueError(
                "banner %r CoA wajib centered margin>=8px "
                "[LOCKED 2026-12-27 19:23]" % pihak)
        if not b.get("coa_id") or \
                b.get("checklist_coa") is not True or \
                b.get("sumber_coa") not in ("coa", "flag"):
            raise ValueError(
                "banner %r wajib coa_id + checklist_coa:true "
                "+ sumber_coa coa|flag [TERKUNCI 2026-12-28 "
                "16:44 + 17:26]" % pihak)
        _neg = (b.get("negara") or b.get("induk") or pihak)
        _err = validasi_coa_party(
            canonical_negara(_neg) or _neg, b.get("coa_id"),
            b.get("sumber_coa"), coa_id_wajib_cocok=False)
        if _err:
            raise ValueError(
                "banner %r %s (B4/C1+R5 review Sonnet "
                "2026-12-28: PARTIES dicocokkan di renderer)"
                % (pihak, _err))
        if not _angka_banner(b.get("tinggi")) or \
                b["tinggi"] <= 0:
            raise ValueError(
                "banner %r tinggi px wajib dinyatakan >0; "
                "ukuran tidak dikarang" % pihak)
        if not b.get("layer1") or not b.get("layer2"):
            raise ValueError(
                "banner %r wajib layer1+layer2 dua layer "
                "[LOCKED 2026-12-27 19:24]" % pihak)
        l1 = _buka_rgba(path(b["layer1"]))
        l2 = _buka_rgba(path(b["layer2"]))
        if l1.size != l2.size:
            raise ValueError(
                "banner %r layer1/layer2 kanvas beda "
                "[19:24]" % pihak)
        sudut = [l1.getpixel(c)[3] for c in
                 [(0, 0), (l1.width - 1, 0),
                  (0, l1.height - 1),
                  (l1.width - 1, l1.height - 1)]]
        if any(sudut):
            raise ValueError(
                "banner %r layer1 alpha tidak bersih %r"
                % (pihak, sudut))
        _tabrak = cek_tabrakan_kain(
            l1, l2, b.get("bentuk")
            or bentuk_dari_nama(b.get("layer1")))
        if _tabrak:
            raise ValueError(
                "banner %r %s (B2 review Sonnet 2026-12-28: "
                "anti-tabrakan kain dijalankan di renderer)"
                % (pihak, "; ".join(_tabrak)))
        im = l1.copy()
        im.alpha_composite(l2)
        tinggi = int(round(b["tinggi"]))
        sprite = im.resize(
            (max(1, round(im.width * tinggi / im.height)),
             tinggi), Image.LANCZOS)
        item = {"pihak": pihak, "unit_id": b.get("unit_id"),
                "sprite": sprite,
                "xy_panel": _xy_panel_banner(
                    b, panel, ukuran, "banner %r" % pihak),
                "jejak": None}
        j = b.get("jejak")
        if j is not None:
            vo = (j.get("vo_teks") if isinstance(j, dict)
                  else None) or beat.get("vo") or ""
            validasi_jejak(j, vo)
            mulai = j.get("mulai_detik")
            if not _angka_banner(mulai) or mulai < 0 or \
                    mulai >= beat["durasi_detik"]:
                raise ValueError(
                    "banner %r jejak.mulai_detik %r wajib "
                    "0<=mulai<durasi beat (kata pemicu VO "
                    "dihitung adapter, tidak dikarang "
                    "renderer)" % (pihak, mulai))
            durasi = j.get("durasi_detik")
            if durasi is not None and (
                    not _angka_banner(durasi) or durasi <= 0):
                raise ValueError(
                    "banner %r jejak.durasi_detik %r wajib "
                    ">0 bila dinyatakan" % (pihak, durasi))
            warna = j.get("warna_rgb")
            if not (isinstance(warna, (list, tuple))
                    and len(warna) == 3 and all(
                        isinstance(c, int)
                        and not isinstance(c, bool)
                        and 0 <= c <= 255 for c in warna)):
                raise ValueError(
                    "banner %r jejak.warna_rgb wajib [r,g,b] "
                    "warna pihak dinyatakan plan; warna "
                    "jejak tidak dikarang renderer" % pihak)
            item["jejak"] = {
                "dari": dict(j["dari"], xy_panel=
                             _xy_panel_banner(
                                 j["dari"], panel, ukuran,
                                 "jejak.dari %r" % pihak)),
                "ke": dict(j["ke"], xy_panel=
                           _xy_panel_banner(
                               j["ke"], panel, ukuran,
                               "jejak.ke %r" % pihak)),
                "mulai_detik": float(mulai),
                "durasi_detik": (None if durasi is None
                                 else float(durasi)),
                "warna_rgb": tuple(warna),
                # pasukan yang baru mendekat berhenti sebelum kota
                "henti": min(1.0, max(0.3, float(j.get("henti", 1)))),
                # busur ke sisi lain, mis. tepi barat sungai
                "balik": j.get("busur_balik") is True,
                "laju": j.get("laju"),
                "lengkung": float(j.get("lengkung", 0.12)),
                "kata_pemicu": j.get("kata_pemicu")}
        out.append(item)
    return out


def _tempel_alpha(layer, sprite, x, y):
    """alpha_composite dengan crop tepi (dest boleh negatif)."""
    x0, y0 = max(0, x), max(0, y)
    x1 = min(layer.width, x + sprite.width)
    y1 = min(layer.height, y + sprite.height)
    if x1 <= x0 or y1 <= y0:
        return
    potong = sprite.crop((x0 - x, y0 - y, x1 - x, y1 - y))
    layer.alpha_composite(potong, (x0, y0))


def label_terpotong(sprite, x, y, ukuran):
    """True bila bagian tampak sprite (kiri-atas x,y) keluar frame:
    nama tidak pernah digambar terpotong di tepi layar (2026-12-31)."""
    k = sprite.getbbox()
    return k is not None and (x + k[0] < 0 or y + k[1] < 0 or
                              x + k[2] > ukuran[0] or y + k[3] > ukuran[1])


def _layer_banner_jejak(banners, beat, panel, e, span, t,
                        ukuran, kotak=None):
    """(troop_rgba|None, info) banner kain + jejak dotted.

    Jejak digambar dulu (gambar_jejak), banner di atasnya
    mengikuti ujung; keduanya satu layer troop-banner
    §1N. Fraksi draw-on ease_cubic dari mulai_detik
    selama durasi jejak / sampai akhir beat; jejak
    bertahan sesudah fraksi 1 sampai beat selesai.
    """
    if not banners:
        return None, []
    layer = Image.new("RGBA", ukuran)
    skala = ukuran[0] / 1920.0
    info = []
    for b in banners:
        j = b["jejak"]
        if j is None:
            ujung = _xy_morph(b, e, span, panel)
            fraksi = None
        else:
            durasi = j["durasi_detik"] or max(
                beat["durasi_detik"] - j["mulai_detik"], 1e-9)
            mentah = (t - j["mulai_detik"]) / durasi
            jalan = laju_rata if j["laju"] == "rata" else ease_cubic
            fraksi = jalan(min(1.0, max(0.0, mentah))) * j["henti"]
            a = _xy_morph(j["dari"], e, span, panel)
            z = _xy_morph(j["ke"], e, span, panel)
            ujung = gambar_jejak(
                layer, a, z, fraksi, warna=j["warna_rgb"],
                balik=j["balik"], lengkung=j["lengkung"],
                radius=max(1, round(9 * skala)),
                jarak=max(2, round(31 * skala)))
        sprite = b["sprite"]
        x = round(ujung[0] - sprite.width / 2)
        y = round(ujung[1] - sprite.height)
        _tempel_alpha(layer, sprite, x, y)
        r = _kotak_gambar(sprite, x, y)
        if kotak is not None and r:
            r = [max(0, r[0]), max(0, r[1]),
                 min(ukuran[0], r[2]), min(ukuran[1], r[3])]
            if r[0] < r[2] and r[1] < r[3]:
                kotak.append(r)
        info.append({
            "pihak": b["pihak"], "unit_id": b["unit_id"],
            "status_kunci": "UJI",
            "fraksi_jejak": (None if fraksi is None
                             else round(fraksi, 3)),
            "ujung_xy": [round(ujung[0], 1),
                         round(ujung[1], 1)],
            "banner_anchor_xy": [round(ujung[0], 1),
                                 round(ujung[1], 1)],
            "jejak": (None if j is None else {
                "dari": {"jenis": j["dari"]["jenis"],
                         "nama": j["dari"]["nama"]},
                "ke": {"jenis": j["ke"]["jenis"],
                       "nama": j["ke"]["nama"]},
                "warna_rgb": list(j["warna_rgb"]),
                "mulai_detik": j["mulai_detik"],
                "durasi_detik": j["durasi_detik"]})})
    return np.asarray(layer), info


def cek_sebelum_render(beat, ukuran=(1920, 1080)):
    """Semua syarat sekuens yang bisa diukur tanpa menggambar frame:
    kepadatan label, georeferensi, jalur kamera, upscale, timing, dan
    Sonnet 1-9. Satu definisi renderer dan adapter, supaya beat yang
    pasti ditolak renderer sudah ditolak saat plan dikonversi.
    -> beat dengan panel satu anchor; ValueError bila gagal."""
    cek_kepadatan_label(beat)
    gagal_geo = cek_georeferensi_beat(beat, ukuran)
    if gagal_geo:
        raise ValueError("QC georeferensi FAIL: "
                         + "; ".join(gagal_geo))
    gagal_jalur = cek_jalur_kamera(beat, ukuran)
    if gagal_jalur:
        raise ValueError("QC jalur kamera FAIL: "
                         + "; ".join(gagal_jalur))
    beat = dict(beat, panel=panel_satu_anchor(beat["panel"], ukuran))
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
            wajib_tanggal=bool(beat.get("chip_tanggal_wajib")),
            data_blok=beat.get("data_blok"))
        if gagal_sonnet:
            raise ValueError("QC Sonnet 1-9 FAIL: "
                             + "; ".join(gagal_sonnet))
    return beat


def _kotak_subtitle(beat, ukuran):
    """Kotak kartu subtitle terlebar beat ini (dibakar 07)."""
    g = SUBTITLE_GEOMETRI
    font = ImageFont.truetype(FONT_SUBTITLE, g["font_px"])
    kartu = beat.get("subtitle_kartu") or beat.get("subtitle") or []
    w = max([font.getlength(baris) for k in kartu
             for baris in str(k.get("teks") or "").split("\n")] or [0]) \
        + g["lebar_tambah"] + 20
    return (ukuran[0] / 2 - w / 2, g["y"] - 40,
            ukuran[0] / 2 + w / 2, g["y"] + g["h"] + 12)


WARNA_SOROT = {"jalan": ((255, 214, 92, 235), (150, 44, 28, 255), 22, 6),
               "sungai": ((226, 246, 248, 235), (38, 104, 132, 255), 24, 9)}


def _sibak(layer, label_im, kuat=0.88):
    """Garis (jalan, sungai) disibak di belakang tulisan supaya nama
    tidak pernah ditembus garis, apa pun tempatnya."""
    if layer is None:
        return None
    a = label_im.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    # cv2.dilate = MaxFilter(9) piksel demi piksel, ~50x lebih cepat
    # (RankFilter PIL ~1,4 dtk per frame 1080p per lapis)
    import cv2
    a = Image.fromarray(cv2.dilate(np.asarray(a), np.ones((9, 9), np.uint8))
                        ).filter(ImageFilter.GaussianBlur(3))
    out = np.array(layer)
    out[..., 3] = (out[..., 3] * (1 - kuat * np.asarray(
        a, np.float32) / 255)).astype(np.uint8)
    return out


def _titik_sorot(sorot, t, bbox, ukuran):
    """Titik layar jalur sorot yang sudah tumbuh pada t."""
    u = ease_cubic((t - sorot["mulai_detik"]) / sorot["durasi_detik"])
    if u <= 0:
        return []
    p = [xy_dari_lonlat(lo, la, bbox, ukuran) for lo, la in sorot["titik"]]
    L = [0.0]
    for a, b in zip(p, p[1:]):
        L.append(L[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return [q for q, d in zip(p, L) if d <= u * L[-1]]


def _gambar_jalan_sorot(im, sorot, t, bbox, ukuran, jenis="jalan"):
    """Jalur atau sungai yang disebut narasi menyala dari
    `mulai_detik` (kata pemicu), tumbuh selama `durasi_detik`, lalu
    tetap."""
    terang, inti, w1, w2 = WARNA_SOROT[jenis]
    u = ease_cubic((t - sorot["mulai_detik"]) / sorot["durasi_detik"])
    if u <= 0:
        return
    p = _titik_sorot(sorot, t, bbox, ukuran)
    if len(p) < 2:
        return
    lapis = Image.new("RGBA", ukuran)
    ImageDraw.Draw(lapis).line(p, fill=terang, width=w1,
                               joint="curve")
    k = lapis.getbbox()  # blur kanvas penuh 1920x1080 mahal, garisnya kecil
    if k:
        k = (max(0, k[0] - 32), max(0, k[1] - 32), min(ukuran[0], k[2] + 32), min(ukuran[1], k[3] + 32))
        lapis.paste(lapis.crop(k).filter(ImageFilter.GaussianBlur(5)), k)
    ImageDraw.Draw(lapis).line(p, fill=inti, width=w2,
                               joint="curve")
    im.alpha_composite(lapis)
    return True


def _halangan_alam(beat, panel, e, ukuran, ingatan, banners, jalan_im,
                   sungai_ims, kota=None):
    """Kotak yang sudah terpakai di posisi zoom e (kota+pin, plakat
    negara, sungai bernama, banner, furniture) dan garis yang
    dihindari bila bisa (jalan, sungai)."""
    span = span_frame(panel, e)
    labels = [dict(l, _xy=_xy_morph(l, e, span, panel))
              for l in beat.get("labels", [])]
    bbox = bbox_kamera(panel, e, ukuran)
    garis = np.zeros(ukuran[::-1], np.uint8)
    if jalan_im is not None:
        garis = np.asarray(_warp_jalan(
            jalan_im, beat["jalan"]["bbox"], bbox, ukuran))[..., 3]
    terpilih, _t = tata_furniture(
        labels, span, _frame_km_panel(panel, e), beat.get("pin"),
        panel[-1]["span_deg"], ingatan, ukuran,
        faktor_morph(span), _cadangan_frame(),
        garis if jalan_im is not None else None,
        data_blok=beat.get("data_blok"),
        rintangan=kotak_banner(banners, panel, e, span))
    chip, _kartu, atribusi = _cadangan_frame()
    kotak = [chip, atribusi, _kotak_subtitle(beat, ukuran),
             *kotak_banner(banners, panel, e, span),
             *beat.get("_kotak_kartu", ())]
    for it in terpilih:
        (cx, cy), s = it["pusat"], it["sprite"]
        kotak.append((cx - s.width / 2, cy - s.height / 2,
                      cx + s.width / 2, cy + s.height / 2))
        x, y = it["lab"]["_xy"]
        r = it["pin_dia"] / 2 + 4
        if it["pin_dia"]:
            kotak.append((x - r, y - r, x + r, y + r))
            if kota is not None:
                kota[it["lab"]["teks"]] = kotak[-2:]
    i = min(range(len(panel)), key=lambda k: abs(math.log(
        panel[k]["span_deg"] / span)))
    if sungai_ims[i] is not None:
        garis = np.maximum(garis, np.asarray(_warp_jalan(
            sungai_ims[i], panel[i]["bbox"], bbox, ukuran))[..., 3])
    return bbox, span, _frame_km_panel(panel, e), kotak, garis


def siapkan_kartu_peta(beat, panel, ukuran, ingatan, banners, jalan_im,
                       xy_ikon, buka):
    """Kartu tokoh di peta (kartu_tokoh.py, 03): letaknya dihitung dari
    isi peta saat kamera diam. -> (KartuPeta, kotak yang dihindari nama
    alam)."""
    kp, zoom, kota = beat["kartu_peta"], beat["zoom"], {}
    kartu = kartu_tokoh.KartuPeta(
        kp, buka(kp["aset"]), beat["durasi_detik"],
        zoom["mulai_detik"] + zoom["durasi_detik"], ukuran)
    _b, span, _km, kotak, jalan = _halangan_alam(
        beat, panel, 1.0, ukuran, dict(ingatan), banners, jalan_im,
        [None] * len(panel), kota)
    for it, titik in zip(beat.get("ikon") or [], xy_ikon):
        q = [_xy_morph(t, 1.0, span, panel) for t in titik]
        r = float(it.get("tinggi") or 60)
        kotak.append((min(x for x, _y in q) - r, min(y for _x, y in q) - r,
                      max(x for x, _y in q) + r, max(y for _x, y in q) + r))
    k = kartu.tempatkan(kotak, jalan, kota)
    hindari = [k]
    if kp.get("kota"):
        hindari += [(min(p[0], q[0]), min(p[1], q[1]) - 12,
                     max(p[0], q[0]), max(p[1], q[1]) + 12)
                    for p, q in zip(kartu.garis, kartu.garis[1:])]
    return kartu, hindari


def render_sekuens(beat, akar=".", ukuran=(1920, 1080),
                   mode_uji=None, hanya_frame=None):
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

    # Daftar izin flag + tolak flag mentah (flag-rules,
    # vonis 2026-12-28 20:23), sebelum aset dibuka.
    tolak_flag(beat, (akar,))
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
    beat = cek_sebelum_render(beat, ukuran)
    panel = beat["panel"]
    # Panel resolusi native, TIDAK resize turun ke frame:
    # detail panel perantara dipakai warp apa adanya
    # (tengah zoom tajam dari sumber, Skipper 2026-12-28).
    bases = [Image.open(path(p["base"])).convert("RGB")
             for p in panel]
    gagal_sisi = cek_upscale_wilayah_beat(
        beat, [b.width for b in bases], ukuran)
    if gagal_sisi:
        raise ValueError("QC upscale wilayah FAIL: "
                         + "; ".join(gagal_sisi))
    bases_frame = [b if b.size == ukuran else
                   b.resize(ukuran, Image.LANCZOS)
                   for b in bases]
    masks = []
    for a in beat.get("areas", []):
        n = len(panel) - 1
        per = a.get("mask_panel") or [None] * n + [a["mask"]]
        geo = a.get("mask_panel_geo") if a.get("mask_panel") \
            else [None] * n + [a.get("mask_geo")]
        haluskan = mask_lunak if a.get("perkiraan") else haluskan_mask
        masks.append([None if m is None else haluskan(
            muat_mask(path(m), g, p.get("bbox"), ukuran,
                      a.get("negara")), ukuran)
            for m, g, p in zip(per, geo or [None] * len(per), panel)])
    jalan_im = None
    jalan_lama, jalan_lama_im = None, None
    if beat.get("jalan"):
        # aset jalan apa adanya; penjajaran per frame dari
        # bbox aset vs bbox frame (_warp_jalan), bukan
        # resize statis full-frame (kegeser, audit
        # 2026-12-28).
        jalan_im = Image.open(path(beat["jalan"]["aset"])) \
            .convert("RGBA")
        jalan_lama = beat["jalan"].get("sebelumnya")
        if jalan_lama:
            jalan_lama_im = Image.open(path(jalan_lama["aset"])) \
                .convert("RGBA")
    pin_ims = {p.get("teks") or p.get("nama"): (
        Image.open(path(p["aset"])).convert("RGBA"), p)
        for p in beat.get("pin", [])}
    # Ikon kapal/panah zoom kontinu (vonis 2026-12-28 20:27):
    # fail-closed sebelum frame pertama; ukuran proporsi frame.
    ikon = beat.get("ikon") or []
    galat_ikon = ikon_gambar.validasi_ikon(
        ikon, beat.get("vo") or "", "kontinu")
    if galat_ikon:
        raise ValueError("ikon FAIL sebelum gambar: "
                         + "; ".join(galat_ikon))
    sprite_ikon = ikon_gambar.muat(ikon)
    xy_ikon = [[{"xy_panel": [list(xy_dari_lonlat_panel(
        ll[0], ll[1], pn, ukuran)) for pn in panel]}
        for ll in ikon_gambar.titik_ikon(it)] for it in ikon]
    banners = _validasi_banner_sekuens(beat, panel, path,
                                       ukuran)
    ingatan = rencana_sisi_pan(beat, panel, ukuran, banners)
    sungai_ims = [None if not p.get("sungai") else
                  Image.open(path(p["sungai"])).convert("RGBA")
                  for p in panel]
    zoom = beat["zoom"]
    settle = zoom["mulai_detik"] + zoom["durasi_detik"]
    n_frame = round(beat["durasi_detik"] * FPS)
    alam = None
    if (beat.get("data_blok") or {}).get("label_alam"):
        # Sisi nama kota dipatok dari frame akhir lalu awal, supaya
        # tidak pindah di tengah zoom dan nama alam tahu tempatnya.
        for e in (1.0, 0.0):
            sisi = {}
            _halangan_alam(beat, panel, e, ukuran, sisi, banners,
                           jalan_im, [None] * len(panel))
            ingatan = {**sisi, **ingatan}
    kartu = None
    if beat.get("kartu_peta"):
        kartu, hindari = siapkan_kartu_peta(
            beat, panel, ukuran, ingatan, banners, jalan_im, xy_ikon,
            lambda p: Image.open(path(p)))
        beat = dict(beat, _kotak_kartu=hindari)
    if (beat.get("data_blok") or {}).get("label_alam"):
        alam = label_alam.LabelAlam(
            beat, panel, bases, ukuran, lambda e: _halangan_alam(
                beat, panel, e, ukuran, dict(ingatan), banners, jalan_im,
                sungai_ims))
    for fi in range(n_frame):
        if hanya_frame is not None and fi not in hanya_frame:
            continue  # pratinjau/tes frame terpilih
        t = fi / FPS
        e, bergerak, _s = kamera_zoom(zoom, t)
        pos, i, frac, span = posisi_panel(panel, e)
        frame_km = span * 93.0
        # Base langkah: warp panel KINI saja di luar jendela
        # blend. Panel berikut tidak pernah di-blend
        # sepanjang frac zoom (inset kotak bertepi keras,
        # cacat Skipper 2026-12-28 frame 4s bukti prolog).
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
            # Piramida satu sumber: kasar->halus, panel
            # berikut masuk sebanding frac, tepi taper ke
            # dalam (tanpa inset kotak/pengisi buram).
            rgba, tepi = komposit_panel(bases, panel, i, frac,
                                        span, anch, ukuran)
            base_im = Image.fromarray(np.clip(
                rgba[..., :3], 0, 255).astype(np.uint8))
            tepi_panel = dict(tepi,
                              jendela="kontinu-satu-sumber",
                              batas_panel=i + 1)
            if frac > 0.001:
                blend_panel_faktor = round(frac, 3)
        # Blend ujung zoom 7/8 frame ke panel tetangga utuh
        # (full-frame, tanpa coverage inset), sesudah settle
        # awal + sebelum settle akhir (P1-5); di dalam settle
        # e=0/1 gambarnya sama, blend sia-sia.
        b_awal, b_awal_n, b_akhir, b_akhir_n = jendela_blend(zn)
        if zoom.get("hanyut_sampai_detik"):
            b_awal_n = b_akhir_n = 0  # blend ke panel ujung utuh akan berbayang karena e belum 0/1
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
            kira = bool(a.get("perkiraan"))
            areas.append({"negara": a["negara"], "rgb": a["rgb"],
                          "mask": mask > 0.5 if kira else mask,
                          **({"lunak": mask} if kira else {}),
                          "alpha": al,
                          "hilang_setelah_detik":
                              a.get("hilang_setelah_detik", 3),
                          "penuh_detik": tw["penuh_detik"],
                          "hilang_mulai_detik":
                              tw["hilang_mulai_detik"]})
        # Wilayah yang berpindah tangan: pihak yang sudah padam tidak
        # boleh melubangi wash penggantinya di tanah yang sama.
        nyala = [x for x in areas if x["alpha"] > 0]
        areas = [x for x in areas if x["alpha"] > 0 or not any(
            np.any(np.asarray(x["mask"]) & np.asarray(y["mask"]))
            for y in nyala)]
        # furniture segar: label ramp + pin + jalan
        labels = []
        for lab in beat.get("labels", []):
            lab = dict(lab)
            lab["_xy"] = _xy_morph(lab, e, span, panel)
            labels.append(lab)
        # Jalan: ramp region fade-out 17,5->13,5, set tactical/
        # bersama 18,5->14 menahannya di zoom dekat (§1O).
        # "sebelumnya": jalan region padam bersamaan jalan
        # tactical+nama lokal masuk, bukan simpul tanpa nama.
        jalan_alpha = alpha_ramp(
            "jalan", span,
            (beat.get("jalan") or {}).get("set", "region")) \
            if jalan_im is not None else 0.0
        lapis_jalan = []
        if jalan_lama_im is not None:
            a_lama = alpha_ramp("jalan", span, "region") \
                * (1.0 - jalan_alpha)
            if a_lama > 0:
                lapis_jalan.append((jalan_lama_im,
                                    jalan_lama["bbox"], a_lama))
        if jalan_alpha > 0:
            lapis_jalan.append((jalan_im, beat["jalan"]["bbox"],
                                jalan_alpha))
        jalan_layer, simpang = None, 0.0
        sorot_kini = []  # catatan saja: sorot yang benar digambar
        if lapis_jalan:
            bbox_f = bbox_kamera(panel, e, ukuran)
            gabung = Image.new("RGBA", ukuran)
            for im_j, bbox_j, a_j in lapis_jalan:
                jl = _warp_jalan(im_j, bbox_j, bbox_f, ukuran)
                jl.putalpha(jl.split()[3].point(
                    lambda v: int(v * a_j)))
                gabung.alpha_composite(jl)
            for s in beat["jalan"].get("sorot") or []:
                if _gambar_jalan_sorot(gabung, s, t, bbox_f, ukuran):
                    sorot_kini.append(["jalan", "%s-%s" % (
                        s.get("dari"), s.get("ke"))])
            jalan_layer = np.asarray(gabung)
        terpilih, tata = tata_furniture(
            labels, span, frame_km, beat.get("pin"),
            panel[-1]["span_deg"],
            ingatan if alam is None else dict(ingatan), ukuran,
            faktor_morph(span), _cadangan_frame(),
            None if jalan_layer is None else jalan_layer[..., 3],
            data_blok=beat.get("data_blok"),
            rintangan=kotak_banner(banners, panel, e, span))
        if alam is None and not bergerak \
                and _frame_km_nominal(panel, e) < FRAME_KM_KAYA \
                and len(terpilih) < LABEL_KAYA_MIN:
            raise ValueError(
                "kepadatan label kaya-30s FAIL §1O: t=%.3f "
                "frame_km %.0f label tergambar %d < %d"
                % (t, frame_km, len(terpilih), LABEL_KAYA_MIN))
        label_im = Image.new("RGBA", ukuran)
        pin_layer = Image.new("RGBA", ukuran)
        n_pin, pasangan = 0, 0
        alam_frame = [] if alam is None else alam.pada(
            span, bbox_kamera(panel, e, ukuran), frame_km,
            [(it["pusat"], it["sprite"].size) for it in terpilih])
        label_alam.tempel(label_im, alam_frame)
        kotak_label = []
        for im_a, x_a, y_a, al_a, teks_a in alam_frame:
            r = _kotak_gambar(im_a, max(0, round(x_a - im_a.width / 2)),
                              max(0, round(y_a - im_a.height / 2)), al_a)
            if r:
                kotak_label.append(
                    {"nama": teks_a, "jenis": "wilayah", "rect": r})
        for item in terpilih:
            lab, al, sprite = item["lab"], item["alpha"], \
                item["sprite"]
            al *= sisa_banner(beat.get("areas"), lab, t, settle)
            if al < 1:
                sprite = sprite.copy()
                sprite.putalpha(sprite.split()[3].point(
                    lambda v: int(v * al)))
            cx, cy = item["pusat"]
            x_l = round(cx - sprite.width / 2)
            y_l = round(cy - sprite.height / 2)
            if label_terpotong(sprite, x_l, y_l, ukuran):
                continue  # nama dan pinnya sama-sama menunggu utuh
            label_im.alpha_composite(sprite, (x_l, y_l))
            r = _kotak_gambar(sprite, x_l, y_l)
            if r:
                kelas = lab["kelas"]
                kotak_label.append({
                    "nama": lab["teks"], "rect": r, "jenis":
                    "kota" if kelas.startswith("kota-") else
                    kelas if kelas in ("sungai", "laut") else "wilayah"})
            if not lab["kelas"].startswith("kota-"):
                continue
            # Pin digambar dari keputusan tata yang sama:
            # nama dan pin muncul/hilang bersamaan.
            ada = pin_ims.get(lab["teks"])
            if ada is None:
                if beat.get("pin"):
                    tata["nama_tanpa_pin"].append(lab["teks"])
                continue
            im, p = ada
            tinggi = item["pin_dia"]
            pin = im.resize((max(1, round(
                im.width * tinggi / im.height)), tinggi),
                Image.LANCZOS)
            if al < 1:
                pin.putalpha(pin.split()[3].point(
                    lambda v: int(v * al)))
            x, y = _xy_morph(p, e, span, panel)
            pin_layer.alpha_composite(
                pin, (round(x - pin.width / 2),
                      round(y - pin.height / 2)))
            n_pin += 1
            pasangan += 1
        label_layer = np.asarray(label_im)
        kota_tampil = [it["lab"]["teks"] for it in terpilih
                       if it["lab"]["kelas"].startswith("kota-")]
        label_sorot = [it["lab"]["teks"] for it in terpilih
                       if it["sorot"]]
        gagal_sorot = cek_sorot_kota(
            beat.get("labels"), kota_tampil, label_sorot,
            (beat.get("data_blok") or {}).get("subjek_kota"))
        if gagal_sorot:
            raise ValueError("QC highlighter FAIL t=%.3f: " % t
                             + "; ".join(gagal_sorot))
        gagal_tata = cek_tata_label(
            tata, settle=not bergerak and (t < zoom["mulai_detik"]
                                           or t >= settle))
        if gagal_tata:
            raise ValueError("QC tata nama-pin FAIL t=%.3f: "
                             % t + "; ".join(gagal_tata))
        if lapis_jalan:
            for item in terpilih:
                lab = item["lab"]
                if lab["kelas"].startswith("kota-") \
                        and lab.get("lonlat"):
                    jx, jy = xy_dari_lonlat(
                        lab["lonlat"][0], lab["lonlat"][1],
                        bbox_f, ukuran)
                    px_, py_ = lab["_xy"]
                    simpang = max(simpang,
                                  math.hypot(jx - px_, jy - py_))
            gagal_jalan = cek_jalan_sejajar(simpang)
            if gagal_jalan:
                raise ValueError("QC jalan FAIL t=%.3f: " % t
                                 + "; ".join(gagal_jalan))
        # Satu jalur komposit §1N ada/tidak ada wash (P1-4):
        # jalan di layer sungai-jalan, bukan troop-banner.
        # Sonnet 2: sungai panel dikomposit kamera dan bobot
        # yang sama dengan base; alpha ramp sungai.
        sungai_alpha = max(alpha_ramp("sungai", span, "region"),
                           alpha_ramp("sungai", span, "tactical"))
        # Zoom lebar: sungai besar tetap tampil tipis (user 2026-12-31).
        # Saklar per beat supaya model prolog terkunci tidak berubah.
        if (beat.get("data_blok") or {}).get("sungai_lebar"):
            sungai_alpha = max(sungai_alpha, 0.7)
        sungai_layer, sungai_fraksi = None, 0.0
        if sungai_alpha > 0 and any(sungai_ims):
            if e >= 1.0:
                a_s = np.asarray(sungai_ims[-1].convert("RGBA").getchannel("A")
                                 .resize(ukuran, Image.LANCZOS), np.float32)
            else:
                a_s = komposit_panel(sungai_ims, panel, i, frac,
                                     span, anch, ukuran)[0][..., 3]
            sungai_fraksi = float((a_s > 24).mean())
            gagal_sungai = cek_lapisan_sungai(sungai_fraksi)
            if gagal_sungai:
                raise ValueError("QC sungai FAIL t=%.3f: " % t
                                 + "; ".join(gagal_sungai))
            # Recolor alpha ke garis air abu-cokelat v4 gelap
            # supaya terbaca di atas wash (Sonnet 2).
            sungai_layer = np.zeros(ukuran[::-1] + (4,), np.uint8)
            sungai_layer[..., :3] = (104, 116, 112)
            sungai_layer[..., 3] = np.clip(
                a_s * sungai_alpha, 0, 255).astype(np.uint8)
        if beat.get("sungai_sorot"):
            lapis = Image.new("RGBA", ukuran) if sungai_layer is None \
                else Image.fromarray(sungai_layer)
            for s in beat["sungai_sorot"]:
                u = 0.0 if s.get("padam_detik") is None else min(
                    1.0, max(0.0, (t - s["padam_detik"])
                             / s["padam_durasi"]))
                sisa = 1 - u * u * (3 - 2 * u)
                if sisa <= 0:
                    continue
                dasar = lapis.copy() if sisa < 1 else lapis
                if _gambar_jalan_sorot(dasar, s, t, bbox_kamera(
                        panel, e, ukuran), ukuran, "sungai"):
                    sorot_kini.append(["sungai", s.get("nama")])
                    if u > 0:
                        sorot_kini.append(["sungai-padam", s.get("nama")])
                if sisa < 1:
                    lapis = Image.blend(lapis, dasar, sisa)
            sungai_layer = np.asarray(lapis)
        if alam is not None:
            jalan_layer = _sibak(jalan_layer, label_im)
            sungai_layer = _sibak(sungai_layer, label_im)
        kotak_dunia, kotak_kain, kotak_chip = {}, [], {}
        alpha_alam = {a[4].upper(): a[3] for a in alam_frame}
        furniture_layer, world_alpha = _layer_world_furniture(
            beat, panel, e, span, ukuran, path, kotak_dunia, alpha_alam)
        # Banner kain + jejak dotted layer troop-banner
        # §1N: di atas pin, di bawah label (B1).
        banner_layer, banner_info = _layer_banner_jejak(
            banners, beat, panel, e, span, t, ukuran, kotak_kain)
        ikon_info = []
        if ikon:
            lapis = (Image.new("RGBA", ukuran) if banner_layer is None
                     else Image.fromarray(np.array(banner_layer)))
            ikon_info = ikon_gambar.gambar(
                lapis, ikon,
                [[_xy_morph(q, e, span, panel) for q in titik]
                 for titik in xy_ikon], sprite_ikon, t=t)
            banner_layer = np.asarray(lapis)
        hasil = render_opsi_c(
            np.asarray(base_im), areas, frame_km=frame_km,
            sungai_rgba=sungai_layer,
            jalan_rgba=jalan_layer, label_rgba=label_layer,
            pin_rgba=np.asarray(pin_layer),
            troop_rgba=banner_layer,
            furniture_rgba=furniture_layer)
        frame = hasil["frame"]
        if kartu is not None:
            frame = np.asarray(kartu.tempel(
                Image.fromarray(np.asarray(frame)).convert("RGB"), t))
        frame = _gambar_chip_subtitle(frame, beat, t,
                                      mode_uji=mode_uji,
                                      kotak=kotak_chip)
        # Sungai hanya dinyatakan bila base terpisah dari sungai (tiap
        # panel punya lapisan sungai) dan lapisan raster itu, yang
        # tanpa polyline, tidak ikut digambar frame ini.
        sungai_qc = None
        if all(sungai_ims) and sungai_alpha <= 0:
            sungai_qc = _sungai_sorot_tergambar(
                beat.get("sungai_sorot") or [], t,
                bbox_kamera(panel, e, ukuran), ukuran)
        yield t, frame, {
            # Kartu tokoh memuat tulisan yang tidak dikotaki.
            "metadata_piksel": _metadata_piksel(
                kotak_label + kotak_dunia.get("label", []),
                kotak_dunia, kotak_chip, kotak_kain, sungai_qc,
                kartu is None, chip_pada(beat.get("chip"), t)[1]),
            "e": round(e, 4), "bergerak": bergerak,
            "span_deg": round(span, 2),
            "frame_km": round(frame_km),
            "alpha_wash": alpha_wash,
            **({"sorot_tergambar": sorot_kini} if beat.get("sungai_sorot")
               or (beat.get("jalan") or {}).get("sorot") else {}),
            "jumlah_label": len(terpilih),
            "jumlah_banner": len(banner_info),
            "ikon": ikon_info,
            "banner": banner_info,
            "jumlah_pin": n_pin,
            # Ukuran untuk gate 08 (pengganti deklarasi tulisan).
            "jumlah_label_digambar": len(kotak_label),
            "jalan_piksel": 0 if jalan_layer is None else int(
                np.count_nonzero(jalan_layer[..., 3])),
            "frame_km_nominal": round(_frame_km_nominal(panel, e))
                if "frame_km" in panel[0] and "frame_km" in panel[-1]
                else None,
            "pasangan_label_pin": pasangan,
            "tata": tata,
            "simpang_jalan_px": round(simpang, 2),
            "sungai_fraksi_piksel": round(sungai_fraksi, 4),
            "alpha_sungai": round(sungai_alpha, 3),
            "alpha_world_furniture": world_alpha,
            "alpha_jalan": round(jalan_alpha, 3),
            "upscale_wilayah_maks": round(upscale_frame(
                panel, [b.width for b in bases], e, ukuran), 3),
            "label_kota": kota_tampil,
            "label_teks": [it["lab"]["teks"] for it in terpilih],
            **({} if alam is None else {
                "label_alam": [a[4] for a in alam_frame],
                "label_samudra": [
                    k["nama"] for k in kotak_dunia.get("label", [])
                    if alpha_alam.get(k["nama"].upper(), 0) < 0.5],
                "rencana_alam": alam.laporan()}),
            "label_sorot": label_sorot,
            "label_sorot_ukuran": {
                it["lab"]["teks"]: list(it["sprite"].size)
                for it in terpilih if it["sorot"]},
            "label_wilayah_tergambar": [
                it["lab"]["teks"] for it in terpilih
                if it["lab"]["teks"] in set(
                    (beat.get("data_blok") or {}).get(
                        "label_wilayah_wajib") or ())],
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
            **({} if kartu is None else {"kartu_peta": {
                "kotak": list(kartu.kotak), "label_ai": kartu.kotak_ai(),
                "fase": kartu.fase,
                "bukaan": round(kartu.bukaan(t), 3)}}),
            "fps": FPS,
            "mode_uji": bool(mode_uji),
            "subtitle_terbakar": bool(
                mode_uji and subtitle_pada(
                    beat.get("subtitle"), t)),
        }
