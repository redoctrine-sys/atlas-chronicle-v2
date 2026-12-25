#!/usr/bin/env python3
"""G-REFERENCE checker: every entry card complete, licensed, honest status.

Usage: reference_check.py <reference-dir>
Exit 0 pass, 1 fail, 2 not measured (no entries found).
"""
import os, sys
REQ=["Source:","Licence:","Episode:","Mode:","Target skill:","Status:","Verdict:","## Findings","## Do not copy"]
MODES=("video","image","text")
def main():
    if len(sys.argv)!=2 or not os.path.isdir(sys.argv[1]):
        print("NOT MEASURED: reference dir missing"); return 2
    entries=[]
    for root,_,files in os.walk(sys.argv[1]):
        for f in files:
            if f.endswith("-reference.md"):
                entries.append(os.path.join(root,f))
    if not entries:
        print("NOT MEASURED: no entries"); return 2
    fails=[]
    for p in sorted(entries):
        t=open(p,encoding="utf-8").read()
        for r in REQ:
            if r not in t: fails.append(f"{p}: missing {r}")
        m=[l.split("Mode:",1)[1].strip() for l in t.splitlines() if l.startswith("- Mode:")]
        if m and m[0] not in MODES: fails.append(f"{p}: invalid mode {m[0]}")
        if m and m[0] in MODES and f"-{m[0]}-" not in os.path.basename(p):
            fails.append(f"{p}: filename missing mode token {m[0]}")
        if "[TEST pending Skipper]" not in t and "Verdict:" in t:
            v=[l for l in t.splitlines() if l.startswith("- Verdict:")]
            if not v or "Skipper" not in v[0]:
                fails.append(f"{p}: status not TEST and no Skipper verdict")
        if os.path.getsize(p)>200_000:
            fails.append(f"{p}: entry too large, catalogue cards only")
    if fails:
        print("FAIL"); [print(" -",f) for f in fails]; return 1
    print(f"PASS {len(entries)} entries"); return 0
if __name__=="__main__": sys.exit(main())
