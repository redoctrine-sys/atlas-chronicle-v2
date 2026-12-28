#!/usr/bin/env python3
"""Batas ukuran troop vs kastil war/micro (vonis Skipper
2026-12-28 20:23): 2,0x war, 0,8x micro, fail-closed."""
import ast
import sys
from pathlib import Path

from PIL import Image, ImageDraw

SKILL = Path(__file__).resolve().parents[4]
for p in ("03-raw-asset/troop/creator/scripts",
          "03-raw-asset/shield/creator/scripts",
          "04-shot-plan/story-and-shots/review-qc/scripts"):
    sys.path.insert(0, str(SKILL / p))
import troop as T  # noqa: E402
import shotplan_check as g04  # noqa: E402


def tes_batas():
    for level, batas, lewat in (("war", 2.0, 2.01),
                                ("micro", 0.8, 0.81)):
        k = T.kastil_px(level)
        assert T.cek_ukuran_troop(level, batas * k, k) is None
        pesan = T.cek_ukuran_troop(level, lewat * k, k)
        assert pesan
        print("  FAIL sesuai harapan:", pesan[:90])
        try:
            T.wajib_ukuran_troop(level, lewat * k, k)
        except ValueError:
            pass
        else:
            raise AssertionError("harus FAIL " + level)
    assert T.cek_ukuran_troop("war", 10, 0)  # kastil tak terukur


def tes_acuan_kastil():
    """Angka acuan = gambar kastil di kode, bukan karangan."""
    # modul kit mengimpor engine produksi (tak ada di repo): ambil
    # fungsi city_pin_icon apa adanya dari sumbernya.
    src = (SKILL / "03-raw-asset/shield/creator/scripts/"
           "shield_castle_banner.py").read_text()
    fn = next(n for n in ast.parse(src).body
              if getattr(n, "name", "") == "city_pin_icon")
    ns = dict(GOLD=(212, 175, 55), INK=(62, 44, 28), MAROON=(128, 38, 48),
              PAPERC=(246, 239, 222))
    exec(compile(ast.Module([fn], []), "kit", "exec"), ns)
    wv = (SKILL / "03-raw-asset/environment/creator/scripts/"
          "war_v18.py").read_text()
    assert "city_pin_icon(d, gx, gy, F(30), MAROON, big=True)" in wv
    im = Image.new("RGBA", (800, 800))
    ns["city_pin_icon"](ImageDraw.Draw(im), 400, 400, 60, big=True)  # 2x
    l, t, r, b = im.getbbox()
    assert abs((r - l) / 2 - T.KASTIL_WAR_PX) <= 1, (r - l) / 2
    assert T.kastil_micro_px() == 350.0
    assert T.kastil_micro_px(0.5) == 175.0


def tes_ukuran_terkunci_lolos():
    s = T.SKALA_BLOK_MICRO
    for level, w, h, logo in (("war", 36, 88, 1.0),
                              ("micro", 54 * s, 132 * s,
                               T.SKALA_LOGO_MICRO)):
        for unit, leader in ((None, False), ("cav", False),
                             ("arch", False), (None, True)):
            px = T.ukuran_tampil(w, h, unit, leader, logo)
            k = T.kastil_px(level)
            print("  %s %s%s: troop %d px, kastil %.1f px, %.2fx"
                  % (level, unit or "infanteri",
                     " leader" if leader else "", px, k, px / k))
            assert T.cek_ukuran_troop(level, px, k) is None


def cek04(level, **troop):
    beat = {"zoom": {"jenis": level}, "inventaris_aset": {
        "troop": dict({"status": "dipakai"}, **troop)}}
    fails, warns = [], []
    g04._cek_ukuran_troop_beat("B", beat, fails, warns)
    return fails, warns


def tes_gate04():
    for level, pas, lewat in (("war", 153.6, 154.4),
                              ("micro", 280.0, 283.5)):
        assert cek04(level, ukuran=[36, pas]) == ([], [])
        assert cek04(level, ukuran=[36, lewat])[0]
        assert cek04(level, ukuran="36x%s px" % lewat)[0]
    assert cek04("war", skala=1.0) == ([], [])
    assert cek04("war", skala=2.0)[0]
    assert cek04("war", ukuran="sedang")[1]  # NOT MEASURED, bukan diam
    assert cek04("kontinu", ukuran=[999, 999]) == ([], [])
    fails = []
    g04._cek_ukuran_troop_beat("B", {
        "zoom": {"jenis": "micro"}, "denah_crop": {"skala": 0.3},
        "pasukan": [{"pihak": "mongol", "wujud": "blok",
                     "ukuran": [38, 92]}]}, fails, [])
    assert fails, "kastil 105 px: troop 92 px > 0.8x harus FAIL"


def tes_jalur_gambar_terpasang():
    """block_engine/war_v18 (engine inventaris, tidak bisa
    dijalankan di repo): pemeriksaan ada sebelum gambar."""
    be = (SKILL / "05-video-creator/motion/creator/scripts/"
          "block_engine.py").read_text()
    assert be.count("_boxes.append(_MD.wash_dot_block(") == 2
    assert be.count("_cek_blok(") == 3  # def + dua pemanggil
    wv = (SKILL / "03-raw-asset/environment/creator/scripts/"
          "war_v18.py").read_text()
    assert wv.index("wajib_ukuran_troop(level") < wv.index("draw_block(d,")


if __name__ == "__main__":
    for tes in (tes_batas, tes_acuan_kastil, tes_ukuran_terkunci_lolos,
                tes_gate04, tes_jalur_gambar_terpasang):
        tes()
        print("PASS", tes.__name__)
