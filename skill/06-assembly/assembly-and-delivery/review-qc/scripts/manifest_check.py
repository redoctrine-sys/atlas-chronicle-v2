#!/usr/bin/env python3
"""Pre-assembly validator: refuse to start on a bad assembly manifest.

Step 2 of the procedure (SKILL.md; step 1 builds the manifest).
Checks, per creator/assembly-rules.md (Inputs and refusal, Rel five
inputs, FINAL/ANIMATIC gate): schema, FINAL format 1920x1080@30,
script_sha256 + per-line text against the locked script (--script)
parsed by the ONE official parser (02-voice-over vo_manifest
parse_naskah: JN/suffixed codes, [NAPAS]/[QUOTE] markers, trailing
editorial flags, body stops at ## Lampiran), locked format file with
complete subtitle style, font dir present with font files, output
kind, unique line IDs, VO files present with real WAV duration ==
duration_s, onset order/no overlap, images present (JN rail lines
exempt), image fallback_tier 0, potong_kata or written reason on
multi-image lines, no duplicate image across line contexts,
burn_in:false only on lines in a block carrying a quote fase,
ts_sumber vocabulary of 02 (asr/listened/estimated; estimated never
FINAL), Rel five inputs (Background, Rel, Script, Still, Map) +
peta_jenis (data-sheet/still opening = FAIL until Skipper rules) +
timed fase per transition (jenis vocabulary; silence fase = 3.0 s,
quote fase = 7.0 s), jn_line_id resolving to a real line, audio
files present, credits gate: the REAL 05-audio ledger schema
(credits-manifest/1 aset[] jenis/nama/sumber/lisensi/lisensi_url/
atribusi/status, file=/sha256= in catatan) judged by 05's own
ledger_check.py, or the 05 asset-catalog shape (assets[] kind
BGM/SFX, license, attribution, sha256, local_file, verified status)
judged fail-closed here; every audio file the manifest uses (bed,
room_tone) must have a ledger/catalog entry whose sha256 matches.
An invented assets[] shape (licence spelling, no kind/status) FAILs.

Relative paths resolve against the manifest's directory.
audio.assets_dir names the folder ledger file= paths resolve under
(default: the credits manifest's directory).
Exit 0 pass, 1 validation failure (refuse, return to owner stage),
2 cannot run, 3 incomplete (e.g. --script not given: text/sha NOT
MEASURED, gate not passed).
"""
import argparse, hashlib, importlib.util, json, pathlib, re, subprocess
import sys, wave
HERE = pathlib.Path(__file__).resolve()
SKILL_ROOT = HERE.parents[4]  # skill/
sys.path.insert(0, str(HERE.parents[2] / "creator" / "scripts"))
from cue_rules import norm_text

STYLE_KEYS = ("font", "font_size", "text_color", "plaque_color",
              "outline_px", "margin_lr_px", "margin_v_px", "alignment")
REL_FILES = ("background", "rel", "still", "map")
FASE_JENIS = {"gerak", "jn", "silence", "quote", "zoom", "dip"}
FASE_DUR = {"silence": 3.0, "quote": 7.0}
TS_SUMBER = {"asr", "listened", "estimated"}
NC_RE = re.compile(r"non[ -]?commercial|no[ -]?derivatives|"
                   r"share[ -]?alike|\b(?:BY|CC)[ -](?:NC|ND|SA)\b|"
                   r"\b(?:NC|ND|SA)[ -]\d", re.I)


