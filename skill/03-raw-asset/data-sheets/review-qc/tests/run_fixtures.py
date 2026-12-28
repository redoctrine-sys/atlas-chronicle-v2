#!/usr/bin/env python3
"""Fixtures for data_sheets_check.py: good passes; broken exits 1 with FAIL text."""
import copy, json, os, subprocess, sys, tempfile
HERE=os.path.dirname(os.path.abspath(__file__))
CHECK=os.path.join(os.path.dirname(os.path.dirname(HERE)),"review-qc","scripts","data_sheets_check.py")
GOOD={'id': 'DS-001', 'card_type': 'T3', 'status': 'LOCKED', 'licence_status': 'own-code', 'source': 'D-01', 'path': 'sheets/T3.py', 'sha256': 'aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa'}
SECOND=None
ITEMS=[GOOD]+([SECOND] if SECOND else [])
fails=[]
import hashlib
def _exec(obj,args):
    with tempfile.NamedTemporaryFile("w",suffix=".json",delete=False) as f:
        if isinstance(obj,str): f.write(obj)
        else: json.dump(obj,f)
        path=f.name
    r=subprocess.run([sys.executable,"-I",CHECK,path,*args],capture_output=True,text=True)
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
bad=copy.deepcopy(GOOD); bad.pop('card_type')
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
r=subprocess.run([sys.executable,"-I",CHECK,"/nonexistent/manifest.json",_mf_slots.name,"--assets-dir",tempfile.mkdtemp()],capture_output=True,text=True)
cek("missing file fails",r.returncode==1 and "unreadable" in r.stdout+r.stderr,r.stdout+r.stderr)
bad=copy.deepcopy(GOOD); bad["card_type"]="two-claims"
rc,out=run([bad]); cek("test type as LOCKED fails",rc==1 and "test type" in out,out)
good=copy.deepcopy(GOOD); good["card_type"]="scroll"
rc,out=run([good]); cek("scroll card type passes",rc==0,out)
bad=copy.deepcopy(GOOD); bad["card_type"]="scroll"; bad["licence"]="border clipart; licence NOT verified"
rc,out=run([bad]); cek("scroll NOT verified licence fails selection",rc==1 and "pending" in out,out)
bad=copy.deepcopy(GOOD); bad["card_type"]="mystery"
rc,out=run([bad]); cek("unknown card type fails",rc==1 and "unknown" in out,out)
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

# Inventory locked-only (Skipper 2026-12-28 17:31 "Sisakan yang udah
# dikunci coba"): a test/UNSELECTED inventory entry FAILs, never pending.
with tempfile.TemporaryDirectory() as _td:
    _data=b"fixture-test-asset"
    open(os.path.join(_td,"uji.png"),"wb").write(_data)
    for _st in ("test \u2014 contoh uji; UNSELECTED \u2014 awaiting Skipper selection",
                "[UNSELECTED calon \u2014 awaiting Skipper selection] contoh"):
        _inv=[{"name":"uji.png","size":len(_data),
               "sha256":hashlib.sha256(_data).hexdigest(),
               "licence":"Project-proprietary","status":_st}]
        rc,out=_exec(_inv,("--assets-dir",_td,"--inventory"))
        cek("inventory test/UNSELECTED entry fails locked-only",
            rc==1 and "not locked" in out,out)
