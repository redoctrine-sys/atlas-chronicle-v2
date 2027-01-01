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
REQ=["Source:","Licence:","Episode:","Mode:","Target skill:","Status:","Verdict:","Recorded:","## Measurements","## Findings","## Do not copy"]
MODES=("video","image","text")
EVIDENCE=re.compile(r"Evidence:\s*(\d{1,2}:\d{2}(:\d{2})?|region\b[^.\n]*\bpx\b|line\s+\d+|L\d+\b)",re.I)
DATE=r"\d{4}-\d{2}-\d{2}"
def verdict_ok(s):
    # judge only the verdict segment: a [LOCKED Skipper DATE] tag, or a
    # Verdict: segment carrying Skipper + date + a decision word.
    # Words elsewhere in a finding ("belum disebut") never poison it.
    s=s or ""
    if re.search(r"\[LOCKED Skipper\s+"+DATE+r"\]",s): return True
    seg=re.search(r"Verdict:\s*([^\n]*)",s)
    seg=seg.group(1) if seg else s
    if re.search(r"(?i)awaiting|pending|none yet|belum",seg): return False
    return bool(re.search(r"Skipper\b[^.\n]*"+DATE,seg)
                and re.search(r"(?i)adopt|reject|lock|approve|verdict|kunci|setuju|tolak|diterima|ditolak",seg))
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
        lic=field(t,"Licence").lower()
        open_lic=re.search(r"\b(public domain|own work|karya sendiri|cc0|cc by|mit|apache|bsd|ofl|not copyrighted)\b",lic)
        # NC/ND dan "not public domain" bukan lisensi terbuka: hanya boleh study-only
        if re.search(r"\b(nc|nd)\b|non[- ]?(commercial|komersial)|no[- ]?deriv|"
                     r"\bnot (in the |a )?public domain",lic):
            open_lic=None
        if lic and not open_lic and not re.search(
                r"study.only|study proposal|trial proposal only|usulan studi",lic):
            fails.append(f"{p}: licence not clearly open and without study-only mark (rules section 4)")
        status,verdict=field(t,"Status"),field(t,"Verdict")
        if not status or not re.search(r"\[TEST pending Skipper\]|\[LOCKED|rejected",status,re.I):
            fails.append(f"{p}: Status not in vocabulary ([TEST pending Skipper] / [LOCKED …] / rejected): {status}")
        if "[LOCKED" in status and not verdict_ok(verdict):
            fails.append(f"{p}: Status claims [LOCKED] but Verdict "
                         "records no Skipper verdict with date")
        if os.path.getsize(p)>200_000:
            fails.append(f"{p}: entry too large, catalogue cards only")
        im,ifl=t.find("## Measurements"),t.find("## Findings")
        if im>=0 and ifl>=0 and im>ifl:
            fails.append(f"{p}: Measurements after Findings, measure first then interpret")
        meas=section(t,"Measurements")
        meas_num="\n".join(l for l in meas.splitlines()
                            if not re.search(r"NOT MEASURED|belum diukur",l))
        meas_num=re.sub(r"\d{4}-\d{2}-\d{2}|section \d+|§\s*\d+|v\d+\.\d+","",meas_num)
        if meas and re.search(r"NOT MEASURED|belum diukur",meas) and re.search(r"\d",meas_num):
            warns.append(f"{p}: some dimensions NOT MEASURED/belum diukur (honest per-dimension mark; "
                         "findings must not rest on them)")
        if meas and not re.search(r"\d",meas_num):
            fails.append(f"{p}: Measurements without any number: NOT MEASURED")
        elif meas and "Discrepancy:" not in meas and "single-source" not in meas:
            fails.append(f"{p}: Measurements lacks two-tool Discrepancy line or single-source mark")
        # detailed report, rules section 12 (LOCKED Skipper 2026-12-25)
        if shelf(p)=="result" and p.endswith("-findings.md"):
            rec=re.search(r"Recorded:\s*(\d{4}-\d{2}-\d{2})",t)
            fname_date=re.match(r"(\d{4})(\d{2})(\d{2})-",os.path.basename(p))
            fname_iso="-".join(fname_date.groups()) if fname_date else ""
            latest=max(rec.group(1) if rec else "",fname_iso)
            detailed=("Detailed report: yes" in t or latest>"2026-12-25")
            if detailed:
                order=["Question and sample","Measurements","Findings",
                       "Comparison","Recommendation","Limitations","Do not copy"]
                pos=[]
                for head in order:
                    m=re.search(rf"^## {re.escape(head)}\b",t,re.M)
                    if not m:
                        fails.append(f"{p}: detailed report missing "
                                     f"## {head} (rules section 12)")
                    else:
                        pos.append(m.start())
                        if not section(t,head).strip():
                            fails.append(f"{p}: detailed report section ## {head} is empty (rules section 12)")
                if pos!=sorted(pos):
                    fails.append(f"{p}: detailed report sections out of order (rules section 12)")
                rows=[l for l in meas.splitlines() if l.strip().startswith("|")]
                sep=[r for r in rows if re.fullmatch(r"[|:\- ]+",r.strip())]
                if len(rows)<3 or not sep:
                    fails.append(f"{p}: detailed report Measurements without a real table "
                                 "(header + separator + data row, rules section 12)")
                if not re.search(r"(?i)smallest test|uji terkecil|uji a/b|membuktikan atau membunuh|pass/fail",section(t,"Recommendation")):
                    fails.append(f"{p}: detailed Recommendation without smallest test/uji terkecil (rules section 12)")
                for b in bullets(section(t,"Findings")):
                    if not re.search(r"\[(measured|inferred|unknown)\]",b):
                        fails.append(f"{p}: detailed finding without confidence mark "
                                     f"[measured]/[inferred]/[unknown]: {b[:80]}")
        finds=bullets(section(t,"Findings"))
        if not finds:
            fails.append(f"{p}: no finding bullets")
        for b in finds:
            if "[TEST pending Skipper]" not in b and "[LOCKED" not in b and "rejected" not in b.lower():
                fails.append(f"{p}: finding without [TEST pending Skipper]/verdict tag: {b[:80]}")
            if "[LOCKED" in b and not verdict_ok(b):
                fails.append(f"{p}: [LOCKED] finding without its own "
                             f"Skipper verdict + date: {b[:80]}")
            if "Evidence: NOT MEASURED" in b:
                fails.append(f"{p}: finding evidence NOT MEASURED: {b[:80]}")
            elif not EVIDENCE.search(b):
                fails.append(f"{p}: finding without evidence pointer: {b[:80]}")
            if re.search(r"Evidence:\s*line\s+\d+\s+of (this card|result file)",b,re.I):
                rec2=re.search(r"Recorded:\s*(\d{4}-\d{2}-\d{2})",t)
                msg=f"{p}: self-referential evidence pointer: {b[:80]}"
                if rec2 and rec2.group(1)>"2026-12-25": fails.append(msg)
                else: warns.append(msg+" (pre-2026-12-26 entry; fix on re-measure)")
    catalog=os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),"CATALOG.md")
    if os.path.exists(catalog):
        cat=open(catalog,encoding="utf-8").read()
        linked=set(re.findall(r"\((episode/[^)]+-reference\.md)\)",cat))
        for p in sorted(entries):
            if shelf(p)=="raw" and os.path.basename(p) not in cat:
                fails.append(f"{p}: raw card missing from reference/CATALOG.md")
        for link in sorted(linked):
            if not os.path.exists(os.path.join(os.path.dirname(catalog),link)):
                fails.append(f"CATALOG.md links missing raw card: {link}")
    for w in warns: print("WARN",w)
    if fails:
        print("FAIL"); [print(" -",f) for f in fails]; return 1
    print(f"PASS {len(entries)} entries"
          + (f" ({len(warns)} WARN)" if warns else "")); return 0
if __name__=="__main__": sys.exit(main())
