#!/usr/bin/env python3
"""Tes lane L8: frame_beat + sheet_beat + tiga titik sunting block_engine.

  python3 tools/test_frame_beat.py

Tanpa render produksi, tanpa kata VO: provider mock + frame sintetis.
"""
import copy
import hashlib
import json
import os
import sys
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
EB = os.path.dirname(HERE)
sys.path.insert(0, EB)
import frame_beat as fb  # noqa: E402
import sheet_beat as sb  # noqa: E402
from PIL import Image  # noqa: E402

SIDIK_EDGE_AA = 'eea3a29b9c716d92fc10fb3d12ca1358'  # baseline pra-L8


def beat(jenis, **kw):
    b = {'id': 'PX', 'kata': [0, 9], 'visual': {'jenis': jenis, 'isi': 'x'}}
    b.update(kw)
    return b


def mock(jenis, warna):
    def render(b, konteks):
        konteks.setdefault('dipanggil', []).append(jenis)
        return Image.new('RGB', (1920, 1080), warna)
    return render


class TestPilihVisual(unittest.TestCase):
    def test_jenis(self):
        self.assertEqual(fb.pilih_visual(beat('world')), 'world')
        self.assertEqual(fb.pilih_visual(beat('still')), 'still')
        self.assertEqual(fb.pilih_visual(beat('data-sheet')), 'data_sheet')
        self.assertEqual(fb.pilih_visual(
            beat('still', pohon={'keadaan': '1257'})), 'pohon')

    def test_tak_dikenal_galat(self):
        with self.assertRaises(fb.AsetBeatBelumAda):
            fb.pilih_visual(beat('video'))

    def test_beat_aktif_batas_kata(self):
        beats = [{'id': 'A', 'kata': [0, 13]}, {'id': 'B', 'kata': [14, 20]}]
        self.assertEqual(fb.beat_aktif(beats, 0.0)['id'], 'A')
        self.assertEqual(fb.beat_aktif(beats, 13.9 / 21)['id'], 'A')
        self.assertEqual(fb.beat_aktif(beats, 14.0 / 21)['id'], 'B')
        self.assertEqual(fb.beat_aktif(beats, 1.0)['id'], 'B')


class TestRenderMock(unittest.TestCase):
    def test_empat_jenis_ke_provider_benar(self):
        for jenis in ('world', 'still', 'data-sheet', 'pohon'):
            konteks = {'render_' + jenis.replace('-', '_'):
                       mock(jenis, (10, 20, 30))}
            b = beat(jenis, pohon={'keadaan': '1257'} if jenis == 'pohon'
                     else None)
            if jenis != 'pohon':
                del b['pohon']
            frame = fb.render_beat_diam(b, konteks)
            self.assertEqual(frame.size, (1920, 1080))
            self.assertEqual(konteks['dipanggil'], [jenis])

    def test_still_belum_ada_tidak_dikarang(self):
        with self.assertRaises(fb.AsetBeatBelumAda):
            fb.render_beat_diam(beat('still', aset={'status': 'belum-ada'}),
                                {'assets_root': '/tidak/ada'})

    def test_data_sheet_tanpa_panel_tidak_dikarang(self):
        with self.assertRaises(fb.AsetBeatBelumAda):
            fb.render_beat_diam(beat('data-sheet', wadah={'id': 'W',
                                                          'fase': 'kosong'}))

    def test_alias_pin_inset(self):
        self.assertEqual(fb._tempat('stepa-barat')[0], 'stepa')
        self.assertEqual(fb._tempat('india-selatan')[0], 'india')
        self.assertEqual(fb._tempat('baghdad')[1], 'Baghdad')
        with self.assertRaises(fb.AsetBeatBelumAda):
            fb._tempat('pin-karangan')


