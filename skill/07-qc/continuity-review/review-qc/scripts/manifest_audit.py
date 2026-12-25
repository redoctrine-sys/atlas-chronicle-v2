#!/usr/bin/env python3
"""Mechanical audit of a continuity QC pack (frame manifest).

Rules: ../../creator/continuity-rules.md; schema:
../../creator/references/frame-manifest.md.

Evidence, not self-confession: every image and sheet file named in
the manifest is opened (relative to the manifest), recognised as an
image by magic bytes, and its real sha256 must equal the declared
sha256. Duplicate content is judged by that real hash; `echo_of`
is valid only when it names an earlier unit that really contains
the same hash. Sheet panel width is measured from the sheet image
width / columns, and every panel is matched to a manifest unit via
`panels_detail` (unit_id + displayed label); every unit must appear
on a sheet. Reviewer findings (`labels_match`, `collides_with`)
are not creator-manifest fields and are ignored with a WARN.

With --script, unit text is compared both ways against the locked
script parsed by the ONE official parser (02-voice-over
parse_naskah, via 06-assembly parse_locked_script): a script line
missing from the manifest FAILs exactly like a manifest unit
missing from the script. Without --script that comparison is
NOT MEASURED, never PASS.

Levels: [TEST] items WARN and do not hold the gate (panel width,
fact pack, pop-up-over-still, deferred item 15 incl. important
names [TEST pending Skipper: whether a missing important name
holds G-CONT]), except items explicitly marked integration gate
in the rules (fallback, placeholder/waiting, duplicate content,
potong_kata, text == locked script, sheet completeness/coverage),
which refuse exactly as written.

Findings are FAIL / WARN / NOT MEASURED with evidence; no score.
Exit 0 all measured gate items pass, 1 a gate item fails,
2 cannot run (unreadable manifest/script, missing parser/tool),
3 nothing failed but items NOT MEASURED.
"""
import argparse, hashlib, importlib.util, json, pathlib, re, struct, sys

HERE = pathlib.Path(__file__).resolve()
SKILL_ROOT = HERE.parents[4]  # skill/
PANEL_MIN_PX = 480  # operational [TEST] threshold, WARN only


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s'-]", " ", str(s).lower())).strip()


def contains_phrase(text, phrase):
    """Word-boundary phrase match: 'Ur' does not match inside 'court'."""
    t, p = norm(text).split(), norm(phrase).split()
    if not p:
        return False
    return any(t[i:i + len(p)] == p for i in range(len(t) - len(p) + 1))


