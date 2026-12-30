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
           "shield_castle_banner.py").read_text(encoding="utf-8")
    fn = next(n for n in ast.parse(src).body
              if getattr(n, "name", "") == "city_pin_icon")
    ns = dict(GOLD=(212, 175, 55), INK=(62, 44, 28), MAROON=(128, 38, 48),
              PAPERC=(246, 239, 222))
    exec(compile(ast.Module([fn], []), "kit", "exec"), ns)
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


def tes_ukuran_tampil():
    """Skipper 2026-12-29 17:20 WIB "yaa": 1,33 kali dan lebih pekat di
    semua plan, kecuali prolog terkunci."""
    import troop_pakai as tp
    from PIL import Image
    assert tp.tampilan({"skala": 0.8}, True) == {"skala": 0.8}
    assert tp.tampilan({}, True) == {"skala": 1.0}
    assert tp.tampilan({}, False) == {"skala": 1.33, "pekat": 1.15}
    assert tp.tampilan({"skala": 0.8}, False)["skala"] == 1.064
    # ukuran standar lolos batas kastil di kedua peta, semua varian
    for level, (w, h, logo) in tp.UKURAN_BLOK.items():
        for unit, leader in tp.VARIAN.values():
            s = tp.BESAR_PASUKAN
            assert T.cek_ukuran_troop(level, T.ukuran_tampil(
                w * s, h * s, unit, leader, logo * s),
                T.kastil_px(level)) is None

    def tinta(**x):
        im = Image.new("RGBA", (1920, 1080))
        tp.gambar_blok(im, [dict({"pihak": "a", "varian": "infanteri",
                                  "warna_rgb": [178, 46, 40],
                                  "xy": [900, 500]}, **x)], "war")
        return im.getbbox(), sum(im.getchannel("A").tobytes())
    lama, baru = tinta(), tinta(**tp.tampilan({}, False))
    assert baru[1] > 1.33 ** 2 * 1.15 * lama[1], (lama, baru)
    # gate 04 memakai ukuran tampil yang sama: 1,2 x 1,33 lewat batas
    b = {"zoom": {"jenis": "war"}, "pasukan": [
        {"pihak": "mongol", "wujud": "blok", "skala": 1.2}]}
    for prolog, gagal in ((True, False), (False, True)):
        f = []
        g04._cek_ukuran_troop_beat("B", b, f, [], prolog)
        assert bool(f) == gagal, f


def tes_diam_tidak_menumpuk():
    import troop_pakai as tp

    def blok(nama, x, y, **k):
        return dict({"pihak": "mongol", "unit_id": nama, "xy": [x, y],
                     "varian": "leader"}, **tp.tampilan({}, False), **k)
    a = blok("a", 500, 500)
    assert tp.cek_diam([a, blok("b", 560, 500)], "war") == []
    assert "bertumpuk" in tp.cek_diam([a, blok("b", 520, 500)], "war")[0]
    # bertumpuk di tengah jalan masuk juga ketahuan
    b = blok("b", 700, 500, dari_xy=[300, 500],
             masuk={"mulai_detik": 0, "selesai_detik": 2})
    assert "bertumpuk" in tp.cek_diam([a, b], "war", durasi=3)[0]
    nama = [("Baghdad", (540, 480, 640, 510))]
    assert "menutupi nama 'Baghdad'" in tp.cek_diam(
        [blok("a", 530, 500)], "war", nama)[0]
    assert tp.cek_diam([blok("a", 440, 500)], "war", nama) == []


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    for tes in (tes_batas, tes_acuan_kastil, tes_ukuran_terkunci_lolos,
                tes_gate04, tes_ukuran_tampil, tes_diam_tidak_menumpuk):
        tes()
        print("PASS", tes.__name__)
