#!/usr/bin/env python3
"""Fixtures for reference_check.py: good passes, broken fails, empty NOT MEASURED."""
import os, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
CHECK=os.path.join(os.path.dirname(HERE),"review-qc","scripts","reference_check.py")
GOOD="""# X
- Source: s
- Licence: study only
- Episode: umum
- Mode: text
- Target skill: qc
- Status: [TEST pending Skipper]
- Verdict: none yet
- Recorded: 2026-12-25
## Measurements
- trafilatura vs Readability section count 12 both. Discrepancy: none.
## Findings
- [TEST pending Skipper] f Evidence: line 132
## Do not copy
- nothing
"""
fails=[]
def run(files):
    with tempfile.TemporaryDirectory() as td:
        for name,content in files.items():
            p=os.path.join(td,name); os.makedirs(os.path.dirname(p),exist_ok=True)
            open(p,"w").write(content)
        r=subprocess.run([sys.executable,"-I","-X","utf8",CHECK,td],capture_output=True,text=True,encoding="utf-8")
        return r.returncode, r.stdout+r.stderr
def cek(name,cond,detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"+(f" -- {detail}" if detail and not cond else ""))
    if not cond: fails.append(name)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD}); cek("good entry passes",rc==0,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- Licence: study only\n","")})
cek("missing licence fails",rc==1 and "Licence" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("[TEST pending Skipper]","[LOCKED]")})
cek("locked status without verdict fails",rc==1 and "Status claims" in out,out)
# per-finding: [TEST] elsewhere in file exempts no [LOCKED] finding
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- [TEST pending Skipper] f Evidence:","- [LOCKED] f Evidence:")})
cek("locked finding without own verdict fails despite TEST status",rc==1 and "[LOCKED] finding" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- [TEST pending Skipper] f Evidence:","- [LOCKED Skipper 2026-12-25] f Evidence:")})
cek("locked finding with own Skipper verdict+date passes",rc==0,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("Status: [TEST pending Skipper]","Status: [LOCKED]").replace("Verdict: none yet","Verdict: awaiting Skipper")})
cek("awaiting Skipper is not a verdict",rc==1,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("Status: [TEST pending Skipper]","Status: [LOCKED]").replace("Verdict: none yet","Verdict: Skipper 2026-12-25 adopt")})
cek("locked status with Skipper verdict+date passes",rc==0,out)
# result shelf is checked
rc,out=run({"episode/umum/result/qc/notes.md":GOOD})
cek("unknown file on result shelf fails",rc==1 and "unknown entry" in out,out)
rc,out=run({"episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":GOOD})
cek("findings without paired raw card fails",rc==1 and "without paired raw" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":GOOD})
cek("paired raw+findings passes, no warn",rc==0 and "WARN" not in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD})
cek("raw without findings warns, not silent",rc==0 and "WARN" in out and "without findings" in out,out)
rc,out=run({"episode/umum/raw/qc/stray.md":GOOD})
cek("unknown file on raw shelf fails",rc==1 and "unknown entry" in out,out)
rc,out=run({}); cek("empty is NOT MEASURED",rc==2,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- Mode: text","- Mode: audio")})
cek("invalid mode fails",rc==1 and "mode" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-x-reference.md":GOOD})
cek("filename without mode token fails",rc==1 and "mode token" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace(" Evidence: line 132","")})
cek("finding without evidence fails",rc==1 and "evidence" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("Evidence: line 132","Evidence: NOT MEASURED")})
cek("NOT MEASURED evidence fails",rc==1 and "NOT MEASURED" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("## Measurements\n- trafilatura vs Readability section count 12 both. Discrepancy: none.\n","")})
cek("missing measurements fails",rc==1 and "Measurements" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace(" Discrepancy: none.","")})
cek("no discrepancy or single-source fails",rc==1 and "Discrepancy" in out,out)
rc,out=run({"episode/umum/raw/video-creator/20261225-umum-video-creator-text-x-reference.md":GOOD.replace("- Target skill: qc","- Target skill: video-creator")})
cek("video-creator target with text mode passes token",rc==0,out)
rc,out=run({"episode/umum/raw/video-creator/20261225-umum-video-creator-text-x-reference.md":GOOD.replace("- Target skill: qc","- Target skill: video-creator").replace("- Mode: text","- Mode: video")})
cek("video-creator segment does not satisfy video mode",rc==1 and "mode token" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- Licence: study only","- Licence:")})
cek("empty licence fails",rc==1 and "Licence field empty" in out,out)
# detailed report, rules section 12 (LOCKED Skipper 2026-12-25)
DET=GOOD.replace("- Verdict: none yet\n","- Verdict: none yet\n- Detailed report: yes\n")
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":DET})
cek("detailed report missing sections fails",rc==1 and "detailed report missing" in out,out)
DET_OK=(DET.replace("## Measurements","## Question and sample\n- question, sample 12 lines, counting rules declared\n## Measurements")
    .replace("- trafilatura vs Readability section count 12 both. Discrepancy: none.",
             "| tool | sections |\n|---|---|\n| trafilatura | 12 |\n| Readability | 12 |\nDiscrepancy: none.")
    .replace("- [TEST pending Skipper] f Evidence: line 132","- [TEST pending Skipper] [measured] f, fixed in source. Evidence: line 132")
    .replace("## Do not copy","## Comparison\n- compared on sections\n## Recommendation\n- adopt, smallest test: one entry\n## Limitations\n- single reference\n## Do not copy"))
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":DET_OK})
cek("detailed report with all sections passes",rc==0,out)
rc,out=run({"episode/umum/raw/qc/20261226-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261226-umum-qc-text-x-findings.md":GOOD.replace(
                "- Verdict: none yet\n","- Verdict: none yet\n- Recorded: 2026-12-26\n")})
cek("findings recorded after 2026-12-25 must be detailed",rc==1 and "detailed report missing" in out,out)
# 2026-12-26 Opus lane B: detailed content, Recorded, verdict, licence, NOT MEASURED
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- Recorded: 2026-12-25\n","")})
cek("missing Recorded fails",rc==1 and "Recorded" in out,out)
rc,out=run({"episode/umum/raw/qc/20261226-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261226-umum-qc-text-x-findings.md":GOOD})
cek("filename date after 2026-12-25 must be detailed even without Recorded trigger",rc==1 and "detailed" in out,out)
DET_EMPTY=DET_OK.replace("- question, sample 12 lines, counting rules declared\n","")
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":DET_EMPTY})
cek("detailed report empty section fails",rc==1 and "empty" in out,out)
DET_NOMARK=DET_OK.replace("[measured] ","")
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":DET_NOMARK})
cek("detailed finding without confidence mark fails",rc==1 and "confidence" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("Status: [TEST pending Skipper]","Status: [LOCKED]").replace("Verdict: none yet","Verdict: awaiting Skipper 2026-12-25")})
cek("awaiting Skipper with date is not a verdict",rc==1,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- Licence: study only","- Licence: unknown")})
cek("unknown licence without study-only fails",rc==1 and "study-only" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("Status: [TEST pending Skipper]","Status: approved")})
cek("status outside vocabulary fails",rc==1 and "vocabulary" in out,out)
NM=GOOD.replace("section count 12 both. Discrepancy: none.","section count 12 both. Discrepancy: none.\n- OCR NOT MEASURED (tool absent).")
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":NM})
cek("per-dimension NOT MEASURED warns, not fails",rc==0 and "NOT MEASURED" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace(
    "- trafilatura vs Readability section count 12 both. Discrepancy: none.",
    "- NOT MEASURED sejak 2026-12-25; single-source")})
cek("all-NOT-MEASURED measurements fail (date is not a number)",rc==1 and "without any number" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace(
    "- [TEST pending Skipper] f Evidence:","- [LOCKED Skipper 2026-12-25] wilayah belum disebut, f Evidence:")})
cek("locked finding with belum in body passes verdict segment",rc==0,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace(
    "- Licence: study only","- Licence: Public domain; author unknown")})
cek("public domain licence passes without study-only",rc==0,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace(
    "- Licence: study only","- Licence: All rights reserved")})
cek("all-rights-reserved without study-only fails",rc==1 and "study-only" in out,out)
for lic in ("CC BY-NC 4.0","CC BY-ND 4.0","CC BY-NC-SA 3.0","Creative Commons Attribution-NonCommercial (CC BY)",
            "CC BY, no derivatives","not public domain"):
    rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- Licence: study only","- Licence: "+lic)})
    cek("NC/ND/negated without study-only fails: "+lic,rc==1 and "study-only" in out,out)
    rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- Licence: study only","- Licence: "+lic+"; study only")})
    cek("NC/ND/negated with study-only passes: "+lic,rc==0,out)
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
