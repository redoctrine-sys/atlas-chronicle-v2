#!/usr/bin/env python3
"""Tes mapstyle/animasi_wilayah.py (engine animasi code peta, Skipper
2026-12-24 23:04 "Kok skill doang? Script? Engine?").

Cepat, tanpa DEM/aset episode: base polos, mask sintetis.
Yang dijaga: fraksi 0 = keadaan awal persis, fraksi 1 = akhir persis,
belah garis tumbuh sebelum label boleh, wash menyebar dari asal,
arsir tumbuh dari sisi pengklaim, dim hanya di luar fokus, chase
satu putaran, easing/fraksi kata.
Pakai: python tools/test_animasi_wilayah.py"""
import os
import sys

import numpy as np
from PIL import Image

_SKILL = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      '..', '..', '..')
for _d in ('05-video-creator/effects',):
    sys.path.insert(0, os.path.join(_SKILL, _d, 'creator', 'scripts'))
import animasi_wilayah as AW  # noqa: E402

W, H = 960, 540
BASE = Image.new('RGB', (W, H), (240, 225, 190))
GAGAL = []


def cek(nama, kond, info=''):
    print(('OK   ' if kond else 'GAGAL ') + nama +
          ('' if kond else '  ' + str(info)))
    if not kond:
        GAGAL.append(nama)


def beda(a, b):
    return int(np.abs(np.asarray(a).astype(int) -
                      np.asarray(b).astype(int)).sum())


# mask sintetis: wilayah kiri (A) dan kanan (B) berbagi garis x=480
POLI_A = [[[(200, 100), (480, 100), (480, 440), (200, 440)]]]
POLI_B = [[[(480, 100), (760, 100), (760, 440), (480, 440)]]]
MA = AW.mask_poligon((W, H), POLI_A)
MB = AW.mask_poligon((W, H), POLI_B)
GARIS = [(480, 100), (480, 440)]
UTUH, WA, WB = (190, 90, 70), (70, 140, 150), (190, 90, 70)

# --- easing + fraksi kata
cek('easing ujung persis',
    AW.ease_out(0) == 0 and AW.ease_out(1) == 1 and
    AW.ease_in(0) == 0 and AW.ease_in(1) == 1 and
    AW.ease_in_out(0.5) == 0.5)
cek('fraksi_pada di luar rentang 0/1',
    AW.fraksi_pada(0.5, 1.0, 3.0) == 0.0 and
    AW.fraksi_pada(9.0, 1.0, 3.0) == 1.0 and
    0.0 < AW.fraksi_pada(2.0, 1.0, 3.0) < 1.0)
try:
    AW.fraksi_pada(1.0, 2.0, 2.0)
    cek('fraksi_pada rentang kosong ditolak', False)
except ValueError:
    cek('fraksi_pada rentang kosong ditolak', True)

# --- mask + alpha wash opsi C §1M
a = AW.alpha_wash(MA)
cek('alpha wash 0 di luar mask', a[10, 10] == 0.0)
cek('alpha wash tint rata 0,20 opsi C (bukan peak/fill lama)',
    abs(float(a[270, 202]) - 0.20) < 0.02 and abs(float(a[270, 340]) - 0.20) < 0.02,
    (float(a[270, 202]), float(a[270, 340])))

# --- belah
f0 = AW.belah_wilayah(BASE, MA, MB, GARIS, 0.0, UTUH, WA, WB)
f_tengah = AW.belah_wilayah(BASE, MA, MB, GARIS, 0.2, UTUH, WA, WB)
f1 = AW.belah_wilayah(BASE, MA, MB, GARIS, 1.0, UTUH, WA, WB)
cek('belah fraksi 0 satu warna utuh dua sisi',
    f0.getpixel((340, 270)) == f0.getpixel((620, 270)),
    (f0.getpixel((340, 270)), f0.getpixel((620, 270))))
cek('belah fraksi 0 tanpa garis celah',
    f0.getpixel((480, 270)) != AW.PARCHMENT)
cek('belah tengah garis tumbuh (beda dari awal, belum akhir)',
    beda(f_tengah, f0) > 0 and beda(f_tengah, f1) > 0)
cek('belah akhir dua warna berbeda',
    f1.getpixel((340, 270)) != f1.getpixel((620, 270)),
    (f1.getpixel((340, 270)), f1.getpixel((620, 270))))
cek('belah akhir celah parchment di garis',
    f1.getpixel((472, 270)) == AW.PARCHMENT, f1.getpixel((472, 270)))
cek('label hanya sesudah belah selesai',
    not AW.fase_belah(0.99)['label_boleh'] and
    AW.fase_belah(1.0)['label_boleh'] and
    AW.fase_belah(0.0)['garis'] == 0.0)
