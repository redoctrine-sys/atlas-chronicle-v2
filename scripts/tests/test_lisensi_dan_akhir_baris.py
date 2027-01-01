"""Celah catatan "belum dicatat" bukan lisensi buruk; sha teks = LF."""
import hashlib
import json
import pathlib
import sys
import tempfile
import types

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]
                       / "skill/03-raw-asset"))
import asset_manifest as A  # noqa: E402

ok = lambda t: A.licence_state({"licence": t})[0]
assert ok("own work; prompt belum dicatat") == "ok"
assert ok("own work; lisensi belum jelas") == "fail"
assert ok("generative image, lisensi model belum dicatat") == "fail"
assert ok("belum diketahui") == "fail"

with tempfile.TemporaryDirectory() as d:
    f = pathlib.Path(d) / "a.json"
    f.write_bytes(b"{}\r\n")
    a = types.SimpleNamespace(
        manifest=str(pathlib.Path(d) / "MANIFEST.json"), daftar=str(f),
        cara="perintah uji", cara_berkas=None, licence="own work",
        status="UJI", source="uji", siapa="uji", tanggal="2027-01-01",
        diminta="uji", alat="uji", versi_repo="abcdef1",
        diperiksa="uji otomatis", gambar_ai=False, jenis_base="")
    assert A.daftar(a) == []
    e = json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))[0]
    assert e["size"] == 3 and e["sha256"] == hashlib.sha256(b"{}\n").hexdigest()
    assert A.verify_asset_file(str(f), e) is None
print("PASS test_lisensi_dan_akhir_baris")
