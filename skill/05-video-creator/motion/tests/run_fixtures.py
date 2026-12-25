#!/usr/bin/env python3
"""Run every former-discipline fixture suite of motion."""
import subprocess, sys
from pathlib import Path
SUITES=['constraint_fixtures.py', 'keyframe-curve_fixtures.py', 'engine_fixtures.py']
def main():
    here=Path(__file__).resolve().parent; bad=0
    for s in SUITES:
        r=subprocess.run([sys.executable,"-I",str(here/s)])
        print(s, "PASS" if r.returncode==0 else f"FAIL({r.returncode})")
        bad+= r.returncode!=0
    return 1 if bad else 0
if __name__=="__main__":
    raise SystemExit(main())
