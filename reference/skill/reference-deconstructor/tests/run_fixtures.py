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
## Measurements
- trafilatura vs Readability section count 12 both. Discrepancy: none.
## Findings
- f Evidence: line 132
## Do not copy
- nothing
"""
fails=[]
def run(files):
    with tempfile.TemporaryDirectory() as td:
        for name,content in files.items():
            p=os.path.join(td,name); os.makedirs(os.path.dirname(p),exist_ok=True)
            open(p,"w").write(content)
        r=subprocess.run([sys.executable,"-I",CHECK,td],capture_output=True,text=True)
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
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- f Evidence:","- [LOCKED] f Evidence:")})
cek("locked finding without own verdict fails despite TEST status",rc==1 and "[LOCKED] finding" in out,out)
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD.replace("- f Evidence:","- [LOCKED Skipper 2026-12-25] f Evidence:")})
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
DET=GOOD.replace("- Verdict: none yet\n","- Verdict: none yet\n- Detailed report: yes\n- Recorded: 2026-12-25\n")
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":DET})
cek("detailed report missing sections fails",rc==1 and "detailed report missing" in out,out)
DET_OK=DET.replace("## Measurements","## Question and sample\n- q\n## Measurements").replace(
    "## Do not copy","## Comparison\n- c\n## Recommendation\n- r\n## Limitations\n- l\n## Do not copy")
rc,out=run({"episode/umum/raw/qc/20261225-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261225-umum-qc-text-x-findings.md":DET_OK})
cek("detailed report with all sections passes",rc==0,out)
rc,out=run({"episode/umum/raw/qc/20261226-umum-qc-text-x-reference.md":GOOD,
            "episode/umum/result/qc/20261226-umum-qc-text-x-findings.md":GOOD.replace(
                "- Verdict: none yet\n","- Verdict: none yet\n- Recorded: 2026-12-26\n")})
cek("findings recorded after 2026-12-25 must be detailed",rc==1 and "detailed report missing" in out,out)
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