# Real repo manifest: 49 locked only (62 minus 7 coloured fringe
# stills 18:07 and 6 old T3/P3/A3 panel files 18:08, Skipper
# 2026-12-28), deleted test files absent,
# disk == manifest (no silent extra/missing file).
_real=os.path.join(os.path.dirname(os.path.dirname(HERE)),"result","MANIFEST.json")
if os.path.isfile(_real):
    r=subprocess.run([sys.executable,"-I",CHECK,_real,"--assets-dir",
                      os.path.dirname(_real),"--inventory"],
                     capture_output=True,text=True)
    cek("real MANIFEST.json inventory passes locked-only",
        r.returncode==0 and "PASS" in r.stdout,r.stdout+r.stderr)
    _inv=json.load(open(_real))
    cek("real MANIFEST 49 entries all locked",
        len(_inv)==49 and all(str(x.get("status","")).startswith("locked")
                              for x in _inv),str(len(_inv)))
    _disk=set()
    for _root,_dirs,_files in os.walk(os.path.dirname(_real)):
        for _f in _files:
            _rel=os.path.relpath(os.path.join(_root,_f),os.path.dirname(_real))
            if _rel not in ("MANIFEST.json","README.md"): _disk.add(_rel)
    cek("result disk == manifest, no test file left",
        _disk=={x["name"] for x in _inv},
        str(sorted(_disk^{x["name"] for x in _inv})))
    _gone=["family-tree/20261225-umum-data-sheets-family-tree-pohon-mongol.json",
           "claim-sheet/20261226-baghdad-data-sheets-claim-sheet-aleppo-damascus.png",
           "vignette/20261225-umum-data-sheets-test-manifest-asal-usul.json",
           "t3/20261225-baghdad-data-sheets-t3-qutuz.png"]
    _mag=[f"scroll-fact/20261226-umum-data-sheets-scroll-variasi-generate-{s}.webp"
          for s in ("c-r2c1","d-r2c3","e-r2c5","f-r3c3")]
    _fringe=["scroll-fact/20261226-baghdad-data-sheets-scroll-peletakan1-still-kota-alpha.png"]+[f"scroll-fact/20261226-umum-data-sheets-scroll-variasi-still-{c}-alpha.png" for c in "abcdef"]
    _panel=["panel/20261225-umum-data-sheets-locked-panel-data-sheet.md",
            "t3/20261223-umum-data-sheets-locked-panel-t3-b1-krem-scale-kepala-utuh-blok4.png",
            "t3/20261225-umum-data-sheets-locked-portrait-t3-b1-krem.png"]
    cek("deleted fringe stills absent from result",
        not any(os.path.exists(os.path.join(os.path.dirname(_real),g))
                for g in _fringe),str(_fringe))
    cek("deleted old panel absent from result",
        not any(os.path.exists(os.path.join(os.path.dirname(_real),g))
                for g in _panel),str(_panel))
    cek("deleted magenta generate-raw absent from result",
        not any(os.path.exists(os.path.join(os.path.dirname(_real),g))
                for g in _mag),str(_mag))
    import collections as _c
    cek("real MANIFEST three groups 8/38/3",
        _c.Counter(x["name"].split("/")[0] for x in _inv)==
        {"family-tree":8,"scroll-fact":38,"kartu-tokoh":3},
        str(_c.Counter(x["name"].split("/")[0] for x in _inv)))
    cek("old result folders gone",
        not any(os.path.isdir(os.path.join(os.path.dirname(_real),d))
                for d in ("scroll","scroll-variasi","t3","contact-sheet")),
        "scroll/scroll-variasi/t3/contact-sheet")
    cek("deleted test files absent from result",
        not any(os.path.exists(os.path.join(os.path.dirname(_real),g))
                for g in _gone),str(_gone))
