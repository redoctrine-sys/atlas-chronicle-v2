#!/usr/bin/env python3
"""Audit B9: TIDAK BERLAKU hanya bila plan membuktikannya."""
import json
import os
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]
                       / "review-qc/scripts"))
from checklist_pra_tampil import (periksa, sha256_berkas,  # noqa: E402
                                  tulis_hasil)

KUNCI = "kepung-aturan-pakai-renderer"
with tempfile.TemporaryDirectory() as t:
    def plan(beat):
        p = os.path.join(t, "plan.json")
        with open(p, "w", encoding="utf-8") as f:
            json.dump({"beats": [beat]}, f)
        return ("plan.json", sha256_berkas(p), {"beats": [beat]})

    sha = "a" * 64
    teks = tulis_hasil({}, {}, sha, plan=plan({"kode": "A"}))
    assert KUNCI + ": TIDAK BERLAKU [skrip]" in teks, teks
    kurang, _f, belum = periksa(teks, sha, t)
    assert KUNCI not in kurang + belum
    assert "claim-test-frame" in belum  # butir lain tetap tidak lulus
    # plan diganti / memakai kepung = ditolak
    plan({"kode": "A", "kepung": [1]})
    assert KUNCI in periksa(teks, sha, t)[0]
    teks2 = tulis_hasil({}, {}, sha, plan=plan({"kode": "A", "kepung": [1]}))
    assert KUNCI + ": TIDAK DIUKUR" in teks2
    # ketik tangan pada butir yang tidak boleh N/A
    ketik = teks.replace("sungai-garis: TIDAK DIUKUR", "sungai-garis: TIDAK BERLAKU")
    plan({"kode": "A"})
    assert "sungai-garis" in periksa(ketik, sha, t)[0]
print("PASS test_checklist_tak_berlaku")
