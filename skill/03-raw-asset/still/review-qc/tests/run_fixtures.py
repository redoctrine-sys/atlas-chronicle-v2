#!/usr/bin/env python3
"""Fixtures for still_check.py: good passes; broken exits 1 with FAIL text."""
import copy, json, os, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
CHECK=os.path.join(os.path.dirname(os.path.dirname(HERE)),"review-qc","scripts","still_check.py")
GOOD={'id': 'STILL-001', 'slot_id': 'B04-09', 'route': 'generate', 'status': 'TEST', 'licence_status': 'generated-ledger', 'qc_glif': 'PASS', 'qc_wajah_bernama': 'PASS', 'qc_anakronisme': 'PASS', 'path': 'stills/B04-09.png', 'sha256': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'ai_label': True}
SECOND=None
ITEMS=[GOOD]+([SECOND] if SECOND else [])
fails=[]
import hashlib
def _exec(obj,args):
    with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
        if isinstance(obj,str): f.write(obj)
        else: json.dump(obj,f)
        path=f.name
    r=subprocess.run([sys.executable, "-X", "utf8","-I",CHECK,path,*args],capture_output=True,text=True, encoding="utf-8")
    os.unlink(path); return r.returncode, r.stdout+r.stderr
def run(obj,extra_args=()):
    # Both measurement inputs are required (03-A): materialise real asset
    # files (placeholder sha "a"*64 becomes the real hash) and a slots file
    # covering the items, unless the caller supplies that input itself.
    extra=list(extra_args); obj=copy.deepcopy(obj)
    items=obj if isinstance(obj,list) else []
    td=None
    if "--assets-dir" not in extra:
        td=tempfile.mkdtemp()
        for it in items:
            if isinstance(it,dict) and isinstance(it.get("path"),str) and it["path"]:
                data=b"fixture-asset:"+it["path"].encode()
                fp=os.path.join(td,it["path"]); os.makedirs(os.path.dirname(fp),exist_ok=True)
                open(fp,"wb").write(data)
                if it.get("sha256")=="a"*64: it["sha256"]=hashlib.sha256(data).hexdigest()
        extra+=["--assets-dir",td]
    if not any(a.endswith(".json") for a in extra):
        slot_ids=[]
        for it in items:
            if isinstance(it,dict):
                sid=it.get("slot_id") or it.get("id")
                if sid and sid not in slot_ids: slot_ids.append(sid)
        with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
            json.dump({"slot_ids":slot_ids or ["NOPE-404"]},f); extra=[f.name]+extra
    return _exec(obj,extra)
