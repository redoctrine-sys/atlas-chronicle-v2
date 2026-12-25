#!/usr/bin/env python3
"""Validate a footage candidate set (creator lane).

Checks structure only: candidate count or supply note, exactly one
selected, backup presence, medium recorded, page URL present,
rejection codes valid, resolution floor for the selected file.
Licence judgement lives in review-qc/footage_ledger_check.py.
Exit 0 = PASS, 1 = FAIL lines printed.
"""
import json
import sys

CODES = {"LIS", "RES", "ERA", "SUB", "WM", "AIP", "DUP", "ULG", "GAYA"}


def check(data):
    fails, warns = [], []
    fmt = data.get("format") or {}
    frame_w = fmt.get("frame_width", 1920)
    panel_min = fmt.get("panel_min_width", 1280)
    shots = data.get("shots")
    if not isinstance(shots, list) or not shots:
        return ["FAIL: shots list missing or empty"], warns
    seen_shots = set()
    for shot in shots:
        sid = shot.get("id")
        if not sid:
            fails.append("FAIL: shot without id")
            continue
        if sid in seen_shots:
            fails.append(f"FAIL {sid}: duplicate shot id")
        seen_shots.add(sid)
        if shot.get("medium") not in ("still", "clip"):
            fails.append(f"FAIL {sid}: medium must be still or clip")
        cands = shot.get("candidates")
        if not isinstance(cands, list) or not cands:
            fails.append(f"FAIL {sid}: no candidates (gap must be explicit, not empty)")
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
                if not (c.get("licence") or "").strip():
                    fails.append(f"FAIL {sid}/{cid}: licence string missing")
        for c in selected:
            w, h = c.get("width"), c.get("height")
            if not isinstance(w, int) or not isinstance(h, int):
                fails.append(f"FAIL {sid}: selected resolution not recorded from file")
                continue
            floor = panel_min if shot.get("panel") else frame_w
            if w < floor and not c.get("below_floor_decision"):
                fails.append(
                    f"FAIL {sid}: selected width {w} below floor {floor} "
                    "without visible below_floor_decision (RES)")
            if shot.get("medium") == "clip":
                dur, need = c.get("duration_s"), shot.get("duration_s")
                if isinstance(dur, (int, float)) and isinstance(need, (int, float)) and dur < need:
                    fails.append(f"FAIL {sid}: clip {dur}s shorter than shot {need}s")
    return fails, warns


def main(argv):
    if len(argv) != 2:
        print("usage: candidate_check.py candidates.json")
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    fails, warns = check(data)
    for line in warns + fails:
        print(line)
    print(f"candidate_check: {'FAIL' if fails else 'PASS'} "
          f"({len(fails)} fail, {len(warns)} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
