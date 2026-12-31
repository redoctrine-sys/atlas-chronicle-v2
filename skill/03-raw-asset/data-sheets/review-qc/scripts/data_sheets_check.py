#!/usr/bin/env python3
"""Gate check for data-sheets: manifest completeness, no taste verdicts.
Usage: data_sheets_check.py manifest.json slots.json --assets-dir DIR
Both slots.json and --assets-dir are required measurement inputs:
without either, the asset files / slot coverage are NOT MEASURED
(exit 2), never PASS. Unmeasured is not PASS.
slots.json: {"slot_ids":[...]} every slot must be covered.
Manifest: plain list per ../../asset-manifest-contract.md
(inventory name/licence entries + selection id/licence_status
entries); --inventory checks the result/ library manifest, which
holds locked files only (Skipper 2026-12-28 17:31 WIB "Sisakan
yang udah dikunci coba"): any non-locked inventory entry FAILs.
Magenta generate-raw intermediates also FAIL in inventory
(Skipper 2026-12-28 18:02 WIB "Yang magenta itu hapus deh"):
solid-magenta chroma-key input is a production intermediate,
never a locked result or style reference (rules §7/§8).
Coloured city stills with pink/magenta keying fringe on the
feathered alpha edge also FAIL (Skipper 2026-12-28 18:07 WIB
"Oke lakukan"): measured 22.1% of edge pixels pink on the
deleted specimen, 22.7-23.0% on its six placement stills,
0% on border/font layers; style reference is the sepia
parchment example image (rules §8). Old T3/P3/A3 panel
version files also FAIL (Skipper 2026-12-28 18:08 WIB
"Hapus"): superseded by the sepia scroll. Inventory entries
live in three groups (Skipper 2026-12-28 18:09 WIB "Oke
rapikan folder data sheet sekatanh. Harisnya cuma ada 3 ya?
Family tree, scroll fact dan kartu tokoh?"): family-tree/,
scroll-fact/, kartu-tokoh/. The three are not a closed set
(Skipper 2026-12-28 18:13 WIB "Oke buat aturan. Jima nanti ada
perlu data sheet. Bisa recrete baru dengan folder yang baru
juga"): a future data sheet may be recreated in a NEW group
folder, never forced into the three and never by reviving a
merged/deleted folder (scroll/, scroll-variasi/, t3/,
contact-sheet/, panel/, claim-sheet/, vignette/ FAIL). A new
group is recognised only when CATALOG.md and
creator/data-sheets-rules.md (beside the result/ assets dir)
both record "`<group>/`" with a Skipper verdict + date nearby;
an unrecorded new folder FAILs.
Kartu tokoh/family tree (Skipper 2026-12-28 18:33 WIB "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree"):
kartu tokoh dipakai saat tokoh penting pertama diperkenalkan,
di-generate baru tiap tokoh berbeda, tokoh sama kartu sama
sepanjang video; family tree saat silsilah menentukan
keputusan, generate baru per silsilah, silsilah sama tree sama
sepanjang video; acuan QC style terkunci rules §9/§10.
Selection entries kartu-tokoh-a/b wajib tokoh_id+ kartu_ref+
pemakaian+acuan_qc_style, family-tree wajib silsilah_id+
tree_ref+alasan_pakai+acuan_qc_style; pelanggaran FAIL.
Exit 1 on any FAIL; missing/empty/unrecognised input FAILs, never skips.
Licence is an allowlist: anything unlisted (BELUM, unclear, NC-SA...)
fails. SUPERSEDED items fail: replaced material is not usable."""
import hashlib, json, os, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
from asset_manifest import (classify_status, entry_id, entry_path,
    entry_refs, is_selection, licence_state, load_manifest,
    verify_asset_file)
REQUIRED=['id', 'card_type', 'status', 'licence_status', 'source', 'path', 'sha256']
ALLOWED_STATUS={"LOCKED","TEST"}
ALLOWED_LICENCE={"own-code","own-generated","generated-ledger","ofl-1.1","cc-by-4.0","cc0-1.0","pd","public-domain","eu-dem-copernicus","mit-cmu","isc","bsd-3-clause"}
def load(path):
    return json.load(open(path,encoding="utf-8"))