def load_parse_naskah():
    """The one official script parser, owned by 02-voice-over."""
    path = (SKILL_ROOT / "02-voice-over" / "vo-production" / "creator"
            / "scripts" / "vo_manifest.py")
    spec = importlib.util.spec_from_file_location("vo_manifest_02", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.parse_naskah


def parse_locked_script(script_path, napas_dtk=2.5):
    """-> {id_baris: teks_kanon}; raises SystemExit from the parser."""
    rows = load_parse_naskah()(str(script_path), napas_dtk)
    return {r["id_baris"]: r["teks_kanon"] for r in rows}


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

    def resolve(rel):
        p = pathlib.Path(rel)
        return p if p.is_absolute() else base / p

    def exists(rel):
        return resolve(rel).exists()

    if man.get("schema") != "assembly-manifest/1":
        fail(f"schema {man.get('schema')!r} != assembly-manifest/1")
    out = man.get("output", {})
    kind = out.get("kind")
    if kind not in ("FINAL", "ANIMATIC"):
        fail(f"output.kind {kind!r} must be FINAL or ANIMATIC")
    for k in ("width", "height", "fps"):
        if not out.get(k):
            fail(f"output.{k} missing")
    want_final = a.final or kind == "FINAL"
    if want_final and (out.get("width"), out.get("height")) != (1920, 1080):
        fail(f"FINAL output {out.get('width')}x{out.get('height')} != "
             "1920x1080 (ep2+ final native 1080p; 960x540/1280x720 "
             "are test/ep1, never FINAL)")
    if want_final and out.get("fps") not in (30, 30.0):
        fail(f"FINAL fps {out.get('fps')!r} != 30")
    if not man.get("format_file"):
        fail("format_file missing (locked format owns plaque geometry)")
    elif not exists(man["format_file"]):
        fail(f"format_file not found: {man['format_file']}")
    else:
        try:
            fmt = json.loads(resolve(man["format_file"]).read_text())
            style = fmt.get("subtitles", {})
            missing = [k for k in STYLE_KEYS if k not in style]
            if missing:
                fail(f"format subtitles style missing {missing}")
        except Exception as e:
            fail(f"format_file unreadable: {e}")
    if not man.get("font_dir"):
        fail("font_dir missing (missing font = stop, no system fallback)")
    elif not exists(man["font_dir"]):
        fail(f"font_dir not found: {man['font_dir']}")
    elif not any(p.suffix.lower() in (".ttf", ".otf")
                 for p in resolve(man["font_dir"]).rglob("*")
                 if p.is_file()):
        fail(f"font_dir {man['font_dir']} holds no .ttf/.otf font file")
    if (man.get("subtitles") or {}).get("burn_in") is not True:
        fail("subtitles.burn_in must be true (burn-in mandatory)")

    # locked script: sha + per-line text, official 02 parser only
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
        try:
            script_lines = parse_locked_script(sp)
        except SystemExit as e:
            fail(f"locked script unparseable by 02 parse_naskah: {e}")
        if not script_lines and not fails:
            fail("no VO lines parsed from locked script")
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
            quote_block = bool(rel) and any(
                isinstance(f, dict) and f.get("jenis") == "quote"
                for f in rel.get("fase", []))
            jn_id = rel.get("jn_line_id") if rel else None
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
                pj = rel.get("peta_jenis")
                if not pj:
                    fail(f"{bid}: rel_in.peta_jenis missing")
                elif str(pj).lower() in ("data-sheet", "data sheet",
                                         "datasheet", "still"):
                    fail(f"{bid}: block opens on {pj} instead of a map "
                         "(checklist item 5 FAIL until Skipper rules; "
                         "recorded, never silently decided)")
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
                        dur_f = float(f["selesai_s"]) - float(f["mulai_s"])
                        if dur_f <= 0:
                            fail(f"{bid}: fase {f['nama']} selesai <= mulai")
                        if last is not None and float(f["mulai_s"]) < last:
                            fail(f"{bid}: fase {f['nama']} out of order")
                        last = float(f["selesai_s"])
                        if f["jenis"] not in FASE_JENIS:
                            fail(f"{bid}: fase {f['nama']} jenis "
                                 f"{f['jenis']!r} not in {sorted(FASE_JENIS)}")
                        elif f["jenis"] in FASE_DUR and \
                                abs(dur_f - FASE_DUR[f["jenis"]]) > 0.05:
                            fail(f"{bid}: {f['jenis']} fase {f['nama']} "
                                 f"{dur_f:.2f}s != {FASE_DUR[f['jenis']]}s "
                                 "(silence 3 s act boundary/heaviest, "
                                 "quote held 7.0 s; an unbounded fase "
                                 "never exempts detection)")
                        if f["jenis"] == "quote" and not f.get("quote"):
                            fail(f"{bid}: quote fase without quote text")
                if jn_id and jn_id not in {l.get("id")
                                           for l in block.get("lines", [])}:
                    fail(f"{bid}: jn_line_id {jn_id} is not a line in this "
                         "block (JN lines are ordinary lines entries)")
            first_block = False
            for line in block.get("lines", []):
                lid = line.get("id", "?")
                if lid in seen_ids:
                    fail(f"{lid}: duplicate line id")
                seen_ids.add(lid)
                if line.get("burn_in") is False and not quote_block:
                    fail(f"{lid}: burn_in:false outside a quote fase "
                         "block (burned-in subtitles mandatory; only "
                         "the quote card hides)")
                ts = line.get("ts_sumber")
                if ts is not None and ts not in TS_SUMBER:
                    fail(f"{lid}: ts_sumber {ts!r} not in 02 vocabulary "
                         f"{sorted(TS_SUMBER)}")
                elif ts == "estimated" and want_final:
                    fail(f"{lid}: ts_sumber estimated in FINAL "
                         "(kata_ts from a real source required; "
                         "estimated is animatic only)")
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
                if line.get("vo_file") and exists(line["vo_file"]):
                    try:
                        with wave.open(str(resolve(line["vo_file"])),
                                       "rb") as w:
                            real = w.getnframes() / w.getframerate()
                        if abs(real - dur) > 0.05:
                            fail(f"{lid}: duration_s {dur} != real WAV "
                                 f"duration {real:.3f}s (estimates are "
                                 "replaced before frames are built)")
                    except Exception as e:
                        fail(f"{lid}: vo_file not a readable WAV: {e}")
                if prev_end is not None and onset < prev_end - 1e-9:
                    fail(f"{lid}: onset {onset} overlaps previous line "
                         f"end {prev_end}")
                prev_end = max(prev_end or 0, onset + dur)
                images = line.get("images", [])
                if not images and lid != jn_id:
                    fail(f"{lid}: images empty (every VO line carries "
                         "its visual; only the JN rail line may be "
                         "imageless)")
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
    check_credits(audio, base, resolve, want_final, fail)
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


def check_credits(audio, base, resolve, want_final, fail):
    """Credits gate on the real 05 schemas; see module docstring."""
    def gate(msg):
        if want_final:
            fail(msg)
        else:
            print("WARN", msg)

    credits_rel = audio.get("credits_manifest")
    if not credits_rel:
        gate("credits_manifest missing")
        return
    if not resolve(credits_rel).exists():
        fail(f"credits_manifest not found: {credits_rel}")
        return
    cpath = resolve(credits_rel)
    try:
        credits = json.loads(cpath.read_text())
    except Exception as e:
        fail(f"credits manifest unreadable: {e}")
        return
    assets_dir = resolve(audio["assets_dir"]) if audio.get("assets_dir") \
        else cpath.parent
    used = [audio[k] for k in ("bed", "room_tone") if audio.get(k)]

    if isinstance(credits.get("aset"), list):
        # Real ledger: 05's own checker judges licence/status/sha/orphans.
        ledger = (SKILL_ROOT / "05-audio" / "bgm-sfx-creator"
                  / "review-qc" / "scripts" / "ledger_check.py")
        r = subprocess.run([sys.executable, "-I", str(ledger),
                            "--manifest", str(cpath),
                            "--assets-dir", str(assets_dir)],
                           capture_output=True, text=True)
        for ln in (r.stdout + r.stderr).splitlines():
            print("ledger_check:", ln)
        if r.returncode != 0:
            gate("credits ledger fails 05 ledger_check.py "
                 "(see ledger_check lines above)")
        listed = {}
        for e in credits["aset"]:
            if not isinstance(e, dict):
                continue
            note = str(e.get("catatan", ""))
            m = re.search(r"\bfile\s*[:=]\s*(\S+)", note)
            rel = e.get("file") or (m.group(1).strip(";,") if m else "")
            if rel:
                listed[pathlib.PurePosixPath(rel).as_posix()] = e
        for u in used:
            up = resolve(u)
            try:
                rel = up.relative_to(assets_dir.resolve()).as_posix()
            except ValueError:
                rel = None
            if rel is None or rel not in listed:
                gate(f"audio file {u} has no ledger aset[] entry "
                     f"(file= under assets_dir {assets_dir})")
        return

    if isinstance(credits.get("assets"), list):
        # 05 asset-catalog shape only; invented shapes fail closed.
        entries = credits["assets"]
        if want_final and not entries:
            fail("asset catalog has no assets (FINAL)")
        by_local = {}
        for e in entries:
            if not isinstance(e, dict):
                gate(f"catalog entry not an object: {e!r}")
                continue
            name = e.get("name") or e.get("id", "?")
            if e.get("kind") not in ("BGM", "SFX") or \
                    not e.get("license") or "licence" in e:
                gate(f"catalog: {name} is not a 05 asset-catalog entry "
                     "(kind BGM/SFX + license required; invented "
                     "assets[] shapes never pass FINAL)")
                continue
            if NC_RE.search(str(e["license"])):
                gate(f"catalog: {name} licence {e['license']!r} names "
                     "an NC/ND/SA component")
            if not str(e.get("status", "")).startswith("verified"):
                gate(f"catalog: {name} status {e.get('status')!r} is "
                     "not verified-provenance")
            if e.get("attribution_required") and not e.get("attribution"):
                gate(f"catalog: {name} attribution required but missing")
            sha = str(e.get("sha256", ""))
            if not re.fullmatch(r"[0-9a-f]{64}", sha.lower()):
                gate(f"catalog: {name} missing/invalid sha256")
            local = e.get("local_file")
            if not local:
                gate(f"catalog: {name} missing local_file")
                continue
            by_local[pathlib.PurePosixPath(local).as_posix()] = e
            lp = resolve(local)
            if not lp.exists():
                gate(f"catalog: {name} local_file not found: {local} "
                     "(sha256 unverifiable never passes FINAL)")
            elif re.fullmatch(r"[0-9a-f]{64}", sha.lower()) and \
                    hashlib.sha256(lp.read_bytes()).hexdigest() != sha.lower():
                gate(f"catalog: sha256 mismatch for {name}")
        for u in used:
            if pathlib.PurePosixPath(u).as_posix() not in by_local:
                gate(f"audio file {u} has no asset-catalog entry "
                     "(local_file must match)")
        return

    gate("credits manifest is neither the 05 ledger (aset[]) nor the "
         "05 asset catalog (assets[] kind BGM/SFX); unknown schema "
         "never passes FINAL")


if __name__ == "__main__":
    sys.exit(main())