class TestSidik(unittest.TestCase):
    def setUp(self):
        self.b = beat('still', aset={'status': 'kandidat',
                                     'berkas': 'SH000.png'})
        self.k = {'assets_root': '/tidak/ada', 'config': {'a': 1}}

    def test_stabil_dan_berubah_bila_beat_berubah(self):
        s1 = fb.sidik_keadaan(self.b, self.k)
        self.assertEqual(s1, fb.sidik_keadaan(copy.deepcopy(self.b),
                                              dict(self.k)))
        b2 = copy.deepcopy(self.b)
        b2['kata'] = [0, 10]
        self.assertNotEqual(s1, fb.sidik_keadaan(b2, self.k))

    def test_berubah_bila_config_atau_aset_berubah(self):
        s1 = fb.sidik_keadaan(self.b, self.k)
        self.assertNotEqual(s1, fb.sidik_keadaan(
            self.b, {'assets_root': '/tidak/ada', 'config': {'a': 2}}))
        self.assertNotEqual(s1, fb.sidik_keadaan(
            self.b, dict(self.k, aset_hash='f' * 64)))


class TestBlockEngine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(os.path.join(EB, 'block_engine.py'),
                  encoding='utf-8') as f:
            cls.src = f.read()
        cls.baris = cls.src.splitlines()

    def test_tanpa_beats_identik(self):
        self.assertFalse(fb.ada_beats({}))
        self.assertFalse(fb.ada_beats({'kode': 'B4-01'}))
        self.assertTrue(fb.ada_beats({'beats': [{'id': 'P01a'}]}))
        # pengalihan ter-guard dan import frame_beat hanya di dalamnya
        # (guard kedua di loop variant: shot ber-beats tidak dibangun
        # variant jalur lama, integrasi efek 2026-12-24 23:38)
        i = next(n for n, l in enumerate(self.baris)
                 if "if s.get('beats'):   # L8:" in l)
        j = next(n for n, l in enumerate(self.baris)
                 if 'import frame_beat' in l)
        self.assertEqual(j, i + 1)
        self.assertEqual(self.src.count('import frame_beat'), 1)
        # inset still penuh hanya bila dideklarasikan
        self.assertEqual(self.src.count("s.get('inset_anchor')"), 1)
        self.assertIn("if (s.get('fullscreen') or _fsd) and "
                      "s.get('inset_anchor'):", self.src)
        # suntingan sesudah CUR={}: hash cache peta tidak berubah
        cur = next(n for n, l in enumerate(self.baris)
                   if l.startswith('CUR='))
        self.assertGreater(i, cur)

    def test_nama_log_qc_per_blok(self):
        self.assertNotIn('qc-pixel-blok04', self.src)
        self.assertEqual(
            self.src.count("'qc-pixel-blok%02d.json'%BLK"), 2)
        self.assertEqual(fb.nama_log_qc(0), 'qc-pixel-blok00.json')
        self.assertEqual(fb.nama_log_qc(4), 'qc-pixel-blok04.json')

    def test_edge_aa_diff_nol(self):
        baris = [l.strip() for l in self.baris if 'EDGE_AA' in l]
        self.assertEqual(len(baris), 10)
        sidik = hashlib.md5(('\n'.join(baris) + '\n')
                            .encode()).hexdigest()
        self.assertEqual(sidik, SIDIK_EDGE_AA)