def cek(name,cond,detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"+(f" -- {detail}" if detail and not cond else ""))
    if not cond: fails.append(name)
def badcase(name,obj,needle):
    rc,out=run(obj); cek(name,rc==1 and needle in out and "Traceback" not in out,out)
rc,out=run(ITEMS); cek("good manifest passes",rc==0,out)
bad=copy.deepcopy(GOOD); bad.pop('qc_glif')
badcase("missing required field fails",[bad]+ITEMS[1:],"missing")
badcase("duplicate id fails",ITEMS+[GOOD],"duplicate")
bad=copy.deepcopy(GOOD); bad["licence_status"]="BELUM"
badcase("BELUM licence fails allowlist",[bad]+ITEMS[1:],"allowlist")
bad=copy.deepcopy(GOOD); bad["licence_status"]="cc-by-nc-sa"
badcase("NC-SA licence fails allowlist",[bad]+ITEMS[1:],"allowlist")
bad=copy.deepcopy(GOOD); bad["status"]="SUPERSEDED"
badcase("SUPERSEDED status fails",[bad]+ITEMS[1:],"SUPERSEDED")
badcase("empty manifest fails, never skips",[],"no items")
badcase("legacy items[] wrapper fails, one shape only",{"items":ITEMS},"plain list")
badcase("unrecognised shape fails",{},"no items")
badcase("broken JSON fails", "{not json","unreadable")
badcase("empty file fails","","unreadable")
_mf_slots=tempfile.NamedTemporaryFile("w",suffix=".json",delete=False); json.dump({"slot_ids":["X"]},_mf_slots); _mf_slots.close()
r=subprocess.run([sys.executable, "-X", "utf8","-I",CHECK,"/nonexistent/manifest.json",_mf_slots.name,"--assets-dir",tempfile.mkdtemp()],capture_output=True,text=True, encoding="utf-8")
cek("missing file fails",r.returncode==1 and "unreadable" in r.stdout+r.stderr,r.stdout+r.stderr)
bad=copy.deepcopy(GOOD); bad["qc_glif"]="FAIL"
rc,out=run([bad]); cek("QC FAIL still fails gate",rc==1 and "must regenerate" in out,out)
bad=copy.deepcopy(GOOD); bad["route"]="original"
rc,out=run([bad]); cek("original without licence proof fails",rc==1 and "licence_proof" in out,out)
# slots coverage + assets-dir hash proof
with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
    json.dump({"slot_ids":["NOPE-404"]},f); slots=f.name
rc,out=run(ITEMS,(slots,)); os.unlink(slots)
cek("uncovered slot fails",rc==1 and "not covered" in out,out)
import hashlib
with tempfile.TemporaryDirectory() as td:
    item=copy.deepcopy(GOOD); data=b"fixture-asset"
    fp=os.path.join(td,item["path"]); os.makedirs(os.path.dirname(fp),exist_ok=True)
    open(fp,"wb").write(data); item["sha256"]=hashlib.sha256(data).hexdigest()
    for other in ITEMS[1:]:
        fp2=os.path.join(td,other["path"]); os.makedirs(os.path.dirname(fp2),exist_ok=True)
        open(fp2,"wb").write(data); other["sha256"]=hashlib.sha256(data).hexdigest()
    rc,out=run([item]+ITEMS[1:],("--assets-dir",td))
    cek("assets-dir hash match passes",rc==0,out)
    item["sha256"]="b"*64
    rc,out=run([item]+ITEMS[1:],("--assets-dir",td))
    cek("assets-dir hash mismatch fails",rc==1 and "mismatch" in out,out)

# 03-A probes: one measurement input removed -> NOT MEASURED exit 2, never PASS;
# a fictional asset file with both inputs supplied -> FAIL.
with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
    json.dump({"slot_ids":[GOOD.get("slot_id") or GOOD["id"]]},f); _slots=f.name
with tempfile.TemporaryDirectory() as _td:
    rc,out=_exec(ITEMS,(_slots,))
    cek("no --assets-dir is NOT MEASURED exit 2",rc==2 and "NOT MEASURED" in out,out)
    rc,out=_exec(ITEMS,("--assets-dir",_td))
    cek("no slots is NOT MEASURED exit 2",rc==2 and "NOT MEASURED" in out,out)
    rc,out=_exec(ITEMS,())
    cek("neither input is NOT MEASURED exit 2",rc==2 and "NOT MEASURED" in out,out)
    rc,out=_exec(ITEMS,(_slots,"--assets-dir",_td))
    cek("fictional asset file fails with both inputs",rc==1 and "missing under --assets-dir" in out,out)
os.unlink(_slots)

# Real repo manifest (plain list) inventory + episode-material
# slot probe: materi episode entries are test/locked/episode-
# material, never UNSELECTED/HELD pending selection (audit
# mendalam 2026-12-27, 178 entries misclassified before).
_real=os.path.join(os.path.dirname(os.path.dirname(HERE)),"result","MANIFEST.json")
if os.path.isfile(_real):
    r=subprocess.run([sys.executable, "-X", "utf8","-I",CHECK,_real,"--assets-dir",
                      os.path.dirname(_real),"--inventory"],
                     capture_output=True,text=True, encoding="utf-8")
    cek("real MANIFEST.json inventory passes, pending reported",
        r.returncode==0 and "PASS" in r.stdout,r.stdout+r.stderr)
    _inv=json.load(open(_real, encoding="utf-8"))
    _uns=[x for x in _inv if "UNSELECTED" in str(x.get("status",""))]
    if _uns:
        with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
            json.dump({"slot_ids":[_uns[0]["name"]]},f); _sl=f.name
        r=subprocess.run([sys.executable, "-X", "utf8","-I",CHECK,_real,_sl,"--assets-dir",
                          os.path.dirname(_real)],capture_output=True,text=True, encoding="utf-8")
        os.unlink(_sl)
        cek("slot citing materi-episode entry is not HELD pending Skipper",
            r.returncode!=2 and "HELD" not in r.stdout and "pending Skipper" not in r.stdout,
            r.stdout+r.stderr)
# lane A rescan P0-5: ST-51 selaras non-wash.
_root=os.path.normpath(os.path.join(HERE,"..",".."))
_rules=open(os.path.join(_root,"creator","still-rules.md"),encoding="utf-8").read()
cek("ST-51 non-wash beat tanpa wash lolos, bukan FAIL",
    "non-wash beat" in _rules and "without wash PASSES" in _rules
    and "map\n  panel without readable wash = sheet FAIL" not in _rules,
    _rules[:200])
# Tulisan "AI generated" di dalam gambar AI (ST-47, 2026-12-29).
sys.path.insert(0,os.path.join(_root,"creator","scripts"))
import still_pakai as sp
_lab={"teks":"AI generated","kotak":[10,10,180,40]}
cek("gambar AI tanpa label_ai: dicap renderer, bukan ditolak",not sp.cek_label_ai({"licence":"AI generated (project)"}))
cek("label_ai bertulisan lain FAIL",sp.cek_label_ai({"gambar_ai":True,"label_ai":dict(_lab,teks="AI")}))
cek("gambar AI berlabel PASS",not sp.cek_label_ai({"gambar_ai":True,"label_ai":_lab}))
cek("gambar buatan kode tidak diminta label",not sp.cek_label_ai({"licence":"own work - generated by code (PIL)"}))
cek("kotak label rusak FAIL",sp.cek_label_ai({"gambar_ai":True,"label_ai":dict(_lab,kotak=[9,9,3,40])}))
cek("label terpotong layar FAIL",sp.cek_label_layar([1800,1050,1930,1080]))
cek("label terlalu kecil FAIL",sp.cek_label_layar([1700,1050,1800,1062]))
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