cek('belah murni seek (ulang = sama)',
    beda(AW.belah_wilayah(BASE, MA, MB, GARIS, 0.5, UTUH, WA, WB),
         AW.belah_wilayah(BASE, MA, MB, GARIS, 0.5, UTUH, WA, WB)) == 0)
g1 = AW.gabung_wilayah(BASE, MA, MB, GARIS, 1.0,
                       warna_utuh=UTUH, warna_a=WA, warna_b=WB)
cek('gabung akhir = belah awal', beda(g1, f0) == 0)

# --- wash menyebar dari asal
w0 = AW.wash_menyebar(BASE, MA, (220, 270), 0.0, WA)
w_kecil = AW.wash_menyebar(BASE, MA, (220, 270), 0.25, WA)
w1 = AW.wash_menyebar(BASE, MA, (220, 270), 1.0, WA)
cek('wash menyebar fraksi 0 = base persis', beda(w0, BASE) == 0)
cek('wash menyebar dekat asal dulu, jauh belakangan',
    w_kecil.getpixel((240, 270)) != BASE.getpixel((240, 270)) and
    w_kecil.getpixel((460, 270)) == BASE.getpixel((460, 270)))
cek('wash menyebar akhir penuh, luar mask bersih',
    w1.getpixel((460, 270)) != BASE.getpixel((460, 270)) and
    w1.getpixel((620, 270)) == BASE.getpixel((620, 270)))

# --- arsir tumbuh dari sisi pengklaim
s0 = AW.arsir_tumbuh(BASE, MA, (200, 270), 0.0, AW.MERAH)
s_kecil = AW.arsir_tumbuh(BASE, MA, (200, 270), 0.3, AW.MERAH)
s1 = AW.arsir_tumbuh(BASE, MA, (200, 270), 1.0, AW.MERAH)
cek('arsir fraksi 0 = base persis', beda(s0, BASE) == 0)
cek('arsir tumbuh dari asal, belum sampai jauh',
    beda(s_kecil, BASE) > 0 and
    s_kecil.getpixel((470, 270)) == BASE.getpixel((470, 270)))
cek('arsir akhir ada pola, luar mask bersih',
    beda(s1, BASE) > beda(s_kecil, BASE) and
    s1.getpixel((620, 270)) == BASE.getpixel((620, 270)))

# --- dim hanya di luar fokus
berwarna = Image.new('RGB', (W, H), (180, 60, 40))
d0 = AW.dim_wilayah(berwarna, MA, 0.0)
d1 = AW.dim_wilayah(berwarna, MA, 1.0)
cek('dim fraksi 0 = base persis', beda(d0, berwarna) == 0)
cek('dim fokus tetap pekat, luar redup',
    d1.getpixel((340, 270)) == (180, 60, 40) and
    d1.getpixel((900, 270)) != (180, 60, 40) and
    d1.getpixel((900, 270))[0] - d1.getpixel((900, 270))[2] < 140)

# --- border chase satu putaran
RING = [(200, 100), (760, 100), (760, 440), (200, 440), (200, 100)]
c0 = AW.border_chase(BASE, RING, 0.0)
c_tengah = AW.border_chase(BASE, RING, 0.5)
c1 = AW.border_chase(BASE, RING, 1.0)
cek('chase fraksi 0 = base persis', beda(c0, BASE) == 0)
cek('chase tengah sebagian, akhir border penuh',
    0 < beda(c_tengah, BASE) < beda(c1, BASE) and
    c1.getpixel((480, 100)) == AW.MERAH)
# regresi P1-8: jejak terlewati digambar, frame terakhir tidak melompat
luas = [beda(AW.border_chase(BASE, RING, f), BASE)
        for f in (0.25, 0.5, 0.75, 0.99, 1.0)]
cek('chase luas naik monoton, lompatan akhir kecil',
    all(a <= b for a, b in zip(luas, luas[1:]))
    and luas[-1] - luas[-2] < 0.05 * luas[-1])

# --- garis tumbuh menurut panjang busur
cek('garis_tumbuh setengah panjang',
    AW.garis_tumbuh([(0, 0), (100, 0), (100, 100)], 0.5)[-1] == (100.0, 0.0))
cek('garis_tumbuh fraksi 0 kosong, 1 utuh',
    AW.garis_tumbuh(GARIS, 0.0) == [] and
    AW.garis_tumbuh(GARIS, 1.0) == GARIS)

print()
if GAGAL:
    print('GAGAL %d: %s' % (len(GAGAL), ', '.join(GAGAL)))
    sys.exit(1)
print('SEMUA LULUS')
