"""cek_asal_aset deterministik; mesin lama gagal dengan nama asetnya."""
import pathlib
import subprocess
import sys

ENV = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ENV / "review-qc/scripts"))
import cek_asal_aset as C  # noqa: E402

assert not C.ada_api("peta cease-fire 1260") and not C.ada_api("ceasefire")
assert C.ada_api("greek fire") and C.ada_api("pin-api")

C._baca_manifest = lambda path: [
    {"name": "x", "status": "locked"}, {"name": "x", "status": "test"},
    {"name": "x", "status": "superseded"}]
fails = []
C.cek_manifest_entri("a", {"aset": "x", "manifest": "m.json"}, "uji",
                     ".", fails)
assert len(fails) == 1 and "superseded" in fails[0], fails

if not (ENV.parents[2] / "engines").is_dir():
    r = subprocess.run(
        [sys.executable, str(ENV / "creator/scripts/render_peta_dunia_1258.py")],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    assert r.returncode and "engines/atlas-chronicle-1204" in r.stderr, r.stderr
print("PASS test_asal_aset_dan_mesin_lama")
