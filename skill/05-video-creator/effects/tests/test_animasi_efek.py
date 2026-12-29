#!/usr/bin/env python3
"""Tes mapstyle/animasi_efek.py (sisa katalog animasi code peta,
Skipper 2026-12-24 23:14 "Kenapa ga sekalian?").

Cepat, tanpa DEM/aset episode: base polos, data sintetis.
Yang dijaga: border morph resample + ujung persis, rute draw-on /
panah lengkung / jejak memudar dari kosong ke penuh, kamera drift +
momentum handoff ujung persis dan arah tidak berbalik, pin spring
overshoot lalu diam, label stagger berurutan, leader line sebelum
kartu, api disebut berdenyut lain redup, data sheet wadah kosong /
highlight satu frasa / counter / waterfall.
Pakai: python tools/test_animasi_efek.py"""
import math
import os
import sys

import numpy as np
from PIL import Image

_SKILL = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      '..', '..', '..')
for _d in ('05-video-creator/effects',):
    sys.path.insert(0, os.path.join(_SKILL, _d, 'creator', 'scripts'))
import animasi_efek as AE  # noqa: E402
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


# --- border morph
RING_A = [(200, 120), (520, 120), (520, 420), (200, 420)]
RING_B = [(300, 80), (760, 160), (700, 460), (260, 380), (180, 240)]
rs = AE.resample_ring(RING_A, 64)
cek('resample jumlah titik sama', len(rs) == 64 and len(AE.resample_ring(RING_B, 64)) == 64)
cek('resample titik pertama dipertahankan',
    abs(rs[0][0] - 200) < 1e-6 and abs(rs[0][1] - 120) < 1e-6, rs[0])
m0 = AE.morph_ring(RING_A, RING_B, 0.0, n=64)
m1 = AE.morph_ring(RING_A, RING_B, 1.0, n=64)
cek('morph fraksi 0 = ring A resample', m0 == rs)
cek('morph fraksi 1 titik-titik ring B (sejajar putaran)',
    set((round(x, 3), round(y, 3)) for x, y in m1) ==
    set((round(x, 3), round(y, 3)) for x, y in AE.resample_ring(RING_B, 64)))
mt = AE.morph_ring(RING_A, RING_B, 0.5, n=64)
cek('morph tengah di antara A dan B',
    all(min(a[0], b[0]) - 1e-6 <= t[0] <= max(a[0], b[0]) + 1e-6
        for a, b, t in zip(m0, m1, mt)))
cek('morph murni seek (ulang = sama)',
    AE.morph_ring(RING_A, RING_B, 0.37, n=64) ==
    AE.morph_ring(RING_A, RING_B, 0.37, n=64))
bm0 = AE.border_morph(BASE, RING_A, RING_B, 0.0)
bm1 = AE.border_morph(BASE, RING_A, RING_B, 1.0)
cek('border_morph awal/akhir beda, isi wilayah terwarnai',
    beda(bm0, bm1) > 0 and bm0.getpixel((360, 270)) != BASE.getpixel((360, 270)))
try:
    AE.resample_ring([(0, 0), (1, 1)], 8)
    cek('ring <3 titik ditolak', False)
except ValueError:
    cek('ring <3 titik ditolak', True)

# --- rute draw-on
RUTE = [(120, 440), (360, 300), (620, 330), (840, 140)]
r0 = AE.rute_draw_on(BASE, RUTE, 0.0)
r_kecil = AE.rute_draw_on(BASE, RUTE, 0.25)
r1 = AE.rute_draw_on(BASE, RUTE, 1.0)
cek('rute draw-on fraksi 0 = base persis', beda(r0, BASE) == 0)
cek('rute tumbuh bertahap, belum sampai tujuan',
    0 < beda(r_kecil, BASE) < beda(r1, BASE) and
    r_kecil.getpixel((840, 140)) == BASE.getpixel((840, 140)))
cek('rute akhir sampai tujuan berkepala panah',
    r1.getpixel((830, 148)) != BASE.getpixel((830, 148)))

# --- panah lengkung Bezier
cek('bezier ujung persis',
    AE.titik_bezier((0, 0), (50, 100), (100, 0), 0.0) == (0.0, 0.0) and
    AE.titik_bezier((0, 0), (50, 100), (100, 0), 1.0) == (100.0, 0.0))
