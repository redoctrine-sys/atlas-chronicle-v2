#!/usr/bin/env python3
"""Validasi leader shield sebagai token di peta — satu definisi
gate 04 / adapter / renderer. Aturan rumahnya ../shield-rules.md
dan environment §1A (war/micro saja, samping formasi troop).
Fail-closed. Tidak mengurus daftar izin flag (lane lain)."""
import os
import pathlib
import sys

_HERE = pathlib.Path(__file__).resolve().parent
_R = _HERE.parents[2]
for _p in (_HERE, _R, _R / "kepung" / "creator" / "scripts"):
    sys.path.insert(0, str(_p))
from ikon_proporsi import validasi_ukuran  # noqa: E402
from kepung_pakai import kata_di_teks, lonlat_sah  # noqa: E402
from shield_flag_coa import (PARTIES, out_name,  # noqa: E402
                             validasi_coa_party)

ZOOM_SAH = ("war", "micro")
# Kredit ganda wajib [LOCKED Skipper 2026-12-26].
KREDIT = {"coa": "Coat of arms (c) Paradox Interactive, via ck3db.com",
          "flag": "Flag (c) Paradox Interactive, via eu4db.com"}


def token(pihak):
    return "skill/03-raw-asset/shield/result/" + out_name(pihak)


def aset_sah(pihak, ref):
    return pihak in PARTIES and isinstance(ref, str) and \
        os.path.basename(ref.strip()) == out_name(pihak)


def validasi_shield(entri, vo, zoom_jenis, pasukan=(),
                    aset_field="aset_ref"):
    if not isinstance(entri, dict):
        return ["simbol shield %r bukan objek" % (entri,)]
    pihak = str(entri.get("pihak") or "").strip().lower()
    galat = []
    if zoom_jenis not in ZOOM_SAH:
        galat.append("leader shield zoom %r ditolak: war/micro saja "
                     "(environment §1A)" % (zoom_jenis,))
    else:
        galat += validasi_ukuran("shield", entri, zoom_jenis)
    if pihak not in PARTIES:
        galat.append("shield pihak %r tidak terpetakan di PARTIES; "
                     "tidak dikarang" % entri.get("pihak"))
        return galat
    if not any(isinstance(p, dict) and p.get("wujud") == "blok"
               and str(p.get("pihak") or "").strip().lower() == pihak
               for p in pasukan):
        galat.append("shield %s tanpa pasukan wujud blok pihak yang "
                     "sama; shield komponen, tidak berdiri sendiri"
                     % pihak)
    err = validasi_coa_party(pihak, out_name(pihak),
                             entri.get("sumber_coa"))
    if err:
        galat.append("shield %s" % err)
    if not kata_di_teks(entri.get("kata_pemicu"), vo):
        galat.append("shield %s kata_pemicu %r tidak ada di vo"
                     % (pihak, entri.get("kata_pemicu")))
    if not aset_sah(pihak, entri.get(aset_field)):
        galat.append("shield %s %s %r bukan token terkunci persis %s"
                     % (pihak, aset_field, entri.get(aset_field),
                        token(pihak)))
    if not lonlat_sah(entri.get("lonlat")):
        galat.append("shield %s lonlat %r invalid"
                     % (pihak, entri.get("lonlat")))
    return galat
