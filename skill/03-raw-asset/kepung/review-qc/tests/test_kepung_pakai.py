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
from kepung_pakai import (ASET_TERKUNCI, validasi_ford_skematik,  # noqa: E402
                          validasi_kepung)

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


def main():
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
    sys.exit(main())
