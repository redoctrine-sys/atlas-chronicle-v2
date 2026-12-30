#!/usr/bin/env python3
"""Satu still hanya masuk sekali per blok (Skipper 2026-12-30)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import shotplan_check as g  # noqa: E402

S = "scene-still/contoh.png"


def test_sekali_lolos():
    assert g.still_berulang([{"kode": "A", "aset_ref": S},
                             {"kode": "B", "aset_ref": ["panel.png"]}]) == {}


def test_masuk_lagi_dan_lewat_kartu_ditolak():
    hasil = g.still_berulang([
        {"kode": "A", "aset_ref": S}, {"kode": "B", "aset_ref": "peta.png"},
        {"kode": "C", "kartu": {"still_ref": S}}])
    assert hasil == {"contoh.png": ["A", "C"]}


if __name__ == "__main__":
    test_sekali_lolos()
    test_masuk_lagi_dan_lewat_kartu_ditolak()
    print("PASS test_still_berulang")
