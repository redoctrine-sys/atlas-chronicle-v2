#!/usr/bin/env python3
"""Tes panel A3 (X3) dan pohon keluarga. Jalankan: python3 test_panel_pohon.py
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


def p06(k1, k2, castile=("Castile", "claims a German crown")):
    return {"model": "A3", "hedge": "TWO CLAIMS, FAR AWAY", "klaim": [
        {"angka": "Tunis", "sumber": "claims the caliph's title", "keadaan": k1},
        {"angka": castile[0], "sumber": castile[1], "keadaan": k2}]}


lama = {"model": "A3", "hedge": "HOW MANY DIED?",
        "klaim": [["200,000", "a claim"], ["over 800,000", "another"]]}
eksplisit = dict(lama, klaim=[{"angka": a, "sumber": s, "keadaan": "terisi"}
                              for a, s in lama["klaim"]])
cek("A3 lama = keadaan terisi", panel(lama)[0] == panel(eksplisit)[0])
a = panel(p06("terisi", "kosong"), "P06a")
cek("P06a tanpa galat", a[1] == [], a[1])
cek("P06a Castile tak digambar",
    not any("Castile" in t or "German" in t for t in a[2]), a[2])
cek("P06a piksel tak bergantung isi kolom kosong",
    a[0] == panel(p06("terisi", "kosong", ("XXXXXXX", "YYYY")))[0])
cek("P06a kolom Tunis digambar", "Tunis" in a[2])
b = panel(p06("redup", "terisi"), "P06b")
cek("P06b tanpa galat, Castile digambar", b[1] == [] and "Castile" in b[2], b[1])
cek("P06 dua keadaan berbeda", a[0] != b[0])
# piksel di luar panel+bayangan tidak berubah antar keadaan
lf = a[3].copy()
lf.paste(b[3].crop((56, 198, 701, 501)), (56, 198))
cek("beda P06a/b hanya di dalam panel", lf.tobytes() == b[3].tobytes())
g = panel(p06("terisi", "terisi", ("Castile", "a German crown he never visits")))[1]
cek("teks > 308 px dilaporkan", len(g) == 1 and "kolom 308" in g[0], g)
g = panel(p06("terisi", "samar"))
cek("keadaan tak dikenal = galat, tidak digambar",
    len(g[1]) == 1 and "Castile" not in g[2], g[1])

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
