#!/usr/bin/env python3
"""Pre-assembly validator: refuse to start on a bad assembly manifest.

Step 1 of the procedure (SKILL.md). Checks, per
creator/assembly-rules.md (Inputs and refusal, Rel five inputs,
FINAL/ANIMATIC gate): schema, script_sha256 + per-line text against
the locked script (--script), locked format file with complete
subtitle style, font dir, output kind, unique line IDs, VO files
present, onset order/no overlap, image fallback_tier 0, potong_kata
or written reason on multi-image lines, no duplicate image across
line contexts, Rel five inputs (Background, Rel, Script, Still, Map)
+ peta_jenis + timed fase per transition, jn_line_id resolving to a
real line, audio files present, burn_in on, credits manifest
complete when FINAL (output.kind FINAL or --final).

Relative paths resolve against the manifest's directory.
Exit 0 pass, 1 validation failure (refuse, return to owner stage),
2 cannot run, 3 incomplete (e.g. --script not given: text/sha NOT
MEASURED, gate not passed).
"""
import argparse, hashlib, json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]
                       / "creator" / "scripts"))
from cue_rules import norm_text
import re

STYLE_KEYS = ("font", "font_size", "text_color", "plaque_color",
              "outline_px", "margin_lr_px", "margin_v_px", "alignment")
