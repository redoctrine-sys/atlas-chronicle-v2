#!/usr/bin/env python3
"""Licence judge for visual-asset credit-manifest entries (review-qc).

Fail-closed: only exact accepted licence strings clear. NC/ND/GFDL/
unknown/unstated FAIL. CC BY-SA and 'no known restrictions' are WARN
pending Skipper. Attribution required for CC BY. sha256 must match
the file under --assets-dir. Display budget: tampil_di <= 2 unless a
written exception; Atlas panel event_id must be unique. AI entries
need the label. status belum-jelas FAILs.
Exit 0 = PASS (warns allowed), 1 = FAIL.
"""
import argparse
import hashlib
import json
import os
import re
import sys

ACCEPTED = {
    "cc0", "pd", "public domain", "pd-us-gov", "nasa-media",
    "cc-by-3.0", "cc-by-4.0", "cc by 3.0", "cc by 4.0",
    "pixabay", "pexels", "mixkit", "coverr",
    "buatan-sendiri", "own work",
}
WARN_PENDING = {
    "cc-by-sa-3.0", "cc-by-sa-4.0", "cc by-sa 3.0", "cc by-sa 4.0",
    "cc-by-sa-3.0-de", "no known restrictions",
}
NEEDS_ATTRIBUTION = ("cc-by", "cc by")
SHA_RE = re.compile(r"^[0-9a-f]{64}$")


def norm(s):
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def check(entries, assets_dir):
    fails, warns = [], []
    if not isinstance(entries, list) or not entries:
        return ["FAIL: manifest entries missing or empty"], warns
    seen_ids, seen_events, seen_sha = set(), {}, {}
    for e in entries:
        eid = e.get("id") or "?"
        if eid in seen_ids:
            fails.append(f"FAIL {eid}: duplicate entry id")
        seen_ids.add(eid)
        if norm(e.get("status")) == "belum-jelas":
            fails.append(f"FAIL {eid}: status belum-jelas holds final")
        lic_raw = e.get("lisensi") or ""
        lic = norm(lic_raw)
        if not lic:
            fails.append(f"FAIL {eid}: lisensi missing (unstated = rejected)")
        elif lic in ACCEPTED:
            pass
        elif lic in WARN_PENDING:
            warns.append(f"WARN {eid}: licence {lic_raw!r} pending Skipper decision")
        else:
            fails.append(f"FAIL {eid}: licence {lic_raw!r} outside accepted list (fail-closed)")
        if lic.startswith(NEEDS_ATTRIBUTION) and not (e.get("atribusi_teks") or "").strip():
            fails.append(f"FAIL {eid}: CC BY without atribusi_teks")
        for key in ("sumber_url", "halaman_lisensi_url", "tanggal_baca_lisensi"):
            if e.get("sumber_kelas") not in ("buatan_sendiri", "ai") and not (e.get(key) or "").strip():
                fails.append(f"FAIL {eid}: {key} missing (file-page verification record)")
        sha = (e.get("sha256") or "").lower()
        if not SHA_RE.match(sha):
            fails.append(f"FAIL {eid}: sha256 missing or malformed")
        elif sha in seen_sha:
            fails.append(f"FAIL {eid}: duplicate sha256 with {seen_sha[sha]} (DUP)")
        else:
            seen_sha[sha] = eid
        berkas = e.get("berkas") or ""
        if assets_dir:
            path = os.path.join(assets_dir, berkas)
            if not berkas or not os.path.isfile(path):
                fails.append(f"FAIL {eid}: file {berkas!r} not found under assets dir")
            elif SHA_RE.match(sha):
                digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
                if digest != sha:
                    fails.append(f"FAIL {eid}: sha256 does not match file on disk")
        tampil = e.get("tampil_di") or []
        if len(tampil) > 2 and not (e.get("crop_detail") and e.get("klaim_berbeda")):
            fails.append(f"FAIL {eid}: appears in {len(tampil)} shots without written exception (ULG)")
        event = e.get("event_id")
        if event:
            if event in seen_events:
                fails.append(f"FAIL {eid}: panel event {event} already served by {seen_events[event]} (one image per event)")
            seen_events[event] = eid
        if e.get("sumber_kelas") == "ai":
            ai = e.get("ai") or {}
            if not ai.get("ai_generated"):
                fails.append(f"FAIL {eid}: ai entry without ai_generated flag")
            if norm(ai.get("label_layar")) != "ai generated":
                fails.append(f"FAIL {eid}: ai entry without 'AI generated' label_layar")
    return fails, warns


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest")
    ap.add_argument("--assets-dir", required=True)
    args = ap.parse_args(argv[1:])
    with open(args.manifest, encoding="utf-8") as fh:
        data = json.load(fh)
    entries = data.get("aset") or data.get("entries") or data
    fails, warns = check(entries, args.assets_dir)
    for line in warns + fails:
        print(line)
    print(f"footage_ledger_check: {'FAIL' if fails else 'PASS'} "
          f"({len(fails)} fail, {len(warns)} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