class TestKameraBeat(unittest.TestCase):
    """Gerak kamera per beat: interpolasi bingkai_dari -> bingkai_ke."""

    @classmethod
    def setUpClass(cls):
        fb._impor_peta_ep2()
        import kamera_world
        cls.kw = kamera_world
        path = os.path.join(EB, '..', '..', 'atlas-chronicle-1258',
                            'data-shot', 'prolog.json')
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
        cls.beats = {t['id']: t for b in data['baris']
                     for t in b['beats']}

    def test_posisi_dan_fraksi_gerak(self):
        beats = [{'id': 'A', 'kata': [0, 13]}, {'id': 'B', 'kata': [14, 20]}]
        b, detik, dur = fb.posisi_beat(beats, 14.0 / 21, 21.0)
        self.assertEqual((b['id'], detik, dur), ('B', 0.0, 7.0))
        b, detik, dur = fb.posisi_beat(beats, 1.0, 21.0)
        self.assertEqual((b['id'], detik), ('B', 7.0))
        gerak = {'kamera': {'bingkai_dari': [960, 540, 1.0],
                            'bingkai_ke': [1160, 360, 3.0],
                            'durasi_usulan_detik': 2.0}}
        self.assertEqual(fb.fraksi_gerak(gerak, 0.0), 0.0)
        self.assertEqual(fb.fraksi_gerak(gerak, 1.0), 0.5)
        self.assertEqual(fb.fraksi_gerak(gerak, 9.0), 1.0)
        diam = {'kamera': {'bingkai_ke': [960, 540, 1.0]}}
        self.assertEqual(fb.fraksi_gerak(diam, 0.0), 1.0)

    def test_bingkai_pada_ujung_persis_dan_skala_log(self):
        p02 = self.beats['P02']
        self.assertEqual(self.kw.bingkai_pada(p02, 0.0),
                         [960.0, 540.0, 1.0])
        self.assertEqual(self.kw.bingkai_pada(p02, 1.0),
                         [1240.0, 335.0, 2.4])
        tengah = self.kw.bingkai_pada(p02, 0.5)
        self.assertAlmostEqual(tengah[0], 1100.0)   # smootherstep(0,5)=0,5
        self.assertAlmostEqual(tengah[2], 2.4 ** 0.5)  # skala logaritmik
        skala = [self.kw.bingkai_pada(p02, f / 10)[2] for f in range(11)]
        self.assertEqual(skala, sorted(skala))      # zoom-in monoton
        p11 = self.beats['P11']                     # zoom-out monoton turun
        skala = [self.kw.bingkai_pada(p11, f / 10)[2] for f in range(11)]
        self.assertEqual(skala, sorted(skala, reverse=True))
        # bingkai_contoh sampel sheet bukan titik lintasan
        self.assertNotEqual(self.kw.bingkai_pada(p11, 1.0),
                            [float(v) for v in
                             p11['kamera']['bingkai_contoh']])

    def test_semua_beat_bergerak_prolog(self):
        bergerak = [t for t in self.beats.values()
                    if (t.get('kamera') or {}).get('bingkai_dari')]
        self.assertEqual(len(bergerak), 10)
        for t in bergerak:
            kam = t['kamera']
            self.assertEqual(self.kw.bingkai_pada(t, 0.0),
                             [float(v) for v in kam['bingkai_dari']])
            self.assertEqual(self.kw.bingkai_pada(t, 1.0),
                             [float(v) for v in kam['bingkai_ke']])
            dur = kam['durasi_usulan_detik']
            self.assertLess(fb.fraksi_gerak(t, dur / 2), 1.0)
            self.assertEqual(fb.fraksi_gerak(t, dur), 1.0)

    def _base_sintetis(self):
        kecil = Image.new('RGB', (64, 36))
        kecil.putdata([(x * 4, y * 7, 128) for y in range(36)
                       for x in range(64)])
        return kecil.resize((3840, 2160))

    def test_frame_gerak_beda_dan_akhir_bukan_contoh(self):
        konteks = {'assets_root': '/tidak/ada',
                   'base_zoom': self._base_sintetis()}
        p02 = self.beats['P02']
        f0, s0, _ = fb.ambil_bergerak(p02, konteks, 0.0)
        f1, s1, _ = fb.ambil_bergerak(p02, konteks, 1.5)   # tengah gerak
        f2, s2, hit = fb.ambil_bergerak(p02, konteks, 3.0)  # gerak selesai
        self.assertEqual(len({s0, s1, s2}), 3)
        self.assertNotEqual(f0.tobytes(), f1.tobytes())
        self.assertNotEqual(f1.tobytes(), f2.tobytes())
        _, _, hit2 = fb.ambil_bergerak(p02, konteks, 9.0)  # tahan: cache
        self.assertTrue(hit2)
        # P11: akhir gerak = bingkai_ke penuh, bukan bingkai_contoh sheet
        p11 = self.beats['P11']
        akhir, _, _ = fb.ambil_bergerak(p11, konteks, 99.0)
        contoh, _, _ = fb.ambil_diam(p11, konteks)
        self.assertNotEqual(akhir.tobytes(), contoh.tobytes())

    def test_api_ditolak_jalur_kamera(self):
        # Api dihapus semua [LOCKED Skipper 2026-12-27]: beat atau
        # status yang menyebut api nyala/redup ditolak kamera;
        # tanpa api frame kamera tetap digambar.
        beat = {'id': 'PX', 'api_nyala': ['baghdad'],
                'kamera': {'bingkai_dari': [300, 300, 3.0],
                           'bingkai_ke': [1160, 360, 3.0]}}
        base = self._base_sintetis()
        with self.assertRaises(ValueError):
            self.kw.frame_beat_world(beat, {}, {}, base, fraksi=0.0)
        bersih = dict(beat, api_nyala=[])
        with self.assertRaises(ValueError):
            self.kw.frame_beat_world(
                bersih, {'baghdad': 'nyala'}, {}, base, fraksi=0.0)
        frame = self.kw.frame_beat_world(
            bersih, {}, {}, base, fraksi=0.0)
        self.assertEqual(frame.size, (1920, 1080))

