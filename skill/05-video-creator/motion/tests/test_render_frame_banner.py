#!/usr/bin/env python3
"""Banner dua layer + pin terkunci masuk jalur render produksi.

Skipper 2026-12-27 19:23 CoA centered margin>=8px, 19:24
layer1 base alpha + layer2 CoA aset, 19:58 pin terkunci.
Beat banner dimuat dari result banner-label repo, bukan
RGBA bebas caller; margin <8 ditolak. Jalur still juga
menjalankan validasi PARTIES + anti-tabrakan warna kain
(vonis Skipper 2026-12-28 19:22 WIB "Pernaiki lagi"):
Mamluk sumber_coa coa FAIL, kain/CoA merah bertabrakan
FAIL, banner tanpa checklist CoA FAIL.
"""
import importlib.util
import os
import sys
import tempfile

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.normpath(os.path.join(
    HERE, '..', 'creator', 'scripts'))
spec = importlib.util.spec_from_file_location(
    'render_frame_peta', os.path.join(SCRIPTS,
                                     'render_frame_peta.py'))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

B = ('skill/03-raw-asset/banner-label/result/'
     '20261227-baghdad-banner-label-banner-mongol-swallowtail-')
PIN = ('skill/03-raw-asset/city-pin/result/'
       '20261226-umum-city-pin-pin-kota-bulat-generatif-'
       'alpha-besar.png')


def beat(margin=29):
    return {
        'kode': 'UJI-banner', 'frame_km': 4000,
        'base': 'base.png', 'base_bbox': [32, 26.7, 56, 39.4],
        'areas': [{'negara': 'mongol', 'rgb': [150, 40, 60],
                   'mask': 'mask.png', 'mask_geo': {
                       'proyeksi': 'mercator',
                       'bbox': [32, 26.7, 56, 39.4]}}],
        'banner': [{'pihak': 'mongol',
                    'layer1': B + 'layer1-base-alpha-uji-v0.1.0.png',
                    'layer2': B + 'layer2-coa-alpha-uji-v0.1.0.png',
                    'xy': [560, 60], 'tinggi': 300,
                    'coa_centered': True, 'margin_px': margin,
                    'coa_id': 'shield-mongol',
                    'checklist_coa': True,
                    'sumber_coa': 'coa'}],
        'pin': [{'aset': PIN, 'xy': [820, 420], 'tinggi': 60}],
    }


def main():
    with tempfile.TemporaryDirectory() as d:
        Image.new('RGB', (960, 540), (220, 205, 175)).save(
            os.path.join(d, 'base.png'))
        _m = Image.new('L', (960, 540), 0)
        for _x in range(50, 500):
            for _y in range(50, 450):
                _m.putpixel((_x, _y), 255)
        _m.save(os.path.join(d, 'mask.png'))
        frame, dek = mod.render_beat_peta(beat(), d)
        assert frame.shape == (540, 960, 3), frame.shape
        # banner+pin benar-benar tergambar di atas base
        assert not np.all(frame == (220, 205, 175))
        assert dek['banner'][0]['pihak'] == 'mongol'
        # Lima vonis 2026-12-28 di deklarasi render.
        assert dek['fps'] == 24, dek
        assert dek['jalur_renderer'] == 'render_frame_peta.py'
        assert dek['subtitle_dibakar_di'] == '07-assembly'
        assert dek['subtitle_terbakar'] is False
        assert dek['mask']['status_kunci'] == 'TEST'
        assert dek['banner'][0]['status_kunci'] == 'UJI'
        for rusak in (dict(beat(), fps=30),
                      dict(beat(), jalur_renderer='block_engine.py'),
                      dict(beat(), subtitle_terbakar=True),
                      dict(beat(), mask_status_kunci='terkunci')):
            try:
                mod.render_beat_peta(rusak, d)
            except ValueError:
                pass
            else:
                raise AssertionError(
                    'pelanggaran lima vonis harus FAIL: %r'
                    % (rusak,))
        assert dek['pin'][0]['aset'] == PIN
        # PARTIES di jalur still: Mamluk bahan flag EU4,
        # berlabel sumber_coa coa FAIL sebelum layer dibuka.
        _m = beat()
        _m['banner'][0].update(pihak='mamluk',
                               sumber_coa='coa')
        try:
            mod.render_beat_peta(_m, d)
        except ValueError as e:
            assert 'PARTIES' in str(e), e
        else:
            raise AssertionError(
                'Mamluk sumber_coa coa harus FAIL still')
        # Tanpa checklist CoA FAIL still.
        _c = beat()
        _c['banner'][0]['checklist_coa'] = False
        try:
            mod.render_beat_peta(_c, d)
        except ValueError as e:
            assert 'checklist_coa' in str(e), e
        else:
            raise AssertionError(
                'tanpa checklist CoA harus FAIL still')
        # Anti-tabrakan di jalur still: kain merah + CoA
        # merah sintetis (England) FAIL bertabrakan.
        _l1 = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
        _l2 = Image.new('RGBA', (200, 200), (0, 0, 0, 0))
        for _x in range(20, 180):
            for _y in range(20, 180):
                _l1.putpixel((_x, _y), (200, 30, 30, 255))
        for _x in range(70, 130):
            for _y in range(70, 130):
                _l2.putpixel((_x, _y), (205, 35, 35, 255))
        _l1.save(os.path.join(d, 'eng-l1.png'))
        _l2.save(os.path.join(d, 'eng-l2.png'))
        _e = beat()
        _e['banner'][0].update(
            pihak='england', layer1='eng-l1.png',
            layer2='eng-l2.png', coa_id='shield-england')
        try:
            mod.render_beat_peta(_e, d)
        except ValueError as e:
            assert 'bertabrakan' in str(e), e
        else:
            raise AssertionError(
                'kain/CoA merah harus FAIL still')
        try:
            mod.render_beat_peta(beat(margin=7), d)
        except ValueError as e:
            assert 'margin>=8' in str(e), e
        else:
            raise AssertionError('margin 7 harus FAIL')
    print('PASS banner dua layer + pin jalur render, '
          'margin<8/PARTIES/checklist/anti-tabrakan '
          'still FAIL')
    return 0


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
