#!/usr/bin/env python3
"""Validasi pemakaian panah-gerak — satu definisi gate 04 /
adapter / renderer. Aturan rumahnya ../panah-gerak-rules.md
"Kapan dipakai". Fail-closed. Murni data, tanpa PIL."""
import os
import pathlib
import sys

_R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(_R))
sys.path.insert(0, str(_R / "kepung" / "creator" / "scripts"))
from ikon_proporsi import validasi_ukuran  # noqa: E402
from kepung_pakai import (kata_di_teks, lonlat_sah, _frasa_di,  # noqa: E402
                          _num)

TIPE = ("serang", "flank", "mundur", "rout", "tembakan")
JENIS = tuple("panah-" + t for t in TIPE)
ZOOM_SAH = ("kontinu", "war", "micro")
MAKS_PER_PIHAK = 2  # rumah: rigging-rules 05 [TEST 2026-12-23]
ASET = {"panah-" + t: "skill/03-raw-asset/panah-gerak/result/"
        "20261226-umum-icons-tokens-panah-gerak-%s-alpha.png" % t
        for t in TIPE}
KATA = {
    "serang": ("menyerang", "menyerbu", "maju", "attacked", "rode out",
               "charged", "advanced"),
    "flank": ("memutar", "mengapit", "mengepung", "flanked",
              "encircled"),
    "mundur": ("mundur", "menarik diri", "withdrew", "retreated"),
    "rout": ("kocar-kacir", "melarikan diri", "kabur", "lari",
             "broke", "fled", "routed"),
    "tembakan": ("menembak", "tembakan", "hujan panah", "volley",
                 "shot"),
}


def aset_sah(jenis, ref):
    return jenis in ASET and isinstance(ref, str) and \
        os.path.basename(ref.strip()) == os.path.basename(ASET[jenis])


def validasi_panah(entri, vo, zoom_jenis, kontak=False,
                   aset_field="aset_ref"):
    if not isinstance(entri, dict) or entri.get("jenis") not in JENIS:
        return ["simbol panah %r tidak dikenal" % (entri,)]
    jenis = entri["jenis"]
    tipe = jenis[len("panah-"):]
    galat = []
    if zoom_jenis not in ZOOM_SAH:
        galat.append("%s zoom %r ditolak: tidak di world/prolog/rel"
                     % (jenis, zoom_jenis))
    else:
        galat += validasi_ukuran("panah-gerak", entri, zoom_jenis)
    kata = entri.get("kata_pemicu")
    if not kata_di_teks(kata, vo):
        galat.append("%s kata_pemicu %r tidak ada di vo; bila VO "
                     "tidak menyatakan gerak, jangan gambar panah"
                     % (jenis, kata))
    elif not any(_frasa_di(k, kata) for k in KATA[tipe]):
        galat.append("%s kata_pemicu %r bukan gerak %s %s"
                     % (jenis, kata, tipe, list(KATA[tipe])))
    if not isinstance(entri.get("pihak"), str) or not entri["pihak"]:
        galat.append("%s tanpa pihak (batas %d panah per pihak)"
                     % (jenis, MAKS_PER_PIHAK))
    rute = entri.get("rute")
    if not isinstance(rute, list) or len(rute) < 2 or \
            not all(lonlat_sah(p) for p in rute):
        galat.append("%s rute wajib >=2 titik lonlat sah; tanpa rute "
                     "tidak ada panah" % jenis)
    rgb = entri.get("warna_rgb")
    if not (isinstance(rgb, (list, tuple)) and len(rgb) == 3
            and all(_num(c) and 0 <= c <= 255 for c in rgb)):
        galat.append("%s warna_rgb wajib [r,g,b] (data shot)" % jenis)
    sk = entri.get("schematic", entri.get("skematik"))
    if not isinstance(sk, bool):
        galat.append("%s wajib schematic: true|false dinyatakan" % jenis)
    elif sk is False and not (isinstance(entri.get("sumber_rute"), str)
                              and entri["sumber_rute"].strip()):
        galat.append("%s schematic false tanpa sumber_rute: rute tak "
                     "terverifikasi tidak boleh diklaim persis" % jenis)
    if tipe == "rout" and not kontak:
        galat.append("panah-rout tanpa kontak di beat: rout hanya "
                     "sesudah kontak")
    if not aset_sah(jenis, entri.get(aset_field)):
        galat.append("%s %s %r bukan spesimen terkunci persis %s"
                     % (jenis, aset_field, entri.get(aset_field),
                        ASET[jenis]))
    return galat


def validasi_jumlah(daftar):
    """Maksimal 2 panah gerak per pihak pada saat yang sama."""
    n = {}
    for e in daftar:
        if isinstance(e, dict) and e.get("jenis") in JENIS:
            p = str(e.get("pihak"))
            n[p] = n.get(p, 0) + 1
    return ["pihak %r %d panah gerak > %d" % (p, c, MAKS_PER_PIHAK)
            for p, c in sorted(n.items()) if c > MAKS_PER_PIHAK]
