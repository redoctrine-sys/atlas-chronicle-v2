#!/usr/bin/env python3
"""Frame world ber-kamera untuk beat prolog (ATURAN UJI PROLOG).

bingkai = [cx, cy, skala] di koordinat world 1920x1080. Base wajib
render-sumber yang diserahkan pemanggil (base lama yang dihapus
tidak dicrop); jendela sumber <1920px = crop-zoom upscale ditolak.
Label dan keterangan digambar
SESUDAH potong supaya ukurannya sama di semua tingkat zoom.
Api TIDAK digambar di jalur ini: api dihapus semua termasuk
Baghdad [LOCKED Skipper 2026-12-27]; beat/status yang menyebut
api nyala/redup ditolak ValueError (review Opus ulang P0-2).
Penanda event = wash/non-wash area event + city-pin/label.

Tanpa fraksi: frame diam = keadaan akhir gerak (bingkai_contoh menang
bila diambil di tengah gerak, perilaku sheet lama). Dengan fraksi
0..1: bingkai diinterpolasi bingkai_dari -> bingkai_ke (pusat linear,
skala logaritmik, waktu smootherstep) supaya render klip nanti bisa
menyampel gerak kamera per beat; durasi gerak dari data beat
(durasi_usulan_detik, usulan uji belum kunci) dibaca frame_beat.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.append(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
    '..', '..', '..', 'scene', 'creator', 'scripts')))  # rumah paket mapstyle

try:
    import api_world  # warisan; base lama tidak lagi dipakai
except (ImportError, OSError):  # data warisan tidak ada di repo
    api_world = None

W, H = 1920, 1080
# Base lama world-1258-polos-3840/dasar-3840 DIHAPUS: tidak ada
# default path; pemanggil wajib menyerahkan base render-sumber
# palet v4. Konstanta lama dipertahankan sebagai None penanda.
BASE_ZOOM = None
DASAR_ZOOM = None
FONTS = os.environ.get(
    "ATLAS_FONTS",
    os.path.abspath(os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
        "03-raw-asset", "typography", "result", "font", "alegreya")))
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
        if base is None:
            raise ValueError("base render-sumber wajib diserahkan; "
                             "base lama tidak dicrop-zoom")
        k = base.width / W
        lebar_sumber = (self.kotak[2] - self.kotak[0]) * k
        if lebar_sumber < W:
            raise ValueError(
                "jendela sumber %.0fpx < %dpx: crop-zoom upscale "
                "dilarang, render ulang dari sumber pada frame_km "
                "ini (zoom kontinu)" % (lebar_sumber, W))
        return base.convert("RGB").resize(
            (W, H), Image.LANCZOS, tuple(v * k for v in self.kotak))


def _tolak_api(beat, status):
    """ValueError bila beat/status menyebut api nyala/redup."""
    nyala = (beat or {}).get("api_nyala")
    api = (beat or {}).get("api") if isinstance(
        (beat or {}).get("api"), dict) else {}
    if nyala or api.get("nyala"):
        raise ValueError(
            "%s: api_nyala %r ditolak: api dihapus semua termasuk "
            "Baghdad [LOCKED Skipper 2026-12-27]"
            % ((beat or {}).get("id", "?"), nyala or api.get("nyala")))
    hidup = {i: v for i, v in (status or {}).items()
             if v in ("nyala", "redup")}
    if hidup:
        raise ValueError(
            "status api %r ditolak: api dihapus semua termasuk "
            "Baghdad [LOCKED Skipper 2026-12-27]" % (hidup,))


def titik(frame, xy, keadaan, r):
    """Ditolak: titik keadaan api adalah api (dihapus 2026-12-27)."""
    raise ValueError(
        "titik api %r ditolak: api dihapus semua termasuk Baghdad "
        "[LOCKED Skipper 2026-12-27]" % (keadaan,))


def plakat(frame, xy, nama, r, bawah=False, ukuran=56, tepi=40):
    f = ImageFont.truetype(os.path.join(FONTS, "AlegreyaSC-Bold.ttf"), ukuran)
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
    f = ImageFont.truetype(os.path.join(FONTS, "Alegreya-Italic-VF.ttf"), 58)
    f.set_variation_by_axes([600])
    ImageDraw.Draw(frame).text(xy, label, font=f, fill=INK, anchor="mm",
                               stroke_width=5, stroke_fill=KREM)


def frame_beat_world(beat, status, api, base=None, fraksi=None):
    """beat + {id: keadaan} + {id: entri api-prolog} -> PIL 1920x1080.

    fraksi=None: frame diam (bingkai_contoh/bingkai_ke). fraksi
    0..1: frame gerak pada titik itu. status/api warisan jalur
    api lama: wajib kosong/mati, selain itu ValueError — api
    tidak digambar lagi di jalur kamera.
    """
    _tolak_api(beat, status)
    k = beat["kamera"]
    kam = Kamera(bingkai_pada(beat, fraksi) if fraksi is not None
                 else k.get("bingkai_contoh") or k["bingkai_ke"])
    if base is None:
        raise ValueError("frame_beat_world: base render-sumber wajib "
                         "diserahkan; base lama tidak dicrop-zoom")
    f = kam.ambil(base)
    for ket in beat.get("keterangan", []):
        keterangan(f, kam.layar(ket["xy"]), ket["label"])
    return f


def inset_wilayah(inset, status, api, base=None):
    """Inset data sheet fullscreen: potongan world, bukan seluruh dunia.

    inset = {pin, ukuran [w, h], bingkai [cx, cy, lebar world]}.
    Status api nyala/redup ditolak: api dihapus semua
    [LOCKED Skipper 2026-12-27], inset tidak menggambar api.
    """
    _tolak_api(None, status)
    from mapstyle.frame_furniture import draw_inset_panel
    w, h = inset["ukuran"]
    cx, cy, lebar = inset["bingkai"]
    tinggi = lebar * h / w
    x0, y0 = cx - lebar / 2, cy - tinggi / 2
    if base is None:
        raise ValueError("inset_wilayah: base render-sumber wajib "
                         "diserahkan; base lama tidak dicrop-zoom")
    k = base.width / W
    if lebar * k < w:
        raise ValueError(
            "inset: jendela sumber %.0fpx < %dpx: crop-zoom upscale "
            "dilarang, render ulang dari sumber" % (lebar * k, w))
    peta = base.convert("RGB").crop(tuple(
        round(v * k) for v in (x0, y0, x0 + lebar, y0 + tinggi)))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw_inset_panel(im, (0, 0, w, h), peta)
    muka = im.convert("RGB")
    muka.putalpha(im.getchannel("A"))
    return muka
