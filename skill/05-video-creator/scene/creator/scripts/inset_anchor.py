#!/usr/bin/env python3
"""Inset anchor 272x154 (L7): world polos + satu titik kota netral
+ satu nama, tanpa legend, untuk ditempel di still/data sheet.
Titiknya penanda kota, BUKAN api: api dihapus semua termasuk
Baghdad [LOCKED Skipper 2026-12-27]; keadaan api yang diminta
pemanggil ditolak ValueError (review Opus ulang P0-2).
Panel = draw_inset_panel
(plakat + border yang sama dengan inset ep2); ep2_frame.py tidak dipakai
dan tidak diubah.

    im = inset_anchor(lat, lon, "Tunis")   # RGBA 272x154
    tempel_inset(still, im)                # kanan atas (1560, 80)

Butuh render_peta_dunia_1258.py --polos (dasar tanpa border/judul).
"""
import sys

from PIL import Image, ImageDraw

import api_world
from api_world import world

if world.ENGINE_BLOCK not in sys.path:
    sys.path.insert(0, world.ENGINE_BLOCK)
from mapstyle.frame_furniture import draw_inset_panel, furniture_font  # noqa: E402

W, H = 272, 154
XY_FRAME = (1560, 80)           # posisi inset ep2 di frame 1920x1080
PAD = 7                         # tepi peta di dalam panel
R_INSET = 6
INK, HALO = (62, 44, 28), (244, 236, 216)


def inset_anchor(lat, lon, nama, base=None, keadaan=None):
    """Gambar RGBA 272x154. base = world polos 1920x1080 tanpa border.

    keadaan warisan jalur api lama: hanya None/"kota" yang sah;
    "nyala"/"redup"/api ditolak, tidak digambar.
    """
    if keadaan not in (None, "kota"):
        raise ValueError(
            "inset keadaan %r ditolak: api dihapus semua termasuk "
            "Baghdad [LOCKED Skipper 2026-12-27]" % (keadaan,))
    if base is None:
        base = Image.open(world.OUT_POLOS_DASAR)
    assert base.size == (1920, 1080), base.size
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw_inset_panel(im, (0, 0, W, H), base)
    mw, mh = W - 2 * PAD, H - 2 * PAD
    px, py = api_world.posisi_ll(lat, lon)
    x, y = PAD + px / 1920 * mw, PAD + py / 1080 * mh
    # Titik kota netral (krem + outline tinta + inti merah kecil),
    # bukan pin api nyala.
    d0 = ImageDraw.Draw(im)
    d0.ellipse([x - R_INSET, y - R_INSET, x + R_INSET, y + R_INSET],
               fill=HALO, outline=INK, width=2)
    d0.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(179, 38, 30))
    d = ImageDraw.Draw(im)
    ukuran = 16
    font = furniture_font(ukuran, weight="Bold")
    jarak = R_INSET + 4
    lebar = d.textlength(nama, font=font)
    while lebar > mw / 2 - jarak and ukuran > 11:
        ukuran -= 1
        font = furniture_font(ukuran, weight="Bold")
        lebar = d.textlength(nama, font=font)
    kanan = x + jarak + lebar <= W - PAD - 3
    tx = x + jarak if kanan else x - jarak
    ty = min(max(y, PAD + ukuran), H - PAD - ukuran)
    d.text((tx, ty), nama, font=font, fill=INK, anchor="lm" if kanan else "rm",
           stroke_width=3, stroke_fill=HALO)
    return im


def tempel_inset(frame, inset, xy=XY_FRAME):
    frame.paste(inset, xy, inset)
    return frame
