#!/usr/bin/env python3
"""Gate check for still: manifest completeness, no taste verdicts.
Usage: still_check.py manifest.json slots.json --assets-dir DIR
Both slots.json and --assets-dir are required measurement inputs:
without either, the asset files / slot coverage are NOT MEASURED
(exit 2), never PASS. Unmeasured is not PASS.
slots.json: {"slot_ids":[...]} every slot must be covered.
Exit 1 on any FAIL; missing/empty/unrecognised input FAILs, never skips.
Licence is an allowlist: anything unlisted (BELUM, unclear, NC-SA...)
fails. SUPERSEDED items fail: replaced material is not usable."""
import hashlib, json, os, re, sys
REQUIRED=['id', 'slot_id', 'route', 'status', 'licence_status', 'qc_glif', 'qc_wajah_bernama', 'qc_anakronisme', 'path', 'sha256']
ALLOWED_STATUS={"LOCKED","TEST"}
ALLOWED_LICENCE={"own-code","own-generated","generated-ledger","ofl-1.1","cc-by-4.0","cc0-1.0","pd","public-domain","eu-dem-copernicus","mit-cmu","isc","bsd-3-clause"}
def load(path):
    return json.load(open(path,encoding="utf-8"))
ASSETS_DIR=None
def main(argv):
    global ASSETS_DIR
    args=argv[1:]
    if "--assets-dir" in args:
        i=args.index("--assets-dir")
        if i+1>=len(args): print("FAIL --assets-dir needs a directory"); return 1
        ASSETS_DIR=args[i+1]; args=args[:i]+args[i+2:]
    argv=[argv[0]]+args
    if len(argv)>3:
        print("FAIL usage: manifest.json slots.json --assets-dir DIR"); return 1
    if len(argv)!=3 or not ASSETS_DIR:
        missing=[]
        if len(argv)!=3: missing.append("slots.json (slot coverage)")
        if not ASSETS_DIR: missing.append("--assets-dir (asset files + sha256)")
        print("NOT MEASURED: required input missing: "+", ".join(missing)); return 2
    try:
        data=load(argv[1])
    except Exception as e:
        print(f"FAIL unreadable manifest: {e}"); return 1
    items=data.get("items") if isinstance(data,dict) else None
    if not isinstance(items,list) or not items:
        print("FAIL manifest has no items list"); return 1
    fails=[]; seen=set()
    for i,it in enumerate(items):
        if not isinstance(it,dict):
            fails.append(f"item {i} not an object"); continue
        for f in REQUIRED:
            if it.get(f) in (None,"",[],{}):
                fails.append(f"item {i} missing {f}")
        ident=it.get("id")
        if ident in seen: fails.append(f"duplicate id {ident}")
        seen.add(ident)
        if it.get("status") not in ALLOWED_STATUS:
            fails.append(f"{ident} status not LOCKED/TEST (SUPERSEDED/BELUM unusable)")
        if str(it.get("licence_status","")).lower() not in ALLOWED_LICENCE:
            fails.append(f"{ident} licence not in allowlist: {it.get('licence_status')}")
        if not isinstance(it.get("sha256"),str) or not re.fullmatch(r"[0-9a-f]{64}",it["sha256"]):
            fails.append(f"{ident} sha256 not 64 hex")
        if not isinstance(it.get("path"),str) or not it["path"]:
            fails.append(f"{ident} path not a non-empty string")
        if str(it.get("licence_status","")).lower() in ("cc-by-4.0","eu-dem-copernicus") and not it.get("attribution"):
            fails.append(f"{ident} attribution required for licence")
        fp=os.path.join(ASSETS_DIR,str(it.get("path","")))
        if not os.path.isfile(fp):
            fails.append(f"{ident} asset file missing under --assets-dir")
        elif hashlib.sha256(open(fp,"rb").read()).hexdigest()!=it.get("sha256"):
            fails.append(f"{ident} sha256 mismatch with file")
        if it.get("route") not in ("original","photo","generate","fallback-card"):
            fails.append(f"{ident} route outside ladder")
        if it.get("route")=="original" and not it.get("licence_proof"):
            fails.append(f"{ident} original without licence_proof")
        if it.get("route")=="generate" and it.get("ai_label") is not True:
            fails.append(f"{ident} generated still without ai_label")
        for f in ("qc_glif","qc_wajah_bernama","qc_anakronisme"):
            if it.get(f) not in ("PASS","FAIL"):
                fails.append(f"{ident} {f} not PASS/FAIL")
            elif it.get(f)=="FAIL":
                fails.append(f"{ident} {f}=FAIL must regenerate")

    try:
        slots=load(argv[2]).get("slot_ids")
    except Exception as e:
        print(f"FAIL unreadable slots: {e}"); return 1
    if not isinstance(slots,list) or not slots:
        fails.append("slots file has no slot_ids")
    else:
        covered={it.get("slot_id") or it.get("id") for it in items if isinstance(it,dict)}
        for s in slots:
            if s not in covered: fails.append(f"slot {s} not covered")
    for f in fails: print("FAIL",f)
    print(f"{'FAIL' if fails else 'PASS'} {len(items)} items, {len(fails)} failures")
    return 1 if fails else 0
if __name__=="__main__":
    sys.exit(main(sys.argv))
