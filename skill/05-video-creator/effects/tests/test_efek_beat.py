#!/usr/bin/env python3
"""Tes integrasi animasi code peta ke jalur beat (2026-12-24 23:38).

  python3 tools/test_efek_beat.py

Beat data menyebut efek + kata_pemicu; frame_beat.ambil_bergerak
menerapkannya lewat mapstyle/efek_beat (animasi_wilayah +
animasi_efek). Tanpa render produksi: base + dataset sintetis.
"""
import hashlib
import json
import os
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
EB = os.path.dirname(HERE)
sys.path.insert(0, EB)
import frame_beat as fb  # noqa: E402
from mapstyle import beat as beatmod  # noqa: E402
from mapstyle import efek_beat as eb  # noqa: E402
from mapstyle import selera_gerak as sg  # noqa: E402
from PIL import Image  # noqa: E402

META = {'n': 131072, 'asal': [79937, 47862], 'k': 0.6682909850330665}
PROY = {'meta': META, 'fokus': [43.5, 42.0], 'zoom': 1.05}


def dataset_georgia(path):
    """Dua kotak bersebelahan lon 41-43,5 / 43,5-46, lat 41-43."""
    def kotak(lon0, lon1):
        return {'type': 'Polygon', 'coordinates': [[
            [lon0, 41.0], [lon1, 41.0], [lon1, 43.0], [lon0, 43.0],
            [lon0, 41.0]]]}
    data = [{'name': 'Georgia West', 'geometry': kotak(41.0, 43.5)},
            {'name': 'Georgia East', 'geometry': kotak(43.5, 46.0)}]
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return path


def beat_belah(dataset):
    return {
        'id': 'B21-02', 'kata': [0, 18],
        'visual': {'jenis': 'peta', 'isi': 'Georgia dua David'},
        'aset': {'status': 'uji', 'berkas': 'base.png'},
        'gerak_latar': 'api-redup',
        'efek': [{
            'jenis': 'belah-wilayah', 'kata_pemicu': 2,
            'tujuan': 'demonstrasi',
            'durasi_detik': 3.0, 'schematic': True,
            'dataset': {'berkas': dataset}, 'proyeksi': PROY,
            'wilayah_a': {'nama': 'Georgia West', 'warna': [70, 140, 150]},
            'wilayah_b': {'nama': 'Georgia East', 'warna': [190, 90, 70]},
            'warna_utuh': [190, 90, 70],
            'label_sebelum': [{'teks': 'GEORGIA', 'titik': [43.5, 42.0],
                               'warna': [52, 36, 22], 'ukuran': 84}],
            'label_sesudah': [
                {'teks': 'DAVID — west', 'titik': [42.2, 42.5]},
                {'teks': 'DAVID — east', 'titik': [44.8, 42.5]}],
        }],
    }


class TestSkema(unittest.TestCase):
    def test_jenis_sama_dengan_beat_py(self):
        self.assertEqual(set(eb.JENIS), set(beatmod.EFEK))

    def test_validasi_galat(self):
        b = beat_belah('x.json')
        self.assertEqual(eb.validasi_efek(b), [])
        b['efek'][0]['kata_pemicu'] = 19
        self.assertTrue(any('di luar rentang' in e
                            for e in eb.validasi_efek(b)))
        b['efek'][0]['kata_pemicu'] = 2
        b['efek'][0]['jenis'] = 'ledakan'
        self.assertTrue(any('tak dikenal' in e
                            for e in eb.validasi_efek(b)))
        del b['efek'][0]['wilayah_a']
        b['efek'][0]['jenis'] = 'belah-wilayah'
        self.assertTrue(any('hilang' in e for e in eb.validasi_efek(b)))

    def test_beat_py_validasi_efek(self):
        data = {'total_n_kata': 3, 'baris': [{
            'kode': 'P01', 'vo_ref': 'P01', 'vo_sha': 'a' * 64,
            'n_kata': 3, 'beats': [{
                'id': 'P01a', 'kata': [0, 2],
                'visual': {'jenis': 'peta'},
                'transisi_masuk': {'jenis': 'awal', 'alasan': 'x'},
                'efek': [{'jenis': 'belah-wilayah', 'kata_pemicu': 9,
                          'durasi_detik': 2.0}]}]}]}
        err = beatmod.validasi(data)
        self.assertTrue(any('kata_pemicu 9 di luar' in e for e in err),
                        err)


