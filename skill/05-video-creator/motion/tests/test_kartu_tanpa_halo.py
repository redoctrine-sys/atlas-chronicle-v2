#!/usr/bin/env python3
"""Kartu di peta wajib ditandai tanpa_halo di MANIFEST [LOCKED user 2026-12-31]."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "creator" / "scripts"))
import plan_ke_beat as p  # noqa: E402


class Palsu:
    assets = {}

    def __init__(self, entri):
        self.entri = entri

    def resolve(self, *a, **k):
        return "x.png", self.entri, "test"

    def _asal(self, *a):
        pass

    def _label_ai(self, *a):
        pass


beat = {"kartu_peta": {"kartu_ref": "k.png", "potong": [0, 0, 1, 1], "nama_detik": 4, "vo_selesai_detik": 8},
        "durasi_detik": 10, "zoom": {"mulai_detik": 0.5, "durasi_detik": 2}}
try:
    p.Adapter.kartu_peta(Palsu({}), "B1", beat, {})
    raise SystemExit("FAIL: kartu tanpa tanda diterima")
except p.TolakBeat as e:
    assert "tanpa_halo" in str(e), e
assert p.Adapter.kartu_peta(Palsu({"tanpa_halo": True}), "B1", beat, {})["kartu_peta"]["aset"] == "x.png"
print("PASS test_kartu_tanpa_halo")
