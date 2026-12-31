#!/usr/bin/env python3
"""Pihak tambahan episode baru dari data, dipakai tiga registry PARTIES
(shield_flag_coa.py, shield.py, banner_coa.py). Isi
../support/pihak-tambahan.json; kunci berawalan "_" diabaikan:

  "nama-pihak": {"game": "ck3"|"eu4", "file": "<berkas coa/flag>",
                 "note": "...", "field": [r, g, b], "kunci": "<vonis>"}

Tanpa "kunci" lambangnya UJI (belum dinilai Skipper).
"""
import json
import os
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "support" / "pihak-tambahan.json"


def muat(terpakai):
    """{pihak: entri}. `terpakai` = pihak bawaan; data tidak boleh
    menimpanya (warna/lambang terkunci)."""
    data = json.loads(Path(os.environ.get("ATLAS_PIHAK_DATA") or DATA)
                      .read_text(encoding="utf-8"))
    out = {}
    for pihak, e in data.items():
        if pihak.startswith("_"):
            continue
        if pihak in terpakai:
            raise ValueError("pihak-tambahan: %r sudah ada di registry bawaan" % pihak)
        rgb = e.get("field")
        if e.get("game") not in ("ck3", "eu4") or not e.get("file") \
                or not (isinstance(rgb, list) and len(rgb) == 3):
            raise ValueError("pihak-tambahan: %r wajib game ck3/eu4, file, field [r,g,b]" % pihak)
        out[pihak] = e
    return out
