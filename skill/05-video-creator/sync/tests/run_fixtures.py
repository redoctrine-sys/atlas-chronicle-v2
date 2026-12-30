#!/usr/bin/env python3
"""Run every former-discipline fixture suite of sync."""
import subprocess, sys
from pathlib import Path
SUITES=['audio-visual-sync_fixtures.py']
def main():
    here=Path(__file__).resolve().parent; bad=0
    for s in SUITES:
        r=subprocess.run([sys.executable, "-X", "utf8","-I",str(here/s)])
        print(s, "PASS" if r.returncode==0 else f"FAIL({r.returncode})")
        bad+= r.returncode!=0
    return 1 if bad else 0
if __name__=="__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