class TestFraksiKataPemicu(unittest.TestCase):
    def test_mulai_di_kata_pemicu(self):
        b = beat_belah('x.json')          # 19 kata, pemicu kata 2
        durasi_beat = 19 / 2.24
        mulai = 2 / 19 * durasi_beat
        self.assertEqual(eb.fraksi_semua(b, 0.0, durasi_beat), [0.0])
        self.assertEqual(eb.fraksi_semua(b, mulai, durasi_beat), [0.0])
        tengah = eb.fraksi_semua(b, mulai + 1.5, durasi_beat)[0]
        self.assertAlmostEqual(tengah, 0.5, places=6)
        self.assertEqual(
            eb.fraksi_semua(b, mulai + 3.0, durasi_beat), [1.0])
        self.assertEqual(eb.fraksi_semua(b, durasi_beat, durasi_beat),
                         [1.0])


class TestRenderBeatEfek(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        Image.new('RGB', (1920, 1080), (247, 232, 194)).save(
            os.path.join(self.tmp.name, 'base.png'))
        self.dataset = dataset_georgia(
            os.path.join(self.tmp.name, 'clio.json'))
        self.konteks = {'assets_root': self.tmp.name}
        # visual proyeksi sama dengan efek supaya mask menempel base
        self.beat = beat_belah(self.dataset)
        self.beat['visual']['proyeksi'] = PROY
        fb._CACHE_DIAM.clear()

    def test_peta_dipilih(self):
        self.assertEqual(fb.pilih_visual(self.beat), 'peta')
        b = dict(self.beat, visual={'jenis': 'region'})
        self.assertEqual(fb.pilih_visual(b), 'peta')

    def test_belah_bergerak_lewat_ambil_bergerak(self):
        durasi = 19 / 2.24
        f0, s0, _ = fb.ambil_bergerak(self.beat, self.konteks, 0.0, durasi)
        f1, s1, _ = fb.ambil_bergerak(
            self.beat, self.konteks, 2 / 19 * durasi + 1.5, durasi)
        f2, s2, hit2 = fb.ambil_bergerak(self.beat, self.konteks,
                                         durasi, durasi)
        self.assertEqual(f0.size, (1920, 1080))
        self.assertNotEqual(hashlib.sha256(f0.tobytes()).hexdigest(), hashlib.sha256(f1.tobytes()).hexdigest())
        self.assertNotEqual(hashlib.sha256(f1.tobytes()).hexdigest(), hashlib.sha256(f2.tobytes()).hexdigest())
        self.assertNotEqual(s0, s1)
        self.assertNotEqual(s1, s2)
        self.assertFalse(hit2)
        # keadaan akhir masuk cache diam; tengah tidak
        _, _, hit_akhir = fb.ambil_bergerak(self.beat, self.konteks,
                                            durasi, durasi)
        self.assertTrue(hit_akhir)
        _, _, hit_tengah = fb.ambil_bergerak(
            self.beat, self.konteks, 2 / 19 * durasi + 1.5, durasi)
        self.assertFalse(hit_tengah)

    def test_diam_keadaan_akhir(self):
        frame = fb.render_beat_diam(self.beat, self.konteks)
        akhir, _, _ = fb.ambil_bergerak(self.beat, self.konteks,
                                        19 / 2.24, 19 / 2.24)
        self.assertEqual(hashlib.sha256(frame.tobytes()).hexdigest(), hashlib.sha256(akhir.tobytes()).hexdigest())

    def test_sidik_berubah_bila_data_efek_berubah(self):
        s1 = fb.sidik_keadaan(self.beat, self.konteks)
        b2 = json.loads(json.dumps(self.beat))
        b2['efek'][0]['durasi_detik'] = 4.0
        self.assertNotEqual(s1, fb.sidik_keadaan(b2, self.konteks))

    def test_efek_tak_dikenal_galat_eksplisit(self):
        self.beat['efek'][0]['jenis'] = 'ledakan'
        with self.assertRaises(fb.AsetBeatBelumAda):
            fb.ambil_bergerak(self.beat, self.konteks, 1.0, 8.0)


class TestDispatchSemuaJenis(unittest.TestCase):
    """Semua jenis katalog bisa disebut data beat dan digambar."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dataset = dataset_georgia(
            os.path.join(self.tmp.name, 'clio.json'))
        self.konteks = {'assets_root': self.tmp.name}
        # base berpola supaya efek kamera (potong bingkai) terbaca beda
        self.base = Image.new('RGB', (1920, 1080), (247, 232, 194))
        from PIL import ImageDraw
        d = ImageDraw.Draw(self.base)
        for x in range(0, 1920, 160):
            d.rectangle([x, 0, x + 80, 1080], fill=(210, 190, 150))
        for y in range(0, 1080, 160):
            d.rectangle([0, y, 1920, y + 80], fill=(225, 205, 165))

    def beat(self, efek):
        efek = dict(efek, tujuan=sg.TUJUAN_USULAN[efek['jenis']])
        gerak = (efek['jenis'] if efek['jenis'] in
                 ('kamera-drift', 'momentum-handoff') else 'api-redup')
        return {'id': 'PX', 'kata': [0, 9],
                'visual': {'jenis': 'peta'}, 'gerak_latar': gerak,
                'efek': [efek]}

    def test_semua_jenis(self):
        wilayah = {'nama': 'Georgia East', 'warna': [190, 90, 70]}
        umum = {'kata_pemicu': 1, 'durasi_detik': 2.0,
                'dataset': {'berkas': self.dataset}, 'proyeksi': PROY}
        kasus = {
            'belah-wilayah': dict(
                umum, wilayah_a={'nama': 'Georgia West',
                                 'warna': [70, 140, 150]},
                wilayah_b=wilayah),
            'gabung-wilayah': dict(
                umum, wilayah_a={'nama': 'Georgia West',
                                 'warna': [70, 140, 150]},
                wilayah_b=wilayah),
            'wash-menyebar': dict(umum, wilayah=wilayah,
                                  asal=[44.8, 41.7]),
            'arsir-tumbuh': dict(umum, wilayah=wilayah,
                                 asal=[43.6, 42.0]),
            'dim-wilayah': dict(umum, wilayah=wilayah),
            'border-chase': dict(umum, wilayah=wilayah),
            'border-morph': dict(
                umum, wilayah_a={'nama': 'Georgia West'},
                wilayah_b=wilayah),
            'rute-draw-on': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                             'titik_px': [[200, 800], [900, 400],
                                          [1600, 300]]},
            'panah-lengkung': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                               'awal_px': [200, 800],
                               'kontrol_px': [900, 200],
                               'akhir_px': [1600, 500]},
            'jejak-memudar': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                              'titik_px': [[200, 800], [900, 400],
                                           [1600, 300]]},
            'pin-spring': {'kata_pemicu': 1, 'durasi_detik': 0.45,
                           'titik_px': [960, 540]},
            'label-stagger': {'kata_pemicu': 1, 'durasi_detik': 0.25,
                              'label': [{'teks': 'SATU',
                                         'titik_px': [500, 300]},
                                        {'teks': 'DUA',
                                         'titik_px': [1200, 300]}]},
            'leader-line': {'kata_pemicu': 1, 'durasi_detik': 0.6,
                            'dari_px': [400, 300], 'ke_px': [960, 540],
                            'kartu': {'teks': 'KARTU'}},
            'kamera-drift': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                             'bingkai': [960, 540, 1.0]},
            'momentum-handoff': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                                 'bingkai_tujuan': [960, 540, 1.2],
                                 'arah': [1.0, 0.0]},
            'data-sheet': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                           'judul': 'UJI', 'baris': ['satu', 'dua'],
                           'counter': 10, 'label_counter': 'total'},
        }
        self.assertEqual(set(kasus), set(eb.JENIS))
        for jenis, data in kasus.items():
            with self.subTest(jenis=jenis):
                b = self.beat(dict(data, jenis=jenis))
                self.assertEqual(eb.validasi_efek(b), [])
                tengah = eb.terapkan(self.base, b, [0.5], self.konteks,
                                     detik_dalam_beat=1.0)
                akhir = eb.terapkan(self.base, b, [1.0], self.konteks,
                                    detik_dalam_beat=2.0)
                self.assertEqual(tengah.size, (1920, 1080))
                # momentum-handoff fraksi 1 = bingkai tujuan persis
                # (= base di kasus ini); tengahnya yang harus beda
                h = lambda im: hashlib.sha256(im.tobytes()).hexdigest()
                self.assertTrue(h(tengah) != h(self.base)
                                or h(akhir) != h(self.base))


class TestSatuClockTujuanLatar(unittest.TestCase):
    """Langkah 4 lane C: token per peran, satu clock, tujuan wajib,
    gerak latar wajib, push-through transisi data."""

    def beat(self, efek_list, **lain):
        b = {'id': 'PC', 'kata': [0, 9], 'visual': {'jenis': 'peta'},
             'gerak_latar': 'api-redup', 'efek': efek_list}
        b.update(lain)
        return b

    def test_token_baru_diterima_dan_menggerakkan(self):
        e = {'jenis': 'dim-wilayah', 'kata_pemicu': 0,
             'durasi_detik': 2.0, 'tujuan': 'suplemen',
             'easing': 'expo-out', 'wilayah': {'nama': 'X'}}
        b = self.beat([e])
        self.assertEqual(eb.validasi_efek(b), [])
        # expo-out: di tengah durasi fraksi sudah jauh di depan 0,5
        self.assertGreater(eb.fraksi_semua(b, 1.0, 10.0)[0], 0.9)
        e['easing'] = 'karangan'
        self.assertTrue(any('easing tak dikenal' in x
                            for x in eb.validasi_efek(b)))

    def test_default_easing_per_jenis(self):
        e = {'jenis': 'label-stagger', 'kata_pemicu': 0,
             'durasi_detik': 0.5, 'tujuan': 'suplemen',
             'label': [{'teks': 'A', 'titik_px': [1, 1]}]}
        b = self.beat([e])
        self.assertEqual(eb.easing_efek(e), 'expo-out')
        self.assertAlmostEqual(eb.fraksi_semua(b, 0.25, 10.0)[0],
                               sg.easing_token('expo-out')(0.5))

    def test_smoothing_internal_terima_progress_mentah(self):
        drift = {'jenis': 'kamera-drift', 'kata_pemicu': 0,
                 'durasi_detik': 2.0, 'tujuan': 'suplemen',
                 'bingkai': [960, 540, 1.0]}
        b = self.beat([drift], gerak_latar='kamera-drift')
        self.assertEqual(eb.validasi_efek(b), [])
        # tengah durasi = progress mentah 0,5 persis; sine internal
        # bingkai_drift yang menghaluskan, bukan dispatcher
        self.assertEqual(eb.fraksi_semua(b, 1.0, 10.0), [0.5])
        drift['easing'] = 'quint-in-out'
        self.assertTrue(any('smoothing-bertumpuk' in x
                            for x in eb.validasi_efek(b)))

    def test_drift_momentum_satu_beat_ditolak(self):
        b = self.beat([
            {'jenis': 'kamera-drift', 'kata_pemicu': 0,
             'durasi_detik': 3.5, 'tujuan': 'suplemen',
             'bingkai': [960, 540, 1.0]},
            {'jenis': 'momentum-handoff', 'kata_pemicu': 1,
             'durasi_detik': 1.4, 'tujuan': 'transisi',
             'bingkai_tujuan': [960, 540, 1.2], 'arah': [1.0, 0.0]}],
            gerak_latar='kamera-drift')
        self.assertTrue(any('smoothing-bertumpuk' in x
                            for x in eb.validasi_efek(b)))

    def test_audit_satu_clock(self):
        b = self.beat([
            {'jenis': 'dim-wilayah', 'kata_pemicu': 0,
             'durasi_detik': 2.0, 'tujuan': 'suplemen',
             'wilayah': {'nama': 'X'}},
            {'jenis': 'pin-spring', 'kata_pemicu': 0,
             'durasi_detik': 2.0, 'tujuan': 'feedback',
             'titik_px': [960, 540]}])
        audit = eb.audit_satu_clock(b, 1.0, 10.0)
        self.assertEqual(audit['clock'], 'detik_dalam_beat')
        self.assertEqual(audit['galat'], [])
        self.assertEqual([r['progress_mentah'] for r in audit['efek']],
                         [0.5, 0.5])
        self.assertEqual(audit['efek'][0]['easing_diterapkan_di'],
                         'dispatcher')
        self.assertEqual(audit['efek'][1]['easing_diterapkan_di'],
                         'internal-efek')
        self.assertEqual(audit['efek'][1]['fraksi'], 0.5)

    def test_tujuan_dan_gerak_latar_wajib(self):
        e = {'jenis': 'dim-wilayah', 'kata_pemicu': 0,
             'durasi_detik': 0.8, 'wilayah': {'nama': 'X'}}
        b = {'id': 'PC', 'kata': [0, 9], 'visual': {'jenis': 'peta'},
             'efek': [e]}
        err = ' '.join(eb.validasi_efek(b))
        self.assertIn('efek-tanpa-tujuan', err)
        self.assertIn('latar-diam-tanpa-alasan', err)
        e['tujuan'] = 'dekorasi'
        b['alasan_diam'] = 'hening sebelum pukulan babak'
        err = ' '.join(eb.validasi_efek(b))
        self.assertIn('dekorasi-tanpa-alasan', err)
        self.assertNotIn('latar-diam', err)
        e['alasan_tujuan'] = 'redup latar supaya still berikutnya naik'
        self.assertEqual(eb.validasi_efek(b), [])
        # beat tanpa efek pun tergerbang lewat validasi_beat
        kosong = {'id': 'PD', 'kata': [0, 2],
                  'visual': {'jenis': 'still'}}
        self.assertTrue(any('latar-diam' in x
                            for x in eb.validasi_beat(kosong)))
        kosong['alasan_diam'] = 'still ditahan, VO yang bergerak'
        self.assertEqual(eb.validasi_beat(kosong), [])

    def transisi(self, **lain):
        tr = {'jenis': 'push-through', 'level_dari': 'region',
              'level_ke': 'tactical', 'bingkai_dari': [960, 540, 1.0],
              'bingkai_ke': [1100, 500, 1.6],
              'alasan': 'arc sama, zoom menembus ke tactical'}
        tr.update(lain)
        return tr

    def test_push_through_validasi(self):
        b = self.beat([], transisi_masuk=self.transisi())
        self.assertEqual(eb.validasi_beat(b), [])
        for rusak in ({'level_ke': 'region'}, {'level_dari': 'bulan'},
                      {'bingkai_ke': [960, 540, 0.9]},
                      {'alasan': ' '}, {'durasi_detik': 0}):
            b = self.beat([], transisi_masuk=self.transisi(**rusak))
            self.assertTrue(eb.validasi_transisi(b), rusak)
        # push-through + drift satu beat = kamera bertumpuk
        b = self.beat([{'jenis': 'kamera-drift', 'kata_pemicu': 0,
                        'durasi_detik': 3.5, 'tujuan': 'suplemen',
                        'bingkai': [960, 540, 1.0]}],
                      gerak_latar='kamera-drift',
                      transisi_masuk=self.transisi())
        self.assertTrue(any('smoothing-bertumpuk' in x
                            for x in eb.validasi_beat(b)))
        # transisi jenis lain bukan vonis modul ini
        b = self.beat([], transisi_masuk={'jenis': 'cut',
                                          'alasan': 'x'})
        self.assertEqual(eb.validasi_transisi(b), [])

    def test_push_through_bingkai_dan_gambar(self):
        tr = self.transisi()
        self.assertEqual(eb.bingkai_push_through(
            tr['bingkai_dari'], tr['bingkai_ke'], 0.0),
            [960.0, 540.0, 1.0])
        self.assertEqual(eb.bingkai_push_through(
            tr['bingkai_dari'], tr['bingkai_ke'], 1.0),
            [1100.0, 500.0, 1.6])
        tengah = eb.bingkai_push_through(
            tr['bingkai_dari'], tr['bingkai_ke'], 0.5)
        # expo-out: tengah waktu skala sudah dekat tujuan, monoton
        self.assertGreater(tengah[2], 1.5)
        skala = [eb.bingkai_push_through(
            tr['bingkai_dari'], tr['bingkai_ke'], i / 10)[2]
            for i in range(11)]
        self.assertEqual(skala, sorted(skala))
        # durasi bawaan terkunci 0,8 dtk dari clock beat yang sama
        self.assertEqual(eb.fraksi_transisi(tr, 0.4), 0.5)
        self.assertEqual(eb.fraksi_transisi(tr, 9.0), 1.0)
        base = Image.new('RGB', (1920, 1080), (247, 232, 194))
        from PIL import ImageDraw
        d = ImageDraw.Draw(base)
        for x in range(0, 1920, 160):
            d.rectangle([x, 0, x + 80, 1080], fill=(210, 190, 150))
        awal = eb.terapkan_push_through(base, tr, 0.0)
        akhir = eb.terapkan_push_through(base, tr, 1.0)
        h = lambda im: hashlib.sha256(im.tobytes()).hexdigest()
        self.assertNotEqual(h(awal), h(akhir))
        self.assertEqual(akhir.size, (1920, 1080))


class TestBlockEngineJalur(unittest.TestCase):
    def test_block_engine_memanggil_ambil_bergerak_dan_lewati_variant(self):
        with open(os.path.join(EB, 'block_engine.py'),
                  encoding='utf-8') as f:
            src = f.read()
        self.assertIn("_fb.ambil_bergerak(_beat", src)
        self.assertIn("if s.get('beats'):   # shot ber-beats digambar "
                      "frame_beat", src)


class TestPreflightBeats(unittest.TestCase):
    # P1-2 review Opus engine: validasi semua beat sebelum render
    def _beat(self, bid='BX-01'):
        return {'id': bid, 'kata': [0, 4],
                'visual': {'jenis': 'peta'},
                'alasan_latar_diam': 'napas',
                'efek': [{'jenis': 'pin-spring',
                          'kelas_tujuan': 'feedback',
                          'kata_pemicu': 1, 'durasi_detik': 0.45,
                          'titik_px': [10, 10]}]}

    def test_bersih_dan_kosong(self):
        self.assertEqual(eb.preflight_beats([self._beat()]), [])
        self.assertTrue(eb.preflight_beats([]))

    def test_rusak_di_beat_terakhir_tertangkap_di_awal(self):
        rusak = self._beat('BX-99')
        rusak['efek'] = [{'jenis': 'pin-spring', 'kata_pemicu': 99,
                          'durasi_detik': 0.45}]
        err = eb.preflight_beats([self._beat(), rusak])
        self.assertTrue(any('BX-99' in e for e in err), err)

    def test_alias_tujuan_lolos_preflight(self):
        b = self._beat()
        b['efek'][0]['tujuan'] = b['efek'][0].pop('kelas_tujuan')
        b['alasan_diam'] = b.pop('alasan_latar_diam')
        self.assertEqual(eb.preflight_beats([b]), [])


class TestApiDihapus(unittest.TestCase):
    """Api dihapus semua [LOCKED Skipper 2026-12-27, Opus P1-10]."""

    def test_api_berdenyut_ditolak_validasi_dan_dispatcher(self):
        b = {'id': 'PX', 'kata': [0, 9], 'visual': {'jenis': 'peta'},
             'gerak_latar': 'api-redup',
             'efek': [{'jenis': 'api-berdenyut', 'kata_pemicu': 1,
                       'durasi_detik': 2.0, 'titik_px': [960, 540],
                       'kelas_tujuan': 'feedback',
                       'kaitan_tesis': 'pin'}]}
        err = eb.validasi_efek(b)
        self.assertTrue(any('api dihapus' in e for e in err), err)
        self.assertNotIn('api-berdenyut', eb.JENIS)
        self.assertFalse(eb.ada_api_berdenyut(b))
        with self.assertRaises(eb.GalatEfek):
            eb.terapkan(Image.new('RGB', (1920, 1080)), b, [0.5], {},
                        detik_dalam_beat=1.0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
