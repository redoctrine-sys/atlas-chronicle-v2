#!/usr/bin/env python3
"""Tes jejak dotted banner kain (vonis Skipper 2026-12-28 16:32)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]
                       / "creator" / "scripts"))
from PIL import Image  # noqa: E402
from jejak_banner import (JARAK_TITIK, LENGKUNG, RADIUS_TITIK,  # noqa: E402
                          gambar_jejak, validasi_jejak)
# Angka model terkunci Skipper 2026-12-28 16:42 "Nice kunci"
# atas contoh sha 608daf71; berubah hanya dengan vonis baru.
assert (RADIUS_TITIK, JARAK_TITIK, LENGKUNG) == (9, 31, 0.12)

VO = "The army marched from Hamadan toward Baghdad and Khuzistan."
OK = {"dari": {"jenis": "kota-utama", "nama": "Hamadan",
               "lonlat": [48.51, 34.80]},
      "ke": {"jenis": "kota-utama", "nama": "Baghdad",
             "lonlat": [44.36, 33.31]}}
assert validasi_jejak(OK, VO)
# wilayah-naskah sah bila disebut VO, FAIL bila tidak
w = {"dari": OK["dari"],
     "ke": {"jenis": "wilayah-naskah", "nama": "Khuzistan",
            "lonlat": [48.7, 31.3]}}
assert validasi_jejak(w, VO)
for buruk in (
        {"dari": {"jenis": "desa", "nama": "X", "lonlat": [0, 0]},
         "ke": OK["ke"]},
        {"dari": OK["dari"],
         "ke": {"jenis": "wilayah-naskah", "nama": "Fars",
                "lonlat": [52.5, 29.6]}},
        {"dari": {"jenis": "kota-utama", "nama": "Hamadan"},
         "ke": OK["ke"]}):
    try:
        validasi_jejak(buruk, VO)
        raise AssertionError(f"seharusnya FAIL: {buruk}")
    except ValueError:
        pass
# draw-on: fraksi 0 tanpa titik merah, fraksi 1 ujung = tujuan
im = Image.new("RGBA", (960, 540), (220, 205, 175, 255))
u0 = gambar_jejak(im, (800, 150), (480, 300), 0.0)
assert u0 == (800, 150)
im2 = Image.new("RGBA", (960, 540), (220, 205, 175, 255))
u1 = gambar_jejak(im2, (800, 150), (480, 300), 1.0)
assert u1 == (480, 300)
merah = sum(1 for px in im2.getdata() if px[:3] == (178, 34, 34))
assert merah > 200, merah
print("test_jejak_banner PASS")

# Banner-CoA-konsistensi [TERKUNCI Skipper 2026-12-28 16:44 WIB]
from jejak_banner import validasi_banner_unit  # noqa: E402


def _unit(unit_id, negara, warna, logo, bentuk="swallowtail"):
    return {"wujud": "banner", "unit_id": unit_id, "negara": negara,
            "banner": {"bentuk": bentuk, "warna_kain": warna,
                       "tekstur": "polos", "layer1_ref": f"l1-{logo}",
                       "layer2_ref": logo, "coa_id": logo,
                       "checklist_coa": True,
                       "sumber_coa": "coa"}}


# sah: unit sama konsisten + negara sama warna sama logo beda
assert validasi_banner_unit([
    _unit("u1", "mongol", "merah", "coa-a"),
    _unit("u1", "mongol", "merah", "coa-a"),
    _unit("u2", "mongol", "merah", "coa-b"),
    _unit("u3", "abbasid", "hitam", "coa-c")])
for buruk in (
        # unit sama ganti banner tengah episode
        [_unit("u1", "mongol", "merah", "coa-a"),
         _unit("u1", "mongol", "merah", "coa-b")],
        # dua unit banner identik
        [_unit("u1", "mongol", "merah", "coa-a"),
         _unit("u2", "abbasid", "merah", "coa-a")],
        # negara sama warna beda
        [_unit("u1", "mongol", "merah", "coa-a"),
         _unit("u2", "mongol", "biru", "coa-b")],
        # negara sama logo sama
        [_unit("u1", "mongol", "merah", "coa-a"),
         _unit("u2", "mongol", "merah", "coa-a", bentuk="shield")],
        # banner tanpa checklist CoA
        [{**_unit("u1", "mongol", "merah", "coa-a"),
          "banner": {**_unit("u1", "mongol", "merah", "coa-a")["banner"],
                     "checklist_coa": False}}],
        [{**_unit("u1", "mongol", "merah", "coa-a"),
          "banner": {k: v for k, v in
                     _unit("u1", "mongol", "merah", "coa-a")["banner"].items()
                     if k != "coa_id"}}]):
    try:
        validasi_banner_unit(buruk)
        raise AssertionError(f"seharusnya FAIL: {buruk}")
    except ValueError:
        pass
# B4/C1: banner kain Mamluk sumber wajib flag (PARTIES EU4)
try:
    validasi_banner_unit([_unit("u9", "mamluk", "hijau", "coa-m")])
    raise AssertionError("mamluk sumber coa seharusnya FAIL")
except ValueError:
    pass
_m = _unit("u9", "mamluk", "hijau", "coa-m")
_m["banner"]["sumber_coa"] = "flag"
assert validasi_banner_unit([_m])
print("test_banner_coa_konsistensi PASS")
