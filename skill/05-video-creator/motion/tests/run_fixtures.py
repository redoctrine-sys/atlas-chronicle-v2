#!/usr/bin/env python3
"""Run motion fixture suites (incl. 04->05 adapter). Engine unit
tests needing absent mapstyle are NOT RUN, never counted PASS."""
import subprocess, sys
from pathlib import Path
SUITES=['constraint_fixtures.py', 'keyframe-curve_fixtures.py', 'engine_fixtures.py', 'adapter_fixtures.py']
NOT_RUN=['test_beat.py','test_perf.py']
def main():
    here=Path(__file__).resolve().parent; bad=0
    for s in SUITES:
        r=subprocess.run([sys.executable, "-X", "utf8","-I",str(here/s)])
        print(s, "PASS" if r.returncode==0 else f"FAIL({r.returncode})")
        bad+= r.returncode!=0
    for s in NOT_RUN: print(s, 'NOT RUN (butuh mapstyle/engine v1; bukan PASS)')
    return 1 if bad else 0
if __name__=="__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