class TestSheet(unittest.TestCase):
    def test_label_dan_sheet_sintetis(self):
        pertanyaan = [{'id': 'Q01', 'isi': 'x', 'dibuka_di': 'P01a',
                       'dijawab_di': 'P12'}]
        b = {'id': 'P01a', 'kata': [0, 13],
             'visual': {'jenis': 'world'}, 'api_nyala': [],
             'api_redup_semua': True, 'wadah': {'id': 'P01-titik',
                                                'fase': 'kosong'},
             'transisi_masuk': {'jenis': 'awal', 'alasan': 'pembuka'},
             'inset': {'induk': 'world', 'pin': 'baghdad'},
             'aset': {'status': 'kandidat', 'berkas': 'x/SH001.png'}}
        label = '\n'.join(sb.baris_label(b, pertanyaan))
        for wajib in ('P01a', 'kata 0-13', 'world', 'B1 Q01 buka',
                      'V3', 'X1 awal', 'X3 wadah P01-titik kosong',
                      'inset 272x154 pin baghdad', 'aset kandidat SH001.png'):
            self.assertIn(wajib, label)
        sheet = sb.susun_sheet(
            [{'beat': b, 'frame': Image.new('RGB', (1920, 1080),
                                           (90, 80, 60))},
             {'beat': dict(b, id='P01b', aset={'status': 'belum-ada'}),
              'frame': None}],
            kolom=2, lebar_thumb=320, pertanyaan=pertanyaan)
        self.assertGreater(sheet.width, 640)
        self.assertGreater(sheet.height, 180)  # label di luar gambar

    def test_prolog_nyata_label_semua_beat(self):
        path = os.path.join(EB, '..', '..', 'atlas-chronicle-1258',
                            'data-shot', 'prolog.json')
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
        beats = [t for baris in data['baris'] for t in baris['beats']]
        self.assertEqual(len(beats), 22)
        for t in beats:  # label terbangun, kata hanya nomor
            label = sb.baris_label(t, data['pertanyaan'])
            self.assertIn('kata %d-%d' % tuple(t['kata']), label[0])
            fb.pilih_visual(t)  # semua jenis prolog dikenal frame_beat


if __name__ == '__main__':
    unittest.main(verbosity=2)
