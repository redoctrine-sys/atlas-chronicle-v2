#!/usr/bin/env python3
"""Tes panel T3/P3/A3 mati (D1) dan pohon keluarga. Jalankan: python3 test_panel_pohon.py
[--keluar DIR] untuk menyimpan frame uji PNG."""
import copy
import hashlib
import json
import os
import sys
import tempfile

from PIL import Image, ImageDraw

SINI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(SINI, "..", "..", "creator", "scripts"))
import panel_datasheet as pd  # noqa: E402
import pohon_keluarga as pk  # noqa: E402

KELUAR = sys.argv[sys.argv.index("--keluar") + 1] if "--keluar" in sys.argv else None
GAGAL = []


def cek(nama, ok, detail=""):
    print(("LOLOS " if ok else "GAGAL ") + nama + ("" if ok else " :: %s" % detail))
    if not ok:
        GAGAL.append(nama)


def panel(data, nama=None):
    frame = Image.new("RGB", (1920, 1080), (90, 110, 130))
    teks, asli = [], ImageDraw.ImageDraw.text

    def intip(self, xy, s, *a, **kw):
        teks.append(s)
        return asli(self, xy, s, *a, **kw)
    ImageDraw.ImageDraw.text = intip
    try:
        _, galat = pd.draw_panel_data_sheet(frame, data)
    finally:
        ImageDraw.ImageDraw.text = asli
    if KELUAR and nama:
        frame.save(os.path.join(KELUAR, nama + ".png"))
    return hashlib.md5(frame.tobytes()).hexdigest(), galat, teks, frame


# D1: panel T3/P3/A3 mati (dihapus Skipper 2026-12-28
# 18:08) — renderer menolak, tidak menggambar.
for _model in ("T3", "P3", "A3"):
    _h, _galat, _teks, _frame = panel({"model": _model})
    cek("panel %s mati ditolak" % _model,
        len(_galat) == 1 and "mati" in _galat[0]
        and _teks == [], _galat)


# Data pohon contoh Mongol test dihapus 2026-12-28 (Skipper 17:31
# "Sisakan yang udah dikunci coba"); mesin diuji dengan fixture
# sintetis kecil di sini, isi episode asli datang dari shot-plan.
def _kartu(nama, x, dari=1200):
    return {"nama": nama, "x": x, "y": 420, "w": 300,
            "warna": [90, 110, 140], "sub": ["fixture"],
            "tampil": [{"dari": dari}]}
data = {
    "header": {},
    "kartu": {"a": _kartu("Alpha", 480), "b": _kartu("Beta", 960),
              "c": _kartu("Gamma", 1440),
              "d": _kartu("Delta", 960, dari=1300)},
    "relasi": {
        "r-ab": {"kartu": ["a", "b"], "dari": 1200, "warna": [90, 110, 140],
                 "tebal": 3, "putus": False, "jalur": [[[630, 420], [810, 420]]]},
        "r-bc": {"kartu": ["b", "c"], "dari": 1200, "warna": [90, 110, 140],
                 "tebal": 3, "putus": True, "jalur": [[[1110, 420], [1290, 420]]]},
        "r-depan": {"kartu": ["a", "b"], "dari": 1300,
                    "warna": [154, 44, 36], "konflik": True,
                    "tebal": 3, "putus": False,
                    "jalur": [[[630, 460], [810, 460]]]}},
    "keadaan": {"dasar": {"tahun": 1250, "judul": "Fixture Tree",
                          "subjudul": "synthetic test data",
                          "warna_rumah": True, "sorot": [],
                          "kartu": ["a", "b", "c"],
                          "relasi": ["r-ab", "r-bc"]}}}
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
    json.dump(data, fh); berkas_fixture = fh.name
try:
    try:
        pk.muat(); cek("muat tanpa berkas ditolak jelas", False)
    except ValueError as e:
        cek("muat tanpa berkas ditolak jelas", "wajib eksplisit" in str(e), e)
    img, galat, tata = pk.render_pohon("dasar", berkas_fixture,
                                       kembalikan_tata=True)
    cek("pohon fixture tata letak bersih", galat == [], galat)
    if KELUAR:
        img.save(os.path.join(KELUAR, "pohon-fixture.png"))
    _, kartu, relasi = pk.susun(data, "dasar")
    cek("keadaan dasar tanpa kartu masa depan",
        "d" not in kartu and set(relasi) == {"r-ab", "r-bc"}, sorted(kartu))

    def ditolak(ubah, pesan):
        d = copy.deepcopy(data)
        ubah(d["keadaan"]["dasar"])
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(d, fh)
        try:
            pk.render_pohon("dasar", fh.name)
        except ValueError as e:
            return pesan in str(e)
        finally:
            os.unlink(fh.name)
        return False

    cek("menolak relasi masa depan",
        ditolak(lambda k: k["relasi"].append("r-depan"), "relasi masa depan"))
    cek("menolak kartu masa depan",
        ditolak(lambda k: k["kartu"].append("d"), "belum ada"))
    # pemeriksa tata letak sendiri harus bisa gagal
    x = copy.deepcopy(tata)
    x["kartu"]["a"] = (1700, 500, 1950, 620)
    x["teks"].append(("uji", x["kartu"]["b"], None))
    h = pk.periksa_tata_letak(x)
    cek("pemeriksa menangkap keluar bingkai & teks tertutup",
        any("keluar bingkai" in s for s in h) and any("tertutup kartu" in s for s in h), h)
    h = panel({"model": "POHON", "keadaan": "dasar", "berkas": berkas_fixture})
    cek("panel_data model POHON jalan", h[1] == [], h[1])
finally:
    os.unlink(berkas_fixture)
print("\n%d gagal" % len(GAGAL))
sys.exit(1 if GAGAL else 0)
