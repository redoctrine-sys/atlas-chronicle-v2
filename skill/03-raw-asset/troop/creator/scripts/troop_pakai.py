#!/usr/bin/env python3
"""Validasi pemakaian blok troop (hanya beraksi) — dipakai gate
04 dan adapter. Aturan rumahnya ../troop-rules.md + 05
constraint-rules "Acting-troops law" [LOCKED 2026-12-24].

Tidak mengatur ukuran (dipegang lane paralel). Label vassal,
kontak terlihat sudah ditegakkan gate 04, tidak disalin."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]
                       / "kepung" / "creator" / "scripts"))
from kepung_pakai import kata_di_teks  # noqa: E402



def validasi_blok(pasukan, vo):
    """pasukan wujud blok: kata_pemicu aksinya ada di VO."""
    if kata_di_teks(pasukan.get("kata_pemicu"), vo):
        return []
    return ["pasukan %r blok kata_pemicu %r tidak ada di vo; blok "
            "hanya untuk pasukan yang aksinya dinarasikan"
            % (pasukan.get("pihak"), pasukan.get("kata_pemicu"))]
