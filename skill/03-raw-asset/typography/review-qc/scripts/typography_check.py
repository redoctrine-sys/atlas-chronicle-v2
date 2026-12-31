#!/usr/bin/env python3
"""Gate check for typography: manifest completeness, no taste verdicts.
Usage: typography_check.py manifest.json slots.json --assets-dir DIR
Both slots.json and --assets-dir are required measurement inputs:
without either, the asset files / slot coverage are NOT MEASURED
(exit 2), never PASS. Unmeasured is not PASS.
slots.json: {"slot_ids":[...]} every slot must be covered.
Manifest: plain list per ../../asset-manifest-contract.md
(inventory name/licence entries + selection id/licence_status
entries); --inventory checks a whole library manifest and
reports UNSELECTED/unclassified as pending, never selected.
Exit 1 on any FAIL; missing/empty/unrecognised input FAILs, never skips.
Licence is an allowlist: anything unlisted (BELUM, unclear, NC-SA...)
fails. SUPERSEDED items fail: replaced material is not usable."""
import hashlib, json, os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from asset_manifest import (classify_status, entry_id, entry_path,
    entry_refs, is_selection, licence_state, load_manifest,
    verify_asset_file)
REQUIRED=['id', 'element', 'font', 'status', 'licence_status', 'size_px_1080p', 'path', 'sha256']
ALLOWED_STATUS={"LOCKED","TEST"}
ALLOWED_LICENCE={"own-code","own-generated","generated-ledger","ofl-1.1","cc-by-4.0","cc0-1.0","pd","public-domain","eu-dem-copernicus","mit-cmu","isc","bsd-3-clause"}
def load(path):
    return json.load(open(path,encoding="utf-8"))
ASSETS_DIR=None
def main(argv):
    global ASSETS_DIR
    args=argv[1:]
    inventory="--inventory" in args
    args=[a for a in args if a!="--inventory"]
    if "--assets-dir" in args:
        i=args.index("--assets-dir")
        if i+1>=len(args): print("FAIL --assets-dir needs a directory"); return 1
        ASSETS_DIR=args[i+1]; args=args[:i]+args[i+2:]
    argv=[argv[0]]+args
    if len(argv)>3 or (inventory and len(argv)!=2):
        print("FAIL usage: manifest.json [slots.json] --assets-dir DIR [--inventory]"); return 1
    if (len(argv)!=3 and not inventory) or not ASSETS_DIR:
        missing=[]
        if len(argv)!=3 and not inventory: missing.append("slots.json (slot coverage)")
        if not ASSETS_DIR: missing.append("--assets-dir (asset files + sha256)")
        print("NOT MEASURED: required input missing: "+", ".join(missing)); return 2
    try:
        data=load(argv[1])
    except Exception as e:
        print(f"FAIL unreadable manifest: {e}"); return 1
    items,err=load_manifest(data)
    if err:
        print("FAIL",err); return 1
    fails=[]; held=[]; pending={"unselected":0,"unclassified":0,"licence":0}
    seen=set()
    for i,it in enumerate(items):
        if not isinstance(it,dict):
            fails.append(f"item {i} not an object"); continue
        selection=is_selection(it)
        for f in (REQUIRED if selection else
                  ['name','size','sha256','licence','status']):
            if it.get(f) in (None,"",[],{}):
                fails.append(f"item {i} missing {f}")
        ident=entry_id(it)
        if ident in seen: fails.append(f"duplicate id {ident}")
        seen.add(ident)
        cls=classify_status(it.get("status"))
        if selection and cls not in ("locked","test"):
            fails.append(f"{ident} status not LOCKED/TEST ({cls}; SUPERSEDED/BELUM unusable)")
        elif not selection and cls=="superseded":
            fails.append(f"{ident} status superseded (SUPERSEDED unusable)")
        elif not selection and cls in pending:
            pending[cls]+=1
        lic_state,lic_detail=licence_state(it)
        if lic_state=="fail":
            fails.append(f"{ident} licence not in allowlist: {lic_detail}")
        elif lic_state=="pending":
            if selection:
                fails.append(f"{ident} licence pending, not proven: {lic_detail}")
            else:
                pending["licence"]+=1
        if not isinstance(it.get("sha256"),str) or not re.fullmatch(r"[0-9a-f]{64}",it.get("sha256") or ""):
            fails.append(f"{ident} sha256 not 64 hex")
        if not isinstance(entry_path(it),str) or not entry_path(it):
            fails.append(f"{ident} path not a non-empty string")
        if str(it.get("licence_status","")).lower() in ("cc-by-4.0","eu-dem-copernicus") and not it.get("attribution"):
            fails.append(f"{ident} attribution required for licence")
        if "legend" in str(entry_path(it) or "").lower():
            fails.append(f"{ident} aset legend rumahnya environment "
                         "(vonis Skipper 2026-12-28 18:31 'Pindahkan "
                         "legend ke environment'); typography hanya "
                         "rumah font Cormorant SC + Italianno")
        fp=os.path.join(ASSETS_DIR,str(entry_path(it) or ""))
        verr=verify_asset_file(fp,it)
        if verr:
            fails.append(f"{ident} {verr}")
        if selection:
            el=str(it.get("element","")).lower()
            font=str(it.get("font","")).lower()
            opus_surface=el.startswith(("plaque","legend","inset","label-kota","label_kota"))
            if opus_surface and not font.startswith(("cormorant sc","italianno")):
                fails.append(f"{ident} Opus-surface font must be Cormorant SC/Italianno, not {it.get('font')}")
            elif not font.startswith(("alegreya","cormorant sc","italianno")):
                fails.append(f"{ident} font outside locked families (Alegreya/Cormorant SC/Italianno)")
            if "sans" in str(it.get("font","")).lower() and (el.startswith("legend") or el.startswith("inset") or el.startswith("subtitle")):
                fails.append(f"{ident} Alegreya Sans superseded for ep2+ legend/inset")
            sizes={"subtitle":28,"legend-title":19,"legend-label":18,"inset-tab":15,"act-title":31}
            if el in sizes and it.get("size_px_1080p")!=sizes[el]:
                fails.append(f"{ident} locked size for {el} is {sizes[el]}px")

    if not inventory:
        try:
            slots=load(argv[2]).get("slot_ids")
        except Exception as e:
            print(f"FAIL unreadable slots: {e}"); return 1
        if not isinstance(slots,list) or not slots:
            fails.append("slots file has no slot_ids")
        else:
            by_ref={}
            for it in items:
                if isinstance(it,dict):
                    for ref in entry_refs(it):
                        by_ref.setdefault(ref,it)
            for s in slots:
                if s not in by_ref:
                    fails.append(f"slot {s} not covered")
                else:
                    cls=classify_status(by_ref[s].get("status"))
                    if cls=="unselected":
                        held.append(f"slot {s} cites UNSELECTED entry "
                                    f"{entry_id(by_ref[s])}: selection "
                                    "pending Skipper, not decided here")
                    elif cls not in ("locked","test"):
                        fails.append(f"slot {s} cites {cls} entry "
                                     f"{entry_id(by_ref[s])}: not usable")
    for f in fails: print("FAIL",f)
    for h in held: print("HELD",h)
    if any(pending.values()):
        print("PENDING "+" ".join(f"{k}={v}" for k,v in pending.items() if v)
              +" (reported, not selected/decided)")
    verdict="FAIL" if fails else ("HELD" if held else "PASS")
    print(f"{verdict} {len(items)} items, {len(fails)} failures")
    return 1 if fails else (2 if held else 0)
if __name__=="__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
