#!/usr/bin/env python3
"""Check a BGM/SFX cue list (JSON list) against creator/audio-rules.md.

Schema: creator/support/output-contract.md. Each cue: {"id", "anchor"
(script line ID + offset, e.g. "PA05a", "B1-01+0.4"), "trigger", "kind"
SFX|BED|HENING, "description", "asset_id" or "empty_reason", optional
"family" (e.g. "impact"), "marker_word", HENING "duration_s" +
"act_boundary"|"heaviest" (ep2+ [LOCKED]: exactly 3.0s, only at
act boundary/heaviest punch; --episode 1 declares legacy ep1).
Seconds in a cue FAIL: seconds belong in sfx_cues.json, computed by
assembly from measured VO onsets. Density caps are READ-only [TEST] and
never hold the gate, computed from a separate --onsets file (list of
{"id"/"cue_id", "seconds"} or a {id: seconds} map; the real assembly
sfx_cues.json shape {"fps": 24, "cues": [{"id", "frame", "detik",
"jenis", "momen", "asset_id", "gain_db", "kind"}]} from the 07
jembatan cue_sfx 05 -> 06 (paket 1 2026-12-28, output-contract
§2b) is read as frame/fps) with a sliding 60 s window. But a partially read
onsets file is a data-integrity FAIL, not a density verdict: every row
must carry a cue id that exists in the cue list and a finite readable
time, or density would be NOT MEASURED reported as measured (Sonnet2
P1-6). A subset of cues is fine (sfx_cues.json scope is [TEST pending
Skipper]); an unknown or renamed id (k01 for C01) is not. With
--vo-manifest, anchor line IDs are checked against its id_baris values;
without it that check is reported as not done. With --manifest, every
asset_id is checked against its aset[].id values and must name an
audio (musik/sfx/...) entry, not a still/font/data entry; without it
that check is reported as not done. Exit 1 on any FAIL.
"""
import argparse, json, math, re, sys

AUDIO_KINDS = {"music", "musik", "bed", "sfx", "ambience"}

ANCHOR = re.compile(r"^([A-Z]{1,4}\d+[a-z]*(?:[-·]\d+[a-z]*)?)([+-]\d+\.\d+|\+\d+)?$")
KINDS = {"SFX", "BED", "HENING"}


def collect_ids(node, out):
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "id_baris" and isinstance(v, str):
                out.add(v)
            else:
                collect_ids(v, out)
    elif isinstance(node, list):
        for v in node:
            collect_ids(v, out)


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) \
        and math.isfinite(v)


def load_onsets(path):
    """(rows, problems). Rows of (cue_id, seconds, family, kind); reads
    the real assembly sfx_cues.json shape too: {"fps": n, "cues":
    [{"id", "frame", ...}]} becomes frame/fps seconds; kind rides along
    so HENING is filtered by kind, never by family. Row id =
    instance id unik per momen; cue_id = id cue 06 asal (jenis
    sama sah berulang antar momen, integrasi paket 1). Every unreadable
    row is a problem, never silently dropped: density over a partially
    read file is NOT MEASURED, not a pass."""
    data = json.loads(open(path, encoding="utf-8").read())
    rows, problems, seen = [], [], set()
    fps = data.get("fps") if isinstance(data, dict) else None
    if fps is not None and not (_num(fps) and fps > 0):
        problems.append(f"--onsets fps {fps!r} is not a positive number; "
                        "frame times cannot be read")
        fps = None
    if isinstance(data, dict):
        items = data.get("onsets", data.get("cues", data))
        if isinstance(items, dict):
            items = [dict(v, id=cid) if isinstance(v, dict)
                     else {"id": cid, "seconds": v}
                     for cid, v in items.items() if cid != "fps"]
        data = items
    if not isinstance(data, list):
        return [], ["--onsets file is not a list / cues object; "
                    "no timed cue could be read"]
    for i, r in enumerate(data):
        if not isinstance(r, dict):
            problems.append(f"--onsets row {i} is not an object: {r!r}; "
                            "density over a partially read file is "
                            "NOT MEASURED, not PASS")
            continue
        cid = str(r.get("id", "")).strip()
        cue_id = str(r.get("cue_id", cid)).strip()
        if not cid:
            problems.append(f"--onsets row {i} has no cue id; density over "
                            "a partially read file is NOT MEASURED, not PASS")
            continue
        if cid in seen:
            problems.append(f"--onsets cue id {cid!r} appears twice; "
                            "density would double-count it")
            continue
        seen.add(cid)
        sec = next((r[k] for k in ("seconds", "onset_s", "onset", "time_s")
                    if _num(r.get(k))), None)
        if sec is None and _num(r.get("frame")):
            if fps:
                sec = r["frame"] / fps
            else:
                problems.append(f"--onsets cue {cid!r} has a frame but no "
                                "usable fps; its time is NOT MEASURED")
                continue
        if sec is None or sec < 0:
            problems.append(f"--onsets cue {cid!r} has no readable time "
                            "(seconds, or frame+fps); density over a "
                            "partially read file is NOT MEASURED, not PASS")
            continue
        rows.append((cue_id, float(sec), str(r.get("family", "")),
                     str(r.get("kind", "")).upper()))
    return rows, problems