p0 = AE.panah_lengkung(BASE, (140, 430), (480, 60), (820, 430), 0.0)
p_tengah = AE.panah_lengkung(BASE, (140, 430), (480, 60), (820, 430), 0.5)
p1 = AE.panah_lengkung(BASE, (140, 430), (480, 60), (820, 430), 1.0)
cek('panah lengkung fraksi 0 = base persis', beda(p0, BASE) == 0)
cek('panah lengkung tengah tanpa kepala di tujuan, akhir berkepala',
    p_tengah.getpixel((820, 430)) == BASE.getpixel((820, 430)) and
    beda(p1, p_tengah) > 0 and
    p1.getpixel((812, 422)) != BASE.getpixel((812, 422)))

# --- jejak memudar
j0 = AE.jejak_memudar(BASE, [(100, 270), (860, 270)], 0.0)
j1 = AE.jejak_memudar(BASE, [(100, 270), (860, 270)], 0.8)
cek('jejak fraksi 0 = base persis', beda(j0, BASE) == 0)
ekor = j1.getpixel((130, 270))
ujung = j1.getpixel((700, 270))
cek('jejak ekor lebih memudar dari ujung aktif',
    abs(ekor[0] - BASE.getpixel((130, 270))[0]) <
    abs(ujung[0] - BASE.getpixel((700, 270))[0]), (ekor, ujung))
cek('jejak belum menggambar di depan fraksi',
    j1.getpixel((850, 270)) == BASE.getpixel((850, 270)))

# --- kamera drift + momentum handoff
B = [960.0, 540.0, 2.0]
cek('drift fraksi 0 = bingkai persis', AE.bingkai_drift(B, 0.0) == B)
d1 = AE.bingkai_drift(B, 1.0)
cek('drift akhir zoom 1,07 + geser diagonal',
    abs(d1[2] - 2.14) < 1e-9 and d1[0] == 984.0 and d1[1] == 554.0, d1)
cek('drift pelan monoton skala',
    B[2] < AE.bingkai_drift(B, 0.5)[2] < d1[2])
arah = AE.arah_momentum([400, 540, 1.5], [900, 540, 2.0])
cek('arah momentum ke timur', arah == (1.0, 0.0), arah)
cek('arah momentum diam = nol',
    AE.arah_momentum(B, B) == (0.0, 0.0))
h0 = AE.momentum_handoff([960, 540, 2.0], arah, 0.0)
h1 = AE.momentum_handoff([960, 540, 2.0], arah, 1.0)
cek('handoff mulai di belakang tujuan, akhir persis tujuan',
    h0 == [900.0, 540.0, 2.0] and h1 == [960.0, 540.0, 2.0], (h0, h1))
cek('handoff bergerak searah momentum (tidak berbalik)',
    h0[0] < AE.momentum_handoff([960, 540, 2.0], arah, 0.5)[0] < h1[0])
cek('handoff arah nol diam di tujuan',
    AE.momentum_handoff(B, (0.0, 0.0), 0.3) == B)
besar = Image.new('RGB', (1920, 1080), (200, 180, 140))
cek('potong_bingkai ukuran keluar persis',
    AE.potong_bingkai(besar, [960, 540, 2.0], (960, 540)).size == (960, 540))
try:
    AE.bingkai_drift([0, 0, 0], 0.5)
    cek('bingkai skala nol ditolak', False)
except ValueError:
    cek('bingkai skala nol ditolak', True)

# --- pin spring
cek('skala pin 0 -> overshoot -> 1 persis',
    AE.skala_pin(0.0) == 0.0 and AE.skala_pin(1.0) == 1.0 and
    max(AE.skala_pin(f / 100.0) for f in range(101)) > 1.0)
pin0 = AE.pin_spring(BASE, (480, 360), 0.0)
pin1 = AE.pin_spring(BASE, (480, 360), 1.0)
cek('pin fraksi 0 = base persis', beda(pin0, BASE) == 0)
cek('pin akhir ujung di lokasi, badan di atasnya',
    pin1.getpixel((480, 356)) != BASE.getpixel((480, 356)) and
    pin1.getpixel((480, 330)) != BASE.getpixel((480, 330)))

# --- label stagger
LABEL = [((220, 160), 'BAGHDAD'), ((480, 160), 'TIBILISI'),
         ((740, 160), 'KONYA')]
