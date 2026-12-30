#!/usr/bin/env python3
"""Fixture P0 12-14 lane B (rescan 2026-12-27).

blok_renderer subtitle light + chip tahun merah hanya saat berganti
+ tanpa crop-zoom + wash hanya negara VO + deklarasi gate tidak
dikarang; frame_beat/kamera_world jangan crop base lama;
ep2_frame kompas world saja fade + tahun tidak dobel; layout_check.

  python3 skill/05-video-creator/scene/tests/test_p0_lane_b.py
"""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
SCENE = os.path.join(os.path.dirname(HERE), 'creator', 'scripts')
MOTION = os.path.abspath(os.path.join(
    HERE, '..', '..', 'motion', 'creator', 'scripts'))
sys.path.insert(0, SCENE)
sys.path.insert(0, MOTION)
from PIL import Image, ImageFont  # noqa: E402
import blok_renderer as br  # noqa: E402
import ep2_frame  # noqa: E402
import frame_beat as fb  # noqa: E402
import kamera_world as kw  # noqa: E402

FONT = os.path.abspath(os.path.join(
    HERE, '..', '..', '..', '03-raw-asset', 'typography', 'result',
    'font', 'cormorant-sc', 'CormorantSC-SemiBold.ttf'))


def panel_dir(td, resep='palet-v4', sumber=True, wash_per_polity=True):
    d = os.path.join(td, 'panel')
    os.makedirs(d, exist_ok=True)
    Image.new('RGBA', (2560, 1440), (220, 205, 170, 255)).save(
        f'{d}/plain.png')
    Image.new('RGBA', (2560, 1440), (0, 0, 0, 0)).save(
        f'{d}/rivers-alpha.png')
    # wash monolitik semua polity: tidak boleh pernah dikomposit
    Image.new('RGBA', (2560, 1440), (255, 0, 0, 255)).save(
        f'{d}/wash-alpha.png')
    if wash_per_polity:
        Image.new('RGBA', (2560, 1440), (45, 105, 185, 120)).save(
            f'{d}/wash-abbasid.png')
    json.dump([], open(f'{d}/labels.json', 'w', encoding="utf-8"))
    json.dump({'bbox': [30, 20, 50, 40], 'panel': [2560, 1440],
               'resep_base': resep, 'render_dari_sumber': sumber,
               'frame_km_panel': 2000}, open(f'{d}/meta.json', 'w', encoding="utf-8"))
    return d


