#!/usr/bin/env python3
"""Adapter 04 -> 05 (+ combined per-unit manifest for 07).

Inputs are the real upstream shapes, nothing else:
- 04 shot plan(s): beats[] {kode, baris[], vo, peran, aset_ref,
  efek[]{jenis,kata_pemicu,durasi_detik,data}, pasukan[], zoom,
  teks_layar[], fallback, durasi_detik, ...}
- 02 vo-manifest: unit[] {id_baris, teks_kanon, berkas, sha256,
  durasi_dtk, jeda_sesudah_rancang, kata_ts}
- 03 asset manifest(s): plain list per
  03-raw-asset/asset-manifest-contract.md

Outputs (in --out-dir), each in the exact shape its 05 checker reads:
- states.json   -> effects/state_check.py   (--states)
- effects.json  -> motion/effect_check.py   (--effects)
- shots.json    -> motion/constraint_check.py (--shots)
- sync.json     -> sync/sync_check.py       (--sync)
- rects.json    -> scene/layout_check.py    (--rects) ONLY when beats
  declare rects[]; layout geometry is not in the 04 contract, so
  without declared rects this is NOT MEASURED, never invented.
- combined-manifest.json: combined per-unit manifest (07 input):
  ordered images per beat/unit with potong_kata, kind/display/owner,
  exact script text, fallback_tier; duplicate image sha256 across
  units is reported, not hidden.
- adapter-report.json: every unmapped / not-measured item by name.
- assembly-manifest.json (only with --assembly-extras): the 07
  assembly-manifest/1 built from combined + VO units; extras carry
  what 04/02 do not own (acts/blocks/headings/rel_in/audio/format).

Honesty rules: effect kinds outside the 05 enum, pasukan flags the
beat does not declare, and word timing without kata_ts are reported
(estimated=true for proportional word timing), never silently
filled with a plausible value. Exit 0 all mapped, 2 outputs written
but NOT MEASURED items remain, 1 unreadable input.
"""
import argparse
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve()
sys.path.insert(0, str(HERE.parents[4] / "03-raw-asset"))
from asset_manifest import classify_status, entry_path, entry_refs, load_manifest  # noqa: E402

EFFECT_KINDS = {"label-stagger", "pin-drop", "leader-grow",
                "wash-reveal", "route-draw", "arrow-grow", "split",
                "merge", "border-morph", "hatch-grow", "dim",
                "border-chase", "trail-fade",
                "contact-pop", "container-fill", "highlight",
                "counter", "waterfall"}
PERAN_KIND = {"peta": "map", "still": "still", "data": "data-sheet",
              "rel": "rel"}
SHOT_FLAGS = ("has_legend", "siege", "encircled", "contact_shot",
              "contact_visible", "route", "schematic")
PARTY_FLAGS = ("garrison", "vassal", "vo_named", "labelled",
               "exits_castle", "script_exit")


