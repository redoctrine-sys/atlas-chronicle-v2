#!/usr/bin/env python3
"""Validate a footage candidate set (creator lane).

Structure only: every frozen shot-list ID present (a missing shot
cannot hide), gap shots explicit with ladder rung + reason, candidate
count or supply note, one selected, backup held to the same floor and
licence-string bar, asset type named, panel floor fixed at 1280 (not
input-lowered), crop area against slot, clip height/duration.
Licence judgement lives in review-qc/footage_ledger_check.py.
Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import json
import re
import sys

CODES = {"LIS", "RES", "ERA", "SUB", "WM", "AIP", "DUP", "ULG", "GAYA"}
ASSET_TYPES = {"person-photo", "place-architecture", "historical-map",
               "manuscript-document", "museum-artefact",
               "satellite-terrain", "painting", "illustration",
               "generative"}
PANEL_MIN_WIDTH = 1280
BAD_LICENCE = re.compile(r"\b(NC|ND|GFDL|noncommercial|noderiv)", re.I)


def floor_ok(shot, c, frame_w, frame_h):
    w, h = c.get("width"), c.get("height")
    if not isinstance(w, int) or not isinstance(h, int):
        return "resolution not recorded from file"
    if shot.get("panel"):
        if w < PANEL_MIN_WIDTH:
            return f"panel width {w} below fixed floor {PANEL_MIN_WIDTH}"
        slot_w, slot_h = shot.get("slot_width"), shot.get("slot_height")
        crop_w, crop_h = c.get("crop_width", w), c.get("crop_height", h)
        if isinstance(slot_w, int) and crop_w < slot_w:
            return f"crop width {crop_w} below panel slot {slot_w}"
        if isinstance(slot_h, int) and crop_h < slot_h:
            return f"crop height {crop_h} below panel slot {slot_h}"
        return None
    if shot.get("medium") == "clip":
        if w < frame_w or h < frame_h:
            return f"clip {w}x{h} below {frame_w}x{frame_h}"
        return None
    if w >= frame_w or (h >= frame_w and w >= frame_h):
        return None
    return f"still {w}x{h} below floor {frame_w} wide / portrait {frame_h}x{frame_w}"


def check(data, shot_list_ids=None):
    fails, warns = [], []
    fmt = data.get("format") or {}
    frame_w = fmt.get("frame_width", 1920)
    frame_h = fmt.get("frame_height", 1080)
    shots = data.get("shots")
    if not isinstance(shots, list) or not shots:
        return ["FAIL: shots list missing or empty"], warns
    seen = set()
    for shot in shots:
        sid = shot.get("id")
        if not sid:
            fails.append("FAIL: shot without id")
            continue
        if sid in seen:
            fails.append(f"FAIL {sid}: duplicate shot id")
        seen.add(sid)
        if shot.get("asset_type") not in ASSET_TYPES:
            fails.append(f"FAIL {sid}: asset_type missing or unknown "
                         f"{shot.get('asset_type')!r} (not only painting)")
        if shot.get("gap"):
            if not shot.get("ladder_rung") or not (shot.get("gap_reason") or "").strip():
                fails.append(f"FAIL {sid}: gap without ladder_rung + gap_reason")
            continue
        if shot.get("medium") not in ("still", "clip"):
            fails.append(f"FAIL {sid}: medium must be still or clip")
        cands = shot.get("candidates")
        if not isinstance(cands, list) or not cands:
            fails.append(f"FAIL {sid}: no candidates and not declared gap")
            continue
        if len(cands) < 3 and not (shot.get("supply_note") or "").strip():
            fails.append(f"FAIL {sid}: fewer than 3 candidates without supply_note")
        selected = [c for c in cands if c.get("status") == "selected"]
        backup = [c for c in cands if c.get("status") == "backup"]
        if len(selected) != 1:
            fails.append(f"FAIL {sid}: exactly one selected required, got {len(selected)}")
        if not backup:
            warns.append(f"WARN {sid}: no backup candidate")
        for c in cands:
            cid = c.get("id", "?")
            if c.get("status") not in ("selected", "backup", "rejected"):
                fails.append(f"FAIL {sid}/{cid}: unknown status {c.get('status')!r}")
            if c.get("status") == "rejected" and c.get("code") not in CODES:
                fails.append(f"FAIL {sid}/{cid}: rejected without valid code")
            if c.get("status") in ("selected", "backup"):
                if not (c.get("page_url") or "").startswith("https://"):
                    fails.append(f"FAIL {sid}/{cid}: page_url missing (provenance)")
                lic = (c.get("licence") or "").strip()
                if not lic:
                    fails.append(f"FAIL {sid}/{cid}: licence string missing")
                elif BAD_LICENCE.search(lic):
                    fails.append(f"FAIL {sid}/{cid}: licence {lic!r} NC/ND/GFDL class")
                problem = floor_ok(shot, c, frame_w, frame_h)
                decision = c.get("below_floor_decision")
                if problem and not (isinstance(decision, str) and decision.strip()):
                    fails.append(f"FAIL {sid}/{cid}: {problem} without written "
                                 "below_floor_decision reason (RES)")
        for c in selected:
            if shot.get("medium") == "clip" and isinstance(shot.get("duration_s"), (int, float)):
                dur = c.get("duration_s")
                if not isinstance(dur, (int, float)):
                    fails.append(f"FAIL {sid}: clip duration not recorded")
                elif dur < shot["duration_s"]:
                    fails.append(f"FAIL {sid}: clip {dur}s shorter than shot {shot['duration_s']}s")
    if shot_list_ids:
        missing = [s for s in shot_list_ids if s not in seen]
        if missing:
            fails.append(f"FAIL: frozen shot-list IDs missing from candidate set: {missing}")
    return fails, warns


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("candidates")
    ap.add_argument("--shot-list", help="JSON list of frozen shot IDs, or {shots:[{id}]}")
    args = ap.parse_args(argv[1:])
    with open(args.candidates, encoding="utf-8") as fh:
        data = json.load(fh)
    ids = None
    if args.shot_list:
        with open(args.shot_list, encoding="utf-8") as fh:
            raw = json.load(fh)
        ids = raw if isinstance(raw, list) else [s["id"] for s in raw.get("shots", [])]
    fails, warns = check(data, ids)
    for line in warns + fails:
        print(line)
    print(f"candidate_check: {'FAIL' if fails else 'PASS'} "
          f"({len(fails)} fail, {len(warns)} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