REL_FILES = ("background", "rel", "still", "map")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--script", help="locked script file")
    ap.add_argument("--final", action="store_true",
                    help="enforce FINAL credits completeness")
    a = ap.parse_args()
    mpath = pathlib.Path(a.manifest)
    try:
        man = json.loads(mpath.read_text())
    except Exception as e:
        print(f"cannot run: manifest unreadable: {e}")
        return 2
    base = mpath.resolve().parent
    fails, not_measured = [], []

    def fail(msg):
        fails.append(msg)
        print("FAIL", msg)

    def exists(rel):
        p = pathlib.Path(rel)
        return (p if p.is_absolute() else base / p).exists()

    if man.get("schema") != "assembly-manifest/1":
        fail(f"schema {man.get('schema')!r} != assembly-manifest/1")
    out = man.get("output", {})
    kind = out.get("kind")
    if kind not in ("FINAL", "ANIMATIC"):
        fail(f"output.kind {kind!r} must be FINAL or ANIMATIC")
    for k in ("width", "height", "fps"):
        if not out.get(k):
            fail(f"output.{k} missing")
    if not man.get("format_file"):
        fail("format_file missing (locked format owns plaque geometry)")
    elif not exists(man["format_file"]):
        fail(f"format_file not found: {man['format_file']}")
    else:
        try:
            fmt = json.loads((base / man["format_file"]).read_text()) \
                if not pathlib.Path(man["format_file"]).is_absolute() \
                else json.loads(pathlib.Path(man["format_file"]).read_text())
            style = fmt.get("subtitles", {})
            missing = [k for k in STYLE_KEYS if k not in style]
            if missing:
                fail(f"format subtitles style missing {missing}")
        except Exception as e:
            fail(f"format_file unreadable: {e}")
    if man.get("font_dir") and not exists(man["font_dir"]):
        fail(f"font_dir not found: {man['font_dir']}")
    if (man.get("subtitles") or {}).get("burn_in") is not True:
        fail("subtitles.burn_in must be true (burn-in mandatory)")

    # locked script: sha + per-line text
    script_lines = {}
    if a.script:
        sp = pathlib.Path(a.script)
        if not sp.exists():
            print(f"cannot run: {a.script} missing")
            return 2
        data = sp.read_bytes()
        sha = hashlib.sha256(data).hexdigest()
        if not man.get("script_sha256"):
            fail("manifest has no script_sha256")
        elif man["script_sha256"] != sha:
            fail("script_sha256 mismatch vs locked script")
        pat = re.compile(r"^\s*-\s+\*\*([A-Za-z0-9][A-Za-z0-9-]*)\*\*"
                         r"(?:\s*\[[^\]]*\])?\s*[—-]\s*(.+?)\s*$")
        for raw in data.decode("utf-8", "replace").splitlines():
            m = pat.match(raw)
            if m:
                script_lines[m.group(1)] = m.group(2)
        if not script_lines:
            fail("no '- **ID** — text' lines parsed from locked script")
    else:
        not_measured.append("script sha/text (--script not given)")
        print("NOT MEASURED script sha/text (--script not given)")

    seen_ids, seen_images, prev_end = set(), {}, None
    first_block = True
    for act in man.get("acts", []):
        if not act.get("blocks"):
            fail(f"act {act.get('id','?')} has no blocks")
        for block in act.get("blocks", []):
            bid = block.get("id", "?")
            rel = block.get("rel_in")
            if rel is None and not first_block:
                fail(f"{bid}: rel_in missing (Rel at every block transition)")
            if rel is not None:
                for k in REL_FILES:
                    if not rel.get(k):
                        fail(f"{bid}: Rel input {k} missing "
                             "(five inputs: Background, Rel, Script, "
                             "Still, Map)")
                    elif not exists(rel[k]):
                        fail(f"{bid}: Rel {k} file not found: {rel[k]}")
                if not rel.get("script") and not rel.get("description"):
                    fail(f"{bid}: Rel Script input missing "
                         "(script/description from locked script)")
                if not rel.get("peta_jenis"):
                    fail(f"{bid}: rel_in.peta_jenis missing")
                fase = rel.get("fase")
                if not isinstance(fase, list) or not fase:
                    fail(f"{bid}: rel_in.fase must be a non-empty timed list")
                else:
                    last = None
                    for f in fase:
                        if not isinstance(f, dict) or not all(
                                k in f for k in
                                ("nama", "mulai_s", "selesai_s", "jenis")):
                            fail(f"{bid}: fase entry lacks "
                                 f"nama/mulai_s/selesai_s/jenis: {f!r}")
                            continue
                        if float(f["selesai_s"]) <= float(f["mulai_s"]):
                            fail(f"{bid}: fase {f['nama']} selesai <= mulai")
                        if last is not None and float(f["mulai_s"]) < last:
                            fail(f"{bid}: fase {f['nama']} out of order")
                        last = float(f["selesai_s"])
                        if f["jenis"] == "quote" and not f.get("quote"):
                            fail(f"{bid}: quote fase without quote text")
                jn = rel.get("jn_line_id")
                if jn and jn not in {l.get("id")
                                     for l in block.get("lines", [])}:
                    fail(f"{bid}: jn_line_id {jn} is not a line in this "
                         "block (JN lines are ordinary lines entries)")
            first_block = False
            for line in block.get("lines", []):
                lid = line.get("id", "?")
                if lid in seen_ids:
                    fail(f"{lid}: duplicate line id")
                seen_ids.add(lid)
                if not (line.get("text") or "").strip():
                    fail(f"{lid}: empty text")
                elif script_lines:
                    if lid not in script_lines:
                        fail(f"{lid}: not in locked script")
                    elif norm_text(line["text"]) != \
                            norm_text(script_lines[lid]):
                        fail(f"{lid}: text != locked script")
                if not line.get("vo_file"):
                    fail(f"{lid}: vo_file missing")
                elif not exists(line["vo_file"]):
                    fail(f"{lid}: vo_file not found: {line['vo_file']}")
                try:
                    onset = float(line["onset_s"])
                    dur = float(line["duration_s"])
                except (KeyError, TypeError, ValueError):
                    fail(f"{lid}: onset_s/duration_s missing or non-numeric")
                    continue
                if dur <= 0:
                    fail(f"{lid}: duration_s {dur} <= 0")
                if prev_end is not None and onset < prev_end - 1e-9:
                    fail(f"{lid}: onset {onset} overlaps previous line "
                         f"end {prev_end}")
                prev_end = max(prev_end or 0, onset + dur)
                images = line.get("images", [])
                if len(images) > 1 and not line.get("potong_kata") \
                        and not any(im.get("potong_kata") for im in images) \
                        and not line.get("potong_alasan") \
                        and not line.get("reason"):
                    fail(f"{lid}: >1 image without potong_kata or "
                         "written reason")
                for im in images:
                    if im.get("fallback_tier", 0) != 0:
                        fail(f"{lid}: fallback_tier "
                             f"{im.get('fallback_tier')} != 0 "
                             f"({im.get('file','?')})")
                    for k in ("file", "kind", "display", "owner"):
                        if not im.get(k):
                            fail(f"{lid}: image missing {k}: {im!r}")
                    f = im.get("file")
                    if f:
                        if f in seen_images and seen_images[f] != lid:
                            fail(f"duplicate image {f} in {seen_images[f]} "
                                 f"and {lid} (different contexts)")
                        seen_images[f] = lid
                        if not exists(f):
                            fail(f"{lid}: image file not found: {f}")
    if script_lines:
        for lid in sorted(set(script_lines) - seen_ids):
            fail(f"{lid}: in locked script, missing from manifest")
    if not seen_ids:
        fail("manifest has no lines")

    audio = man.get("audio", {})
    for k in ("bed", "sfx_cues", "room_tone"):
        if audio.get(k) and not exists(audio[k]):
            fail(f"audio.{k} not found: {audio[k]}")
    want_final = a.final or kind == "FINAL"
    credits_rel = audio.get("credits_manifest")
    if not credits_rel:
        (fail if want_final else
         lambda m: print("WARN", m))("credits_manifest missing")
    elif not exists(credits_rel):
        fail(f"credits_manifest not found: {credits_rel}")
    else:
        try:
            cp = pathlib.Path(credits_rel)
            credits = json.loads(
                (cp if cp.is_absolute() else base / cp).read_text())
            assets = credits.get("assets", [])
            if want_final and not assets:
                fail("credits manifest has no assets (FINAL)")
            for asset in assets:
                name = asset.get("file") or asset.get("name", "?")
                if asset.get("placeholder") and want_final:
                    fail(f"credits: placeholder asset {name} in FINAL")
                for k in ("source", "url", "sha256"):
                    if not asset.get(k):
                        (fail if want_final else
                         lambda m: print("WARN", m))(
                            f"credits: {name} missing {k}")
                if not (asset.get("licence") or asset.get("license")):
                    (fail if want_final else
                     lambda m: print("WARN", m))(
                        f"credits: {name} missing licence")
                if want_final and asset.get("file") and asset.get("sha256") \
                        and exists(asset["file"]):
                    fp = pathlib.Path(asset["file"])
                    digest = hashlib.sha256(
                        (fp if fp.is_absolute() else base / fp)
                        .read_bytes()).hexdigest()
                    if digest != asset["sha256"]:
                        fail(f"credits: sha256 mismatch for {name}")
        except Exception as e:
            fail(f"credits manifest unreadable: {e}")

    if fails:
        print(f"RESULT FAIL ({len(fails)} item(s)) — refuse to start, "
              "return to owning stage")
        return 1
    if not_measured:
        print("RESULT INCOMPLETE — NOT MEASURED:",
              ", ".join(not_measured), "; gate not passed")
        return 3
    print("RESULT PASS manifest_check")
    return 0


if __name__ == "__main__":
    sys.exit(main())
