#!/usr/bin/env python3
"""Validasi pemakaian ship — satu definisi gate 04 / adapter /
renderer (pola kepung_pakai). Aturan rumahnya ../ship-rules.md
"Kapan dipakai". Fail-closed. Murni data, tanpa PIL."""
import os
import pathlib
import sys

_R = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(_R))
sys.path.insert(0, str(_R / "kepung" / "creator" / "scripts"))
from ikon_proporsi import validasi_ukuran  # noqa: E402
from kepung_pakai import kata_di_teks, lonlat_sah, _frasa_di  # noqa: E402

ASET = ("skill/03-raw-asset/ship/result/"
        "20261226-umum-ship-single-generatif-alpha.png")
ZOOM_SAH = ("kontinu", "war")
# [TEST] batas jumlah kapal tunggal yang diulang untuk armada.
ARMADA_MAKS = 7
KATA_LAUT = ("kapal", "armada", "berlayar", "pelayaran",
             "menyeberangi laut", "fleet", "ship", "sailed",
             "crossed the sea", "naval")


def titik(entri):
    """Daftar lonlat kapal: armada[] atau satu lonlat."""
    armada = entri.get("armada")
    if armada is None:
        return [entri.get("lonlat")]
    return list(armada) if isinstance(armada, list) else []


def aset_sah(ref):
    return isinstance(ref, str) and \
        os.path.basename(ref.strip()) == os.path.basename(ASET)


def validasi_kapal(entri, vo, zoom_jenis, aset_field="aset_ref"):
    if not isinstance(entri, dict):
        return ["simbol kapal %r bukan objek" % (entri,)]
    galat = []
    if zoom_jenis not in ZOOM_SAH:
        galat.append("kapal zoom %r ditolak: armada di zoom "
                     "kontinu/war saja [TEST]" % (zoom_jenis,))
    else:
        galat += validasi_ukuran("ship", entri, zoom_jenis)
    kata = entri.get("kata_pemicu")
    if not kata_di_teks(kata, vo):
        galat.append("kapal kata_pemicu %r tidak ada di vo; kapal "
                     "hanya bila armada/pelayaran dinarasikan" % (kata,))
    elif not any(_frasa_di(k, kata) for k in KATA_LAUT):
        galat.append("kapal kata_pemicu %r bukan armada/pelayaran/"
                     "aksi laut %s" % (kata, list(KATA_LAUT)))
    if not aset_sah(entri.get(aset_field)):
        galat.append("kapal %s %r bukan file single ship terkunci %s"
                     % (aset_field, entri.get(aset_field), ASET))
    pts = titik(entri)
    if not 1 <= len(pts) <= ARMADA_MAKS or \
            not all(lonlat_sah(p) for p in pts):
        galat.append("kapal lonlat/armada wajib 1..%d titik lonlat "
                     "sah [TEST]" % ARMADA_MAKS)
    return galat
