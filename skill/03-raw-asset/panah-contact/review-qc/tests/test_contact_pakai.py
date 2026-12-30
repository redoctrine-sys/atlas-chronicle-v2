#!/usr/bin/env python3
"""Tes contact_pakai (satu definisi gate 04/adapter/renderer), vonis
Skipper 2026-12-28 20:07 "Oke. Minya sonnet terapkan ini dan saran
penerapan flag". Stdlib saja."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(
    HERE, "..", "..", "creator", "scripts")))
from contact_pakai import (ASET_TERKUNCI, KATA_KONTAK,  # noqa: E402
                           bertumpuk, entri_manifest, kotak_tanda,
                           validasi_pasangan, validasi_tanda)

VO = "The two armies clashed."


def entri(**kw):
    e = {"jenis": "contact", "kata_pemicu": "clashed",
         "pihak": ["A", "B"], "lonlat": [44.3, 33.3],
         "aset_ref": ASET_TERKUNCI}
    e.update(kw)
    return e


def gagal(galat, potongan):
    assert any(potongan in g for g in galat), (potongan, galat)


def main():
    assert validasi_tanda(entri(), VO, "war", ["A", "B"]) == []
    assert validasi_tanda(entri(tinggi=96), VO, "micro") == []
    for k in KATA_KONTAK:
        assert validasi_tanda(entri(kata_pemicu=k),
                              "They %s there." % k, "war") == [], k
    for z in ("kontinu", "rel", None):
        gagal(validasi_tanda(entri(), VO, z), "war/micro saja")
        gagal(validasi_pasangan(True, True, z), "war/micro saja")
    gagal(validasi_pasangan(True, False, "war"), "kontak true but")
    gagal(validasi_pasangan(False, True, "war"), "tanpa kontak")
    assert validasi_pasangan(False, False, "kontinu") == []
    assert validasi_pasangan(True, True, "war") == []
    for kata in ("marched", "approached", "besieged", "marched to meet"):
        gagal(validasi_tanda(entri(kata_pemicu=kata),
                             "The army %s them." % kata, "war"),
              "bukan kata kontak")
    for kata, vo in (
            ("won", "The caliph's commander rode out against the Mongols, "
                    "and won."),
            ("won", "He won the battle in one day."),
            ("won", "They won at Ain Jalut."),
            ("attacked", "Before dawn they attacked."),
            ("attacked", "At daybreak, they attacked."),
            ("attacked", "They never attacked at night, but at dawn, they "
                         "attacked.")):
        assert validasi_tanda(entri(kata_pemicu=kata), vo, "war") == [], vo
    for kata, vo, sebab in (
            ("won", "Kublai won the throne.", "bukan pertempuran"),
            ("won", "He won over the nobles.", "bukan pertempuran"),
            ("won", "Neither side had almost won.", "tidak terjadi"),
            ("won", "Had they won, the road was open.", "tidak terjadi"),
            ("attacked", "They never attacked.", "tidak terjadi"),
            ("attacked", "The Mongols didn't, and hadn\u2019t attacked.",
             "tidak terjadi")):
        gagal(validasi_tanda(entri(kata_pemicu=kata), vo, "war"), sebab)
    gagal(validasi_tanda(entri(kata_pemicu="fought"), VO, "war"),
          "tidak ada di vo")
    for pihak in (["A"], ["A", "a"], ["A", "B", "C"], None):
        gagal(validasi_tanda(entri(pihak=pihak), VO, "war"),
              "dua pihak")
    gagal(validasi_tanda(entri(), VO, "war", ["A"]),
          "tidak ada di pasukan")
    for ref in ("x-lingkaran-alpha.png",
                "skill/03-raw-asset/panah-contact/result/"
                "20261226-umum-panah-contact-x-lingkaran-alpha.png",
                "skill/03-raw-asset/kepung/result/"
                "20261226-umum-kepung-ponton-alpha.png", None):
        gagal(validasi_tanda(entri(aset_ref=ref), VO, "war"),
              "bukan PNG pedang silang")
    gagal(validasi_tanda(entri(lonlat=None), VO, "war"), "posisi pusat")
    gagal(validasi_tanda(entri(tinggi=0), VO, "war"), "tinggi")
    assert kotak_tanda([100, 100], 72) == (64, 64, 136, 136)
    assert bertumpuk((0, 0, 10, 10), (9, 9, 20, 20))
    assert not bertumpuk((0, 0, 10, 10), (10, 0, 20, 10))
    assert len(entri_manifest()["sha256"]) == 64
    print("PASS test_contact_pakai")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