def parse_locked_script(script_path):
    path = (SKILL_ROOT / "06-assembly" / "assembly-and-delivery"
            / "review-qc" / "scripts" / "manifest_check.py")
    spec = importlib.util.spec_from_file_location("manifest_check_06", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.parse_locked_script(script_path)


def image_info(path):
    """(sha256, width, height) of a real image file, or None.

    Opens the file, checks magic bytes (PNG/JPEG/WebP/GIF) and reads
    dimensions from the header. No external dependency."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if not data:
        return None
    sha = hashlib.sha256(data).hexdigest()
    w = h = None
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        w, h = struct.unpack(">II", data[16:24])
    elif data[:3] == b"\xff\xd8\xff":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                break
            marker, seglen = data[i + 1], struct.unpack(">H", data[i + 2:i + 4])[0]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", data[i + 5:i + 9])
                break
            i += 2 + seglen
    elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        if data[12:16] == b"VP8X" and len(data) >= 30:
            w = int.from_bytes(data[24:27], "little") + 1
            h = int.from_bytes(data[27:30], "little") + 1
    elif data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 10:
        w, h = struct.unpack("<HH", data[6:10])
    else:
        return None
    return sha, w, h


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
    base = mpath.resolve().parent
    fails, warns, not_measured = [], [], []

    def fail(msg):
        fails.append(msg)
        print("FAIL", msg)

    def warn(msg):
        warns.append(msg)
        print("WARN", msg)

    def resolve(file):
        p = pathlib.Path(file or "")
        return p if p.is_absolute() else base / p

    if man.get("schema") != "frame-manifest/1":
        fail(f"schema {man.get('schema')!r} != frame-manifest/1")
    units = man.get("units")
    if not isinstance(units, list) or not units:
        fail("units empty or missing")
        units = units if isinstance(units, list) else []
    seen_ids, seen_sha, unit_hashes = set(), {}, {}
    images_opened = 0
    for u in units:
        uid = u.get("id")
        if not uid or uid in seen_ids:
            fail(f"unit id missing/duplicate: {uid!r}")
            continue
        seen_ids.add(uid)
        unit_hashes[uid] = set()
        text = u.get("teks_kanon") or ""
        if not text.strip():
            fail(f"{uid}: teks_kanon empty")
        if not (u.get("claim") or "").strip():
            warn(f"{uid}: claim sentence missing [TEST fact pack]")
        if not u.get("fact_refs"):
            if u.get("unverified"):
                warn(f"{uid}: no fact_refs, declared unverified [BELUM VERIFIED]")
            else:
                warn(f"{uid}: fact_refs empty, not declared unverified "
                     "[TEST fact pack]")
        if not u.get("fingerprint"):
            warn(f"{uid}: no state fingerprint [TEST]")
        labels = u.get("labels") or []
        label_texts = []
        for lab in labels:
            lt = lab.get("text") or ""
            label_texts.append(lt)
            if contains_phrase(text, lt):
                continue
            if lab.get("label_exception"):
                warn(f"{uid}: label {lt!r} exception: {lab['label_exception']}")
            else:
                warn(f"{uid}: label {lt!r} wording != teks_kanon "
                     "(item 15 [TEST pending Skipper])")
        if "important_names" not in u:
            fail(f"{uid}: important_names field absent (pack must declare "
                 "the spoken important names, possibly [])")
        elif not u.get("important_names"):
            warn(f"{uid}: important_names declared empty — confirm no "
                 "important name is spoken in this unit "
                 "[TEST pending Skipper]")
        for name in u.get("important_names") or []:
            if norm(name) not in [norm(t) for t in label_texts]:
                warn(f"{uid}: important name {name!r} spoken, not on screen "
                     "(item 15 [TEST pending Skipper: holds G-CONT or "
                     "report only])")
            if not contains_phrase(text, name):
                warn(f"{uid}: important name {name!r} not in teks_kanon")
        images = u.get("images")
        if not isinstance(images, list) or not images:
            fail(f"{uid}: images empty (waiting unit refused, never invented)")
            continue
        if u.get("single_image_reason"):
            if len(images) > 1:
                fail(f"{uid}: single_image_reason declared but "
                     f"{len(images)} images present; it never excuses a "
                     "missing potong_kata")
            else:
                print(f"INFO {uid}: single image, reason recorded: "
                      f"{u['single_image_reason']}")
        for i, img in enumerate(images):
            where = f"{uid} image[{i}] {img.get('file')!r}"
            for k in ("file", "kind", "display", "owner"):
                if not img.get(k):
                    fail(f"{where}: missing {k}")
            if img.get("fallback_tier") != 0:
                fail(f"{where}: fallback_tier {img.get('fallback_tier')!r} != 0")
            if img.get("placeholder") or img.get("waiting"):
                fail(f"{where}: placeholder/waiting image in QC pack")
            info = image_info(resolve(img.get("file"))) if img.get("file") else None
            if info is None:
                fail(f"{where}: image file missing/unreadable/not an image "
                     "(opened and hashed, never taken on trust)")
                real_sha = None
            else:
                real_sha, iw, ih = info
                images_opened += 1
                declared = img.get("sha256") or ""
                if not re.fullmatch(r"[0-9a-f]{64}", declared):
                    fail(f"{where}: sha256 missing/not 64 hex")
                elif declared != real_sha:
                    fail(f"{where}: declared sha256 != real file sha256 "
                         f"({declared[:12]}… != {real_sha[:12]}…)")
                unit_hashes[uid].add(real_sha)
            if real_sha is not None:
                echo = img.get("echo_of")
                if echo is not None:
                    if echo == uid or echo not in unit_hashes \
                            or real_sha not in unit_hashes.get(echo, set()):
                        fail(f"{where}: echo_of {echo!r} is not an earlier "
                             "unit containing this exact image hash")
                    elif seen_sha.get(real_sha) in (None, uid):
                        warn(f"{where}: echo_of declared but no duplicate "
                             "content to excuse")
                elif real_sha in seen_sha and seen_sha[real_sha] != uid:
                    fail(f"{where}: duplicate content of unit "
                         f"{seen_sha[real_sha]} (real hash, not path); "
                         "declare echo_of if prolog echo")
                seen_sha.setdefault(real_sha, uid)
            if i >= 1:
                pk = img.get("potong_kata")
                if not pk:
                    fail(f"{where}: multi-image unit without potong_kata")
                elif not contains_phrase(text, pk):
                    fail(f"{where}: potong_kata {pk!r} not in unit text "
                         "(word-boundary match)")
            if img.get("kind") == "popup":
                if img.get("popup_on") != "map":
                    warn(f"{where}: pop-up on {img.get('popup_on')!r}, not a "
                         "map shot [TEST pending Skipper]")
                if "collides_with" in img:
                    warn(f"{where}: collides_with is a reviewer finding, "
                         "not a creator-manifest field; ignored here, "
                         "judged in the verdict list")
    print(f"INFO images opened+hash-verified: {images_opened}")
    sheets = man.get("sheets")
    if not isinstance(sheets, list) or not sheets:
        not_measured.append("no sheets[] in manifest: sheet gate NOT MEASURED")
        print("NOT MEASURED sheet gate (no sheets[])")
        sheets = []
    covered = set()
    for s in sheets:
        where = f"sheet {s.get('file')!r}"
        if "labels_match" in s:
            warn(f"{where}: labels_match is a reviewer finding, not a "
                 "creator-manifest field; ignored here, judged in the "
                 "verdict list")
        info = image_info(resolve(s.get("file"))) if s.get("file") else None
        sheet_w = None
        if info is None:
            fail(f"{where}: sheet file missing/unreadable/not an image "
                 "(opened, never taken on trust)")
        else:
            real_sha, sheet_w, sheet_h = info
            print(f"INFO {where}: opened {sheet_w}x{sheet_h} "
                  f"sha256 {real_sha[:12]}…")
            if s.get("sha256") and s["sha256"] != real_sha:
                fail(f"{where}: declared sha256 != real sheet sha256")
        if "complete" not in s:
            fail(f"{where}: complete/incomplete not declared")
            continue
        if not s["complete"]:
            fail(f"{where}: declared incomplete — an incomplete sheet "
                 "cannot pass G-CONT (placeholder panels live only here)")
        columns = s.get("columns")
        if not isinstance(columns, int) or columns < 1:
            fail(f"{where}: columns {columns!r} missing/invalid")
            columns = None
        elif columns > 4:
            fail(f"{where}: columns {columns} > 4")
        if columns and sheet_w:
            measured = sheet_w // columns
            print(f"INFO {where}: measured panel width {measured}px "
                  f"(sheet {sheet_w}px / {columns} columns)")
            if s.get("panel_width_px") not in (None, measured):
                fail(f"{where}: declared panel_width_px "
                     f"{s.get('panel_width_px')} != measured {measured}")
            if measured < PANEL_MIN_PX:
                warn(f"{where}: measured panel width {measured}px < "
                     f"{PANEL_MIN_PX}px [TEST threshold, WARN only]")
        detail = s.get("panels_detail")
        if not isinstance(detail, list) or not detail:
            fail(f"{where}: panels_detail missing/empty — panels must be "
                 "matched to manifest units, not self-confessed")
            detail = []
        if s.get("panels") != len(detail) or s.get("filled") != len(detail):
            fail(f"{where}: panels {s.get('panels')} / filled "
                 f"{s.get('filled')} != panels_detail entries {len(detail)} "
                 "(empty or undeclared slot)")
        for j, panel in enumerate(detail):
            puid = (panel or {}).get("unit_id")
            label = (panel or {}).get("label") or ""
            if puid not in seen_ids:
                fail(f"{where} panel[{j}]: unit_id {puid!r} not in manifest")
                continue
            covered.add(puid)
            if label != puid and not label.startswith((puid + " ", puid + "|",
                                                      puid + ":")):
                fail(f"{where} panel[{j}]: displayed label {label!r} does "
                     f"not name its unit {puid!r} (swapped/stale panel)")
    if sheets:
        for uid in sorted(seen_ids - covered):
            fail(f"{uid}: unit appears on no contact-sheet panel")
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
        except Exception as e:
            print(f"cannot run: official script parser unavailable: {e}")
            return 2
        for u in units:
            uid = u.get("id")
            if uid not in locked:
                fail(f"{uid}: not in locked script")
            elif norm(u.get("teks_kanon") or "") != norm(locked[uid]):
                fail(f"{uid}: teks_kanon != locked script text")
        for lid in sorted(set(locked) - seen_ids):
            fail(f"{lid}: locked script line missing from manifest "
                 "(a dropped line never passes)")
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
