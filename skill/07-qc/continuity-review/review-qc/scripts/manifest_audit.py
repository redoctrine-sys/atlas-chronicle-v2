#!/usr/bin/env python3
"""Mechanical audit of a continuity QC pack (frame manifest).

Checks (rules in ../../creator/continuity-rules.md, schema in
../../creator/references/frame-manifest.md): schema, unique unit ids,
one claim sentence and fact references per unit, fallback tier 0, no
placeholder/waiting image, duplicate image content by sha256 across
units (declared prolog echo only), potong_kata on multi-image units
with the trigger word in the unit text, pop-up only on a map shot
with no collision, sheet gate fields (complete declared, <=4 columns,
panel >=480 px, filled == panels, labels_match), and deferred item 15
pre-render half: on-screen label wording matches teks_kanon (declared
label_exception = WARN) and every important name spoken appears as a
label. With --script, unit text and script_sha256 are compared
against the locked script parsed by the ONE official parser
(02-voice-over parse_naskah, via 06-assembly parse_locked_script);
without --script that comparison is NOT MEASURED.

Findings are FAIL / WARN / NOT MEASURED with evidence; no score.
Exit 0 all measured items pass, 1 a measured item fails,
2 cannot run, 3 nothing failed but items NOT MEASURED.
"""
import argparse, hashlib, importlib.util, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve()
SKILL_ROOT = HERE.parents[4]  # skill/


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s'-]", " ", str(s).lower())).strip()


def parse_locked_script(script_path):
    path = (SKILL_ROOT / "06-assembly" / "assembly-and-delivery"
            / "review-qc" / "scripts" / "manifest_check.py")
    spec = importlib.util.spec_from_file_location("manifest_check_06", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.parse_locked_script(script_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--script", help="locked script file")
    a = ap.parse_args()
    mpath = pathlib.Path(a.manifest)
    try:
        man = json.loads(mpath.read_text())
    except Exception as e:
        print(f"cannot run: manifest unreadable: {e}")
        return 2
    fails, warns, not_measured = [], [], []

    def fail(msg):
        fails.append(msg)
        print("FAIL", msg)

    def warn(msg):
        warns.append(msg)
        print("WARN", msg)

    if man.get("schema") != "frame-manifest/1":
        fail(f"schema {man.get('schema')!r} != frame-manifest/1")
    units = man.get("units")
    if not isinstance(units, list) or not units:
        fail("units empty or missing")
        units = units if isinstance(units, list) else []
    seen_ids, seen_sha = set(), {}
    for u in units:
        uid = u.get("id")
        if not uid or uid in seen_ids:
            fail(f"unit id missing/duplicate: {uid!r}")
            continue
        seen_ids.add(uid)
        text = u.get("teks_kanon") or ""
        if not text.strip():
            fail(f"{uid}: teks_kanon empty")
        if not (u.get("claim") or "").strip():
            fail(f"{uid}: claim sentence missing (unproven claim cannot be judged)")
        if not u.get("fact_refs"):
            if u.get("unverified"):
                warn(f"{uid}: no fact_refs, declared unverified [BELUM VERIFIED]")
            else:
                fail(f"{uid}: fact_refs empty and not declared unverified")
        if not u.get("fingerprint"):
            warn(f"{uid}: no state fingerprint [TEST]")
        labels = u.get("labels") or []
        label_texts = []
        for lab in labels:
            lt = lab.get("text") or ""
            label_texts.append(lt)
            if norm(lt) and norm(lt) in norm(text):
                continue
            if lab.get("label_exception"):
                warn(f"{uid}: label {lt!r} exception: {lab['label_exception']}")
            else:
                fail(f"{uid}: label {lt!r} wording != teks_kanon (item 15)")
        for name in u.get("important_names") or []:
            if norm(name) not in [norm(t) for t in label_texts]:
                fail(f"{uid}: important name {name!r} spoken, not on screen (item 15)")
            if norm(name) not in norm(text):
                warn(f"{uid}: important name {name!r} not in teks_kanon")
        images = u.get("images")
        if not isinstance(images, list) or not images:
            fail(f"{uid}: images empty (waiting unit refused, never invented)")
            continue
        for i, img in enumerate(images):
            where = f"{uid} image[{i}] {img.get('file')!r}"
            for k in ("file", "kind", "display", "owner"):
                if not img.get(k):
                    fail(f"{where}: missing {k}")
            if img.get("fallback_tier") != 0:
                fail(f"{where}: fallback_tier {img.get('fallback_tier')!r} != 0")
            if img.get("placeholder") or img.get("waiting"):
                fail(f"{where}: placeholder/waiting image in QC pack")
            sha = img.get("sha256")
            if not sha:
                warn(f"{where}: no sha256, duplicate check by path only")
                sha = f"path:{img.get('file')}"
            if sha in seen_sha and seen_sha[sha] != uid and not img.get("echo_of"):
                fail(f"{where}: duplicate content of unit {seen_sha[sha]} "
                     f"(hash, not path); declare echo_of if prolog echo")
            seen_sha.setdefault(sha, uid)
            if i >= 1:
                pk = img.get("potong_kata")
                if not pk:
                    fail(f"{where}: multi-image unit without potong_kata")
                elif norm(pk) not in norm(text):
                    fail(f"{where}: potong_kata {pk!r} not in unit text")
            if img.get("kind") == "popup":
                if img.get("popup_on") != "map":
                    fail(f"{where}: pop-up on {img.get('popup_on')!r}, map shots only")
                if img.get("collides_with"):
                    fail(f"{where}: pop-up collides with {img['collides_with']}")
    sheets = man.get("sheets")
    if not isinstance(sheets, list) or not sheets:
        not_measured.append("no sheets[] in manifest: sheet gate NOT MEASURED")
        print("NOT MEASURED sheet gate (no sheets[])")
    for s in sheets or []:
        where = f"sheet {s.get('file')!r}"
        if "complete" not in s:
            fail(f"{where}: complete/incomplete not declared")
            continue
        if (s.get("columns") or 99) > 4:
            fail(f"{where}: columns {s.get('columns')} > 4")
        if (s.get("panel_width_px") or 0) < 480:
            fail(f"{where}: panel_width_px {s.get('panel_width_px')} < 480")
        if s["complete"]:
            if s.get("filled") != s.get("panels"):
                fail(f"{where}: complete but filled {s.get('filled')} "
                     f"!= panels {s.get('panels')} (empty slot)")
            if s.get("labels_match") is not True:
                fail(f"{where}: labels_match not verified true")
    if a.script:
        spath = pathlib.Path(a.script)
        if not spath.exists():
            print(f"cannot run: script not found: {spath}")
            return 2
        sha = hashlib.sha256(spath.read_bytes()).hexdigest()
        if man.get("script_sha256") != sha:
            fail("script_sha256 != locked script file sha256")
        try:
            locked = parse_locked_script(spath)
        except SystemExit as e:
            fail(f"locked script unparseable by official parser: {e}")
            locked = {}
        for u in units:
            uid = u.get("id")
            if uid not in locked:
                fail(f"{uid}: not in locked script")
            elif norm(u.get("teks_kanon") or "") != norm(locked[uid]):
                fail(f"{uid}: teks_kanon != locked script text")
    else:
        not_measured.append("text==locked script NOT MEASURED (no --script)")
        print("NOT MEASURED text==locked script (no --script)")
    print(f"summary: {len(fails)} FAIL, {len(warns)} WARN, "
          f"{len(not_measured)} NOT MEASURED")
    if fails:
        return 1
    if not_measured:
        return 3
    print("PASS manifest audit (mechanical layer only; eye verdict still owed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
