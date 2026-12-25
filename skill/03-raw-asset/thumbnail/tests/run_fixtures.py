#!/usr/bin/env python3
"""Fixtures for thumbnail_check.py: good passes; broken exits 1 with FAIL text."""
import copy, json, os, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
CHECK=os.path.join(os.path.dirname(HERE),"review-qc","scripts","thumbnail_check.py")
GOOD={'id': 'TH-001', 'layer': 'border-top', 'status': 'LOCKED', 'licence_status': 'own-generated', 'width': 1280, 'height': 720, 'path': 'thumb/border.png', 'skipper_eye_verdict': 'PASS', 'sha256': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}
SECOND={"id":"TH-002","layer":"map-bottom","status":"LOCKED","licence_status":"own-generated","width":1280,"height":720,"path":"thumb/map.jpg","sha256":"aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"}
ITEMS=[GOOD]+([SECOND] if SECOND else [])
fails=[]
def run(obj,extra_args=()):
    with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
        if isinstance(obj,str): f.write(obj)
        else: json.dump(obj,f)
        path=f.name
    r=subprocess.run([sys.executable,"-I",CHECK,path,*extra_args],capture_output=True,text=True)
    os.unlink(path); return r.returncode, r.stdout+r.stderr
def cek(name,cond,detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"+(f" -- {detail}" if detail and not cond else ""))
    if not cond: fails.append(name)
def badcase(name,obj,needle):
    rc,out=run(obj); cek(name,rc==1 and needle in out and "Traceback" not in out,out)
rc,out=run({"items":ITEMS}); cek("good manifest passes",rc==0,out)
bad=copy.deepcopy(GOOD); bad.pop('layer')
badcase("missing required field fails",{"items":[bad]+ITEMS[1:]},"missing")
badcase("duplicate id fails",{"items":ITEMS+[GOOD]},"duplicate")
bad=copy.deepcopy(GOOD); bad["licence_status"]="BELUM"
badcase("BELUM licence fails allowlist",{"items":[bad]+ITEMS[1:]},"allowlist")
bad=copy.deepcopy(GOOD); bad["licence_status"]="cc-by-nc-sa"
badcase("NC-SA licence fails allowlist",{"items":[bad]+ITEMS[1:]},"allowlist")
bad=copy.deepcopy(GOOD); bad["status"]="SUPERSEDED"
badcase("SUPERSEDED status fails",{"items":[bad]+ITEMS[1:]},"SUPERSEDED")
badcase("empty manifest fails, never skips",{"items":[]},"no items")
badcase("unrecognised shape fails",{},"no items")
badcase("broken JSON fails", "{not json","unreadable")
badcase("empty file fails","","unreadable")
r=subprocess.run([sys.executable,"-I",CHECK,"/nonexistent/manifest.json"],capture_output=True,text=True)
cek("missing file fails",r.returncode==1 and "unreadable" in r.stdout+r.stderr,r.stdout+r.stderr)
bad=copy.deepcopy(GOOD); bad["width"]=1024
rc,out=run({"items":[bad,SECOND]}); cek("wrong size fails",rc==1 and "1280x720" in out,out)
rc,out=run({"items":[GOOD]}); cek("border without bottom layer fails",rc==1 and "bottom layer" in out,out)
# slots coverage + assets-dir hash proof
with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
    json.dump({"slot_ids":["NOPE-404"]},f); slots=f.name
rc,out=run({"items":ITEMS},(slots,)); os.unlink(slots)
cek("uncovered slot fails",rc==1 and "not covered" in out,out)
import hashlib
with tempfile.TemporaryDirectory() as td:
    item=copy.deepcopy(GOOD); data=b"fixture-asset"
    fp=os.path.join(td,item["path"]); os.makedirs(os.path.dirname(fp),exist_ok=True)
    open(fp,"wb").write(data); item["sha256"]=hashlib.sha256(data).hexdigest()
    for other in ITEMS[1:]:
        fp2=os.path.join(td,other["path"]); os.makedirs(os.path.dirname(fp2),exist_ok=True)
        open(fp2,"wb").write(data); other["sha256"]=hashlib.sha256(data).hexdigest()
    rc,out=run({"items":[item]+ITEMS[1:]},("--assets-dir",td))
    cek("assets-dir hash match passes",rc==0,out)
    item["sha256"]="b"*64
    rc,out=run({"items":[item]+ITEMS[1:]},("--assets-dir",td))
    cek("assets-dir hash mismatch fails",rc==1 and "mismatch" in out,out)
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