# Magenta generate-raw negative (Skipper 2026-12-28 18:02 "Yang
# magenta itu hapus deh"): locked status does not save a solid-
# magenta chroma-key intermediate in the inventory.
with tempfile.TemporaryDirectory() as _td:
    from PIL import Image
    os.makedirs(os.path.join(_td,"scroll-fact"))
    _p=os.path.join(_td,"scroll-fact","scroll-variasi-generate-c-r2c1.webp")
    Image.new("RGB",(64,64),(255,0,255)).save(_p)
    _data=open(_p,"rb").read()
    _inv=[{"name":"scroll-fact/scroll-variasi-generate-c-r2c1.webp","size":len(_data),
           "sha256":hashlib.sha256(_data).hexdigest(),
           "licence":"Project-proprietary","status":"locked — uji"}]
    rc,out=_exec(_inv,("--assets-dir",_td,"--inventory"))
    cek("inventory magenta generate-raw fails",rc==1 and "magenta" in out,out)
    _p2=os.path.join(_td,"scroll-fact","renamed.webp")
    Image.new("RGB",(64,64),(254,3,249)).save(_p2)
    _data=open(_p2,"rb").read()
    _inv[0].update(name="scroll-fact/renamed.webp",size=len(_data),
                   sha256=hashlib.sha256(_data).hexdigest())
    rc,out=_exec(_inv,("--assets-dir",_td,"--inventory"))
    cek("inventory renamed magenta pixels fail",rc==1 and "magenta" in out,out)
    # Magenta fringe negative (Skipper 2026-12-28 18:07 "Oke
    # lakukan"): semi-transparent pink edge pixels fail even
    # under a fresh name and locked status.
    _im=Image.new("RGBA",(200,200),(210,180,120,255))
    for _y in range(200):
        for _x in range(200):
            if _x<20 or _y<20:
                _im.putpixel((_x,_y),(225,190,186,128))
    _p3=os.path.join(_td,"scroll-fact","still-baru-alpha.png"); _im.save(_p3)
    _data=open(_p3,"rb").read()
    _inv[0].update(name="scroll-fact/still-baru-alpha.png",size=len(_data),
                   sha256=hashlib.sha256(_data).hexdigest())
    rc,out=_exec(_inv,("--assets-dir",_td,"--inventory"))
    cek("inventory magenta fringe still fails",rc==1 and "fringe" in out,out)
    # Old panel negative (Skipper 2026-12-28 18:08 "Hapus").
    _p4=os.path.join(_td,"panel"); os.makedirs(_p4)
    open(os.path.join(_p4,"lama.md"),"wb").write(b"panel lama")
    _inv[0].update(name="panel/lama.md",size=10,
                   sha256=hashlib.sha256(b"panel lama").hexdigest())
    rc,out=_exec(_inv,("--assets-dir",_td,"--inventory"))
    cek("inventory old T3/P3/A3 panel fails",rc==1 and "old T3/P3/A3 panel" in out,out)
    # Three-group negative (Skipper 2026-12-28 18:09 "Oke rapikan
    # folder data sheet sekatanh. Harisnya cuma ada 3 ya?"): a
    # clean locked file in an old folder still FAILs.
    _p5=os.path.join(_td,"scroll"); os.makedirs(_p5)
    _im2=Image.new("RGBA",(64,64),(210,180,120,255))
    _im2.save(os.path.join(_p5,"bersih-alpha.png"))
    _data=open(os.path.join(_p5,"bersih-alpha.png"),"rb").read()
    _inv[0].update(name="scroll/bersih-alpha.png",size=len(_data),
                   sha256=hashlib.sha256(_data).hexdigest())
    rc,out=_exec(_inv,("--assets-dir",_td,"--inventory"))
    cek("inventory old scroll folder fails three-group gate",
        rc==1 and "three data-sheets groups" in out,out)
# New-folder rule (Skipper 2026-12-28 18:13 "Oke buat aturan.
# Jima nanti ada perlu data sheet. Bisa recrete baru dengan
# folder yang baru juga"): a new group folder passes only when
# CATALOG + rules beside result/ record it with a Skipper
# verdict + date; unrecorded new folder FAILs, recorded passes.
with tempfile.TemporaryDirectory() as _td:
    _res=os.path.join(_td,"result"); os.makedirs(os.path.join(_res,"rantai-utang"))
    _data=b"fixture-rantai"
    open(os.path.join(_res,"rantai-utang","kartu.png"),"wb").write(_data)
    _inv=[{"name":"rantai-utang/kartu.png","size":len(_data),
           "sha256":hashlib.sha256(_data).hexdigest(),
           "licence":"Project-proprietary",
           "status":"locked \u2014 [LOCKED Skipper 2026-12-29]"}]
    rc,out=_exec(_inv,("--assets-dir",_res,"--inventory"))
    cek("inventory unrecorded new folder fails",
        rc==1 and "not recorded" in out,out)
    _rec="| `rantai-utang/` | 1 | Skipper 2026-12-29 WIB verdict |\n"
    open(os.path.join(_td,"CATALOG.md"),"w").write(_rec)
    rc,out=_exec(_inv,("--assets-dir",_res,"--inventory"))
    cek("inventory new folder recorded in CATALOG only fails",
        rc==1 and "not recorded" in out,out)
    os.makedirs(os.path.join(_td,"creator"))
    open(os.path.join(_td,"creator","data-sheets-rules.md"),"w").write(
        "[LOCKED Skipper 2026-12-29 WIB] `rantai-utang/` group.\n")
    rc,out=_exec(_inv,("--assets-dir",_res,"--inventory"))
    cek("inventory recorded new folder passes",rc==0,out)
print("FAILURES",len(fails)); sys.exit(1 if fails else 0)