l0 = AE.label_stagger(BASE, LABEL, 0.0)
l_awal = AE.label_stagger(BASE, LABEL, 0.15)
l1 = AE.label_stagger(BASE, LABEL, 1.0)
cek('label stagger fraksi 0 = base persis', beda(l0, BASE) == 0)
cek('label muncul bergiliran (awal belum semua, akhir semua)',
    0 < beda(l_awal, BASE) < beda(l1, BASE))

# --- leader line tumbuh
cek('fase leader garis dulu kartu sesudahnya',
    AE.fase_leader(0.5)['garis'] > 0 and
    AE.fase_leader(0.5)['kartu_alpha'] == 0.0 and
    AE.fase_leader(1.0)['kartu_alpha'] == 1.0)
ld0 = AE.leader_line_tumbuh(BASE, (180, 140), (760, 400), 0.0)
ld_tengah = AE.leader_line_tumbuh(BASE, (180, 140), (760, 400), 0.35)
ld1 = AE.leader_line_tumbuh(BASE, (180, 140), (760, 400), 1.0)
cek('leader fraksi 0 = base persis', beda(ld0, BASE) == 0)
cek('leader tumbuh menuju node, akhir sampai node',
    0 < beda(ld_tengah, BASE) < beda(ld1, BASE) and
    ld1.getpixel((760, 400)) != BASE.getpixel((760, 400)))

# --- api berdenyut
cek('api disebut berdenyut, lain redup diam',
    AE.radius_api(0.0, True) != AE.radius_api(0.4, True) and
    AE.radius_api(0.0, False) == AE.radius_api(9.0, False) == 10.0)
# Api dihapus semua, termasuk Baghdad [LOCKED Skipper 2026-12-27]:
# yang diuji sekarang penolakannya, disebut atau tidak.
for disebut in (True, False):
    try:
        AE.api_berdenyut(BASE, (480, 270), 0.4, disebut=disebut,
                         label='BAGHDAD')
        tolak = ''
    except ValueError as e:
        tolak = str(e)
    cek('api ditolak (disebut=%s)' % disebut, 'dihapus semua' in tolak)

# --- data sheet: wadah, highlight, counter, waterfall
cek('wadah kosong fraksi 0, penuh fraksi 1',
    AE.alpha_wadah(4, 0.0) == [0.0] * 4 and
    AE.alpha_wadah(4, 1.0) == [1.0] * 4)
cek('wadah terisi bergiliran dari atas',
    AE.alpha_wadah(4, 0.3)[0] > AE.alpha_wadah(4, 0.3)[3])
for f in (0.0, 0.25, 0.5, 0.9, 1.0):
    assert abs(sum(AE.bobot_sorot(5, f)) - 1.0) < 1e-9
cek('highlight satu frasa (bobot jumlah 1, berpindah)',
    AE.bobot_sorot(5, 0.0)[0] == 1.0 and
    AE.bobot_sorot(5, 1.0)[4] == 1.0 and
    max(AE.bobot_sorot(5, 0.5)) >= 0.5)
cek('counter naik monoton, akhir persis',
    AE.nilai_counter(1258, 0.0) == 0.0 and
    0 < AE.nilai_counter(1258, 0.5) < 1258 and
    AE.nilai_counter(1258, 1.0) == 1258.0)
air = AE.keadaan_waterfall(4, 0.3)
cek('waterfall baris atas masuk dulu',
    air[0][0] > air[3][0] and air[0][1] < air[3][1])
ds0 = AE.gambar_data_sheet((960, 540), 'A new tax in Georgia',
                           ['grain', 'wine', 'rice', 'one arrow'], 0.0,
                           counter=1258, label_counter='year')
ds1 = AE.gambar_data_sheet((960, 540), 'A new tax in Georgia',
                           ['grain', 'wine', 'rice', 'one arrow'], 1.0,
                           counter=1258, label_counter='year')
cek('data sheet wadah tampil sebelum isi, akhir terisi beda',
    beda(ds0, ds1) > 0 and ds0.size == (960, 540))
cek('data sheet murni seek (ulang = sama)',
    beda(AE.gambar_data_sheet((960, 540), 'X', ['a', 'b'], 0.5),
         AE.gambar_data_sheet((960, 540), 'X', ['a', 'b'], 0.5)) == 0)

print()
if GAGAL:
    print('GAGAL %d: %s' % (len(GAGAL), ', '.join(GAGAL)))
    sys.exit(1)
print('SEMUA LULUS')
