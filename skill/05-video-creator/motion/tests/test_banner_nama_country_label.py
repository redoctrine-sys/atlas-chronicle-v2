#!/usr/bin/env python3
"""Tes banner-nama country label world map zoom.

Vonis Skipper 2026-12-28 17:06: "Besarkan 20%. Ini nanti
kamu mengganti font sebelumnya kan? Jadi tinggal kamu link
raw asset banner ini ke positioning nama negara sebelumnya
kan?" Ya: sprite label kelas negara = plakat banner-nama
raw asset terkunci + CoA, positioning lonlat label negara
shot-plan; wilayah/laut tetap teks polos.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "creator", "scripts"))
from grammar_temporal_30s import _sprite_label  # noqa: E402

BN = {"party": "abbasid", "coa_id": "shield-abbasid-flag-coa",
      "checklist_coa": True, "sumber_coa": "coa",
      "line": [45, 105, 185], "lebar_px": 336}


def gagal(fn):
    try:
        fn()
    except ValueError:
        return True
    return False


def main():
    im = _sprite_label("negara", "ABBASID CALIPHATE", 2000,
                       banner_nama=BN)
    # Plakat 336px + padding CoA kiri: sprite lebih lebar
    # dari plakat, tinggi plakat ~69px + CoA menonjol.
    assert 336 < im.width < 460, im.size
    assert 90 < im.height < 160, im.size
    # +20% dari 50%: lebar 280 -> 336 sprite ikut membesar.
    kecil = _sprite_label("negara", "ABBASID CALIPHATE", 2000,
                          banner_nama=dict(BN, lebar_px=280))
    assert im.width > kecil.width
    # Negatif: tanpa checklist CoA / coa_id / lebar.
    assert gagal(lambda: _sprite_label(
        "negara", "X", 2000,
        banner_nama=dict(BN, checklist_coa=False)))
    assert gagal(lambda: _sprite_label(
        "negara", "X", 2000, banner_nama=dict(BN, coa_id="")))
    assert gagal(lambda: _sprite_label(
        "negara", "X", 2000, banner_nama=dict(BN, lebar_px=0)))
    # Tanpa sumber_coa bahan sumber tidak dinyatakan: FAIL.
    assert gagal(lambda: _sprite_label(
        "negara", "X", 2000,
        banner_nama={k: v for k, v in BN.items()
                     if k != "sumber_coa"}))
    # B4/C1: coa_id/sumber_coa cocok PARTIES shield_flag_coa.
    # Mamluk sumber flag EU4, berlabel coa FAIL; coa_id party
    # lain FAIL; party tak terpetakan FAIL.
    assert gagal(lambda: _sprite_label(
        "negara", "MAMLUKS", 2000,
        banner_nama=dict(BN, party="mamluk",
                         coa_id="MAM-mamluks.png",
                         sumber_coa="coa")))
    assert gagal(lambda: _sprite_label(
        "negara", "X", 2000,
        banner_nama=dict(BN, coa_id="shield-mongol")))
    assert gagal(lambda: _sprite_label(
        "negara", "X", 2000,
        banner_nama=dict(BN, party="khwarezm",
                         coa_id="shield-khwarezm")))
    # Wilayah/laut tidak jadi plakat, tetap teks polos.
    assert gagal(lambda: _sprite_label(
        "geografi", "Syria", 2000, banner_nama=BN))
    geo = _sprite_label("geografi", "Syria", 2000)
    assert geo.width < 200, geo.size
    # Negara tanpa banner_nama tetap jalur teks lama
    # (gate 04 yang mewajibkan di zoom-in, bukan renderer).
    polos = _sprite_label("negara", "ABBASID CALIPHATE", 2000)
    assert polos.height < im.height
    print("PASS test_banner_nama_country_label")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
