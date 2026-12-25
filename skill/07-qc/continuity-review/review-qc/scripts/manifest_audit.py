#!/usr/bin/env python3
"""Mechanical audit of a continuity QC pack (frame manifest).

Rules: ../../creator/continuity-rules.md; schema:
../../creator/references/frame-manifest.md.

Evidence, not self-confession: every image and sheet file named in
the manifest is opened (relative to the manifest), recognised as an
image by magic bytes, and its real sha256 must equal the declared
sha256. Dimensions are parsed for PNG, JPEG (any SOF), WebP
(VP8/VP8L/VP8X) and GIF; unreadable dimensions are an explicit
FAIL + NOT MEASURED, never a silently skipped size check. Image
integrity is checked structurally (PNG chunks + CRC + IDAT decode
to the declared size; JPEG segments + SOS + EOI; WebP RIFF/chunk
sizes + a real image chunk; GIF trailer) and against operational
minimum dimensions per display kind, so a header-only, truncated
or thumbnail-size file is refused. JPEG/WebP pixel data is not
decoded (no stdlib decoder); their check is structural only.
Duplicate content is judged by that real hash; `echo_of`
is valid only when it names an earlier unit that really contains
the same hash. Sheet panel width is measured from the sheet image
width / columns, and every panel is matched to a manifest unit via
`panels_detail` (unit_id + displayed label); every unit must appear
on a sheet. `panels_detail` matching proves the manifest agrees
with itself, not that the sheet image shows those panels/labels:
every sheet therefore also carries a WARN that the in-image panel
check is MANUAL (checklist B) — a plain/blank sheet never passes
silently. Reviewer findings (`labels_match`, `collides_with`)
are not creator-manifest fields and are ignored with a WARN.

With --script, unit text is compared both ways against the locked
script parsed by the ONE official parser (02-voice-over
parse_naskah, via 06-assembly parse_locked_script): a script line
missing from the manifest FAILs exactly like a manifest unit
missing from the script. Without --script that comparison is
NOT MEASURED, never PASS.

Levels: [TEST] items WARN and do not hold the gate (panel width,
fact pack, pop-up-over-still, deferred item 15 incl. an absent
`important_names` field and a missing important name [TEST
pending Skipper: whether either holds G-CONT or is report-only —
undecided, so both report WARN here]), except items explicitly
marked integration gate in the rules (fallback,
placeholder/waiting, duplicate content, potong_kata, text ==
locked script, sheet completeness/coverage, state fingerprint,
image/sheet integrity and dimension floors), which refuse
exactly as written.

Findings are FAIL / WARN / NOT MEASURED with evidence; no score.
Exit 0 all measured gate items pass, 1 a gate item fails,
2 cannot run (unreadable manifest/script, missing parser/tool),
3 nothing failed but items NOT MEASURED.
"""
import argparse, hashlib, importlib.util, json, pathlib, re, struct
import sys, zlib

HERE = pathlib.Path(__file__).resolve()
SKILL_ROOT = HERE.parents[4]  # skill/
PANEL_MIN_PX = 480  # operational [TEST] threshold, WARN only
# Operational integrity floors (not Skipper numbers): below these a
# file cannot be the final image it claims to be (thumbnail/header
# stub), so it refuses under the integration gate. Fullscreen is
# half of 1080p; panel matches the panel-width threshold above.
MIN_DIMS = {"fullscreen": (960, 540), "panel": (480, 270),
            "inset": (240, 135), "popup": (240, 135)}
SHEET_MIN_DIMS = (240, 135)  # below this it is not a readable sheet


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


