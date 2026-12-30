#!/usr/bin/env python3
"""Fixture P0 15-16 lane B (rescan 2026-12-27).

rel_fullscreen_engine zoom kontinu + tile prolog world map +
collage 24 + Rel dikecualikan palet v4 (background berlayer);
build_subtitles/manifest_check tolak subtitle hitam/plaque gelap.

  python3 skill/07-assembly/assembly-and-delivery/tests/test_p0_lane_b.py
"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'creator', 'scripts'))
from PIL import Image  # noqa: E402
import cue_rules  # noqa: E402
import rel_fullscreen_engine as rf  # noqa: E402


def cfg_collage(td):
    def img(name, warna, size=(640, 480)):
        p = os.path.join(td, name)
        Image.new('RGB', size, warna).save(p)
        return p
    blok = []
    for i in range(1, 23):
        blok.append({
            'kode': f'blok{i}', 'arc': 'baghdad', 'tahun': '1258',
            'deskripsi': f'Deskripsi blok {i}.',
            'still': img(f'B{i}-still.png', (100 + i, 80, 60))})
    return {
        'judul_episode': 'Baghdad', 'collage_24': True,
        'background_layers': {
            'parchment': img('parch.png', (240, 225, 190),
                             (960, 540)),
            'wash': img('wash.png', (255, 255, 255), (960, 540)),
            'font': img('font.png', (255, 255, 255), (960, 540))},
        'arc': [{'nama': 'baghdad', 'warna': [150, 40, 30],
                 'label': 'BAGHDAD'}],
        'blok': blok,
        'prolog': {'tile_world_map': img('tile-world.png',
                                         (204, 195, 169)),
                   'jenis_tile': 'world-map', 'tahun': '1251',
                   'deskripsi': 'World map.'},
        'epilog': {'tile': img('tile-epilog.png', (90, 90, 90)),
                   'tahun': '1264', 'deskripsi': 'Epilog.'},
    }


class RelP0(unittest.TestCase):
    def test_zoom_kontinu_region_tactical_ditolak(self):
        class Gate:
            def periksa(self, p):
                return []

            def masalah_acuan(self, p, level):
                return []
        for level in ('region', 'tactical'):
            masalah = rf.masalah_peta(
                Gate(), {'peta': 'x.png', 'peta_level': level})
            self.assertIn('zoom-kontinu', masalah[0])
        self.assertEqual(rf.masalah_peta(
            Gate(), {'peta': 'x.png', 'peta_level': 'zoom-kontinu',
                     'frame_km': 900}), [])
        self.assertTrue(rf.masalah_peta(
            Gate(), {'peta': 'x.png', 'peta_level': 'zoom-kontinu'}))
        self.assertNotIn('region', rf.LEVEL_PETA)

    def test_collage_24_tile_prolog_world_map(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = cfg_collage(td)
            self.assertEqual(rf.masalah_collage_24(cfg), [])
            tiles = rf.daftar_tile_collage(cfg)
            self.assertEqual(len(tiles), 24)
            self.assertEqual(tiles[0]['jenis_tile'], 'world-map')
            letak = rf.tata_letak_collage(cfg)
            self.assertEqual({x['w'] for x in letak},
                             {rf.COLLAGE_TILE_W})  # 124px@1920 seragam
            self.assertEqual(rf.validasi_tata_letak(cfg), [])
            awal, node = rf.ujung_leader(cfg, letak[0])
            # leader berhenti 10px@1920 dari border still
            border = letak[0]['y_kartu'] + letak[0]['h'] + \
                letak[0]['cap_h']
            self.assertEqual(awal[1] - border, rf.COLLAGE_LEADER_STOP)
            cfg['blok'] = cfg['blok'][:-1]
            self.assertTrue(rf.masalah_collage_24(cfg))

    def test_background_berlayer_dikecualikan_palet_v4(self):
        with tempfile.TemporaryDirectory() as td:
            cfg = cfg_collage(td)
            bg = rf.siapkan_background(cfg)
            self.assertEqual(bg.size, (rf.PAGE_W, rf.PAGE_H))
            # multiply wash/font putih = parchment apa adanya,
            # tidak diregrade palet v4
            self.assertEqual(bg.getpixel((10, 10)), (240, 225, 190))
            self.assertTrue(rf.REL_DIKECUALIKAN_PALET_V4)


class SubtitleLight(unittest.TestCase):
    def test_plaque_gelap_ditolak_light_lolos(self):
        gelap = {'plaque_color': '#261C12', 'text_color': '#FAF0DC'}
        self.assertTrue(cue_rules.masalah_warna_subtitle(gelap))
        hitam = {'plaque_color': '#000000', 'text_color': '#FFFFFF'}
        self.assertTrue(cue_rules.masalah_warna_subtitle(hitam))
        light = {'plaque_color': '#F6ECD4', 'text_color': '#3E2C1C'}
        self.assertEqual(cue_rules.masalah_warna_subtitle(light), [])

    def _manifest(self, td, plaque, teks):
        fmt = {'subtitles': {
            'font': 'Alegreya', 'font_size': 24, 'text_color': teks,
            'plaque_color': plaque, 'outline_px': 8,
            'margin_lr_px': 80, 'margin_v_px': 40, 'alignment': 2}}
        fmt_path = os.path.join(td, 'format.json')
        json.dump(fmt, open(fmt_path, 'w', encoding="utf-8"))
        man = {'format_file': fmt_path, 'output': {'fps': 24, 'width': 1920, 'height': 1080},  # tanpa default senyap paket 1
               'acts': [{'blocks': [{'lines': [
                   {'id': 'B1-01', 'onset_s': 0.0, 'duration_s': 3.0,
                    'text': 'Baghdad was the centre of learning.'}]}]}]}
        man_path = os.path.join(td, 'manifest.json')
        json.dump(man, open(man_path, 'w', encoding="utf-8"))
        return man_path

    def test_build_subtitles_tolak_plaque_hitam(self):
        script = os.path.join(ROOT, 'creator', 'scripts',
                              'build_subtitles.py')
        with tempfile.TemporaryDirectory() as td:
            for plaque, teks, harap in (
                    ('#261C12', '#FAF0DC', 2),
                    ('#F6ECD4', '#3E2C1C', 0)):
                man = self._manifest(td, plaque, teks)
                r = subprocess.run(
                    [sys.executable, "-X", "utf8", script, '--manifest', man,
                     '--ass', os.path.join(td, 'o.ass'),
                     '--srt', os.path.join(td, 'o.srt')],
                    capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(r.returncode, harap,
                                 (plaque, r.stdout, r.stderr))
                if harap:
                    self.assertIn('light', r.stdout + r.stderr)


    def test_manifest_check_pakai_gate_warna_yang_sama(self):
        import importlib.util
        path = os.path.join(ROOT, 'review-qc', 'scripts',
                            'manifest_check.py')
        spec = importlib.util.spec_from_file_location(
            'manifest_check', path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        self.assertIs(mod.masalah_warna_subtitle,
                      cue_rules.masalah_warna_subtitle)
        self.assertTrue(mod.masalah_warna_subtitle(
            {'plaque_color': '#000000', 'text_color': '#FFFFFF'}))


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    unittest.main()