def densest(times, window=60.0):
    times = sorted(times)
    best, j = 0, 0
    for i, t in enumerate(times):
        while times[j] <= t - window:
            j += 1
        best = max(best, i - j + 1)
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cues", required=True)
    ap.add_argument("--episode", type=int, default=2,
                    help="default 2 (ep2+ silence lock); 1 = legacy ep1")
    ap.add_argument("--onsets", help="assembly onset JSON; density READ from here")
    ap.add_argument("--vo-manifest", help="VO manifest JSON with id_baris values")
    ap.add_argument("--manifest", help="credit manifest JSON; asset_id "
                    "values are checked against its aset[].id entries")
    a = ap.parse_args()
    cues = json.loads(open(a.cues, encoding="utf-8").read())
    if not isinstance(cues, list) or not cues:
        print("FAIL: cue list is empty or not a list"); return 1
    asset_ids = None
    if a.manifest:
        mdata = json.loads(open(a.manifest, encoding="utf-8").read())
        mentries = mdata if isinstance(mdata, list) else \
            mdata.get("aset", mdata.get("entries", []))
        asset_ids = {}
        for e in mentries:
            if isinstance(e, dict) and e.get("id"):
                asset_ids[str(e["id"])] = str(
                    e.get("jenis", e.get("kind", e.get("type", "")))).lower()
    line_ids = None
    if a.vo_manifest:
        line_ids = set()
        collect_ids(json.loads(open(a.vo_manifest, encoding="utf-8").read()), line_ids)
    fails, reads, seen, seen_ids = [], [], set(), set()
    for i, c in enumerate(cues):
        tag = f"cue[{i}]"
        if not isinstance(c, dict):
            fails.append(f"{tag}: not an object"); continue
        cid = str(c.get("id", "")).strip()
        if cid:
            tag = cid
            if cid in seen_ids:
                fails.append(f"{tag}: duplicate cue id")
            seen_ids.add(cid)
        else:
            fails.append(f"{tag}: missing cue id (output-contract.md)")
        if "seconds" in c:
            fails.append(f"{tag}: seconds belong in sfx_cues.json, not the cue list")
        anchor, kind = str(c.get("anchor", "")), str(c.get("kind", "")).upper()
        m = ANCHOR.match(anchor)
        if not m:
            fails.append(f"{tag}: anchor {anchor!r} is not a script line ID + offset")
        elif line_ids is not None and m.group(1) not in line_ids:
            fails.append(f"{tag}: anchor line ID {m.group(1)!r} not in VO manifest "
                         "(dead/obsolete anchor)")
        if kind not in KINDS:
            fails.append(f"{tag}: kind {kind!r} not in {sorted(KINDS)}")
        if not str(c.get("trigger", "")).strip():
            fails.append(f"{tag}: no beat trigger recorded")
        if not str(c.get("description", "")).strip():
            fails.append(f"{tag}: no one-sentence sound description")
        asset_id = str(c.get("asset_id", "")).strip()
        if kind in ("SFX", "BED") and not (asset_id
                                           or str(c.get("empty_reason", "")).strip()):
            fails.append(f"{tag}: neither asset_id nor empty_reason recorded")
        if asset_id and asset_ids is not None:
            if asset_id not in asset_ids:
                fails.append(f"{tag}: asset_id {asset_id!r} is not in the credit "
                             "manifest aset[].id entries (dangling asset link)")
            elif asset_ids[asset_id] not in AUDIO_KINDS:
                fails.append(f"{tag}: asset_id {asset_id!r} points to a "
                             f"non-audio manifest entry (jenis "
                             f"{asset_ids[asset_id] or '(missing)'!r}); cues "
                             "link to musik/sfx entries only")
        key = (anchor, kind)
        if key in seen:
            fails.append(f"{tag}: duplicate anchor+kind {key}")
        seen.add(key)
        if kind == "HENING":
            if not (_num(c.get("duration_s")) and c["duration_s"] > 0):
                fails.append(f"{tag}: HENING cue without a positive duration_s")
            elif a.episode >= 2 and abs(c["duration_s"] - 3.0) > 0.05:
                fails.append(f"{tag}: HENING {c['duration_s']}s != locked 3.0s ep2+")
            if a.episode >= 2 and not (c.get("act_boundary") is True
                                       or c.get("heaviest") is True):
                fails.append(f"{tag}: HENING without act_boundary/heaviest "
                             "placement [LOCKED ep2+: ordinary transitions "
                             "have no silence]")
    if line_ids is None:
        reads.append("anchors not checked against script (pass --vo-manifest)")
    if asset_ids is None and any(str(c.get("asset_id", "")).strip()
                                 for c in cues if isinstance(c, dict)):
        reads.append("asset_id values not checked against the credit "
                     "manifest (pass --manifest)")
    if a.onsets:
        rows, problems = load_onsets(a.onsets)
        fails.extend(problems)
        if not rows and not problems:
            fails.append("--onsets given but no timed cue could be read "
                         "(seconds, or frame+fps, per cue); density over "
                         "an unread file is not a pass")
        fam_by_id = {str(c.get("id")): str(c.get("family", "")).lower()
                     for c in cues if isinstance(c, dict)}
        kind_by_id = {str(c.get("id")): str(c.get("kind", "")).upper()
                      for c in cues if isinstance(c, dict)}
        for cid, sec, fam, kind in rows:
            if cid not in kind_by_id:
                fails.append(f"onset id {cid!r} is not in the cue list; "
                             "assembly must keep cue ids unchanged or "
                             "density/family are untraceable")
            elif kind and kind != kind_by_id[cid]:
                fails.append(f"onset id {cid!r} kind {kind!r} contradicts "
                             f"the cue list kind {kind_by_id[cid]!r}")
        sfx = [(cid, s) for cid, s, fam, kind in rows
               if kind_by_id.get(cid) == "SFX"]
        times = sorted(s for _, s in sfx)
        close = [(x, y) for x, y in zip(times, times[1:]) if y - x < 5]
        for x, y in close:
            reads.append(f"[TEST density] onsets at {x:.1f}s and {y:.1f}s are <5s apart")
        reads.append(f"[TEST density] {len(times)} timed SFX, densest 60s window "
                     f"holds {densest(times)} (cap 6/minute, READ only, never PASS/FAIL)")
        impacts = [s for cid, s, fam, kind in rows
                   if (fam_by_id.get(cid) or fam.lower()) == "impact"]
        if impacts:
            reads.append(f"[TEST beegnyc] {len(impacts)} impact cue(s) (family=impact), "
                         f"densest 60s window holds {densest(impacts)} impact(s)/minute; "
                         "if every beat is an impact, none is")
    else:
        reads.append(f"{len(cues)} cues, no --onsets supplied; density not computed")
    for r in reads:
        print("READ:", r)
    for f in fails:
        print("FAIL:", f)
    print(f"{'FAIL' if fails else 'PASS'}: {len(fails)} fail(s), {len(cues)} cue(s)")
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