class BlokRenderer(unittest.TestCase):
    def test_subtitle_light_chip_merah_saat_berganti(self):
        fr = Image.new('RGBA', (1920, 1080), (100, 100, 100, 255))
        br.draw_subtitle(fr, 'Baghdad falls.', '1258', 'B1',
                         tahun_sebelumnya='1257')
        # plaque light di tengah bawah, bukan hitam (38,28,18)
        self.assertEqual(fr.getpixel((960, 1010))[:3],
                         br.SUBTITLE_FILL[:3])
        # chip merah kiri atas saat tahun berganti
        self.assertEqual(fr.getpixel((50, 46))[:3],
                         br.CHIP_TAHUN_FILL[:3])
        fr2 = Image.new('RGBA', (1920, 1080), (100, 100, 100, 255))
        br.draw_subtitle(fr2, 'Same year.', '1258', 'B2',
                         tahun_sebelumnya='1258')
        self.assertNotEqual(fr2.getpixel((50, 46))[:3],
                            br.CHIP_TAHUN_FILL[:3])

    def test_wash_hanya_negara_vo(self):
        with tempfile.TemporaryDirectory() as td:
            panel = br.PlainPanel(panel_dir(td))
            kosong = panel.base_untuk_beat(
                {'kode': 'X', 'negara_vo': [], 'mask': []})
            self.assertNotEqual(kosong.getpixel((10, 10))[:3],
                                (255, 0, 0))  # monolitik tidak dipakai
            satu = panel.base_untuk_beat(
                {'kode': 'X', 'negara_vo': ['Abbasid'],
                 'mask': ['abbasid']})
            self.assertNotEqual(satu.getpixel((10, 10))[:3],
                                kosong.getpixel((10, 10))[:3])
            with self.assertRaises(ValueError):  # mask di luar VO
                panel.base_untuk_beat(
                    {'kode': 'X', 'negara_vo': [], 'mask': ['abbasid']})
            with self.assertRaises(ValueError):  # tidak dideklarasikan
                panel.base_untuk_beat({'kode': 'X'})

    def test_panel_resep_lama_ditolak(self):
        with tempfile.TemporaryDirectory() as td:
            with self.assertRaises(ValueError):
                br.PlainPanel(panel_dir(td, resep='opsi-b'))
            with self.assertRaises(ValueError):
                br.PlainPanel(panel_dir(td, sumber=False))

    def test_tanpa_crop_zoom_upscale(self):
        with tempfile.TemporaryDirectory() as td:
            panel = br.PlainPanel(panel_dir(td))
            beat = {'kode': 'X', 'pusat': [40, 30], 'overlay': [],
                    'negara_vo': [], 'mask': [], '_panel': panel,
                    'frame_km': 2000, 'zoom_frame_km': [2000, 1600]}
            fr = br.map_frame(dict(beat), 0.0)
            self.assertEqual(fr.size, (1920, 1080))
            sempit = dict(beat, frame_km=500,
                          zoom_frame_km=[500, 500])
            with self.assertRaises(ValueError) as cm:
                br.map_frame(sempit, 0.0)
            self.assertIn('crop-zoom', str(cm.exception))

    def _cfg(self, td):
        still = os.path.join(td, 'still.png')
        Image.new('RGB', (64, 36), (10, 20, 30)).save(still)
        return {
            'blok': 'uji', 'judul': 'Uji',
            'naskah_sha256': hashlib.sha256(b'naskah').hexdigest(),
            'rel_checklist': {'background': 'pass', 'rel': 'pass',
                              'script': 'pass', 'still': 'pass',
                              'map': 'pass'},
            'rel_aset_ref': 'rel/cover',
            'aset_manifest': [
                {'id': 'rel/cover', 'status': 'LOCKED',
                 'licence_status': 'own-generated', 'path': still}],
            'beats': [{'kode': 'B1', 'teks': 'Baghdad falls.',
                       'tahun': '1258', 'visual': 'still',
                       'still': still, '_dur': 2.0, 'lag_detik': 0.5,
                       'fungsi_kalimat': 'dampak-manusia',
                       'aset_ref': 'rel/cover',
                       'inventaris_aset': {'still': 'dipakai'}}],
        }

    def test_deklarasi_gate_tidak_dikarang(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = self._cfg(td)
            man = br.gate_manifest(cfg)
            self.assertEqual(man['rel_checklist'], cfg['rel_checklist'])
            assets = br.asset_manifest(cfg)
            self.assertNotEqual(assets[0]['sha256'], '0' * 64)
            self.assertEqual(
                assets[0]['sha256'],
                hashlib.sha256(open(cfg['aset_manifest'][0]['path'],
                                    'rb').read()).hexdigest())
            for rusak in (
                    lambda c: c.pop('rel_checklist'),
                    lambda c: c.update(naskah_sha256='0' * 64),
                    lambda c: c['aset_manifest'][0].update(
                        sha256='0' * 64),
                    lambda c: c['beats'][0].pop('aset_ref')):
                import copy
                c = copy.deepcopy(cfg)
                rusak(c)
                with self.assertRaises(ValueError):
                    br.gate_manifest(c)
                    br.asset_manifest(c)


class FrameBeatKamera(unittest.TestCase):
    def test_region_tactical_ditolak_bukan_dipetakan(self):
        for jenis in ('region', 'tactical'):
            with self.assertRaises(fb.AsetBeatBelumAda):
                fb.pilih_visual({'id': 'X',
                                 'visual': {'jenis': jenis}})

    def test_kamera_tanpa_base_lama_dan_tanpa_upscale(self):
        beat = {'id': 'X', 'kamera': {'bingkai_ke': [960, 540, 1.0]}}
        with self.assertRaises(ValueError):
            kw.frame_beat_world(beat, {}, {}, base=None)
        base = Image.new('RGB', (3840, 2160), (220, 205, 170))
        fr = kw.frame_beat_world(beat, {}, {}, base=base, fraksi=1.0)
        self.assertEqual(fr.size, (1920, 1080))
        dalam = {'id': 'X', 'kamera': {'bingkai_ke': [960, 540, 4.0]}}
        with self.assertRaises(ValueError) as cm:
            kw.frame_beat_world(dalam, {}, {}, base=base, fraksi=1.0)
        self.assertIn('crop-zoom', str(cm.exception))
        self.assertIsNone(kw.BASE_ZOOM)


class Ep2Frame(unittest.TestCase):
    def setUp(self):
        self._font = ep2_frame.furniture_font
        ep2_frame.furniture_font = lambda px, weight='Regular': \
            ImageFont.truetype(FONT, px)

    def tearDown(self):
        ep2_frame.furniture_font = self._font

    def test_kompas_world_saja_fade(self):
        fr = Image.new('RGB', (1920, 1080), (220, 205, 170))
        self.assertIsNotNone(ep2_frame.draw_kompas(fr, 'world', 0.5))
        self.assertIsNone(ep2_frame.draw_kompas(fr, 'war', 1.0))
        self.assertIsNone(ep2_frame.draw_kompas(fr, 'micro', 1.0))
        self.assertIsNone(ep2_frame.draw_kompas(fr, 'world', 0.0))

    def test_tahun_merah_tidak_dobel(self):
        fr = Image.new('RGBA', (1920, 1080), (220, 205, 170, 255))
        rect = ep2_frame.draw_tahun_pojok(fr, 1258, 'world',
                                          tahun_sebelumnya=1257)
        self.assertIsNotNone(rect)
        self.assertEqual(fr.getpixel((54, 72))[:3],
                         ep2_frame.CHIP_TAHUN_FILL)
        self.assertIsNone(ep2_frame.draw_tahun_pojok(
            fr, 1258, 'world', tahun_sebelumnya=1258))
        self.assertIsNone(ep2_frame.draw_tahun_pojok(
            fr, 1259, 'world', tahun_sebelumnya=1258,
            chip_sudah_ada=True))

    def test_inset_parent_zoom_kontinu(self):
        self.assertEqual(ep2_frame.INSET_PARENT,
                         {'war': 'world', 'micro': 'war'})


class LayoutCheck(unittest.TestCase):
    def run_check(self, data):
        with tempfile.NamedTemporaryFile(
                'w', suffix='.json', delete=False) as f:
            json.dump(data, f)
            path = f.name
        script = os.path.join(os.path.dirname(HERE), 'review-qc',
                              'scripts', 'layout_check.py')
        r = subprocess.run([sys.executable, "-X", "utf8", script, '--rects', path],
                           capture_output=True, text=True, encoding="utf-8")
        return r.returncode, r.stdout

    def test_date_card_world_sah_kompas_fade_wajib(self):
        code, out = self.run_check({
            'frame': [1920, 1080], 'level': 'world',
            'rects': [
                {'id': 'tahun', 'kind': 'date-card',
                 'x': 50, 'y': 56, 'w': 120, 'h': 50},
                {'id': 'kompas', 'kind': 'compass', 'alpha': 0.5,
                 'x': 1600, 'y': 80, 'w': 80, 'h': 80}]})
        self.assertEqual(code, 0, out)
        code, out = self.run_check({
            'frame': [1920, 1080], 'level': 'world',
            'rects': [{'id': 'kompas', 'kind': 'compass',
                       'x': 1600, 'y': 80, 'w': 80, 'h': 80}]})
        self.assertEqual(code, 1, out)
        self.assertIn('alpha fade', out)

    def test_date_card_dobel_gagal(self):
        code, out = self.run_check({
            'frame': [1920, 1080], 'level': 'war',
            'rects': [
                {'id': 't1', 'kind': 'date-card',
                 'x': 50, 'y': 56, 'w': 120, 'h': 50},
                {'id': 't2', 'kind': 'date-card',
                 'x': 50, 'y': 160, 'w': 120, 'h': 50}]})
        self.assertEqual(code, 1, out)
        self.assertIn('dobel', out)


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    unittest.main()
