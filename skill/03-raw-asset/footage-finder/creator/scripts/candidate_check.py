#!/usr/bin/env python3
"""Validate a footage candidate set (creator lane).

Fail-closed structure: the frozen shot list is a required input (a
missing, empty, or unrecognised-shape shot list FAILs, never skips);
every frozen ID present and no unfrozen shot; gap shots explicit with
ladder rung 1-6 + reason; candidate count or supply note; one
selected; backup held to the same licence-string and floor bar as
selected; asset_type named in the search spec and actually searched
(a painting-only search for a non-painting type is incomplete);
generative only with written evidence original routes were tried;
panel floor fixed at 1280 with a declared slot (missing slot FAILs);
frame floor fixed at 1920x1080 -- format input may raise it, never
lower it; portrait still passes on height >= 1080; clips need a shot
duration and a candidate at least that long.
Licence judgement proper lives in review-qc/footage_ledger_check.py;
here the licence string must at least be an accepted form (SA 3.0/4.0
and "no known restrictions" WARN [TEST pending Skipper]).
Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import json
import re
import sys
from urllib.parse import urlparse

CODES = {"LIS", "RES", "ERA", "SUB", "WM", "AIP", "DUP", "ULG", "GAYA"}
ASSET_TYPES = {"person-photo", "place-architecture", "historical-map",
               "manuscript-document", "museum-artefact",
               "satellite-terrain", "painting", "illustration",
               "generative"}
PANEL_MIN_WIDTH = 1280
FRAME_MIN_W, FRAME_MIN_H = 1920, 1080
DOMAINS = {"commons.wikimedia.org", "archive.org", "images.nasa.gov",
           "nasa.gov", "loc.gov", "dvidshub.net", "metmuseum.org",
           "si.edu", "rijksmuseum.nl", "pexels.com", "pixabay.com",
           "mixkit.co", "coverr.co"}
ACCEPTED = {"cc0-1.0", "pd", "public domain", "pd-us-gov", "nasa-media",
            "cc-by-3.0", "cc-by-4.0", "pixabay", "pexels", "mixkit",
            "coverr", "buatan-sendiri", "own work"}
WARN_PENDING = {"cc-by-sa-3.0", "cc-by-sa-4.0", "no known restrictions"}


def is_int(x):
    return type(x) is int


def is_num(x):
    return type(x) in (int, float)


def norm_licence(s):
    t = re.sub(r"\s+", " ", (s or "").strip().lower())
    t = t.replace("creative commons: by attribution", "cc by")
    t = t.replace("creative commons attribution", "cc by")
    t = t.replace("creative commons zero", "cc0")
    t = re.sub(r"\s+international$", "", t)
    t = re.sub(r"\s+universal$", "", t)
    t = t.replace("public domain mark 1.0", "pd")
    t = t.replace("pixabay content license", "pixabay")
    t = t.replace("pexels license", "pexels").replace("pexels licence", "pexels")
    t = t.replace("stock video free license", "mixkit")
    t = t.replace("coverr license", "coverr").replace("coverr licence", "coverr")
    t = re.sub(r"^cc[ -]by[ -]sa[ -]([34]\.0)([ -]de)?$", r"cc-by-sa-\1", t)
    t = re.sub(r"^cc[ -]by[ -]([34]\.0)$", r"cc-by-\1", t)
    t = re.sub(r"^cc0[ -]1\.0$", "cc0-1.0", t)
    return t


def host_of(url):
    try:
        return (urlparse(url).hostname or "").lower()
    except Exception:
        return ""


def domain_ok(host):
    return any(host == d or host.endswith("." + d) for d in DOMAINS)


def nonempty_text(x):
    if isinstance(x, str):
        return bool(x.strip())
    if isinstance(x, list):
        return bool(x) and all(isinstance(i, str) and i.strip() for i in x)
    return False


def floor_ok(shot, c, frame_w, frame_h):
    """Return (problem, excusable_by_written_decision) or (None, True)."""
    w, h = c.get("width"), c.get("height")
    if not is_int(w) or not is_int(h) or w <= 0 or h <= 0:
        return "resolution not recorded from file", False
    if shot.get("panel"):
        slot_w, slot_h = shot.get("slot_width"), shot.get("slot_height")
        if not is_int(slot_w) or not is_int(slot_h) or slot_w <= 0 or slot_h <= 0:
            return "panel shot without slot_width/slot_height", False
        if w < PANEL_MIN_WIDTH:
            return f"panel width {w} below fixed floor {PANEL_MIN_WIDTH}", True
        crop_w, crop_h = c.get("crop_width", w), c.get("crop_height", h)
        if not is_int(crop_w) or not is_int(crop_h) or crop_w <= 0 or crop_h <= 0 \
                or crop_w > w or crop_h > h:
            return "crop area not recorded within the file", False
        if crop_w < slot_w:
            return f"crop width {crop_w} below panel slot {slot_w}", True
        if crop_h < slot_h:
            return f"crop height {crop_h} below panel slot {slot_h}", True
        return None, True
    if shot.get("medium") == "clip":
        if w < frame_w or h < frame_h:
            return f"clip {w}x{h} below fixed floor {frame_w}x{frame_h}", True
        return None, True
    if w >= frame_w or (h > w and h >= frame_h):
        return None, True
    return (f"still {w}x{h} below floor {frame_w} wide / "
            f"portrait {frame_h} tall"), True


def check(data, shot_list_ids=None):
    fails, warns = [], []
    if not isinstance(data, dict):
        return ["FAIL: candidate set is not an object"], warns
    if shot_list_ids is None:
        fails.append("FAIL: frozen shot list required (--shot-list); "
                     "a missing shot must not hide")
        shot_list_ids = []
    elif not shot_list_ids:
        fails.append("FAIL: frozen shot list is empty")
    elif len(set(shot_list_ids)) != len(shot_list_ids):
        fails.append("FAIL: frozen shot list has duplicate IDs")
    fmt = data.get("format") or {}
    frame_w, frame_h = FRAME_MIN_W, FRAME_MIN_H
    for key, floor in (("frame_width", FRAME_MIN_W),
                       ("frame_height", FRAME_MIN_H),
                       ("panel_min_width", PANEL_MIN_WIDTH)):
        val = fmt.get(key)
        if val is None:
            continue
        if not is_int(val) or val <= 0:
            fails.append(f"FAIL: format.{key} {val!r} is not a positive integer")
        elif val < floor:
            fails.append(f"FAIL: format.{key} {val} lowers the fixed "
                         f"floor {floor}; input cannot lower the floor")
        elif key == "frame_width":
            frame_w = val
        elif key == "frame_height":
            frame_h = val
    shots = data.get("shots")
    if not isinstance(shots, list) or not shots:
        return fails + ["FAIL: shots list missing or empty"], warns
    seen = set()
    for shot in shots:
        if not isinstance(shot, dict):
            fails.append("FAIL: shot entry is not an object")
            continue
        sid = shot.get("id")
        if not sid or not isinstance(sid, str):
            fails.append("FAIL: shot without id")
            continue
        if sid in seen:
            fails.append(f"FAIL {sid}: duplicate shot id")
        seen.add(sid)
        atype = shot.get("asset_type")
        if atype not in ASSET_TYPES:
            fails.append(f"FAIL {sid}: asset_type missing or unknown "
                         f"{atype!r} (not only painting)")
        spec = shot.get("search_spec") or ""
        if not isinstance(spec, str) or not spec.strip():
            fails.append(f"FAIL {sid}: search_spec missing")
        elif atype in ASSET_TYPES and atype not in spec:
            fails.append(f"FAIL {sid}: search_spec does not name "
                         f"asset_type {atype!r}")
        searched = shot.get("searched_types")
        if not isinstance(searched, list) or not searched \
                or any(s not in ASSET_TYPES for s in searched):
            fails.append(f"FAIL {sid}: searched_types missing or unknown "
                         f"{searched!r}")
        elif atype == "generative":
            if not [s for s in searched if s != "generative"]:
                fails.append(f"FAIL {sid}: generative without any original "
                             "asset type searched first")
        elif atype in ASSET_TYPES and atype not in searched:
            fails.append(f"FAIL {sid}: incomplete search: {atype} shot "
                         f"searched only {searched} (painting-only is "
                         "not a supply fact)")
        if shot.get("gap"):
            rung = shot.get("ladder_rung")
            if not is_int(rung) or not 1 <= rung <= 6 \
                    or not (shot.get("gap_reason") or "").strip():
                fails.append(f"FAIL {sid}: gap needs ladder_rung 1-6 + gap_reason")
            continue
        if shot.get("medium") not in ("still", "clip"):
            fails.append(f"FAIL {sid}: medium must be still or clip")
        if shot.get("panel"):
            slot_w, slot_h = shot.get("slot_width"), shot.get("slot_height")
            if not is_int(slot_w) or not is_int(slot_h) \
                    or slot_w <= 0 or slot_h <= 0:
                fails.append(f"FAIL {sid}: panel shot without "
                             "slot_width/slot_height")
        if shot.get("medium") == "clip":
            dur = shot.get("duration_s")
            if not is_num(dur) or dur <= 0:
                fails.append(f"FAIL {sid}: clip shot without duration_s")
        if atype == "generative":
            if not nonempty_text(shot.get("original_search_evidence")):
                fails.append(f"FAIL {sid}: generative without "
                             "original_search_evidence (original routes "
                             "tried and exhausted/unfit)")
            if not nonempty_text(shot.get("generative_brief")):
                fails.append(f"FAIL {sid}: generative without generative_brief")
        cands = shot.get("candidates")
        if not isinstance(cands, list) or not cands:
            fails.append(f"FAIL {sid}: no candidates and not declared gap")
            continue
        if len(cands) < 3 and not (shot.get("supply_note") or "").strip():
            fails.append(f"FAIL {sid}: fewer than 3 candidates without supply_note")
        selected = [c for c in cands if isinstance(c, dict)
                    and c.get("status") == "selected"]
        backup = [c for c in cands if isinstance(c, dict)
                  and c.get("status") == "backup"]
        if len(selected) != 1:
            fails.append(f"FAIL {sid}: exactly one selected required, got {len(selected)}")
        if not backup:
            warns.append(f"WARN {sid}: no backup candidate")
        cand_ids = set()
        for c in cands:
            if not isinstance(c, dict):
                fails.append(f"FAIL {sid}: candidate entry is not an object")
                continue
            cid = c.get("id", "?")
            if cid in cand_ids:
                fails.append(f"FAIL {sid}/{cid}: duplicate candidate id")
            cand_ids.add(cid)
            if c.get("status") not in ("selected", "backup", "rejected"):
                fails.append(f"FAIL {sid}/{cid}: unknown status {c.get('status')!r}")
            if c.get("status") == "rejected" and c.get("code") not in CODES:
                fails.append(f"FAIL {sid}/{cid}: rejected without valid code")
            if c.get("status") in ("selected", "backup"):
                lic = norm_licence(c.get("licence"))
                if not lic:
                    fails.append(f"FAIL {sid}/{cid}: licence string missing")
                elif lic in WARN_PENDING:
                    warns.append(f"WARN {sid}/{cid}: licence "
                                 f"{c.get('licence')!r} [TEST pending Skipper]")
                elif lic not in ACCEPTED:
                    fails.append(f"FAIL {sid}/{cid}: licence "
                                 f"{c.get('licence')!r} is not an accepted "
                                 "form (fail-closed; CC0 needs its version)")
                page = c.get("page_url") or ""
                own = lic in ("buatan-sendiri", "own work")
                if not own and not (page.startswith("https://")
                                    and domain_ok(host_of(page))):
                    fails.append(f"FAIL {sid}/{cid}: page_url {page!r} not "
                                 "on the visual source allowlist (provenance)")
                elif page and not (page.startswith("https://")
                                   and domain_ok(host_of(page))):
                    fails.append(f"FAIL {sid}/{cid}: page_url {page!r} not "
                                 "on the visual source allowlist (provenance)")
                problem, excusable = floor_ok(shot, c, frame_w, frame_h)
                decision = c.get("below_floor_decision")
                if problem and not (excusable and isinstance(decision, str)
                                    and decision.strip()):
                    fails.append(f"FAIL {sid}/{cid}: {problem}"
                                 + (" without written below_floor_decision "
                                    "reason (RES)" if excusable else ""))
                if shot.get("medium") == "clip" and is_num(shot.get("duration_s")):
                    dur = c.get("duration_s")
                    if not is_num(dur):
                        fails.append(f"FAIL {sid}/{cid}: clip duration not recorded")
                    elif dur < shot["duration_s"]:
                        fails.append(f"FAIL {sid}/{cid}: clip {dur}s shorter "
                                     f"than shot {shot['duration_s']}s")
        if atype == "generative":
            for c in selected + backup:
                if (c.get("ai_label") or "").strip().lower() != "ai generated":
                    fails.append(f"FAIL {sid}: generative candidate without "
                                 "'AI generated' ai_label")
    missing = [s for s in shot_list_ids if s not in seen]
    if missing:
        fails.append(f"FAIL: frozen shot-list IDs missing from candidate set: {missing}")
    extra = sorted(seen - set(shot_list_ids))
    if shot_list_ids and extra:
        fails.append(f"FAIL: shots not in frozen shot list: {extra}")
    return fails, warns


def parse_shot_list(raw):
    """Frozen shot IDs from a list of strings or {shots: [{id}]}.
    Any other shape is an error, never a silently skipped check."""
    if isinstance(raw, list):
        ids = raw
    elif isinstance(raw, dict) and isinstance(raw.get("shots"), list):
        ids = []
        for s in raw["shots"]:
            if not isinstance(s, dict) or not isinstance(s.get("id"), str) \
                    or not s["id"].strip():
                raise ValueError("shot-list {shots:[...]} entry without id")
            ids.append(s["id"])
    else:
        raise ValueError("unrecognised shot-list shape; expected a JSON "
                         "list of shot IDs or {\"shots\": [{\"id\": ...}]}")
    if not ids or any(not isinstance(i, str) or not i.strip() for i in ids):
        raise ValueError("shot list is empty or holds a non-string ID")
    if len(set(ids)) != len(ids):
        raise ValueError("shot list has duplicate IDs")
    return ids


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("candidates")
    ap.add_argument("--shot-list", required=True,
                    help="JSON list of frozen shot IDs, or {shots:[{id}]} "
                         "(required: a deleted shot must FAIL)")
    args = ap.parse_args(argv[1:])
    with open(args.candidates, encoding="utf-8") as fh:
        data = json.load(fh)
    with open(args.shot_list, encoding="utf-8") as fh:
        raw = json.load(fh)
    try:
        ids = parse_shot_list(raw)
    except ValueError as exc:
        print(f"FAIL: {exc}")
        print("candidate_check: FAIL (1 fail, 0 warn)")
        return 1
    fails, warns = check(data, ids)
    for line in warns + fails:
        print(line)
    print(f"candidate_check: {'FAIL' if fails else 'PASS'} "
          f"({len(fails)} fail, {len(warns)} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
