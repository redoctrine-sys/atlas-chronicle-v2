#!/usr/bin/env python3
"""Frame world ber-kamera untuk beat prolog (ATURAN UJI PROLOG).

bingkai = [cx, cy, skala] di koordinat world 1920x1080. Peta dipotong dari
base zoom 3840 (base_zoom_1258.py); api, label, dan keterangan digambar
SESUDAH potong supaya ukurannya sama di semua tingkat zoom.

Tanpa fraksi: frame diam = keadaan akhir gerak (bingkai_contoh menang
bila diambil di tengah gerak, perilaku sheet lama). Dengan fraksi
0..1: bingkai diinterpolasi bingkai_dari -> bingkai_ke (pusat linear,
skala logaritmik, waktu smootherstep) supaya render klip nanti bisa
menyampel gerak kamera per beat; durasi gerak dari data beat
(durasi_usulan_detik, usulan uji belum kunci) dibaca frame_beat.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

import api_world

W, H = 1920, 1080
BASE_ZOOM = os.path.join(api_world.world.PETA_ASSET,
                         "20261225-baghdad-environment-world-base-world-1258-polos-3840.png")
DASAR_ZOOM = os.path.join(api_world.world.PETA_ASSET,
                          "20261225-baghdad-environment-world-base-world-1258-polos-dasar-3840.png")
FONTS = os.path.join(api_world.world.ENGINE_BLOCK, "mapstyle", "fonts")
INK, KREM = (60, 30, 12), (244, 236, 216)
R_NYALA, R_REDUP, R_SEMUA = 26, 10, 17      # usulan uji, sama semua tempat


def _smootherstep(x):
    x = min(max(float(x), 0.0), 1.0)
    return x * x * x * (x * (x * 6 - 15) + 10)


def _cek_bingkai(bingkai, nama):
    if (not isinstance(bingkai, (list, tuple)) or len(bingkai) != 3
            or not all(isinstance(v, (int, float)) for v in bingkai)
            or bingkai[2] <= 0):
        raise ValueError("bingkai %s tidak valid: %r" % (nama, bingkai))
    return [float(v) for v in bingkai]


def bingkai_pada(beat, fraksi):
    """Bingkai kamera beat pada fraksi gerak 0..1.

    fraksi 0 = bingkai_dari persis, 1 = bingkai_ke persis. Beat tanpa
    bingkai_dari (diam) selalu bingkai_ke. bingkai_contoh TIDAK dipakai
    di sini: itu sampel sheet, bukan titik lintasan gerak.
    """
    k = beat["kamera"]
    ke = _cek_bingkai(k["bingkai_ke"], "bingkai_ke")
    if not k.get("bingkai_dari"):
        return ke
    dari = _cek_bingkai(k["bingkai_dari"], "bingkai_dari")
    u = _smootherstep(fraksi)
    if u <= 0.0:
        return dari
    if u >= 1.0:
        return ke
    return [dari[0] + (ke[0] - dari[0]) * u,
            dari[1] + (ke[1] - dari[1]) * u,
            math.exp(math.log(dari[2])
                     + (math.log(ke[2]) - math.log(dari[2])) * u)]


class Kamera:
    def __init__(self, bingkai):
        cx, cy, self.s = bingkai
        w, h = W / self.s, H / self.s
        self.x = min(max(cx - w / 2, 0), W - w)
        self.y = min(max(cy - h / 2, 0), H - h)
        self.kotak = (self.x, self.y, self.x + w, self.y + h)

    def layar(self, xy):
        return (xy[0] - self.x) * self.s, (xy[1] - self.y) * self.s

    def ambil(self, base):
        k = base.width / W
        return base.convert("RGB").resize(
            (W, H), Image.LANCZOS, tuple(v * k for v in self.kotak))


def titik(frame, xy, keadaan, r):
    if keadaan == "nyala":          # cahaya lembut di belakang api
        g = Image.new("L", frame.size, 0)
        ImageDraw.Draw(g).ellipse([xy[0] - 2 * r, xy[1] - 2 * r,
                                   xy[0] + 2 * r, xy[1] + 2 * r], fill=150)
        g = g.filter(ImageFilter.GaussianBlur(r * 0.55))
        frame.paste((255, 196, 70), (0, 0, *frame.size), g)
    api_world.tempel_pin(frame, xy, api_world.pin(keadaan, r))


def plakat(frame, xy, nama, r, bawah=False, ukuran=56, tepi=40):
    f = ImageFont.truetype(os.path.join(FONTS, "20261225-umum-typography-fonts-alegreyasc-bold.ttf"), ukuran)
    d = ImageDraw.Draw(frame)
    bb = d.textbbox((0, 0), nama, font=f)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    px, py = round(ukuran * 0.32), round(ukuran * 0.22)
    x = min(max(xy[0] - w / 2, tepi), frame.width - w - tepi)
    y = (xy[1] + r + 2.4 * py if bawah else xy[1] - r - h - 2.7 * py)
    d.rounded_rectangle([x - px, y - py, x + w + px, y + h + py], 10,
                        fill=KREM, outline=INK, width=3)
    d.text((x - bb[0], y - bb[1]), nama, font=f, fill=INK)


def keterangan(frame, xy, label):
    """Keterangan wash: bukan api, bukan panah. Alegreya miring."""
    f = ImageFont.truetype(os.path.join(FONTS, "20261225-umum-typography-fonts-alegreya-italic-vf.ttf"), 58)
    f.set_variation_by_axes([600])
    ImageDraw.Draw(frame).text(xy, label, font=f, fill=INK, anchor="mm",
                               stroke_width=5, stroke_fill=KREM)


def frame_beat_world(beat, status, api, base=None, fraksi=None):
    """beat + {id: keadaan} + {id: entri api-prolog} -> PIL 1920x1080.

    fraksi=None: frame diam lama (bingkai_contoh/bingkai_ke, api nyala
    di luar bingkai = galat). fraksi 0..1: frame gerak pada titik itu;
    label api yang belum masuk bingkai dilewati, bukan galat, karena
    kamera memang sedang berjalan menuju tempat itu.
    """
    k = beat["kamera"]
    kam = Kamera(bingkai_pada(beat, fraksi) if fraksi is not None
                 else k.get("bingkai_contoh") or k["bingkai_ke"])
    f = kam.ambil(base if base is not None else Image.open(BASE_ZOOM))
    pos = {i: kam.layar(api_world.posisi_ll(a["lonlat"][1], a["lonlat"][0]))
           for i, a in api.items()}
    semua = beat["api_nyala"] == "semua"
    for ket in beat.get("keterangan", []):
        keterangan(f, kam.layar(ket["xy"]), ket["label"])
    for keadaan in ("redup", "nyala"):
        for i, s in status.items():
            if s == keadaan:
                titik(f, pos[i], s, R_REDUP if s == "redup"
                      else R_SEMUA if semua else R_NYALA)
    for i in [] if semua else beat["api_nyala"]:
        if not (0 < pos[i][0] < W and 0 < pos[i][1] < H):
            if fraksi is not None:
                continue    # label masuk begitu apinya masuk bingkai
            raise ValueError("%s: api %s di luar bingkai" % (beat["id"], i))
        plakat(f, pos[i], api[i]["label_layar"], R_NYALA,
               bawah=bool(beat.get("label_bawah")))
    return f


def inset_wilayah(inset, status, api, base=None):
    """Inset data sheet fullscreen: potongan world, bukan seluruh dunia.

    inset = {pin, ukuran [w, h], bingkai [cx, cy, lebar world]}.
    """
    from mapstyle.frame_furniture import draw_inset_panel
    w, h = inset["ukuran"]
    cx, cy, lebar = inset["bingkai"]
    tinggi = lebar * h / w
    x0, y0 = cx - lebar / 2, cy - tinggi / 2
    base = base if base is not None else Image.open(DASAR_ZOOM)
    k = base.width / W
    peta = base.convert("RGB").crop(tuple(
        round(v * k) for v in (x0, y0, x0 + lebar, y0 + tinggi)))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_inset_panel(im, (0, 0, w, h), peta)
    muka = im.convert("RGB")
    for keadaan in ("redup", "nyala"):
        for i, s in status.items():
            if s != keadaan:
                continue
            x, y = api_world.posisi_ll(*reversed(api[i]["lonlat"]))
            p = ((x - x0) / lebar * w, (y - y0) / tinggi * h)
            if 20 < p[0] < w - 20 and 20 < p[1] < h - 20:
                titik(muka, p, s, 16 if s == "nyala" else 8)
                if s == "nyala":
                    plakat(muka, p, api[i]["label_layar"], 16, ukuran=44,
                           tepi=30)
    muka.putalpha(im.getchannel("A"))
    return muka
