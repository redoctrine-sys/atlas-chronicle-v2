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
cek("locked without verdict fails",rc==1,out)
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
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
