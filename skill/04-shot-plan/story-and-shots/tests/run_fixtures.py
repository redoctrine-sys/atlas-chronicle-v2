#!/usr/bin/env python3
"""Fixture gate: good manifest is HELD only by pending Rel item 5;
bad and Opus-review manifests FAIL on each named gap."""
import pathlib, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
CHECK = HERE.parent / "review-qc" / "scripts" / "shotplan_check.py"
def run(name, *extra):
    r = subprocess.run([sys.executable, "-I", str(CHECK), "--manifest", str(HERE / name), *extra],
                       capture_output=True, text=True)
    return r.returncode, r.stdout
def main():
    rc, out = run("fixture-good.json", "--stage", "sheet")
    assert rc == 0 and "PASS" in out, out
    rc, out = run("fixture-good.json")
    assert rc == 2 and "NOT MEASURED" in out and "FAIL" not in out, out
    rc, out = run("fixture-bad.json")
    assert rc == 1, out
    for n in ("orphan", "superseded", "kata_pemicu", "fallback", "idle+no contact", "teks_layar"):
        assert n in out, (n, out)
    rc, out = run("fixture-opus.json")
    assert rc == 1, out
    for n in ("rel_checklist.background", "baris_wajib", "celah_aset", "teks_layar must be list",
              "fallback must be integer 0", "durasi_detik", "zoom.kata_pemicu", "first beat must be"):
        assert n in out, (n, out)
    print("fixtures: 3/3 PASS")
    return 0
if __name__ == "__main__":
    sys.exit(main())
