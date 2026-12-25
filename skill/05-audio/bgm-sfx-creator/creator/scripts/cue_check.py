#!/usr/bin/env python3
"""Check a BGM/SFX cue list (JSON list) against creator/audio-rules.md.

Schema: creator/references/output-contract.md. Each cue: {"id", "anchor"
(script line ID + offset, e.g. "PA05a", "B1-01+0.4"), "trigger", "kind"
SFX|BED|HENING, "description", "asset_id" or "empty_reason", optional
"family" (e.g. "impact"), "marker_word", HENING "duration_s"}.
Seconds in a cue FAIL: seconds belong in sfx_cues.json, computed by
assembly from measured VO onsets. Density is READ-only [TEST], computed
from a separate --onsets file (list of {"id"/"cue_id", "seconds"} or a
{id: seconds} map; the real assembly sfx_cues.json shape {"fps": n,
"cues": [{"id", "frame", "kind"}]} is read as frame/fps) with a sliding
60 s window. With --vo-manifest, anchor line IDs are checked against its
id_baris values; without it that check is reported as not done. With
--manifest, every asset_id is checked against its aset[].id values;
without it that check is reported as not done. Exit 1 on any FAIL.
"""
import argparse, json, re, sys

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


def load_onsets(path):
    """Rows of (cue_id, seconds, family, kind). Reads the real assembly
    sfx_cues.json shape too: {"fps": n, "cues": [{"id", "frame", ...}]}
    becomes frame/fps seconds; kind rides along so HENING is filtered
    by kind, never by family."""
    data = json.loads(open(path, encoding="utf-8").read())
    rows = []
    fps = data.get("fps") if isinstance(data, dict) else None
    if isinstance(data, dict):
        items = data.get("onsets", data.get("cues", data))
        if isinstance(items, dict):
            for cid, v in items.items():
                sec = v.get("seconds", v.get("onset_s")) if isinstance(v, dict) else v
                if sec is None and fps and isinstance(v, dict) and \
                        isinstance(v.get("frame"), (int, float)):
                    sec = v["frame"] / fps
                fam = v.get("family", "") if isinstance(v, dict) else ""
                kind = v.get("kind", "") if isinstance(v, dict) else ""
                if isinstance(sec, (int, float)):
                    rows.append((str(cid), float(sec), str(fam), str(kind).upper()))
            return rows
        data = items
    for r in data if isinstance(data, list) else []:
        if not isinstance(r, dict):
            continue
        sec = next((r[k] for k in ("seconds", "onset_s", "onset", "time_s")
                    if isinstance(r.get(k), (int, float))), None)
        if sec is None and fps and isinstance(r.get("frame"), (int, float)):
            sec = r["frame"] / fps
        if sec is not None:
            rows.append((str(r.get("cue_id", r.get("id", ""))), float(sec),
                         str(r.get("family", "")),
                         str(r.get("kind", "")).upper()))
    return rows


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
        asset_ids = {str(e.get("id")) for e in mentries
                     if isinstance(e, dict) and e.get("id")}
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
        if asset_id and asset_ids is not None and asset_id not in asset_ids:
            fails.append(f"{tag}: asset_id {asset_id!r} is not in the credit "
                         "manifest aset[].id entries (dangling asset link)")
        key = (anchor, kind)
        if key in seen:
            fails.append(f"{tag}: duplicate anchor+kind {key}")
        seen.add(key)
        if kind == "HENING" and not (isinstance(c.get("duration_s"), (int, float))
                                     and c["duration_s"] > 0):
            fails.append(f"{tag}: HENING cue without a positive duration_s")
    if line_ids is None:
        reads.append("anchors not checked against script (pass --vo-manifest)")
    if asset_ids is None and any(str(c.get("asset_id", "")).strip()
                                 for c in cues if isinstance(c, dict)):
        reads.append("asset_id values not checked against the credit "
                     "manifest (pass --manifest)")
    if a.onsets:
        rows = load_onsets(a.onsets)
        if not rows:
            fails.append("--onsets given but no timed cue could be read "
                         "(seconds, or frame+fps, per cue); density over "
                         "an unread file is not a pass")
        fam_by_id = {str(c.get("id")): str(c.get("family", "")).lower()
                     for c in cues if isinstance(c, dict)}
        kind_by_id = {str(c.get("id")): str(c.get("kind", "")).upper()
                      for c in cues if isinstance(c, dict)}
        sfx = [(cid, s) for cid, s, fam, kind in rows
               if kind_by_id.get(cid, kind or "SFX") == "SFX"]
        times = sorted(s for _, s in sfx)
        close = [(x, y) for x, y in zip(times, times[1:]) if y - x < 5]
        for x, y in close:
            reads.append(f"[TEST density] onsets at {x:.1f}s and {y:.1f}s are <5s apart")
        reads.append(f"[TEST density] {len(times)} timed SFX, densest 60s window "
                     f"holds {densest(times)} (cap 6/minute, READ only, never PASS/FAIL)")
        impacts = [s for cid, s, fam, kind in rows
                   if fam_by_id.get(cid, fam.lower()) == "impact"]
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
    sys.exit(main())