def magenta_raw(fp, name):
    # Solid-magenta chroma-key generate raw (rules §7 step 3) is an
    # intermediate: the locked asset is the keyed sepia alpha layer.
    # Name pattern catches LFS-pointer files; pixel share catches a
    # renamed copy when the bytes are materialised and decodable.
    if re.search(r"-generate-[a-z]-r\dc\d\.(webp|png)$", str(name or "")):
        return True
    try:
        from PIL import Image
        with Image.open(fp) as im:
            px=list(im.convert("RGB").resize((64,64)).getdata())
    except Exception:
        return False
    mag=sum(1 for r,g,b in px if r>180 and b>180 and g<120)
    return mag/len(px) > 0.5
def pointer_lfs(fp):
    """True: hanya penunjuk LFS, piksel tidak bisa diukur."""
    try:
        with open(fp, "rb") as fh:
            return fh.read(64).startswith(b"version https://git-lfs")
    except OSError:
        return False
DELETED_STILL=re.compile(
    r"(still-kota-alpha|scroll-variasi-still-[a-f]-alpha)\.png$")
OLD_PANEL=re.compile(
    r"(^panel/|locked-panel-t3|locked-portrait-t3|"
    r"locked-contact-sheet-panel-t3)")
def magenta_fringe(fp, name):
    # Pink keying fringe: semi-transparent edge pixels with
    # r well above g and b ~= g (sepia edge has b well below g).
    # r >= 130: merah tua bingkai family-tree (median 98,44,40) bukan
    # tepi kunci magenta (2026-12-31).
    if DELETED_STILL.search(str(name or "")):
        return True
    try:
        from PIL import Image
        import numpy as np
        with Image.open(fp) as im:
            a=np.array(im.convert("RGBA")).astype(int)
    except Exception:
        return False
    r,g,b,al=a[:,:,0],a[:,:,1],a[:,:,2],a[:,:,3]
    edge=(al>10)&(al<255)
    if edge.sum()<1000:
        return False
    pink=edge&(r>=130)&(r-g>25)&(np.abs(b-g)<=10)
    return pink.sum()>1000 and pink.sum()/edge.sum()>0.05
def old_panel(name):
    return bool(OLD_PANEL.search(str(name or "")))
GROUPS=("family-tree/","scroll-fact/","kartu-tokoh/")
OLD_GROUPS=("scroll/","scroll-variasi/","t3/","contact-sheet/",
            "panel/","claim-sheet/","vignette/")
_record_cache={}
def _recorded(group, assets_dir):
    # New folder (Skipper 2026-12-28 18:13): recognised only
    # when CATALOG + rules beside result/ record the group
    # with a Skipper verdict + date. Missing record = FAIL.
    base=pathlib.Path(assets_dir).resolve().parent
    for rel in ("CATALOG.md","creator/data-sheets-rules.md"):
        fp=base/rel
        if fp not in _record_cache:
            try: _record_cache[fp]=fp.read_text(encoding="utf-8")
            except Exception: _record_cache[fp]=""
        text=_record_cache[fp]; needle=f"`{group}/`"; ok=False
        start=0
        while True:
            i=text.find(needle,start)
            if i<0: break
            window=text[max(0,i-600):i+600]
            if "Skipper" in window and re.search(
                    r"20\d\d-\d\d-\d\d",window):
                ok=True; break
            start=i+1
        if not ok: return False
    return True
def group_fail(name, assets_dir):
    name=str(name or "")
    if name.startswith(GROUPS): return None
    if name.startswith(OLD_GROUPS) or "/" not in name:
        return "old"
    group=name.split("/")[0]
    return None if _recorded(group,assets_dir) else "unrecorded"
KARTU_SPECIMEN=("kartu-tokoh/20261226-baghdad-data-sheets-t3-"
    "kartu-tokoh-panel-lengkung.png",
    "kartu-tokoh/20261226-baghdad-data-sheets-t3-"
    "kartu-tokoh-sketsa-sepia-samping.png")
TREE_SPECIMEN=("family-tree/20261226-baghdad-data-sheets-"
    "family-tree-hasil-akhir.png",)
