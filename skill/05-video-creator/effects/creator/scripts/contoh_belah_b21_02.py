#!/usr/bin/env python3
"""Contoh engine animasi wilayah: B21-02 belah Georgia dua David.

Memakai mapstyle/animasi_wilayah.py (bukan logika sekali pakai):
mask Georgia West/East dari Cliopatria snapshot 1260-1271 (clio1264),
garis belah dari batas bersama kedua poligon, fraksi 0..1 seek murni.
Label DAVID west/east hanya di fraksi 1 (fase_belah.label_boleh);
sebelumnya satu label GEORGIA. Batas belah schematic [BELUM VERIFIED].

Base: georgia-zoom-wash.png produksi ep2 (wash dosis +1 terkunci).
Ini frame diam berurutan bukti engine, BUKAN render video (tahan
render Skipper 2026-12-24 tetap berlaku).

Pakai: python3 tools/contoh_belah_b21_02.py
Output: frame-belah-b21-02-engine/frame-*.png di aset produksi +
contact-sheet-belah-b21-02-engine-20261224.png dan
contact-sheet-efek-wilayah-engine-20261224.png di your_files.
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from mapstyle import animasi_wilayah as AW  # noqa: E402

HOME = Path.home()
PROD = HOME / 'workspace/produksi-1258/assets-ep2-20261223/blok17-21-v26'
sys.path.insert(0, str(PROD))
from render import Proj, F, chip_merah, W, H, INK, MERAH  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

OUT = PROD / 'frame-belah-b21-02-engine'
SHEET = HOME / 'workspace/your_files/contact-sheet-belah-b21-02-engine-20261224.png'
SHEET2 = HOME / 'workspace/your_files/contact-sheet-efek-wilayah-engine-20261224.png'
WEST = (70, 140, 150)    # teal, sekeluarga GEOW data blok21
EAST = (190, 90, 70)     # merah Mongol terkunci
FRAKSI = [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]


def poligon():
    clio = json.load(open(HOME / '.cache/vox2125/clio1264.json',
                          encoding='utf-8'))
    out = {}
    for f in clio:
        if f['name'] in ('Georgia West', 'Georgia East'):
            g = f['geometry']
            polys = (g['coordinates'] if g['type'] == 'MultiPolygon'
                     else [g['coordinates']])
            out[f['name']] = [[[(c[0], c[1]) for c in ring]
                               for ring in poly] for poly in polys]
    assert len(out) == 2, out.keys()
    return out


def ke_px(P, polys):
    return [[[P(c) for c in ring] for ring in poly] for poly in polys]


def garis_belah(P, polys_w, polys_e):
    """Batas bersama: simpul West menempel garis lon batas East,
    diurut utara->selatan, disampel rapat supaya bisa tumbuh."""
    lon_batas = min(c[0] for poly in polys_e for ring in poly for c in ring)
    pts = [c for poly in polys_w for ring in poly for c in ring
           if abs(c[0] - lon_batas) < 0.05]
    pts = sorted(set(pts), key=lambda c: -c[1])
    px = [P(c) for c in pts]
    out = []
    for a, b in zip(px, px[1:]):
        for i in range(40):
            t = i / 40
            out.append((a[0] + (b[0] - a[0]) * t,
                        a[1] + (b[1] - a[1]) * t))
    out.append(px[-1])
    return out


def label_nama(d, xy, teks, warna=MERAH, sz=64):
    f = F(sz)
    w = d.textlength(teks, font=f)
    d.text((xy[0] - w / 2, xy[1] - sz / 2), teks, font=f, fill=warna,
           stroke_width=6, stroke_fill=(250, 238, 205))


def cap_bawah(d, teks):
    f = F(42, 'sc')
    w = d.textlength(teks, font=f) + 44
    x, y = (W - w) / 2, H - 150
    d.rectangle([x, y, x + w, y + 74], fill=(250, 238, 205),
                outline=MERAH, width=6)
    d.text((x + 22, y + 8), teks, font=f, fill=MERAH)


def sheet(frames, judul, sub, path, kolom=3):
    pw, ph, pad, cap_h = 960, 540, 12, 54
    baris = (len(frames) + kolom - 1) // kolom
    im = Image.new('RGB', (kolom * pw + (kolom + 1) * pad,
                           118 + baris * (ph + cap_h) + baris * pad),
                   (43, 35, 27))
    d = ImageDraw.Draw(im)
    d.text((pad + 4, 12), judul, font=F(44), fill=(246, 232, 200))
    d.text((pad + 4, 68), sub, font=F(23, 'i'), fill=(200, 184, 150))
    for i, (nama, fr) in enumerate(frames):
        x = pad + (i % kolom) * (pw + pad)
        y = 118 + (i // kolom) * (ph + cap_h + pad)
        im.paste(fr.resize((pw, ph), Image.LANCZOS), (x, y))
        d.text((x + 4, y + ph + 8), nama, font=F(30),
               fill=(242, 214, 150))
    im.save(path)
    print(path, im.size)


def main():
    P = Proj('georgia-zoom-wash', [43.5, 42], 1.05)
    base = P.base()
    polys = poligon()
    mw = AW.mask_poligon((W, H), ke_px(P, polys['Georgia West']))
    me = AW.mask_poligon((W, H), ke_px(P, polys['Georgia East']))
    # klip tint ke daratan: laut base kebiruan (B>R), darat parchment
    import numpy as np
    arr = np.asarray(base).astype(int)
    darat = Image.fromarray(
        np.where(arr[..., 2] > arr[..., 0] + 8, 0, 255).astype('uint8'))
    belah = garis_belah(P, polys['Georgia West'], polys['Georgia East'])
    assert len(belah) > 3
    OUT.mkdir(exist_ok=True)

    frames = []
    for fr in FRAKSI:
        im = AW.belah_wilayah(base, mw, me, belah, fr,
                              warna_utuh=EAST, warna_a=WEST, warna_b=EAST,
                              darat=darat)
        d = ImageDraw.Draw(im)
        chip_merah(d, 40, 40, 'c. 1247–1259')
        if AW.fase_belah(fr)['label_boleh']:
            label_nama(d, P([41.9, 42.6]), 'DAVID — west')
            label_nama(d, P([45.4, 42.4]), 'DAVID — east')
            cap_bawah(d, 'Both appointed by the Mongols')
            nama = 'fraksi %.1f · dua raja, label sesudah belah' % fr
        elif fr == 0.0:
            label_nama(d, P([43.5, 42.35]), 'GEORGIA', INK, 84)
            nama = 'fraksi 0.0 · utuh, satu Georgia'
        else:
            nama = 'fraksi %.1f · garis tumbuh, warna berpisah' % fr
        p = OUT / ('frame-%03d.png' % int(fr * 100))
        im.save(p)
        print(p, im.size, nama)
        frames.append((nama, im))
    sheet(frames,
          'B21-02 — belah Georgia dari mask (engine animasi_wilayah)',
          'Base georgia-zoom-wash wash dosis +1 terkunci · mask Cliopatria '
          '1264 · batas belah schematic [BELUM VERIFIED] · bukan render video',
          SHEET)

    # bukti efek lain modul yang sama di base+mask yang sama
    tbilisi = P([44.8, 41.7])
    ring_east = ke_px(P, polys['Georgia East'])[0][0]
    if ring_east[0] != ring_east[-1]:
        ring_east = ring_east + [ring_east[0]]
    lain = [
        ('wash menyebar fraksi 0.5 dari Tbilisi',
         AW.wash_menyebar(base, me, tbilisi, 0.5, EAST, darat=darat)),
        ('arsir tumbuh fraksi 0.6 dari barat',
         AW.arsir_tumbuh(base, me, P([43.2, 42.0]), 0.6, MERAH,
                         darat=darat)),
        ('dim wilayah lain, fokus Georgia East',
         AW.dim_wilayah(base, me, 1.0)),
        ('border chase fraksi 0.6 Georgia East',
         AW.border_chase(base, ring_east, 0.6, lebar=11)),
    ]
    for nama, im in lain:
        d = ImageDraw.Draw(im)
        chip_merah(d, 40, 40, 'c. 1247–1259')
    sheet(lain,
          'Efek wilayah lain — engine animasi_wilayah, mask yang sama',
          'wash menyebar · arsir tumbuh · dim · border chase · '
          'frame diam bukti, bukan render video',
          SHEET2, kolom=2)


if __name__ == '__main__':
    main()
