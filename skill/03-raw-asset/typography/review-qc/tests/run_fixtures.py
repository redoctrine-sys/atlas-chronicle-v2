#!/usr/bin/env python3
"""Fixtures for typography_check.py: good passes; broken exits 1 with FAIL text."""
import copy, json, os, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
CHECK=os.path.join(os.path.dirname(os.path.dirname(HERE)),"review-qc","scripts","typography_check.py")
GOOD={'id': 'TYPO-001', 'element': 'subtitle', 'font': 'Alegreya', 'status': 'LOCKED', 'licence_status': 'ofl-1.1', 'size_px_1080p': 24, 'path': 'fonts/Alegreya-VF.ttf', 'sha256': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}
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
bad=copy.deepcopy(GOOD); bad.pop('font')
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
bad=copy.deepcopy(GOOD); bad["element"]="legend-title"; bad["font"]="Alegreya Sans"; bad["size_px_1080p"]=19
rc,out=run([bad]); cek("Sans legend fails",rc==1 and "Sans" in out,out)
good=copy.deepcopy(GOOD); good["element"]="legend-title"; good["font"]="Cormorant SC"; good["size_px_1080p"]=19
rc,out=run([good]); cek("Cormorant SC locked font passes",rc==0,out)
good=copy.deepcopy(GOOD); good["element"]="label-kota"; good["font"]="Italianno"; good["size_px_1080p"]=18
rc,out=run([good]); cek("Italianno locked font passes",rc==0,out)
bad=copy.deepcopy(GOOD); bad["element"]="legend-title"; bad["font"]="Alegreya"; bad["size_px_1080p"]=19
rc,out=run([bad]); cek("Alegreya on Opus legend surface fails",rc==1 and "Cormorant SC" in out,out)
bad=copy.deepcopy(GOOD); bad["element"]="legend-title"; bad["font"]="Cormorant Garamond"; bad["size_px_1080p"]=19
rc,out=run([bad]); cek("Cormorant Garamond is not Cormorant SC",rc==1,out)
bad=copy.deepcopy(GOOD); bad["path"]="plaque/20261226-umum-typography-plaque-opus-isi-legend-alpha.png"
rc,out=run([bad]); cek("aset legend di typography FAIL pindah environment",rc==1 and "rumahnya environment" in out,out)
bad=copy.deepcopy(GOOD); bad["size_px_1080p"]=40
rc,out=run([bad]); cek("locked subtitle size enforced",rc==1 and "24px" in out,out)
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

# Real repo manifest (plain list) inventory + UNSELECTED slot HELD probe.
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
        cek("slot citing UNSELECTED entry is HELD pending Skipper",
            r.returncode==2 and "HELD" in r.stdout and "pending Skipper" in r.stdout,
            r.stdout+r.stderr)
# lane A rescan P0-7: Abbasid biru bukan hitam, label_hierarki
# legacy regional/tactical, aturan subtitle light/tahun merah.
_root=os.path.normpath(os.path.join(HERE,"..",".."))
_lh=open(os.path.join(_root,"creator","scripts","label_hierarki.py"),encoding="utf-8").read()
cek("label_hierarki Abbasid biru terkunci bukan hitam",
    '"abbasid": dict(field=(45, 105, 185)' in _lh and "(24, 22, 20)" not in _lh,_lh[:200])
cek("label_hierarki ditandai legacy regional/tactical basi",
    "LEGACY regional/tactical" in _lh and "BASI" in _lh,_lh[:200])
_rules=open(os.path.join(_root,"creator","typography-rules.md"),encoding="utf-8").read()
cek("typography rules subtitle light + tahun merah hanya berganti",
    "Subtitle fill light/subtle, bukan" in _rules
    and "merah hanya saat" in _rules
    and "shield CoA" in _rules,_rules[:200])
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
