#!/usr/bin/env python3
"""Uji pihak tambahan dari data: masuk ke tiga registry, dilaporkan cek_pihak."""
import json
import os
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as d:
    f = Path(d) / "pihak.json"
    f.write_text(json.dumps({"uji-pihak": {"game": "eu4", "file": "X.png", "field": [1, 2, 3]}}),
                 encoding="utf-8")
    os.environ["ATLAS_PIHAK_DATA"] = str(f)
    sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "creator" / "scripts"))
    import cek_pihak as c
    import pihak_data

    assert c.kurang(["uji-pihak", "mongol"]) == {}
    assert "uji-pihak" in c.shield_flag_coa.PIHAK_UJI
    assert c.banner_coa.PARTIES["uji-pihak"] == (1, 2, 3) and "uji-pihak" in c.banner_coa.EU4
    assert c.shield_flag_coa.out_name("uji-pihak").startswith("20261229-umum-")
    assert c.banner_coa.out_name("uji-pihak").startswith("20261229-umum-")
    assert c.banner_coa.out_name("mongol").startswith("20261226-baghdad-")
    assert c.kurang(["tidak-ada"]) == {"tidak-ada": list(c.REGISTRY)}
    assert c.main(["tidak-ada"]) == 1
    try:
        pihak_data.muat({"uji-pihak"})
        raise AssertionError("timpa pihak bawaan harus ditolak")
    except ValueError:
        pass
print("PASS test_pihak_tambahan")
