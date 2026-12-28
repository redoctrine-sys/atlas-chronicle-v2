#!/usr/bin/env python3
"""Ukuran icon sebagai proporsi frame 1920x1080 — satu definisi.

Vonis Skipper 2026-12-28 20:27 WIB persis: "Pastikan ukuran dari
asset yang berupa icon seperti ship itu proporsional terhadsp
frame." Semua angka di bawah [TEST] sampai vonis mata Skipper,
bukan terkunci.

Ukuran dinyatakan shot-plan sebagai tinggi_frac (ship, shield:
tinggi icon / tinggi frame) atau lebar_frac (panah-gerak: lebar
badan panah di kepala / tinggi frame), bukan px absolut. Renderer
menghitung px = frac x tinggi frame. Jenis frame yang tidak ada
di tabel = icon itu tidak dipakai di zoom itu.

Troop TIDAK ada di sini: ukuran troop war/micro dipegang lane
paralel (maks 2x kastil war / 0,8x micro); modul ini tidak
menyentuhnya. Kepung, panah-contact, banner, city-pin memakai
rumah ukurannya sendiri (tidak diubah).
"""
import math

# jenis -> zoom -> (min, maks, anjuran) sebagai fraksi tinggi frame
PROPORSI = {
    "ship": {"kontinu": (0.035, 0.080, 0.055),
             "war": (0.050, 0.120, 0.080)},
    "shield": {"war": (0.040, 0.075, 0.056),
               "micro": (0.045, 0.090, 0.065)},
    "panah-gerak": {"kontinu": (0.005, 0.016, 0.010),
                    "war": (0.008, 0.022, 0.013),
                    "micro": (0.010, 0.028, 0.017)},
}
FIELD_UKURAN = {"ship": "tinggi_frac", "shield": "tinggi_frac",
                "panah-gerak": "lebar_frac"}
# Field px lepas yang ditolak supaya proporsi tidak dilompati.
FIELD_PX = ("tinggi", "tinggi_px", "lebar", "lebar_px", "ukuran_px")


def validasi_ukuran(jenis, entri, zoom_jenis):
    """-> daftar galat (kosong = sah)."""
    pita = PROPORSI[jenis].get(zoom_jenis)
    field = FIELD_UKURAN[jenis]
    if pita is None:
        return ["%s tidak dipakai di zoom %r; sah %s [TEST]"
                % (jenis, zoom_jenis, sorted(PROPORSI[jenis]))]
    galat = ["%s %s px absolut ditolak: ukuran icon wajib %s "
             "(proporsi frame 1920x1080)" % (jenis, f, field)
             for f in FIELD_PX if entri.get(f) is not None]
    v = entri.get(field)
    if not isinstance(v, (int, float)) or isinstance(v, bool) \
            or not math.isfinite(v):
        galat.append("%s %s %r hilang/bukan angka; anjuran %s "
                     "[TEST]" % (jenis, field, v, pita[2]))
    elif not pita[0] <= v <= pita[1]:
        galat.append("%s %s %s di luar batas %s..%s zoom %s [TEST]"
                     % (jenis, field, v, pita[0], pita[1], zoom_jenis))
    return galat
