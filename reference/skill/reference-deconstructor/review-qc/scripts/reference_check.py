#!/usr/bin/env python3
"""G-REFERENCE checker: entry complete, licensed, honest status,
measured before interpreted, every finding carrying evidence.

Usage: reference_check.py <reference-dir>
Exit 0 pass, 1 fail, 2 not measured (no entries found).
Precision rules: creator/reference-rules.md section 8 [TEST].
"""
import os, re, sys
REQ=["Source:","Licence:","Episode:","Mode:","Target skill:","Status:","Verdict:","## Measurements","## Findings","## Do not copy"]
MODES=("video","image","text")
EVIDENCE=re.compile(r"Evidence:\s*(\d{1,2}:\d{2}(:\d{2})?|region\b[^.\n]*\bpx\b|line\s+\d+|L\d+\b)",re.I)
def section(t,head):
    m=re.search(rf"^## {head}.*$",t,re.M)
    if not m: return ""
    rest=t[m.end():]
    n=re.search(r"^## ",rest,re.M)
    return rest[:n.start()] if n else rest
def main():
    if len(sys.argv)!=2 or not os.path.isdir(sys.argv[1]):
        print("NOT MEASURED: reference dir missing"); return 2
    entries=[]
    for root,_,files in os.walk(sys.argv[1]):
        for f in files:
            if f.endswith("-reference.md") or f.endswith("-findings.md"):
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
        im,ifl=t.find("## Measurements"),t.find("## Findings")
        if im>=0 and ifl>=0 and im>ifl:
            fails.append(f"{p}: Measurements after Findings, measure first then interpret")
        meas=section(t,"Measurements")
        if meas and "NOT MEASURED" in meas:
            fails.append(f"{p}: measurements NOT MEASURED, re-measure before verdict")
        elif meas and "Discrepancy:" not in meas and "single-source" not in meas:
            fails.append(f"{p}: Measurements lacks two-tool Discrepancy line or single-source mark")
        bullets=[l for l in section(t,"Findings").splitlines() if l.startswith("- ")]
        if not bullets:
            fails.append(f"{p}: no finding bullets")
        for b in bullets:
            if "Evidence: NOT MEASURED" in b:
                fails.append(f"{p}: finding evidence NOT MEASURED: {b[:80]}")
            elif not EVIDENCE.search(b):
                fails.append(f"{p}: finding without evidence pointer: {b[:80]}")
    if fails:
        print("FAIL"); [print(" -",f) for f in fails]; return 1
    print(f"PASS {len(entries)} entries"); return 0
if __name__=="__main__": sys.exit(main())
