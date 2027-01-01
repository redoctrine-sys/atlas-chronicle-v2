#!/usr/bin/env python3
"""api_world bisa diimpor tanpa prolog.json / mesin lama; gagal baru saat dipakai."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "creator" / "scripts"))
import api_world

assert api_world.IDS[-1] == "baghdad" and len(api_world.TEMPAT) == 11
api_world.PROLOG_JSON = "tidak-ada/prolog.json"
for pakai in (lambda: api_world.status("P12"), lambda: api_world.BEAT):
    try:
        pakai()
    except FileNotFoundError as e:
        assert "prolog.json" in str(e) and "pemilik" in str(e), e
    else:
        raise AssertionError("harus gagal")
try:
    api_world.posisi("baghdad")
except (ImportError, OSError):   # mesin lama tidak ada di repo
    pass
print("OK")
