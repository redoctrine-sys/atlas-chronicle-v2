"""CLI pohon_keluarga dengan contoh JSON sintetis."""
import pathlib
import subprocess
import sys
import tempfile

B = pathlib.Path(__file__).resolve().parents[2] / "creator"
SKRIP, CONTOH = B / "scripts/pohon_keluarga.py", B / "support/contoh-pohon-keluarga.json"


def jalan(*a):
    return subprocess.run([sys.executable, str(SKRIP), str(CONTOH), *a],
                          capture_output=True, text=True, encoding="utf-8")


r = jalan("--daftar")
assert r.returncode == 0 and r.stdout.split() == ["dasar"], r.stderr
with tempfile.TemporaryDirectory() as d:
    out = pathlib.Path(d) / "p.png"
    r = jalan("--keadaan", "dasar", "--out", str(out))
    assert r.returncode == 0 and out.stat().st_size > 0, r.stderr
    r = jalan("--keadaan", "tidak-ada", "--out", str(out) + "x.png")
    assert r.returncode == 1 and "FAIL" in r.stderr, r.stderr
print("PASS test_pohon_cli")
