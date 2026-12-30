#!/usr/bin/env python3
"""Fixtures for effect_check.py."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT = (Path(__file__).resolve().parent.parent
          / "review-qc/scripts/effect_check.py")
GOOD = {"id": "E1", "kind": "split", "trigger_word": "two kings",
        "duration_s": 2.0, "data": {"mask": "georgia-1264"},
        "easing": "ease-in-out", "beat": "B21-02", "large": True}
CASES = [
    ("clean", {"effects": [GOOD]}, 0),
    ("unknown-kind", {"effects": [dict(GOOD, kind="sparkle")]}, 1),
    ("no-trigger", {"effects": [dict(GOOD, trigger_word="")]}, 1),
    ("no-data", {"effects": [dict(GOOD, data={})]}, 1),
    ("bad-duration", {"effects": [dict(GOOD, duration_s=0)]}, 1),
    ("linear-warn", {"effects": [dict(GOOD, easing="linear")]}, 0),
    ("token-warn", {"effects": [dict(GOOD, duration_s=9.0)]}, 0),
    ("token-reason-ok", {"effects": [dict(
        GOOD, duration_s=9.0, alasan_durasi="slow reveal over JN")]}, 0),
    ("two-large-warn", {"effects": [GOOD, dict(GOOD, id="E2")]}, 0),
    ("null-data", {"effects": [dict(GOOD, data={"mask": None})]}, 1),
    ("empty-list-data", {"effects": [dict(GOOD, data={"mask": []})]}, 1),
    ("contact-pop-warn", {"effects": [dict(
        GOOD, kind="contact-pop", duration_s=0.45)]}, 0),
]


def main() -> int:
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, data, want in CASES:
            p = Path(tmp) / f"{name}.json"
            p.write_text(json.dumps(data), encoding="utf-8", newline="\n")
            got = subprocess.run([sys.executable, "-X", "utf8", "-I", str(SCRIPT),
                                  "--effects", str(p)],
                                 capture_output=True, text=True, encoding="utf-8").returncode
            print(f"{name}: exit {got} want {want} "
                  f"{'ok' if got == want else 'MISMATCH'}")
            bad += got != want
    print("ALL PASS" if not bad else f"{bad} MISMATCH")
    return 1 if bad else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
