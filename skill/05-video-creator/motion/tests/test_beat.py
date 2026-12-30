#!/usr/bin/env python3
"""Tes beat.py P0-13: tanpa wajib api, crossfade antar skala
dilarang, region/tactical bukan kategori (zoom kontinu frame_km).

  python3 skill/05-video-creator/motion/tests/test_beat.py
"""
import copy
import os
import sys
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE),
                                'creator', 'scripts'))
import beat  # noqa: E402


def data_sah():
    return {
        'total_n_kata': 4,
        'baris': [{
            'kode': 'P01', 'vo_ref': 'P01', 'n_kata': 4,
            'vo_sha': beat.sha_teks('satu dua tiga empat'),
            'beats': [
                {'id': 'P01a', 'kata': [0, 1],
                 'visual': {'jenis': 'world', 'frame_km': 12000},
                 'transisi_masuk': {'jenis': 'awal',
                                    'alasan': 'pembuka'}},
                {'id': 'P01b', 'kata': [2, 3],
                 'visual': {'jenis': 'peta', 'frame_km': 900},
                 'transisi_masuk': {'jenis': 'zoom-kontinu',
                                    'alasan': 'zoom ke tempat VO'}},
            ],
        }],
    }


class BeatP0(unittest.TestCase):
    def err(self, d, api=None):
        return ' | '.join(beat.validasi(d, api))

    def test_tanpa_api_sah(self):
        self.assertEqual(beat.validasi(data_sah()), [])
        self.assertFalse(hasattr(beat, 'JUMLAH_API'))
        lap = beat.laporan(data_sah())
        self.assertNotIn('api_nyala', lap['kemunculan'])

    def test_api_ditolak(self):
        d = data_sah()
        d['baris'][0]['beats'][0]['api_nyala'] = ['baghdad']
        self.assertIn('api dihapus semua', self.err(d))
        self.assertIn('api dihapus semua',
                      self.err(data_sah(), {'api': [{'id': 'x'}]}))

    def test_crossfade_antar_skala_dilarang(self):
        for jenis in ('crossfade', 'dissolve'):
            d = data_sah()
            d['baris'][0]['beats'][1]['transisi_masuk']['jenis'] = jenis
            self.assertIn('antar skala dilarang', self.err(d), jenis)

    def test_region_tactical_bukan_kategori(self):
        for jenis in ('region', 'tactical'):
            d = data_sah()
            d['baris'][0]['beats'][1]['visual'] = {'jenis': jenis,
                                                   'frame_km': 900}
            self.assertIn('bukan kategori frame', self.err(d), jenis)

    def test_frame_km_wajib(self):
        d = data_sah()
        del d['baris'][0]['beats'][1]['visual']['frame_km']
        self.assertIn('frame_km', self.err(d))

    def test_war_micro_frame_km_terkunci(self):
        d = data_sah()
        d['baris'][0]['beats'][1]['visual'] = {'jenis': 'war',
                                               'frame_km': 900}
        self.assertIn('war frame_km', self.err(d))
        d['baris'][0]['beats'][1]['visual'] = {'jenis': 'micro',
                                               'frame_km': 20}
        self.assertEqual(beat.validasi(d), [])

    def test_struktur_tetap(self):
        d = copy.deepcopy(data_sah())
        d['baris'][0]['beats'][1]['kata'] = [3, 3]
        self.assertIn('celah kata', self.err(d))
        r = beat.rentang(data_sah())
        self.assertEqual(r[0]['selesai_dtk'], r[1]['mulai_dtk'])


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    unittest.main()