def _png_info(data, problems):
    w = h = None
    pos, idat, seen_iend, first = 8, [], False, True
    bit_depth = color_type = interlace = None
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 8 + length
        if end + 4 > len(data):
            problems.append(f"PNG chunk {kind!r} truncated "
                            f"(declares {length} bytes past EOF)")
            return w, h
        body = data[pos + 8:end]
        crc = struct.unpack(">I", data[end:end + 4])[0]
        if zlib.crc32(kind + body) & 0xFFFFFFFF != crc:
            problems.append(f"PNG chunk {kind!r} CRC mismatch")
        if first and kind != b"IHDR":
            problems.append("PNG first chunk is not IHDR")
        first = False
        if kind == b"IHDR" and length >= 13:
            w, h = struct.unpack(">II", body[:8])
            bit_depth, color_type, interlace = body[8], body[9], body[12]
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            seen_iend = True
            pos = end + 4
            break
        pos = end + 4
    if not seen_iend:
        problems.append("PNG has no IEND (truncated/header-only)")
    if not idat:
        problems.append("PNG has no IDAT (header-only, no pixels)")
    elif w and h and color_type in (0, 2, 3, 4, 6) and bit_depth:
        channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type]
        row = -(-w * channels * bit_depth // 8)
        expected = h * (1 + row)
        cap = expected + 1 if not interlace else expected * 2 + 1024
        try:
            d = zlib.decompressobj()
            out = d.decompress(b"".join(idat), cap)
            if not d.eof:
                problems.append("PNG IDAT stream truncated "
                                "(zlib stream never ends)")
            elif not interlace and len(out) != expected:
                problems.append(f"PNG IDAT decodes to {len(out)} bytes, "
                                f"declared {w}x{h} needs {expected}")
            elif interlace and not out:
                problems.append("PNG IDAT decodes to zero bytes")
        except zlib.error as e:
            problems.append(f"PNG IDAT undecodable: {e}")
    return w, h


def _jpeg_info(data, problems):
    w = h = None
    sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
           0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    i, seen_sos = 2, False
    while i + 1 < len(data):
        if data[i] != 0xFF:
            problems.append(f"JPEG segment walk lost sync at byte {i}")
            break
        marker = data[i + 1]
        while marker == 0xFF and i + 2 < len(data):  # padding bytes
            i += 1
            marker = data[i + 1]
        if marker == 0xD9:  # EOI before SOS: header-only
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:
            i += 2
            continue
        if i + 4 > len(data):
            problems.append("JPEG segment header truncated")
            break
        seglen = struct.unpack(">H", data[i + 2:i + 4])[0]
        if seglen < 2 or i + 2 + seglen > len(data):
            problems.append(f"JPEG segment 0xFF{marker:02X} truncated "
                            f"(declares {seglen} bytes past EOF)")
            break
        if marker in sof and seglen >= 7:
            h, w = struct.unpack(">HH", data[i + 5:i + 9])
        if marker == 0xDA:  # SOS: entropy data follows to EOI
            seen_sos = True
            if len(data) - (i + 2 + seglen) < 3:
                problems.append("JPEG SOS with no scan data (header-only)")
            break
        i += 2 + seglen
    if not seen_sos:
        problems.append("JPEG has no SOS scan (header-only/truncated)")
    if data[-2:] != b"\xff\xd9":
        problems.append("JPEG does not end with EOI (truncated)")
    return w, h


def _webp_info(data, problems):
    w = h = None
    if len(data) < 20:
        problems.append("WebP shorter than RIFF+chunk header")
        return w, h
    riff_end = 8 + struct.unpack("<I", data[4:8])[0]
    if riff_end > len(data):
        problems.append(f"WebP RIFF size declares {riff_end} bytes, "
                        f"file has {len(data)} (truncated)")
    elif riff_end < len(data):
        problems.append(f"WebP RIFF size {riff_end} != file size "
                        f"{len(data)} (trailing/corrupt bytes)")
    pos, seen_image = 12, False
    limit = min(riff_end, len(data))
    while pos + 8 <= limit:
        fourcc = data[pos:pos + 4]
        size = struct.unpack("<I", data[pos + 4:pos + 8])[0]
        body = data[pos + 8:pos + 8 + size]
        if len(body) < size:
            problems.append(f"WebP chunk {fourcc!r} truncated "
                            f"(declares {size} bytes past EOF)")
            break
        if fourcc == b"VP8X" and size >= 10:
            w = int.from_bytes(body[4:7], "little") + 1
            h = int.from_bytes(body[7:10], "little") + 1
        elif fourcc == b"VP8 ":
            seen_image = True
            if size < 10 or body[3:6] != b"\x9d\x01\x2a":
                problems.append("WebP VP8 frame header incomplete/"
                                "start code missing")
            elif w is None:
                w = struct.unpack("<H", body[6:8])[0] & 0x3FFF
                h = struct.unpack("<H", body[8:10])[0] & 0x3FFF
        elif fourcc == b"VP8L":
            seen_image = True
            if size < 5 or body[0] != 0x2F:
                problems.append("WebP VP8L header incomplete/"
                                "signature missing")
            elif w is None:
                v = struct.unpack("<I", body[1:5])[0]
                w, h = (v & 0x3FFF) + 1, ((v >> 14) & 0x3FFF) + 1
        elif fourcc == b"ANMF":
            seen_image = True
        pos += 8 + size + (size & 1)
    if not seen_image:
        problems.append("WebP has no VP8/VP8L/ANMF image chunk "
                        "(header-only)")
    return w, h


def image_info(path):
    """Dict {sha, w, h, fmt, problems} for a real image file, or None.

    Opens the file, checks magic bytes (PNG/JPEG/WebP/GIF), parses
    dimensions from the header (all WebP variants, any JPEG SOF)
    and checks structural integrity. `problems` lists integrity
    failures (truncated, header-only, corrupt); w/h None means the
    dimensions could not be read at all. No external dependency."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if not data:
        return None
    problems = []
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        fmt, (w, h) = "PNG", _png_info(data, problems)
    elif data[:3] == b"\xff\xd8\xff":
        fmt, (w, h) = "JPEG", _jpeg_info(data, problems)
    elif data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        fmt, (w, h) = "WebP", _webp_info(data, problems)
    elif data[:6] in (b"GIF87a", b"GIF89a") and len(data) >= 13:
        fmt = "GIF"
        w, h = struct.unpack("<HH", data[6:10])
        if data[-1:] != b"\x3b" or b"\x2c" not in data[13:]:
            problems.append("GIF has no image descriptor/trailer "
                            "(header-only/truncated)")
    else:
        return None
    if not w or not h:
        w = h = None
        problems.append(f"{fmt} dimensions unreadable from header")
    return {"sha": hashlib.sha256(data).hexdigest(), "w": w, "h": h,
            "fmt": fmt, "size": len(data), "problems": problems}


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
        if not isinstance(u.get("fingerprint"), str) \
                or not u["fingerprint"].strip():
            fail(f"{uid}: no state fingerprint (integration gate: a "
                 "passed beat is only exempt from re-judging while "
                 "its fingerprint is recorded and unchanged)")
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
            warn(f"{uid}: important_names field absent — spoken "
                 "important names undeclared, item 15 cannot be "
                 "checked for this unit [TEST pending Skipper: "
                 "holds G-CONT or report-only undecided]")
        elif not isinstance(u.get("important_names"), list):
            warn(f"{uid}: important_names is not a list "
                 "[TEST pending Skipper]")
        elif not u.get("important_names"):
            warn(f"{uid}: important_names declared empty — confirm no "
                 "important name is spoken in this unit "
                 "[TEST pending Skipper]")
        names = u.get("important_names")
        for name in names if isinstance(names, list) else []:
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
                real_sha = info["sha"]
                images_opened += 1
                for prob in info["problems"]:
                    fail(f"{where}: {prob} (integrity, integration gate)")
                if info["w"] is None:
                    not_measured.append(
                        f"{where}: image dimensions NOT MEASURED")
                    print(f"NOT MEASURED {where}: image dimensions "
                          "unreadable, size check cannot run")
                else:
                    floor = MIN_DIMS.get(img.get("display"))
                    if floor is None:
                        warn(f"{where}: display {img.get('display')!r} "
                             "not a known kind, panel floor applied")
                        floor = MIN_DIMS["panel"]
                    if info["w"] < floor[0] or info["h"] < floor[1]:
                        fail(f"{where}: image {info['w']}x{info['h']} "
                             f"below {img.get('display')} minimum "
                             f"{floor[0]}x{floor[1]} (operational "
                             "integrity floor, integration gate)")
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
                    if echo == uid or not re.fullmatch(r"P\d+[a-z]?", echo or "") \
                            or echo not in unit_hashes \
                            or real_sha not in unit_hashes.get(echo, set()):
                        fail(f"{where}: echo_of {echo!r} is not an earlier prologue (Pnn) "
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
            not_measured.append(f"{where}: panel width NOT MEASURED "
                                "(sheet unreadable)")
            print(f"NOT MEASURED {where}: panel width, sheet unreadable")
        else:
            real_sha, sheet_w, sheet_h = info["sha"], info["w"], info["h"]
            print(f"INFO {where}: opened {sheet_w}x{sheet_h} "
                  f"{info['fmt']} sha256 {real_sha[:12]}…")
            for prob in info["problems"]:
                fail(f"{where}: {prob} (integrity, integration gate)")
            if sheet_w is None:
                not_measured.append(
                    f"{where}: panel width NOT MEASURED (sheet "
                    "dimensions unreadable, 480px check cannot run)")
                print(f"NOT MEASURED {where}: panel width — sheet "
                      "dimensions unreadable, the 480px check is "
                      "not skipped silently")
            elif sheet_w < SHEET_MIN_DIMS[0] \
                    or sheet_h < SHEET_MIN_DIMS[1]:
                fail(f"{where}: sheet {sheet_w}x{sheet_h} below "
                     f"minimum {SHEET_MIN_DIMS[0]}x{SHEET_MIN_DIMS[1]} "
                     "(operational integrity floor, integration gate)")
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
        warn(f"{where}: panels_detail matched to the manifest only — "
             "the panel pixels and labels inside the sheet image are "
             "NOT verified by this script; MANUAL in-image sheet "
             "check required (checklist B) before this sheet is "
             "evidence, a plain/blank sheet does not pass silently")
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
