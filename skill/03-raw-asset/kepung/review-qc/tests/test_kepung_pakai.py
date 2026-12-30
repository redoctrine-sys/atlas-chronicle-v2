#!/usr/bin/env python3
"""Tes kepung_pakai: aturan kapan-pakai kepung ditegakkan
satu definisi untuk gate 04, adapter, renderer (vonis
Skipper 2026-12-28 19:26 WIB "Aturan pakainya terapkan ke
renderer"). Positif tiga jenis + negatif: kontinu, kata
generik dikepung/besieged/crossed, kata_pemicu tidak di VO,
aset salah jenis, ford, lonlat/tinggi invalid."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(
    HERE, "..", "..", "creator", "scripts")))
from kepung_pakai import (ASET_TERKUNCI, konteks_kepung,  # noqa: E402
                          validasi_ford_skematik, validasi_kepung)

VO = {
    "ponton": "The army crossed on a bridge of boats at dawn.",
    "tanggul": "Workers raised an earthwork against the wall.",
    "mesin-kepung": "Trebuchets hurled stones over the walls.",
}
KATA = {"ponton": "bridge of boats", "tanggul": "earthwork",
        "mesin-kepung": "Trebuchets"}


def entri(jenis, **kw):
    e = {"jenis": jenis, "kata_pemicu": KATA[jenis],
         "lonlat": [44.36, 33.31], "tinggi": 120,
         "aset_ref": ASET_TERKUNCI[jenis]}
    e.update(kw)
    return e


def tes_mesin_bersumber():
    """Skipper 2026-12-29 17:35 WIB "Boleh"."""
    vo = "The siege itself took less than two weeks."
    beat = {"kepung": {"kota": "Baghdad"}, "tanggal_cerita": "1258-02-09"}
    sumber = {"kota": "Baghdad", "tahun": 1258,
              "rujukan": "Rashiduddin, Jami'u't-Tawarikh",
              "kutipan": "set up catapults opposite the Ajami Tower"}

    def cek(jenis="mesin-kepung", b=beat, vo=vo, **s):
        e = entri(jenis, kata_pemicu="siege", sumber=dict(sumber, **s))
        return " | ".join(validasi_kepung(e, vo, "micro",
                                          konteks=konteks_kepung(b)))
    assert cek() == ""
    assert "bukan pengepungan" in cek(tahun=1157)
    assert "bukan pengepungan" in cek(kota="Aleppo")
    assert "rujukan kosong" in cek(rujukan="")
    assert "tidak menyebut mesin" in cek(kutipan="they fought six days")
    assert "tidak ada di vo" in cek(vo="Baghdad fell.")
    assert "wajib punya kepung.kota" in cek(b={"tahun_layar": 1258})
    # kata pengepungan tanpa sumber, dan jenis lain bersumber: tetap gagal
    e = entri("mesin-kepung", kata_pemicu="siege")
    assert "tanpa `sumber`" in " ".join(validasi_kepung(
        e, vo, "micro", konteks=konteks_kepung(beat)))
    for jenis in ("ponton", "tanggul"):
        assert "bukan aksi" in cek(jenis), jenis


def tes_mesin_waktu_dan_letak():
    import mesin_pakai as m

    def w(v, nama):
        return float(v)

    def siap(dur=4.0, **x):
        s = dict({"jenis": "mesin-kepung", "lonlat": [44.4, 33.3],
                  "tinggi": 120, "muncul": 0.5, "lempar": [
                      {"ke_lonlat": [44.3, 33.3], "mulai": 1.0,
                       "lama": 1.5}]}, **x)
        return " | ".join(m.siapkan({"simbol": [s]}, dur, w)), s
    assert siap()[0] == ""
    assert "`muncul` wajib" in siap(muncul=None)[0]
    assert "tinggi" in siap(tinggi=300)[0]
    assert "sebelum mesinnya" in siap(muncul=0.9)[0]
    assert "batu tiba" in siap(dur=2.6)[0]
    q = siap()[1]["lempar"][0]
    assert "terlalu cepat" in siap(lempar=[dict(q, lama=.4)])[0]
    assert "maksimal 2" in siap(lempar=[dict(q) for _ in range(3)])[0]
    akar = os.path.normpath(os.path.join(HERE, *[".."] * 5))
    jalan = os.path.join(akar, ASET_TERKUNCI["mesin-kepung"])
    with open(jalan, "rb") as f:
        if f.read(20).startswith(b"version https"):
            print("NOT_MEASURED gambar mesin: masih penunjuk LFS")
            return
    it = dict(m.item(siap()[1], lambda p: (1170, 490)),
              aset=jalan, tinggi=120, xy=[1640, 450])
    tembok = [(1000, 300), (1174, 487), (1000, 700)]

    def letak(it=it, blok=(), label=()):
        return " | ".join(m.cek_letak(
            [it], lambda p: p, lambda t: list(blok) if t < 3 else None,
            list(label), tembok))
    assert letak() == ""
    assert "keluar layar" in letak(dict(it, xy=[1850, 450]))
    assert "bertumpuk dengan a" in letak(blok=[("a", (1600, 440, 1660,
                                                      560))])
    assert "menutupi nama" in letak(label=[("nama 'Baghdad'",
                                           (1700, 460, 1800, 490))])
    jauh = dict(it, lempar=[dict(it["lempar"][0], ke_xy=[1300, 490])])
    assert "dari tembok" in letak(jauh)
    # gambar: berkas terkunci utuh, serpihan lepas dan tepi ungu hilang
    from PIL import Image
    im = m.gambar(jalan, 243)
    asli = Image.open(jalan).convert("RGBA")
    assert im.size == asli.size
    assert asli.crop((0, 120, 9, 160)).getbbox()
    assert im.crop((0, 120, 9, 160)).getchannel("A").getbbox() is None
    ungu = [0, 0]
    for i, g in enumerate((asli, im)):
        for y in range(g.height):
            for x in range(g.width):
                r, h, b, a = g.getpixel((x, y))
                ungu[i] += a > 60 and b > h + 12 and r > h + 12
    assert ungu[1] < ungu[0] * .1, ungu
    # frame dihitung langsung dari detiknya, tidak dari urutan
    def frame(t):
        f = Image.new("RGB", (1920, 1080), (228, 208, 164))
        m.tempel(f, [it], t, lambda p: p)
        return f.tobytes()
    polos = Image.new("RGB", (1920, 1080), (228, 208, 164)).tobytes()
    a = frame(1.7)
    assert frame(.4) == polos and frame(3.0) != polos
    assert frame(1.7) == a != frame(3.0)


def main():
    tes_mesin_bersumber()
    tes_mesin_waktu_dan_letak()
    for jenis in ASET_TERKUNCI:
        assert validasi_kepung(entri(jenis), VO[jenis],
                               "war") == [], jenis
        assert validasi_kepung(entri(jenis), VO[jenis],
                               "micro") == [], jenis
        # id manifest (basename persis) juga sah
        e = entri(jenis, aset_ref="kepung/" + os.path.basename(
            ASET_TERKUNCI[jenis]))
        assert validasi_kepung(e, VO[jenis], "war") == [], e
    # kontinu/world/rel/hilang ditolak jelas
    for zoom in ("kontinu", "world", "rel", None):
        g = validasi_kepung(entri("ponton"), VO["ponton"], zoom)
        assert g and "war/micro saja" in g[0], (zoom, g)
    # kata generik saja FAIL walau ada di VO
    for jenis, kata, vo in (
            ("ponton", "crossed",
             "Kitbuqa crossed the river at the ford."),
            ("tanggul", "dikepung",
             "Kota itu dikepung berbulan-bulan."),
            ("mesin-kepung", "besieged",
             "Baghdad was besieged through the winter.")):
        g = validasi_kepung(entri(jenis, kata_pemicu=kata), vo,
                            "war")
        assert g and "bukan aksi" in g[0], (jenis, g)
    # kata_pemicu aksi benar tapi tidak di VO FAIL
    g = validasi_kepung(entri("ponton"),
                        "The army crossed the river.", "war")
    assert g and "tidak ada di vo" in g[0], g
    # aksi jenis lain tidak menyelamatkan jenis ini
    g = validasi_kepung(
        entri("tanggul", kata_pemicu="trebuchet"),
        "A trebuchet stood by the wall.", "war")
    assert g and "bukan aksi" in g[0], g
    # aset salah jenis / file bebas / hilang FAIL
    g = validasi_kepung(
        entri("ponton", aset_ref=ASET_TERKUNCI["tanggul"]),
        VO["ponton"], "war")
    assert g and "bukan file terkunci persis" in g[0], g
    g = validasi_kepung(entri("ponton", aset_ref="bebas.png"),
                        VO["ponton"], "war")
    assert g and "bukan file terkunci persis" in g[0], g
    e = entri("ponton"); del e["aset_ref"]
    assert validasi_kepung(e, VO["ponton"], "war")
    # lonlat/tinggi invalid FAIL
    for kw in ({"lonlat": [999, 33]}, {"lonlat": None},
               {"tinggi": 0}, {"tinggi": -5},
               {"tinggi": "120"}, {"tinggi": None}):
        assert validasi_kepung(entri("ponton", **kw),
                               VO["ponton"], "war"), kw
    # ford: ter-render ditolak; skematik tercatat saja sah
    g = validasi_kepung({"jenis": "ford",
                         "kata_pemicu": "ford",
                         "lonlat": [44.0, 33.0], "tinggi": 60},
                        "They crossed at the ford.", "war")
    assert g and "BELUM ADA" in g[0], g
    assert validasi_ford_skematik(
        {"jenis": "ford", "kata_pemicu": "ford",
         "skematik": True},
        "They crossed at the ford.") == []
    g = validasi_ford_skematik(
        {"jenis": "ford", "kata_pemicu": "ford"},
        "They crossed at the ford.")
    assert g and "skematik" in g[0], g
    g = validasi_ford_skematik(
        {"jenis": "ford", "kata_pemicu": "ford",
         "skematik": True,
         "aset_ref": ASET_TERKUNCI["ponton"]},
        "They crossed at the ford.")
    assert g and "tidak boleh diklaim" in g[0], g
    # jenis asing ditolak
    assert validasi_kepung({"jenis": "api"}, "x", "war")
    print("PASS test_kepung_pakai: 3 jenis war/micro sah; "
          "kontinu/generik/tidak-di-vo/salah-aset/ford/"
          "lonlat/tinggi FAIL")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
