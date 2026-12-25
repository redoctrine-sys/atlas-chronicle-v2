#!/usr/bin/env python3
"""G-REFERENCE checker: entry complete, licensed, honest status,
measured before interpreted, every finding carrying evidence.

Usage: reference_check.py <reference-dir>
Exit 0 pass (WARN lines may print), 1 fail, 2 not measured
(no entries found).
Precision rules: creator/reference-rules.md section 8 [TEST].

Status is judged per finding, never per file:
- A finding bullet tagged [LOCKED] must carry its own Skipper
  verdict record in the bullet ([LOCKED Skipper YYYY-MM-DD] or
  "Verdict: Skipper ... YYYY-MM-DD"); a "[TEST pending Skipper]"
  string elsewhere in the file exempts nothing.
- An entry whose Status claims [LOCKED] needs a Verdict line
  recording Skipper + a date; "awaiting Skipper" is not a verdict.
- The result/ shelf is checked, not ignored: a non-README .md
  under result/ that is not *-findings.md FAILs, a findings file
  without its raw card (same episode/target/mode/slug, suffix
  -reference) FAILs, and a raw card without findings WARNs
  (catalogued, not yet deconstructed — never silently passed).
  A non-README .md under raw/ that is not *-reference.md FAILs.
- Detailed report (rules section 12, LOCKED Skipper 2026-12-25):
  a findings file declaring "Detailed report: yes", or recorded
  after 2026-12-25, must carry Question and sample, Comparison,
  Recommendation and Limitations sections beside Measurements,
  Findings and Do not copy. A summary alone FAILs.
"""
import os, re, sys
REQ=["Source:","Licence:","Episode:","Mode:","Target skill:","Status:","Verdict:","## Measurements","## Findings","## Do not copy"]
MODES=("video","image","text")
EVIDENCE=re.compile(r"Evidence:\s*(\d{1,2}:\d{2}(:\d{2})?|region\b[^.\n]*\bpx\b|line\s+\d+|L\d+\b)",re.I)
DATE=r"\d{4}-\d{2}-\d{2}"
VERDICT_OK=re.compile(r"Skipper\b[^.\n]*"+DATE)
def section(t,head):
    m=re.search(rf"^## {head}.*$",t,re.M)
    if not m: return ""
    rest=t[m.end():]
    n=re.search(r"^## ",rest,re.M)
    return rest[:n.start()] if n else rest
def bullets(sec):
    out=[]
    for l in sec.splitlines():
        if l.startswith("- "):
            out.append(l[2:].strip())
        elif out and l.startswith((" ","\t")) and l.strip():
            out[-1]+=" "+l.strip()
    return out
def field(t,name):
    m=[l.split(name+":",1)[1].strip() for l in t.splitlines()
       if l.startswith("- "+name+":")]
    return m[0] if m else ""
def shelf(p):
    parts=p.replace(os.sep,"/").split("/")
    for s in ("raw","result"):
        if s in parts: return s
    return None
def pair_key(p):
    """(episode, target, stem-without-suffix) for raw/result pairing."""
    parts=p.replace(os.sep,"/").split("/")
    base=parts[-1]
    for suf in ("-reference.md","-findings.md"):
        if base.endswith(suf): base=base[:-len(suf)]
    try:
        i=max(i for i,x in enumerate(parts) if x in ("raw","result"))
        return (parts[i-1] if i else "", parts[i+1] if i+1<len(parts) else "", base)
    except ValueError:
        return ("","",base)
