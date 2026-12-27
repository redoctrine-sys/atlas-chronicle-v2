#!/usr/bin/env python3
"""Grammar temporal model 30s — IMPLEMENTASI renderer/assembly.

Skipper 2026-12-27 20:10 WIB "Lah kenapa ga diterapkan?":
aturan §1O sebelumnya hanya deklarasi+gate; modul ini yang
menjalankannya per frame di jalur produksi
(render_frame_peta --sekuens), bukan script manual lepas.

Yang dijalankan (vonis 1-15 + analisa deep §1O):
- kamera zoom: ease cubic-in-out, skala log-linear, settle
  6 frame awal + 7 frame akhir diam, blend 7 frame awal zoom
  + 8 frame akhir zoom ke panel langkah tetangga, warp panel
  langkah coverage luar = 0 (tanpa bingkai pucat).
- wash opsi C: alpha 0 selama kamera bergerak; reveal cubic
  1,5 dtk mulai sesudah settle + hold non-wash 0,445 dtk;
  area yang disebut VO bergantian, hilang (fade 0,5 dtk)
  hilang_setelah_detik sesudah reveal penuh; dunia tint saja.
- label/pin/jalan: alpha ramp linear terhadap span derajat
  per kelas (bukan pop/fade waktu), alpha<=0,02 tidak
  digambar, prioritas tabrakan negara>geo>laut/sungai>
  penting>cerita>tambahan, pad 4px, kepadatan kaya maks 24
  di zoom menengah/dekat, furniture digambar segar per frame.
- chip tahun code 30s: merah blip teks putih-krem tepat
  0,6 dtk saat angka tahun berganti, selain itu parchment.
- subtitle: ganti kartu pada detik tetap shot-plan.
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
 "jalan": {"aset": "skill/.../road-region-alpha.png"},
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
from renderer_opsi_c import (buat_label_layer, render_opsi_c,  # noqa: E402
                             ukuran_label_1h)
from warp_cakupan import blend_langkah, warp_panel  # noqa: E402

FPS = 24
SETTLE_AWAL, SETTLE_AKHIR = 6, 7
BLEND_AWAL, BLEND_AKHIR = 7, 8
HOLD_NONWASH, REVEAL_DURASI, HOLD_WASH = 0.445, 1.5, 0.5
FADE_HILANG = 0.5
CHIP_POP = 0.6
ALPHA_MIN = 0.02
# ramp span derajat (masuk_dari, masuk_penuh, keluar_mulai,
# keluar_habis); None = tidak fade-out. Terukur klip 30s §1O.
RAMP = {
    "negara": (52.0, 37.0, 17.5, 13.5),
    "geografi": (52.0, 37.0, 17.5, 13.5),
    "pegunungan": (52.0, 37.0, 17.5, 13.5),
    "laut": (130.0, 75.0, None, None),
    "danau": (52.0, 37.0, None, None),
    "sungai": (42.0, 31.0, None, None),
    "kota-penting": (130.0, 75.0, None, None),
    "kota-cerita": (56.0, 39.0, 17.5, 13.5),
    "kota-tambahan": (35.0, 27.0, 17.5, 13.5),
    "jalan": (42.0, 31.0, None, None),
}
PRIORITAS = {"negara": 0, "geografi": 1, "pegunungan": 1,
             "laut": 2, "danau": 2, "sungai": 2,
             "kota-penting": 3, "kota-cerita": 4,
             "kota-tambahan": 5, "jalan": 6}
INK = (62, 44, 28)
CHIP_MERAH, CHIP_TEKS_MERAH = (179, 38, 30), (255, 243, 214)
CHIP_PARCH, CHIP_TEKS = (248, 235, 203), INK
_ROOT = os.path.normpath(os.path.join(_HERE, "..", "..", "..",
                                      "..", ".."))
FONT_CHIP = os.path.join(
    _ROOT, "skill/03-raw-asset/typography/result/font/alegreya",
    "AlegreyaSC-Bold.ttf")


def ease_cubic(t):
    t = min(1.0, max(0.0, t))
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def alpha_ramp(kelas, span_deg):
    """Alpha label/pin/jalan dari span derajat frame (§1O)."""
    dari, penuh, keluar, habis = RAMP[kelas]
    if span_deg >= dari:
        a = 0.0
    elif span_deg <= penuh:
        a = 1.0
    else:
        a = (dari - span_deg) / (dari - penuh)
    if keluar is not None and span_deg < keluar:
        a *= max(0.0, (span_deg - habis) / (keluar - habis)) \
            if span_deg > habis else 0.0
    return a if a > ALPHA_MIN else 0.0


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


def span_frame(panel, e):
    """Span derajat log-linear antar panel langkah."""
    spans = [p["span_deg"] for p in panel]
    pos = e * (len(spans) - 1)
    i = min(int(pos), len(spans) - 2)
    f = pos - i
    return math.exp(math.log(spans[i])
                    + f * (math.log(spans[i + 1])
                           - math.log(spans[i])))


def envelope_wash(area, t, settle_detik):
    """Alpha wash satu area: reveal sesudah settle, hilang.

    Reveal mulai max(sebutan VO, settle+hold non-wash);
    sebutan VO saat kamera masih bergerak menunggu settle —
    wash tidak pernah muncul di tengah gerak kamera.
    """
    mulai = max(area["disebut_vo_detik"],
                settle_detik + HOLD_NONWASH)
    if t < mulai:
        return 0.0, mulai
    if t < mulai + REVEAL_DURASI:
        return ease_cubic((t - mulai) / REVEAL_DURASI), mulai
    penuh_sampai = mulai + REVEAL_DURASI + HOLD_WASH \
        + area.get("hilang_setelah_detik", 3)
    if t < penuh_sampai:
        return 1.0, mulai
    if t < penuh_sampai + FADE_HILANG:
        return 1.0 - (t - penuh_sampai) / FADE_HILANG, mulai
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


def _pilih_label(labels, span_deg, frame_km):
    """Ramp + prioritas tabrakan pad 4px + kepadatan kaya."""
    calon = []
    for lab in labels or []:
        a = alpha_ramp(lab["kelas"], span_deg)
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


def _gambar_chip_subtitle(frame, beat, t):
    im = Image.fromarray(frame).convert("RGB")
    d = ImageDraw.Draw(im, "RGBA")
    teks, merah = chip_pada(beat.get("chip"), t)
    if teks:
        with open(FONT_CHIP, "rb") as fh:
            if fh.read(20).startswith(b"version https://git-lfs"):
                raise ValueError(
                    "font chip masih pointer Git LFS; pull dulu "
                    "skill/03-raw-asset/typography/result/font/"
                    "alegreya/AlegreyaSC-Bold.ttf")
        font = ImageFont.truetype(FONT_CHIP, 38)
        lebar = d.textlength(teks, font=font) + 44
        fill = CHIP_MERAH if merah else CHIP_PARCH + (242,)
        d.rounded_rectangle([96, 84, 96 + lebar, 84 + 60], 6,
                            fill=fill, outline=INK, width=2)
        d.text((96 + lebar / 2, 84 + 30), teks, font=font,
               fill=CHIP_TEKS_MERAH if merah else CHIP_TEKS,
               anchor="mm")
    sub = subtitle_pada(beat.get("subtitle"), t)
    if sub:
        font = ImageFont.truetype(FONT_CHIP, 34)
        lebar = d.textlength(sub, font=font) + 56
        x0 = (im.width - lebar) / 2
        y0 = im.height - 48 - 36
        d.rounded_rectangle([x0, y0, x0 + lebar, y0 + 48], 8,
                            fill=(248, 235, 203, 225))
        d.text((im.width / 2, y0 + 24), sub, font=font,
               fill=INK, anchor="mm")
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


def render_sekuens(beat, akar=".", ukuran=(1920, 1080)):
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
        jalan_im = Image.open(path(beat["jalan"]["aset"])) \
            .convert("RGBA").resize(ukuran, Image.LANCZOS)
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
        # blend ujung zoom 7/8 frame ke panel tetangga utuh
        zi = round((t - zoom["mulai_detik"]) * FPS)
        zn = round(zoom["durasi_detik"] * FPS)
        if 0 <= zi < BLEND_AWAL:
            base_im = Image.blend(bases[0], base_im,
                                  (zi + 1) / (BLEND_AWAL + 1))
        elif zn - BLEND_AKHIR <= zi < zn:
            k = (zi - (zn - BLEND_AKHIR) + 1) / (BLEND_AKHIR + 1)
            base_im = Image.blend(base_im, bases[-1], k)
        # wash envelope per area (bergantian sesuai VO)
        areas, alpha_wash = [], {}
        for ai, a in enumerate(beat.get("areas", [])):
            al, _m = envelope_wash(a, t, settle)
            alpha_wash[a["negara"]] = round(al, 3)
            mask = masks[ai][i + 1] if frac >= 0.5 \
                else masks[ai][i]
            if mask is None:
                mask = masks[ai][-1]
            areas.append({"negara": a["negara"], "rgb": a["rgb"],
                          "mask": mask, "alpha": al,
                          "hilang_setelah_detik":
                              a.get("hilang_setelah_detik", 3)})
        # furniture segar: label ramp + pin + jalan
        labels = []
        for lab in beat.get("labels", []):
            lab = dict(lab)
            lab["_xy"] = _lerp_xy(lab["xy_panel"], e)
            labels.append(lab)
        terpilih = _pilih_label(labels, span, frame_km)
        label_im = Image.new("RGBA", ukuran)
        for al, lab in terpilih:
            sprite = _sprite_label(lab["kelas"], lab["teks"],
                                   frame_km)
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
            # labelnya, marker tidak hilang di level dunia
            al = 1.0 if p.get("kelas", "kota-penting") == \
                "kota-penting" else alpha_ramp(p["kelas"], span)
            if al <= 0:
                continue
            tinggi = int(p.get("tinggi", 40))
            pin = im.resize((max(1, round(
                im.width * tinggi / im.height)), tinggi),
                Image.LANCZOS)
            if al < 1:
                a_ch = pin.split()[3].point(
                    lambda v: int(v * al))
                pin.putalpha(a_ch)
            x, y = _lerp_xy(p["xy_panel"], e)
            pin_layer.alpha_composite(
                pin, (round(x - pin.width / 2),
                      round(y - pin.height / 2)))
            n_pin += 1
        jalan_alpha = alpha_ramp("jalan", span) \
            if jalan_im is not None and frame_km < 8000 else 0.0
        troop = None
        if jalan_alpha > 0:
            jl = jalan_im.copy()
            jl.putalpha(jl.split()[3].point(
                lambda v: int(v * jalan_alpha)))
            troop = np.asarray(jl)
        if areas and any(a["alpha"] > 0 for a in areas):
            hasil = render_opsi_c(
                np.asarray(base_im), areas, frame_km=frame_km,
                label_rgba=label_layer,
                pin_rgba=np.asarray(pin_layer),
                troop_rgba=troop)
            frame = hasil["frame"]
        else:
            # non-wash: layer §1N tetap, tanpa renderer wash
            im = base_im.convert("RGBA")
            if troop is not None:
                im.alpha_composite(Image.fromarray(troop))
            im.alpha_composite(pin_layer)
            im.alpha_composite(Image.fromarray(label_layer))
            frame = np.asarray(im.convert("RGB"))
        frame = _gambar_chip_subtitle(frame, beat, t)
        yield t, frame, {
            "e": round(e, 4), "bergerak": bergerak,
            "span_deg": round(span, 2),
            "frame_km": round(frame_km),
            "alpha_wash": alpha_wash,
            "jumlah_label": len(terpilih),
            "jumlah_pin": n_pin,
            "alpha_jalan": round(jalan_alpha, 3),
            "chip": chip_pada(beat.get("chip"), t),
        }