def _acuan_ok(ref, specimens, section):
    ref=str(ref or "")
    return any(s in ref for s in specimens) or (
        "data-sheets-rules" in ref and section in ref)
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
    seen=set(); kartu_entries=[]; tree_entries=[]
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
        elif not selection and inventory and cls!="locked":
            fails.append(f"{ident} inventory entry not locked ({cls}); "
                         "result/ locked-only, test/UNSELECTED files "
                         "deleted 2026-12-28")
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
        fp=os.path.join(ASSETS_DIR,str(entry_path(it) or ""))
        if inventory and magenta_raw(fp, entry_path(it)):
            fails.append(f"{ident} magenta generate-raw intermediate "
                         "in result/; deleted 2026-12-28, keyed alpha "
                         "layer is the locked asset (rules §7)")
        if inventory and magenta_fringe(fp, entry_path(it)):
            fails.append(f"{ident} magenta fringe coloured still "
                         "in result/; deleted 2026-12-28 18:07, "
                         "sepia parchment example is the style "
                         "reference (rules §8)")
        if inventory:
            gf=group_fail(entry_path(it),ASSETS_DIR)
            if gf=="old":
                fails.append(f"{ident} outside the three data-sheets "
                             "groups family-tree/scroll-fact/kartu-tokoh "
                             "(Skipper 2026-12-28 18:09); old scroll/"
                             "scroll-variasi/t3/contact-sheet folders "
                             "were merged away")
            elif gf=="unrecorded":
                fails.append(f"{ident} new data-sheets folder "
                             f"{str(entry_path(it)).split('/')[0]}/ not "
                             "recorded with a Skipper verdict + date "
                             "in CATALOG.md + creator/"
                             "data-sheets-rules.md (Skipper "
                             "2026-12-28 18:13 new-folder rule)")
        if inventory and old_panel(entry_path(it)):
            fails.append(f"{ident} old T3/P3/A3 panel version "
                         "in result/; deleted 2026-12-28 18:08, "
                         "superseded by sepia scroll")
        verr=verify_asset_file(fp,it)
        if verr:
            fails.append(f"{ident} {verr}")
        if selection:
            test_types={"D-06","D-07","D-08","D-09","D-10","D-11","D-12","D-13","D-14","two-claims","timeline","debt-chain","two-city","map-list","vox-classic"}
            if it.get("card_type") in ("C3-seal","raw-vox"):
                fails.append(f"{ident} card type rejected")
            elif it.get("card_type") in ("T3","P3","A3"):
                # D1 review Sonnet raw1-5, vonis Skipper
                # 2026-12-28 18:42 "Perbaiki": panel T3/P3/A3
                # dihapus Skipper 18:08 "Hapus", status mati;
                # bukan entri pilihan LOCKED lagi. Pengganti:
                # kartu-tokoh-a/b, scroll, family-tree.
                fails.append(f"{ident} card_type "
                             f"{it.get('card_type')} panel "
                             "T3/P3/A3 mati (dihapus Skipper "
                             "2026-12-28 18:08); pakai "
                             "kartu-tokoh-a/b, scroll, atau "
                             "family-tree")
            elif it.get("card_type") not in test_types|{"family-tree","scroll","kartu-tokoh-a","kartu-tokoh-b"}:
                fails.append(f"{ident} unknown card_type")
            if it.get("card_type") in test_types and classify_status(it.get("status"))=="locked":
                fails.append(f"{ident} test type presented as LOCKED")
            if it.get("card_type") in ("kartu-tokoh-a","kartu-tokoh-b"):
                kartu_entries.append(it)
                for f in ("tokoh_id","kartu_ref","pemakaian","acuan_qc_style"):
                    if it.get(f) in (None,"",[],{}):
                        fails.append(f"{ident} kartu tokoh missing {f} "
                            "(generate baru per tokoh, konsisten "
                            "sepanjang video, acuan QC style "
                            "terkunci §9; Skipper 2026-12-28 18:33)")
                if it.get("pemakaian") not in (None,"","perkenalan-pertama","pengulangan"):
                    fails.append(f"{ident} kartu tokoh pemakaian "
                        f"{it.get('pemakaian')} not perkenalan-pertama/"
                        "pengulangan (kartu saat tokoh penting "
                        "pertama diperkenalkan)")
                if it.get("acuan_qc_style") and not _acuan_ok(
                        it.get("acuan_qc_style"),KARTU_SPECIMEN,"§9"):
                    fails.append(f"{ident} kartu tokoh acuan_qc_style "
                        "bukan style terkunci §9 (spesimen "
                        "kartu-tokoh panel-lengkung/sketsa-sepia)")
                if any(s in str(it.get("kartu_ref") or "")
                       for s in KARTU_SPECIMEN):
                    fails.append(f"{ident} kartu tokoh memakai "
                        "spesimen terkunci sebagai kartu; wajib "
                        "generate baru per tokoh")
            if it.get("card_type")=="family-tree":
                tree_entries.append(it)
                for f in ("silsilah_id","tree_ref","alasan_pakai","acuan_qc_style"):
                    if it.get(f) in (None,"",[],{}):
                        fails.append(f"{ident} family tree missing {f} "
                            "(generate baru per silsilah, konsisten "
                            "sepanjang video, acuan QC style "
                            "terkunci §10; Skipper 2026-12-28 18:33)")
                if it.get("alasan_pakai") not in (None,"","silsilah-menentukan-keputusan"):
                    fails.append(f"{ident} family tree alasan_pakai "
                        f"{it.get('alasan_pakai')} not "
                        "silsilah-menentukan-keputusan (family tree "
                        "saat silsilah menentukan keputusan)")
                if it.get("acuan_qc_style") and not _acuan_ok(
                        it.get("acuan_qc_style"),TREE_SPECIMEN,"§10"):
                    fails.append(f"{ident} family tree acuan_qc_style "
                        "bukan style terkunci §10 (spesimen "
                        "family-tree hasil-akhir lima layer)")
                if any(s in str(it.get("tree_ref") or "")
                       for s in TREE_SPECIMEN):
                    fails.append(f"{ident} family tree memakai "
                        "spesimen terkunci sebagai tree; wajib "
                        "generate baru per silsilah")

    # Konsistensi sepanjang video + generate baru (18:33):
    # sama -> kartu/tree sama; berbeda -> kartu/tree berbeda.
    for entries,idf,reff,label in (
            (kartu_entries,"tokoh_id","kartu_ref","kartu tokoh"),
            (tree_entries,"silsilah_id","tree_ref","family tree")):
        by_id={}; by_ref={}
        for it in entries:
            i,r=it.get(idf),it.get(reff)
            if not i or not r: continue
            # dua model kartu (2026-12-29): satu gambar tiap model
            if it.get("model")=="kartu-di-peta": i=f"{i} (di peta)"
            if i in by_id and by_id[i]!=r:
                fails.append(f"{label} {i} tidak konsisten: "
                    f"{reff} berubah {by_id[i]} -> {r} sepanjang "
                    "video (wajib sama)")
            if r in by_ref and by_ref[r]!=i:
                fails.append(f"{label} {r} dipakai {by_ref[r]} dan "
                    f"{i}: wajib generate baru tiap "
                    f"{'tokoh' if label=='kartu tokoh' else 'silsilah'} berbeda")
            by_id.setdefault(i,r); by_ref.setdefault(r,i)
    _perkenalan={}
    for it in kartu_entries:
        if it.get("tokoh_id"):
            _perkenalan.setdefault(it["tokoh_id"],[]).append(
                it.get("pemakaian"))
    for tokoh,pemakaians in _perkenalan.items():
        if pemakaians.count("perkenalan-pertama")!=1:
            fails.append(f"kartu tokoh {tokoh} wajib tepat satu "
                "pemakaian perkenalan-pertama (saat tokoh penting "
                f"pertama diperkenalkan), dapat {pemakaians}")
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
    ukur=[entry_path(it) for it in items if inventory and isinstance(it,dict)
          and str(entry_path(it) or "").lower().endswith((".png",".webp",".jpg"))
          and pointer_lfs(os.path.join(ASSETS_DIR,str(entry_path(it))))]
    if ukur:
        print(f"NOT MEASURED {len(ukur)} gambar masih penunjuk LFS: piksel "
              "(magenta) tidak diperiksa; jalankan git lfs pull")
    if any(pending.values()):
        print("PENDING "+" ".join(f"{k}={v}" for k,v in pending.items() if v)
              +" (reported, not selected/decided)")
    verdict="FAIL" if fails else ("HELD" if held or ukur else "PASS")  # tak terukur bukan PASS
    print(f"{verdict} {len(items)} items, {len(fails)} failures")
    return 1 if fails else (2 if held or ukur else 0)
if __name__=="__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