def load(path):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def word_span(text, trigger):
    m = re.search(r"(?<!\w)" + re.escape(trigger) + r"(?!\w)",
                  text or "", re.I)
    return m.span() if m else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shot-plan", action="append", required=True)
    ap.add_argument("--vo-manifest", required=True)
    ap.add_argument("--asset-manifest", action="append", default=[])
    ap.add_argument("--assembly-extras")
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    report = {"not_measured": [], "unmapped": [], "warnings": []}
    try:
        plans = [load(p) for p in a.shot_plan]
        vo = load(a.vo_manifest)
        units = vo["unit"]
        assets = {}
        for path in a.asset_manifest:
            items, err = load_manifest(load(path))
            if err:
                print(f"FAIL asset manifest {path}: {err}")
                return 1
            for it in items:
                if isinstance(it, dict):
                    # inventory file resolves under its manifest dir;
                    # selection path stays as declared
                    if "name" in it and "id" not in it:
                        it = dict(it, _file=str(
                            pathlib.Path(path).parent / it["name"]))
                    for ref in entry_refs(it):
                        assets.setdefault(ref, it)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR cannot read inputs: {exc}")
        return 1

    beats = []
    for plan in plans:
        for b in plan.get("beats") or []:
            beats.append((plan.get("blok"), b))
    if not beats:
        print("FAIL shot plan has no beats")
        return 1

    # --- states (05 effects) ---
    states = []
    for blok, b in beats:
        kind = PERAN_KIND.get(b.get("peran"))
        if kind is None:
            report["unmapped"].append(
                f"{b.get('kode')}: peran {b.get('peran')!r} has no 05 state kind")
            continue
        st = {"id": b.get("kode"), "kind": kind, "block": blok,
              "act_boundary": b.get("act_boundary") is True,
              "heaviest": b.get("heaviest") is True}
        if b.get("hening_detik"):
            st["silence_s"] = b["hening_detik"]
        states.append(st)
        q = b.get("quote")
        if isinstance(q, dict):
            states.append({
                "id": f"{b.get('kode')}-quote", "kind": "quote",
                "block": blok,
                "act_boundary": q.get("act_boundary") is True,
                "heaviest": b.get("heaviest") is True,
                "quote_hold_s": q.get("hold_s"),
                "quote_verified": q.get("verified") is True,
                # vonis tahan kutipan per blok (state_check)
                "kutipan": b.get("kutipan")})

    # --- effects + sync bindings (05 motion / sync) ---
    effects, bindings = [], []
    # timeline placement: cumulative duration + designed pause, in
    # vo-manifest order. onset_dtk in 02 is inside the WAV, never a
    # timeline position; placement is computed here and declared.
    lines, onset = [], 0.0
    line_by_id = {}
    for u in units:
        dur = float(u.get("durasi_dtk") or 0)
        pause = float(u.get("jeda_sesudah_rancang") or 0)
        ln = {"id": u["id_baris"], "text": u.get("teks_kanon") or "",
              "onset_s": round(onset, 3), "end_s": round(onset + dur, 3),
              "_unit": u, "_pause": pause}
        lines.append(ln)
        line_by_id[ln["id"]] = ln
        onset += dur + pause

    def bind(beat, trigger, label):
        for code in beat.get("baris") or []:
            ln = line_by_id.get(code)
            if ln is None:
                continue
            span = word_span(ln["text"], trigger or "")
            if span is None:
                continue
            kata_ts = ln["_unit"].get("kata_ts") or []
            hit = next((k for k in kata_ts
                        if str(k.get("kata", "")).strip(".,;:!?\"'")
                        .lower() == str(trigger).strip().lower()), None)
            if hit is not None:
                word_onset = ln["onset_s"] + float(hit["mulai_s"])
                estimated = hit.get("ts_sumber") == "estimated"
            else:
                frac = span[0] / max(len(ln["text"]), 1)
                word_onset = ln["onset_s"] + frac * (
                    ln["end_s"] - ln["onset_s"])
                estimated = True
            bindings.append({
                "id": label, "line_id": code, "trigger_word": trigger,
                "visual_onset_s": round(word_onset, 3),
                "visual_onset_source": "planned",
                "word_onset_s": round(word_onset, 3),
                "estimated": estimated})
            return
        report["unmapped"].append(
            f"{beat.get('kode')}: trigger {trigger!r} not in any VO "
            "line of the beat; no sync binding invented")

    for blok, b in beats:
        for i, e in enumerate(b.get("efek") or []):
            label = f"{b.get('kode')}-fx{i + 1}"
            if e.get("jenis") not in EFFECT_KINDS:
                report["unmapped"].append(
                    f"{label}: efek.jenis {e.get('jenis')!r} outside "
                    "05 effect enum; not renamed by guess")
            else:
                effects.append({
                    "id": label, "kind": e["jenis"],
                    "trigger_word": e.get("kata_pemicu"),
                    "duration_s": e.get("durasi_detik"),
                    "data": e.get("data") or {},
                    "beat": b.get("kode")})
            bind(b, e.get("kata_pemicu"), label)
        z = b.get("zoom") or {}
        if z.get("kata_pemicu"):
            bind(b, z["kata_pemicu"], f"{b.get('kode')}-zoom")
        pop = b.get("popup") or {}
        if pop.get("kata_pemicu"):
            bind(b, pop["kata_pemicu"], f"{b.get('kode')}-popup")

    cues = [{"id": f"cue-{ln['id']}", "line_id": ln["id"],
             "start_s": ln["onset_s"], "end_s": ln["end_s"],
             "text": ln["text"]} for ln in lines]
    sync = {"vo_lines": [{k: ln[k] for k in
                          ("id", "text", "onset_s", "end_s")}
                         for ln in lines],
            "bindings": bindings, "subtitle_cues": cues}

    # --- constraint shots (05 motion) ---
    shots = []
    for blok, b in beats:
        if not b.get("pasukan"):
            continue
        shot = {"id": b.get("kode"),
                "legend": b.get("legend") or [],
                "legend_symbols": b.get("legend_symbols") or [],
                "route_source": b.get("route_source"),
                "parties": []}
        for flag in SHOT_FLAGS:
            if flag in b:
                shot[flag] = b[flag]
            elif flag == "has_legend":
                shot[flag] = bool(shot["legend"])
            else:
                shot[flag] = None
                report["not_measured"].append(
                    f"{b.get('kode')}: shot flag {flag} not declared "
                    "in 04 beat")
        for p in b["pasukan"]:
            acting = p.get("gerak") is True
            contact = p.get("kontak") is True
            party = {"name": p.get("pihak"), "acting": acting,
                     "contact": contact,
                     "drawn": acting or contact}
            for flag in PARTY_FLAGS:
                if flag in p:
                    party[flag] = p[flag]
                else:
                    party[flag] = None
                    report["not_measured"].append(
                        f"{b.get('kode')}/{p.get('pihak')}: party flag "
                        f"{flag} not declared in 04 pasukan")
            shot["parties"].append(party)
        shots.append(shot)
    if not shots:
        report["not_measured"].append(
            "no beat declares pasukan[]; constraint shots empty")

    # --- rects (05 scene): declared geometry only ---
    rects, rect_levels = [], set()
    for blok, b in beats:
        for r in b.get("rects") or []:
            rects.append(r)
            jenis = (b.get("zoom") or {}).get("jenis")
            rect_levels.add({"kontinu": "world"}.get(jenis, jenis))
    if rects:
        level = rect_levels.pop() if len(rect_levels) == 1 else None
        if level not in ("world", "war", "micro"):
            report["not_measured"].append(
                f"layout rects level {level!r} not declared as "
                "world/war/micro; furniture check NOT MEASURED")
            level = None
        (out / "rects.json").write_text(json.dumps(
            {"frame": [1920, 1080], "level": level, "rects": rects},
            indent=1), encoding="utf-8")
    else:
        report["not_measured"].append(
            "layout rects: no beat declares rects[]; geometry is "
            "not in the 04 contract and is not invented here")

    # --- combined per-unit manifest (07 input) ---
    combined_units, seen_sha = [], {}
    for blok, b in beats:
        images = []
        refs = b.get("aset_ref")
        refs = refs if isinstance(refs, list) else (
            [refs] if refs else [])
        entries = [(ref, b.get("potong_kata"), "fullscreen")
                   for ref in refs]
        for im in b.get("gambar") or []:
            if isinstance(im, dict) and im.get("aset_ref"):
                entries.append((im["aset_ref"],
                                im.get("potong_kata")
                                or b.get("potong_kata"),
                                im.get("display") or "fullscreen"))
        pop = b.get("popup") or {}
        if pop.get("aset_ref"):
            entries.append((pop["aset_ref"], pop.get("kata_pemicu"),
                            "popup"))
        for ref, potong, display in entries:
            entry = assets.get(ref)
            if entry is None:
                report["unmapped"].append(
                    f"{b.get('kode')}: aset_ref {ref!r} not in any "
                    "03 asset manifest given")
                images.append({"file": None, "aset_ref": ref,
                               "sha256": None,
                               "kind": PERAN_KIND.get(b.get("peran")),
                               "display": display, "owner": "05",
                               "potong_kata": potong,
                               "fallback_tier": b.get("fallback"),
                               "status_class": None})
                continue
            sha = entry.get("sha256")
            if sha and sha in seen_sha and not b.get("echo_of"):
                report["warnings"].append(
                    f"duplicate image sha256 across units "
                    f"{seen_sha[sha]} and {b.get('kode')} "
                    "(no echo_of declared)")
            if sha:
                seen_sha.setdefault(sha, b.get("kode"))
            images.append({
                "file": entry.get("_file") or entry_path(entry),
                "aset_ref": ref,
                "sha256": sha,
                "kind": PERAN_KIND.get(b.get("peran")),
                "display": display, "owner": "05",
                "potong_kata": potong,
                "fallback_tier": b.get("fallback"),
                "status_class": classify_status(entry.get("status"))})
        combined_units.append({
            "id": b.get("kode"), "blok": blok,
            "baris": b.get("baris") or [],
            "teks_kanon": b.get("vo"),
            "fallback_tier": b.get("fallback"),
            "images": images})
    combined = {"schema": "combined-per-unit/1",
                "units": combined_units}

    def dump(name, obj):
        (out / name).write_text(
            json.dumps(obj, indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8")

    dump("states.json", {"states": states})
    dump("effects.json", {"effects": effects})
    dump("shots.json", {"shots": shots})
    dump("sync.json", sync)
    dump("combined-manifest.json", combined)

    # --- assembly manifest (07), only with declared extras ---
    if a.assembly_extras:
        extras = load(a.assembly_extras)
        img_by_line = {}
        for unit in combined_units:
            for code in unit["baris"]:
                img_by_line.setdefault(code, []).extend(unit["images"])
        prefix = extras.get("image_root") or ""
        acts = []
        for act in extras.get("acts") or []:
            blocks = []
            for blk in act.get("blocks") or []:
                onset_b = float(blk.get("lines_onset_s",
                                        blk.get("onset_s") or 0))
                blines = []
                for code in blk.get("line_ids") or []:
                    ln = line_by_id.get(code)
                    if ln is None:
                        report["unmapped"].append(
                            f"assembly block {blk.get('id')}: line "
                            f"{code} not in vo-manifest")
                        continue
                    u = ln["_unit"]
                    dur = float(u.get("durasi_dtk") or 0)
                    images = [{
                        "file": (prefix + im["file"]) if im["file"]
                                else None,
                        "kind": im["kind"], "display": im["display"],
                        "owner": im["owner"],
                        "potong_kata": im["potong_kata"],
                        "fallback_tier": im["fallback_tier"]}
                        for im in img_by_line.get(code, [])]
                    line = {"id": code, "text": ln["text"],
                            "vo_file": extras.get("vo_root", "")
                            + str(u.get("berkas")),
                            "onset_s": round(onset_b, 3),
                            "duration_s": dur,
                            "pause_after_s": ln["_pause"],
                            "images": images}
                    if u.get("kata_ts"):
                        line["kata_ts"] = u["kata_ts"]
                    blines.append(line)
                    onset_b += dur + ln["_pause"]
                blocks.append({"id": blk.get("id"),
                               "heading": blk.get("heading"),
                               "onset_s": blk.get("onset_s"),
                               "rel_in": blk.get("rel_in"),
                               "lines": blines})
            acts.append({"id": act.get("id"), "title": act.get("title"),
                         "chapter_title": act.get("chapter_title"),
                         "blocks": blocks})
        assembly = {
            "schema": "assembly-manifest/1",
            "episode": extras.get("episode"),
            "script_sha256": extras.get("script_sha256"),
            "vo_manifest": extras.get("vo_manifest"),
            "format_file": extras.get("format_file"),
            "font_dir": extras.get("font_dir"),
            "subtitle_names": extras.get("subtitle_names") or [],
            "output": extras.get("output"),
            "acts": acts,
            "audio": extras.get("audio"),
            "subtitles": extras.get("subtitles")}
        dump("assembly-manifest.json", assembly)

    dump("adapter-report.json", report)
    for key in ("unmapped", "not_measured", "warnings"):
        for msg in report[key]:
            print(f"{key.upper()} {msg}")
    print(f"adapter: beats={len(beats)} states={len(states)} "
          f"effects={len(effects)} shots={len(shots)} "
          f"bindings={len(bindings)} units={len(combined_units)} "
          f"rects={len(rects)}")
    if report["unmapped"] or report["not_measured"]:
        print("adapter: INCOMPLETE (not measured / unmapped items "
              "above; outputs written)")
        return 2
    print("adapter: PASS (all declared inputs mapped)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
