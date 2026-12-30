#!/usr/bin/env python3
"""Mechanical audit of a continuity QC pack (frame manifest).

Rules: ../../creator/continuity-rules.md; schema:
../../creator/support/frame-manifest.md.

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
or thumbnail-size file is refused. PNG IHDR fields must be legal
(colour type / bit depth combination, compression, filter,
interlace) and IDAT must decode to exactly the declared raster
size, Adam7 interlaced passes included — a 1-byte IDAT under a
1920x1080 IHDR refuses. JPEG/WebP pixel data is not decoded (no
stdlib decoder); their check is structural only, and for JPEG
that includes DQT/DHT/SOF/SOS structure plus an operational
minimum entropy-scan size for the declared dimensions, so a
1-byte scan under a large SOF refuses — structural plausibility,
never claimed as pixel decode. Manifest field types are exact:
`complete` must be a JSON boolean (`"false"` the string refuses),
`display`/`kind` must be schema values (a typo such as
`full-screen` refuses instead of silently lowering the dimension
floor), and `fallback_tier` must be the integer 0 (`false`
refuses).
Duplicate content is judged by that real hash; `echo_of`
is valid only when it names an earlier unit that really contains
the same hash. One declared exception: the Rel Timeline
prologue tile IS the world map [Skipper 2026-12-27 14:19], so an
image/unit declaring `tile_prolog: "world-map"` may duplicate
the world-map unit's hash without `echo_of`; a tile declared as
a still (or still P02) FAILs, and an undeclared duplicate still
FAILs exactly as before. Sheet panel width is measured from the sheet image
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
parse_naskah, via 07-assembly parse_locked_script): a script line
missing from the manifest FAILs exactly like a manifest unit
missing from the script. Without --script that comparison is
NOT MEASURED, never PASS.

Levels: [TEST] items WARN and do not hold the gate (panel width,
fact pack, pop-up-over-still, potong_kata, state fingerprint,
deferred item 15 incl. an absent `important_names` field and a
missing important name [TEST pending Skipper: whether either
holds G-CONT or is report-only — undecided, so both report WARN
here]). Items that are also [LOCKED] elsewhere or are evidence
integrity FAIL under that lock, never under the [TEST]
"integration gate" label alone: fallback 0, placeholder/waiting,
duplicate content, text == locked script, sheet
completeness/coverage (combined sheet gate [LOCKED 2026-12-24]),
image/sheet integrity and dimension floors. Whether the purely
[TEST] integration items should hold the gate is pending
Skipper; until he rules they WARN.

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
# stub), so it refuses as evidence integrity. Fullscreen is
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
    path = (SKILL_ROOT / "07-assembly" / "assembly-and-delivery"
            / "review-qc" / "scripts" / "manifest_check.py")
    spec = importlib.util.spec_from_file_location("manifest_check_06", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.parse_locked_script(script_path)


def _png_raster_rows(w, h, channels, bit_depth, interlace):
    """[(row_bytes, row_count)] per pass: one entry non-interlaced,
    seven Adam7 passes interlaced. Empty passes contribute nothing."""
    if not interlace:
        return [(-(-w * channels * bit_depth // 8), h)]
    passes = [(0, 0, 8, 8), (4, 0, 8, 8), (0, 4, 4, 8), (2, 0, 4, 4),
              (0, 2, 2, 4), (1, 0, 2, 2), (0, 1, 1, 2)]
    rows = []
    for x0, y0, dx, dy in passes:
        pw = (w - x0 + dx - 1) // dx if w > x0 else 0
        ph = (h - y0 + dy - 1) // dy if h > y0 else 0
        if pw and ph:
            rows.append((-(-pw * channels * bit_depth // 8), ph))
    return rows


# Legal PNG bit depths per colour type (PNG spec, IHDR).
_PNG_DEPTHS = {0: (1, 2, 4, 8, 16), 2: (8, 16), 3: (1, 2, 4, 8),
               4: (8, 16), 6: (8, 16)}


def _png_info(data, problems):
    w = h = None
    pos, idat, seen_iend, first = 8, [], False, True
    bit_depth = color_type = interlace = None
    seen_ihdr = seen_plte = False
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
        if kind == b"IHDR":
            if seen_ihdr:
                problems.append("PNG has more than one IHDR")
            seen_ihdr = True
            if length != 13:
                problems.append(f"PNG IHDR length {length} != 13")
            else:
                w, h = struct.unpack(">II", body[:8])
                bit_depth, color_type = body[8], body[9]
                compression, filter_method, interlace = \
                    body[10], body[11], body[12]
                if not w or not h:
                    problems.append(f"PNG IHDR dimensions {w}x{h} "
                                    "not positive")
                    w = h = None
                if color_type not in _PNG_DEPTHS:
                    problems.append(f"PNG colour type {color_type} "
                                    "illegal (not 0/2/3/4/6)")
                elif bit_depth not in _PNG_DEPTHS[color_type]:
                    problems.append(
                        f"PNG bit depth {bit_depth} illegal for "
                        f"colour type {color_type} (legal: "
                        f"{_PNG_DEPTHS[color_type]})")
                if compression != 0 or filter_method != 0:
                    problems.append("PNG IHDR compression/filter "
                                    "method not 0")
                if interlace not in (0, 1):
                    problems.append(f"PNG interlace method "
                                    f"{interlace} illegal (not 0/1)")
        elif kind == b"PLTE":
            seen_plte = True
        elif kind == b"IDAT":
            idat.append(body)
        elif kind == b"IEND":
            seen_iend = True
            pos = end + 4
            break
        pos = end + 4
    if not seen_iend:
        problems.append("PNG has no IEND (truncated/header-only)")
    elif pos != len(data):
        problems.append(f"PNG has {len(data) - pos} trailing byte(s) "
                        "after IEND")
    if color_type == 3 and not seen_plte:
        problems.append("PNG colour type 3 without PLTE palette")
    if not idat:
        problems.append("PNG has no IDAT (header-only, no pixels)")
    elif w and h and color_type in _PNG_DEPTHS \
            and bit_depth in _PNG_DEPTHS[color_type] \
            and interlace in (0, 1):
        channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}[color_type]
        passes = _png_raster_rows(w, h, channels, bit_depth, interlace)
        expected = sum((1 + row) * count for row, count in passes)
        try:
            d = zlib.decompressobj()
            out = d.decompress(b"".join(idat), expected + 1)
            if not d.eof:
                problems.append("PNG IDAT stream truncated "
                                "(zlib stream never ends)")
            elif d.unused_data:
                problems.append("PNG IDAT has trailing bytes after "
                                "the zlib stream")
            elif len(out) != expected:
                problems.append(
                    f"PNG IDAT decodes to {len(out)} bytes, declared "
                    f"{w}x{h} {'interlaced ' if interlace else ''}"
                    f"needs {expected} (stub/truncated pixels)")
            else:
                at = 0
                for row, count in passes:
                    for _ in range(count):
                        if out[at] > 4:
                            problems.append(
                                f"PNG scanline filter byte {out[at]} "
                                "illegal (not 0-4)")
                            at = None
                            break
                        at += 1 + row
                    if at is None:
                        break
        except zlib.error as e:
            problems.append(f"PNG IDAT undecodable: {e}")
    return w, h


def _jpeg_info(data, problems):
    """Structural JPEG walk: markers, DQT/DHT/SOF/SOS headers and
    entropy-scan size. Pixel data is not decoded (no stdlib
    decoder); a scan too small to carry the declared dimensions
    refuses under an operational floor (see below), which is
    structural plausibility, not a decode claim."""
    w = h = None
    sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
           0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    i, seen_sos, scan_bytes = 2, False, 0
    seen_dqt = seen_dht = False
    sof_components = None
    while i + 1 < len(data):
        if data[i] != 0xFF:
            problems.append(f"JPEG segment walk lost sync at byte {i}")
            break
        marker = data[i + 1]
        while marker == 0xFF and i + 2 < len(data):  # padding bytes
            i += 1
            marker = data[i + 1]
        if marker == 0xD9:  # EOI
            i += 2
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:
            i += 2
            continue
        if marker == 0x00:
            problems.append("JPEG stuffed 0xFF00 outside scan data")
            break
        if i + 4 > len(data):
            problems.append("JPEG segment header truncated")
            break
        seglen = struct.unpack(">H", data[i + 2:i + 4])[0]
        if seglen < 2 or i + 2 + seglen > len(data):
            problems.append(f"JPEG segment 0xFF{marker:02X} truncated "
                            f"(declares {seglen} bytes past EOF)")
            break
        body = data[i + 4:i + 2 + seglen]
        if marker == 0xDB:
            seen_dqt = True
        elif marker == 0xC4:
            seen_dht = True
        elif marker in sof:
            if sof_components is not None:
                problems.append("JPEG has more than one SOF")
            if seglen < 8:
                problems.append("JPEG SOF segment too short")
            else:
                precision = body[0]
                h, w = struct.unpack(">HH", body[1:5])
                ncomp = body[5]
                if precision not in (8, 12):
                    problems.append(f"JPEG sample precision "
                                    f"{precision} illegal")
                if not w or not h:
                    problems.append(f"JPEG SOF dimensions {w}x{h} "
                                    "not positive")
                    w = h = None
                if not 1 <= ncomp <= 4 or seglen != 8 + 3 * ncomp:
                    problems.append(
                        f"JPEG SOF component count {ncomp} / segment "
                        f"length {seglen} inconsistent")
                    sof_components = set()
                else:
                    sof_components = set()
                    for c in range(ncomp):
                        cid, sampling = body[6 + 3 * c], body[7 + 3 * c]
                        sof_components.add(cid)
                        if not 1 <= sampling >> 4 <= 4 \
                                or not 1 <= sampling & 0x0F <= 4:
                            problems.append(
                                "JPEG SOF sampling factor illegal")
        elif marker == 0xDA:  # SOS: entropy data follows
            seen_sos = True
            if sof_components is None:
                problems.append("JPEG SOS before any SOF")
            if not seen_dqt or not seen_dht:
                problems.append("JPEG SOS without preceding "
                                "DQT/DHT tables (stub header)")
            if seglen < 6:
                problems.append("JPEG SOS segment too short")
            else:
                ns = body[0]
                if not 1 <= ns <= 4 or seglen != 6 + 2 * ns:
                    problems.append(
                        f"JPEG SOS component count {ns} / segment "
                        f"length {seglen} inconsistent")
                elif sof_components:
                    for c in range(ns):
                        if body[1 + 2 * c] not in sof_components:
                            problems.append(
                                "JPEG SOS names a component the SOF "
                                "does not declare")
            # entropy-coded data: runs to the next real marker;
            # 0xFF00 is a stuffed data byte, 0xFFD0-D7 restarts,
            # 0xFFFF padding — anything else ends the scan
            j = i + 2 + seglen
            start = j
            while j + 1 < len(data):
                if data[j] != 0xFF:
                    j += 1
                    continue
                nxt = data[j + 1]
                if nxt == 0x00 or 0xD0 <= nxt <= 0xD7:
                    j += 2
                    continue
                if nxt == 0xFF:
                    j += 1
                    continue
                break
            scan_bytes += j - start
            i = j
            continue
        i += 2 + seglen
    if not seen_sos:
        problems.append("JPEG has no SOS scan (header-only/truncated)")
    if data[-2:] != b"\xff\xd9":
        problems.append("JPEG does not end with EOI (truncated)")
    elif i != len(data):
        problems.append("JPEG has trailing bytes after EOI")
    if seen_sos and w and h:
        # Operational scan-size floor (not a Skipper number): even
        # a solid-colour frame entropy-codes at least roughly a
        # bit per 8x8 block, so a scan under ~1 byte per 512
        # pixels cannot carry the declared dimensions. Real JPEGs
        # clear this by a wide margin; a 1-byte stub refuses.
        floor = max(64, -(-w * h // 512))
        if scan_bytes < floor:
            problems.append(
                f"JPEG entropy scan is {scan_bytes} byte(s) for "
                f"declared {w}x{h} (operational minimum {floor}; "
                "stub scan, structural check only)")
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
        man = json.loads(mpath.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"cannot run: manifest unreadable: {e}")
        return 2
    if not isinstance(man, dict):
        print("cannot run: manifest is not a JSON object")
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
        p = pathlib.Path(file if isinstance(file, str) else "")
        return p if p.is_absolute() else base / p

    if man.get("schema") != "frame-manifest/1":
        fail(f"schema {man.get('schema')!r} != frame-manifest/1")
    units = man.get("units")
    if not isinstance(units, list) or not units:
        fail("units empty or missing")
        units = units if isinstance(units, list) else []
    seen_ids, seen_sha, unit_hashes = set(), {}, {}
    tile_prolog_hashes = set()  # hash world map tile prolog sah
    tile_dup_excused = set()  # satu duplikat tile saja yang dimaafkan
    images_opened = 0
    for u in units:
        if not isinstance(u, dict):
            fail(f"unit entry is not an object: {u!r}")
            continue
        uid = u.get("id")
        if not uid or uid in seen_ids:
            fail(f"unit id missing/duplicate: {uid!r}")
            continue
        seen_ids.add(uid)
        unit_hashes[uid] = set()
        text = u.get("teks_kanon")
        if not isinstance(text, str):
            fail(f"{uid}: teks_kanon is not a string")
            text = ""
        if not text.strip():
            fail(f"{uid}: teks_kanon empty")
        if not isinstance(u.get("claim"), str) \
                or not u["claim"].strip():
            warn(f"{uid}: claim sentence missing [TEST fact pack]")
        if not u.get("fact_refs"):
            if u.get("unverified"):
                warn(f"{uid}: no fact_refs, declared unverified [BELUM VERIFIED]")
            else:
                warn(f"{uid}: fact_refs empty, not declared unverified "
                     "[TEST fact pack]")
        if not isinstance(u.get("fingerprint"), str) \
                or not u["fingerprint"].strip():
            warn(f"{uid}: no state fingerprint [TEST: warns, does "
                 "not hold the gate; a passed beat is only exempt "
                 "from re-judging while its fingerprint is "
                 "recorded and unchanged]")
        labels = u.get("labels")
        if labels is None:
            labels = []
        if not isinstance(labels, list):
            fail(f"{uid}: labels is not a list")
            labels = []
        label_texts = []
        for lab in labels:
            if not isinstance(lab, dict):
                fail(f"{uid}: label entry is not an object: {lab!r}")
                continue
            lt = lab.get("text") if isinstance(lab.get("text"), str) else ""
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
            if not isinstance(img, dict):
                fail(f"{uid} image[{i}] entry is not an object: {img!r}")
                continue
            where = f"{uid} image[{i}] {img.get('file')!r}"
            for k in ("file", "kind", "display", "owner"):
                if not isinstance(img.get(k), str) or not img[k].strip():
                    fail(f"{where}: missing/not a string {k}")
            # exact schema values: a typo must refuse, never fall
            # back to a lower dimension floor or evade a kind check
            if img.get("display") not in MIN_DIMS:
                fail(f"{where}: display {img.get('display')!r} is not "
                     f"a schema value {sorted(MIN_DIMS)} (a typo "
                     "never lowers the dimension floor)")
            if img.get("kind") not in ("map", "still", "data-sheet",
                                       "popup", "rel", "other"):
                fail(f"{where}: kind {img.get('kind')!r} is not a "
                     "schema value")
            if type(img.get("fallback_tier")) is not int \
                    or img["fallback_tier"] != 0:
                fail(f"{where}: fallback_tier "
                     f"{img.get('fallback_tier')!r} is not the "
                     "integer 0")
            for k in ("placeholder", "waiting"):
                if k in img and type(img[k]) is not bool:
                    fail(f"{where}: {k} {img[k]!r} is not a boolean")
            if img.get("placeholder") is True \
                    or img.get("waiting") is True:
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
                    fail(f"{where}: {prob} (evidence integrity)")
                if info["w"] is None:
                    not_measured.append(
                        f"{where}: image dimensions NOT MEASURED")
                    print(f"NOT MEASURED {where}: image dimensions "
                          "unreadable, size check cannot run")
                else:
                    # unknown display already FAILed above; the
                    # strictest floor still applies so the size
                    # check itself is never weakened by the typo
                    floor = MIN_DIMS.get(img.get("display"),
                                         MIN_DIMS["fullscreen"])
                    if info["w"] < floor[0] or info["h"] < floor[1]:
                        fail(f"{where}: image {info['w']}x{info['h']} "
                             f"below {img.get('display')} minimum "
                             f"{floor[0]}x{floor[1]} (operational "
                             "operational evidence-integrity floor)")
                declared = img.get("sha256")
                if not isinstance(declared, str) \
                        or not re.fullmatch(r"[0-9a-f]{64}", declared):
                    fail(f"{where}: sha256 missing/not 64 hex")
                elif declared != real_sha:
                    fail(f"{where}: declared sha256 != real file sha256 "
                         f"({declared[:12]}… != {real_sha[:12]}…)")
                unit_hashes[uid].add(real_sha)
            tile = img.get("tile_prolog", u.get("tile_prolog"))
            if tile is not None:
                tile_jenis = tile.get("jenis") if isinstance(tile, dict) else tile
                tile_teks = str(tile_jenis or "").lower()
                if "still" in tile_teks or "p02" in tile_teks \
                        or img.get("kind") == "still":
                    fail(f"{where}: tile_prolog {tile!r} is a still; "
                         "tile prolog Rel Timeline = world map "
                         "palet v4, bukan still P02 "
                         "[Skipper 2026-12-27 14:19]")
                elif tile_teks not in ("world-map", "world_map",
                                       "world map", "peta-dunia"):
                    fail(f"{where}: tile_prolog {tile!r} != "
                         "'world-map'; tile prolog wajib world map")
                elif real_sha is not None:
                    tile_prolog_hashes.add(real_sha)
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
                elif real_sha in seen_sha and seen_sha[real_sha] != uid \
                        and not (real_sha in tile_prolog_hashes
                                 and real_sha not in tile_dup_excused
                                 and not tile_dup_excused.add(real_sha)):
                    fail(f"{where}: duplicate content of unit "
                         f"{seen_sha[real_sha]} (real hash, not path); "
                         "declare echo_of if prolog echo, or "
                         "tile_prolog='world-map' if this is the "
                         "Rel Timeline prologue tile")
                seen_sha.setdefault(real_sha, uid)
            if i >= 1:
                pk = img.get("potong_kata")
                if not pk:
                    warn(f"{where}: multi-image unit without potong_kata "
                         "[TEST: warns, does not hold the gate]")
                elif not contains_phrase(text, pk):
                    warn(f"{where}: potong_kata {pk!r} not in unit text "
                         "(word-boundary match) [TEST: warns, does "
                         "not hold the gate]")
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
        if not isinstance(s, dict):
            fail(f"sheet entry is not an object: {s!r}")
            continue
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
                fail(f"{where}: {prob} (evidence integrity)")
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
                     "(operational evidence-integrity floor)")
            if "sha256" in s and (not isinstance(s["sha256"], str)
                                  or not re.fullmatch(
                                      r"[0-9a-f]{64}", s["sha256"])
                                  or s["sha256"] != real_sha):
                fail(f"{where}: declared sha256 is not the real "
                     "sheet sha256 (64 hex, exact match)")
        if "complete" not in s:
            fail(f"{where}: complete/incomplete not declared")
            continue
        if type(s["complete"]) is not bool:
            fail(f"{where}: complete {s['complete']!r} is not a "
                 "JSON boolean (the string \"false\" is not false, "
                 "and \"true\" is not evidence of completeness)")
        elif not s["complete"]:
            fail(f"{where}: declared incomplete — an incomplete sheet "
                 "cannot pass G-CONT (placeholder panels live only here)")
        columns = s.get("columns")
        if type(columns) is not int or columns < 1:
            fail(f"{where}: columns {columns!r} missing/invalid")
            columns = None
        elif columns > 4:
            fail(f"{where}: columns {columns} > 4")
        if columns and sheet_w:
            measured = sheet_w // columns
            print(f"INFO {where}: measured panel width {measured}px "
                  f"(sheet {sheet_w}px / {columns} columns)")
            if s.get("panel_width_px") is not None and (
                    type(s["panel_width_px"]) is not int
                    or s["panel_width_px"] != measured):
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
        if type(s.get("panels")) is not int \
                or type(s.get("filled")) is not int \
                or s["panels"] != len(detail) \
                or s["filled"] != len(detail):
            fail(f"{where}: panels {s.get('panels')} / filled "
                 f"{s.get('filled')} != panels_detail entries {len(detail)} "
                 "(empty or undeclared slot)")
        for j, panel in enumerate(detail):
            if not isinstance(panel, dict):
                fail(f"{where} panel[{j}] entry is not an object: "
                     f"{panel!r}")
                continue
            puid = panel.get("unit_id")
            label = panel.get("label")
            if not isinstance(label, str):
                label = ""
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
            if not isinstance(u, dict):
                continue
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
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
