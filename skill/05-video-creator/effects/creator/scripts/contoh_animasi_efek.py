#!/usr/bin/env python3
"""Contoh engine sisa katalog animasi code peta (Skipper 2026-12-24
23:14 "Kenapa ga sekalian?").

Memakai mapstyle/animasi_efek.py (bukan logika sekali pakai) di base
georgia-zoom-wash produksi ep2 yang sama dengan contoh_belah_b21_02:
border morph, rute draw-on, panah lengkung, jejak memudar, kamera
base drift + momentum handoff, pin spring, label stagger, leader
line tumbuh, api berdenyut, data sheet wadah/highlight/counter/
waterfall. Semua fraksi seek murni; frame diam berurutan bukti
engine, BUKAN render video (tahan render Skipper tetap berlaku).
Poligon/rute contoh schematic [BELUM VERIFIED], bukan klaim sejarah.

Pakai: python3 tools/contoh_animasi_efek.py
Output: tiga contact sheet di your_files (panel 960 px, 2 kolom,
lolos syarat panel >=480 px gerbang QC sheet).
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mapstyle import animasi_efek as AE  # noqa: E402
from mapstyle import animasi_wilayah as AW  # noqa: E402

HOME = Path.home()
PROD = HOME / 'workspace/produksi-1258/assets-ep2-20261223/blok17-21-v26'
sys.path.insert(0, str(PROD))
from render import Proj, F, chip_merah, W, H, INK, MERAH  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402
from contoh_belah_b21_02 import poligon, ke_px, sheet  # noqa: E402

OUT1 = HOME / 'workspace/your_files/contact-sheet-animasi-efek-rute-morph-20261224.png'
OUT2 = HOME / 'workspace/your_files/contact-sheet-animasi-efek-kamera-label-20261224.png'
OUT3 = HOME / 'workspace/your_files/contact-sheet-animasi-efek-data-sheet-20261224.png'
TEAL = (70, 140, 150)


def chip(im, teks='c. 1258 · contoh engine'):
    d = ImageDraw.Draw(im)
    chip_merah(d, 40, 40, teks)
    return im


def main():
    P = Proj('georgia-zoom-wash', [43.5, 42], 1.05)
    base = P.base()
    polys = poligon()
    ring_east = ke_px(P, polys['Georgia East'])[0][0]
    # snapshot B contoh: ring East diperluas dari centroid (schematic)
    cx = sum(p[0] for p in ring_east) / len(ring_east)
    cy = sum(p[1] for p in ring_east) / len(ring_east)
    ring_b = [(cx + (x - cx) * 1.16, cy + (y - cy) * 0.88)
              for x, y in ring_east]
    rute = [P(c) for c in ([41.7, 41.65], [43.4, 41.7], [44.8, 41.7],
                           [45.7, 41.05], [46.15, 40.75])]

    frames1 = []
    for fr in (0.0, 0.5, 1.0):
        frames1.append(('border morph fraksi %.1f (schematic)' % fr,
                        chip(AE.border_morph(base, ring_east, ring_b, fr,
                                             warna=(190, 90, 70), alpha_isi=0.16))))
    for fr in (0.3, 0.7, 1.0):
        frames1.append(('rute draw-on fraksi %.1f' % fr,
                        chip(AE.rute_draw_on(base, rute, fr, lebar=11,
                                             ukuran_kepala=52))))
    frames1.append(('panah lengkung fraksi 0.6 (kepala belum muncul)',
                    chip(AE.panah_lengkung(base, rute[0], P([44.3, 43.6]),
                                           rute[-1], 0.6, lebar=11,
                                           ukuran_kepala=58))))
    frames1.append(('panah lengkung fraksi 1.0 + jejak memudar 0.8',
                    chip(AE.jejak_memudar(
                        AE.panah_lengkung(base, rute[0], P([44.3, 43.6]),
                                          rute[-1], 1.0, lebar=11,
                                          ukuran_kepala=58),
                        rute, 0.8, warna=TEAL, lebar=11))))
    sheet(frames1, 'Animasi efek engine — border morph + rute',
          'Base georgia-zoom-wash terkunci · poligon/rute schematic '
          '[BELUM VERIFIED] · frame diam, bukan render video',
          OUT1, kolom=2)

    # kamera: bingkai [cx, cy, skala] koordinat base 1920x1080
    bingkai = [W * 0.52, H * 0.5, 1.6]
    frames2 = []
    for fr in (0.0, 1.0):
        im = AE.potong_bingkai(base, AE.bingkai_drift(
            bingkai, fr, geser=(90.0, 52.0)), (W, H))
        frames2.append(('kamera base drift fraksi %.1f (zoom 1,07)' % fr,
                        chip(im)))
    arah = AE.arah_momentum([W * 0.3, H * 0.5, 1.6], bingkai)
    for fr in (0.0, 1.0):
        im = AE.potong_bingkai(base, AE.momentum_handoff(
            bingkai, arah, fr, jarak=260.0), (W, H))
        frames2.append(('momentum handoff fraksi %.1f (arah sama)' % fr,
                        chip(im)))
    label = [(P([44.8, 42.5]), 'TBILISI'), (P([41.55, 42.05]), 'BATUMI'),
             (P([46.3, 42.35]), 'GEORGIA EAST')]
    for fr in (0.35, 1.0):
        im = AE.label_stagger(base, label, fr, ukuran=58)
        im = AE.pin_spring(im, P([44.8, 41.7]), fr, r=36, jatuh=220)
        im = AE.leader_line_tumbuh(im, P([41.2, 43.1]), P([44.8, 41.7]),
                                   fr, lebar=7)
        kartu_a = AE.fase_leader(fr)['kartu_alpha']
        if kartu_a > 0:
            ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            kx, ky = P([41.2, 43.1])
            od.rectangle([kx - 30, ky + 34, kx + 390, ky + 146],
                         fill=(246, 236, 212, int(255 * kartu_a)),
                         outline=MERAH + (int(255 * kartu_a),), width=5)
            od.text((kx, ky + 56), 'TBILISI', font=F(58, 'sc'),
                    fill=INK + (int(255 * kartu_a),))
            im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
        im = AE.api_berdenyut(im, P([46.6, 41.2]), 0.4, disebut=True,
                              label='fire', ukuran_label=52)
        im = AE.api_berdenyut(im, P([42.6, 40.6]), 0.4, disebut=False)
        frames2.append(('pin spring + label stagger + leader + api '
                        'fraksi %.2f' % fr, chip(im)))
    sheet(frames2, 'Animasi efek engine — kamera + label/pin',
          'Drift/handoff di bingkai kamera_world · pin overshoot, '
          'label bergiliran, leader sebelum kartu, api disebut '
          'berdenyut lain redup', OUT2, kolom=2)

    frames3 = []
    for fr in (0.0, 0.4, 0.75, 1.0):
        im = AE.gambar_data_sheet(
            (W, H), 'A new tax in Georgia',
            ['grain', 'wine', 'rice', 'a silver coin', 'and one arrow'],
            fr, counter=1258, label_counter='year')
        frames3.append(('data sheet fraksi %.2f · wadah/highlight/'
                        'counter/waterfall' % fr, im))
    sheet(frames3, 'Animasi efek engine — data sheet Vox klasik (uji)',
          'Wadah kosong dulu, isi di kata VO, satu frasa tersorot, '
          'counter dibayar di akhir', OUT3, kolom=2)


if __name__ == '__main__':
    main()
