#!/usr/bin/env python3
"""Gate 08 beat lengkap: inventaris/SFX hilang di adapter (6 temuan
bukti prolog 2026-12-28) wajib FAIL."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]
                       / "review-qc/scripts"))
from gate_beat_gabungan import periksa  # noqa: E402


def main():
    cue = {"cue": "zoom-peta", "detik": 0.65, "file": "audio/sfx.wav"}
    plan = {"kode": "P-02", "sfx": {"terpasang": True,
                                    "direncanakan": [cue]},
            "inventaris_aset": {"environment": {"status": "dipakai",
                                                "ref": "x"}}}
    lama = {"kode": "P-02"}
    pesan = " ".join(m for _g, m in periksa(plan, lama))
    assert "tidak dibawa adapter" in pesan
    assert "tanpa inventaris_aset" in pesan and "tanpa sfx" in pesan
    baru = dict(lama, sfx=plan["sfx"],
                inventaris_aset=plan["inventaris_aset"])
    pesan = " ".join(m for _g, m in periksa(
        plan, baru, {"cue_sfx": []}))  # cue dikarang
    assert "tidak ada di deklarasi render" in pesan
    print("PASS test_gate_beat_gabungan")


if __name__ == "__main__":
    main()
