#!/usr/bin/env python3
"""Fixtures for cue_check.py and ledger_check.py. Exit 1 on any mismatch."""
import hashlib, json, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
def run(script, *args):
    r = subprocess.run([sys.executable, "-I", str(ROOT / script), *args],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr
def main():
    ok = True
    with tempfile.TemporaryDirectory() as td:
        td = pathlib.Path(td)
        good = [{"anchor": "S07+0.4", "trigger": "first lightning flash", "kind": "SFX",
                 "description": "one distant thunder roll, no rain", "seconds": 54},
                {"anchor": "JN1", "trigger": "act boundary summary ends", "kind": "HENING",
                 "description": "bed and SFX drop, VO stops", "duration_s": 3}]
        bad = [{"anchor": "54s", "trigger": "", "kind": "BOOM", "description": ""},
               {"anchor": "B1-01", "trigger": "x", "kind": "HENING", "description": "silence"}]
        for name, data, want in (("good", good, 0), ("bad", bad, 1)):
            p = td / f"cues-{name}.json"; p.write_text(json.dumps(data))
            code, out = run("creator/scripts/cue_check.py", "--cues", str(p))
            print(name, "cue_check exit", code); ok &= code == want
        asset = td / "crusade.mp3"; asset.write_bytes(b"fixture-audio")
        sha = hashlib.sha256(b"fixture-audio").hexdigest()
        good_m = [{"id": "bed-prologue", "kind": "music", "name": "Crusade",
                   "source": "Incompetech", "licence": "CC BY 4.0",
                   "url": "https://incompetech.com", "sha256": sha,
                   "file": "crusade.mp3",
                   "attribution": "Crusade by Kevin MacLeod (incompetech.com), CC BY 4.0"}]
        bad_m = [{"id": "bed-x", "kind": "music", "name": "Mystery", "source": "Incompetech",
                  "licence": "CC BY 4.0", "url": "", "sha256": "", "attribution": ""}]
        for name, data, want in (("good", good_m, 0), ("bad", bad_m, 1)):
            p = td / f"manifest-{name}.json"; p.write_text(json.dumps(data))
            code, out = run("review-qc/scripts/ledger_check.py", "--manifest", str(p),
                            "--assets-dir", str(td))
            print(name, "ledger_check exit", code); ok &= code == want
    print("PASS" if ok else "FAIL", "fixtures")
    return 0 if ok else 1
if __name__ == "__main__":
    sys.exit(main())