def main():
    if len(sys.argv)!=2 or not os.path.isdir(sys.argv[1]):
        print("NOT MEASURED: reference dir missing"); return 2
    entries=[]; fails=[]; warns=[]
    for root,_,files in os.walk(sys.argv[1]):
        for f in files:
            p=os.path.join(root,f)
            if f.endswith(("-reference.md","-findings.md")):
                entries.append(p)
            elif f.endswith(".md") and f!="README.md" and shelf(p):
                fails.append(f"{p}: unknown entry on {shelf(p)} shelf "
                             "(only *-reference.md in raw/, "
                             "*-findings.md in result/, plus README)")
    if not entries and not fails:
        print("NOT MEASURED: no entries"); return 2
    raw_keys={pair_key(p) for p in entries if shelf(p)=="raw"}
    result_keys={pair_key(p) for p in entries if shelf(p)=="result"}
    for p in sorted(entries):
        if shelf(p)=="result" and pair_key(p) not in raw_keys:
            fails.append(f"{p}: findings without paired raw card "
                         "(same episode/target/mode/slug, "
                         "-reference.md in raw/)")
        if shelf(p)=="raw" and pair_key(p) not in result_keys:
            warns.append(f"{p}: raw card without findings yet "
                         "(catalogued, not deconstructed)")
    for p in sorted(entries):
        t=open(p,encoding="utf-8").read()
        for r in REQ:
            if r not in t: fails.append(f"{p}: missing {r}")
        mode=field(t,"Mode")
        if mode and mode not in MODES: fails.append(f"{p}: invalid mode {mode}")
        if mode in MODES and not re.search(
                r"-(script|voice-over|raw-asset|shot-plan|video-creator|audio|assembly|qc)-"
                + mode + r"-", os.path.basename(p)):
            fails.append(f"{p}: filename missing mode token {mode}")
        if not field(t,"Licence"):
            fails.append(f"{p}: Licence field empty: NOT MEASURED")
        status,verdict=field(t,"Status"),field(t,"Verdict")
        if "[LOCKED" in status and not VERDICT_OK.search(verdict):
            fails.append(f"{p}: Status claims [LOCKED] but Verdict "
                         "records no Skipper verdict with date")
        if os.path.getsize(p)>200_000:
            fails.append(f"{p}: entry too large, catalogue cards only")
        im,ifl=t.find("## Measurements"),t.find("## Findings")
        if im>=0 and ifl>=0 and im>ifl:
            fails.append(f"{p}: Measurements after Findings, measure first then interpret")
        meas=section(t,"Measurements")
        if meas and "NOT MEASURED" in meas:
            fails.append(f"{p}: measurements NOT MEASURED, re-measure before verdict")
        elif meas and not re.search(r"\d",meas):
            fails.append(f"{p}: Measurements without any number: NOT MEASURED")
        elif meas and "Discrepancy:" not in meas and "single-source" not in meas:
            fails.append(f"{p}: Measurements lacks two-tool Discrepancy line or single-source mark")
        # detailed report, rules section 12 (LOCKED Skipper 2026-12-25)
        if shelf(p)=="result" and p.endswith("-findings.md"):
            rec=re.search(r"Recorded:\s*(\d{4}-\d{2}-\d{2})",t)
            detailed=("Detailed report: yes" in t
                      or (rec and rec.group(1)>"2026-12-25"))
            if detailed:
                for head in ("Question and sample","Comparison",
                             "Recommendation","Limitations"):
                    if not re.search(rf"^## {re.escape(head)}\b",t,re.M):
                        fails.append(f"{p}: detailed report missing "
                                     f"## {head} (rules section 12)")
        finds=bullets(section(t,"Findings"))
        if not finds:
            fails.append(f"{p}: no finding bullets")
        for b in finds:
            if "[LOCKED" in b and not VERDICT_OK.search(b):
                fails.append(f"{p}: [LOCKED] finding without its own "
                             f"Skipper verdict + date: {b[:80]}")
            if "Evidence: NOT MEASURED" in b:
                fails.append(f"{p}: finding evidence NOT MEASURED: {b[:80]}")
            elif not EVIDENCE.search(b):
                fails.append(f"{p}: finding without evidence pointer: {b[:80]}")
    for w in warns: print("WARN",w)
    if fails:
        print("FAIL"); [print(" -",f) for f in fails]; return 1
    print(f"PASS {len(entries)} entries"
          + (f" ({len(warns)} WARN)" if warns else "")); return 0
if __name__=="__main__": sys.exit(main())
