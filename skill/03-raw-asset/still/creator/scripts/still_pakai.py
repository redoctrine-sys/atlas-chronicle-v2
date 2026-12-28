#!/usr/bin/env python3
"""Validasi beat still fullscreen — satu definisi adapter dan
renderer. Leader-line rel ada di pembuka blok
(rel-timeline/creator/scripts/rel_blok.py), bukan di still."""

MODE_DIDUKUNG = "fullscreen"
FRAME = (1920, 1080)
CROP_MAKS = 0.10  # [TEST] bagian gambar maksimal yang terpotong
LEBAR_MIN = 1280  # [TEST]


def validasi_ukuran_gambar(w, h):
    """Cover-crop ke 16:9; potongan besar ditolak, tidak diam."""
    r, f = w / h, FRAME[0] / FRAME[1]
    hilang = 1 - min(r / f, f / r)
    if hilang > CROP_MAKS:
        return ["still %dx%d: cover-crop 16:9 memotong %.0f%% > "
                "%.0f%% [TEST]" % (w, h, hilang * 100, CROP_MAKS * 100)]
    if w < LEBAR_MIN:
        return ["still %dx%d lebar < %d, terlalu kecil untuk "
                "fullscreen [TEST]" % (w, h, LEBAR_MIN)]
    return []
