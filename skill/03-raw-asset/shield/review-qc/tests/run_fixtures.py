#!/usr/bin/env python3
"""Fixtures for shield_check.py: good passes; broken exits 1 with FAIL text."""
import copy, json, os, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
CHECK=os.path.join(os.path.dirname(os.path.dirname(HERE)),"review-qc","scripts","shield_check.py")
GOOD={'id': 'ICON-001', 'token': 'shield', 'status': 'LOCKED', 'licence_status': 'own-code', 'source': 'I1 registry', 'path': 'tokens/shield.py', 'sha256': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}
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
bad=copy.deepcopy(GOOD); bad.pop('source')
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
bad=copy.deepcopy(GOOD); bad["token"]="pine-glyph"
rc,out=run([bad]); cek("retired glyph fails",rc==1 and "retired" in out,out)
bad=copy.deepcopy(GOOD); bad["charge"]="crescent"
rc,out=run([bad]); cek("charge without verification field fails",rc==1 and "unverified charge" in out,out)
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
# Paradox game art: conditional on both recorded credits (locked
# credit rule 2026-12-26), never a blanket allowlist entry.
bad=copy.deepcopy(GOOD)
bad["licence_status"]="paradox-credit"
bad["attribution"]="Paradox Interactive via ck3db.com; credit both"
rc,out=run([bad]); cek("paradox-credit with both credits passes",rc==0,out)
bad=copy.deepcopy(GOOD)
bad["licence_status"]="paradox-credit"; bad.pop("attribution",None)
rc,out=run([bad])
cek("paradox-credit without recorded credits fails",
    rc==1 and "both recorded credits" in out,out)
inv={"name":"shield/x.png","path":"shield/x.png","slot_id":"shield/x.png",
     "size":26,"sha256":"a"*64,
     "licence":"Game art (c) Paradox Interactive, copied from ck3db.com. No licence beyond that is claimed.",
     "status":"[LOCKED] shield; credit both fan source and Paradox mention",
     "source":"ck3db.com"}
rc,out=run([inv]); cek("inventory Paradox with credit record passes",rc==0,out)
inv2=dict(inv); inv2["status"]="[LOCKED] shield"; inv2["source"]="somewhere"
inv2["licence"]="Game art (c) Paradox Interactive. No licence beyond that is claimed."
rc,out=run([inv2])
cek("inventory Paradox without fan source/credit fails",
    rc==1 and "both recorded credits" in out,out)
# Guard: shield.py superseded render refuses, writes nothing;
# PARTIES verified-charge record stays importable.
_shield_py=os.path.join(os.path.dirname(os.path.dirname(HERE)),"creator","scripts","shield.py")
with tempfile.TemporaryDirectory() as _td:
    _out=os.path.join(_td,"alpha")
    r=subprocess.run([sys.executable, "-X", "utf8","-I",_shield_py,"--alpha-dir",_out],capture_output=True,text=True, encoding="utf-8")
    cek("shield.py guard refuses superseded render, no output",
        r.returncode!=0 and "SUPERSEDED" in (r.stdout+r.stderr) and not os.path.exists(_out),
        r.stdout+r.stderr)
    r=subprocess.run([sys.executable, "-X", "utf8","-I","-c",
        "import importlib.util; s=importlib.util.spec_from_file_location('sh',%r); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); assert len(m.PARTIES)==18; print('parties ok')" % _shield_py],
        capture_output=True,text=True, encoding="utf-8")
    cek("shield.py PARTIES record importable", r.returncode==0 and "parties ok" in r.stdout, r.stdout+r.stderr)
# Nama icons-tokens / path sumber lama FAIL (vonis 2026-12-28 18:42).
bad=copy.deepcopy(GOOD); bad["path"]="20261226-baghdad-icons-tokens-shield-mamluk-flag-coa-alpha.png"
rc,out=run([bad]); cek("nama icons-tokens shield FAIL",rc==1 and "icons-tokens" in out,out)
bad=copy.deepcopy(GOOD); bad["source"]="asset eu4/result/eu4/MAM-mamluks.png"
rc,out=run([bad]); cek("source eu4/result/eu4 lama FAIL",rc==1 and "path lama" in out,out)
bad=copy.deepcopy(GOOD); bad["source"]="asset ck3/result/ck3/e_mongol_empire-mongol-empire.png"
rc,out=run([bad]); cek("source ck3/result/ck3 lama FAIL",rc==1 and "path lama" in out,out)
# Registri = token + MANIFEST; pihak UJI tidak mengaku terkunci (R-31).
SK=os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0,os.path.join(SK,"creator","scripts"))
import hashlib, shield_flag_coa as sfc  # noqa: E402
man={e["name"]:e for e in json.load(open(os.path.join(SK,"result","MANIFEST.json"),encoding="utf-8"))}
beda=[p for p in sfc.PARTIES if sfc.out_name(p) not in man
      or hashlib.sha256(open(os.path.join(SK,"result",sfc.out_name(p)),"rb").read()).hexdigest()!=man[sfc.out_name(p)]["sha256"]
      or ("LOCKED" in man[sfc.out_name(p)]["status"])==(p in sfc.PIHAK_UJI)]
cek("setiap pihak PARTIES punya token + entri MANIFEST berstatus jujur",not beda,beda)
cek("lambang pihak lain di Venice FAIL",sfc.validasi_coa_party("venice","k_genoa-genoa.png","coa") and not sfc.validasi_coa_party("venice","d_venice-venice.png","coa"),"")
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
