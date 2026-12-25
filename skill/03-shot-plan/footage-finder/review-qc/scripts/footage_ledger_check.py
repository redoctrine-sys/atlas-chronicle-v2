#!/usr/bin/env python3
"""Licence judge for visual entries in credits-manifest/1 (review-qc).

Real schema (story-and-shots, shared with 05/06): top-level
{"aset": [...]}, entry id/jenis/nama/sumber/lisensi/lisensi_url/
atribusi/dipakai_di/status, file+sha256 in catatan as
file=<relative/path> sha256=<64hex> [TEST pending Skipper schema
decision, same convention as 05]. This judge rules only visual kinds
(still, clip); audio/other entries are skipped for the 05 judge, so
one combined manifest can pass both. jenis "clip" is [TEST pending
Skipper] in the shared schema.

Fail-closed: status must be exactly "jelas"; licence forms matched in
full after normalisation (long CC forms accepted, NC/ND/GFDL/SA-2.0/
unknown FAIL, SA 3.0/4.0 and "no known restrictions" WARN pending
Skipper); lisensi_url must match the licence claimed (CC BY/CC0 ->
matching creativecommons.org page, stock -> source domain); sumber
domain must be on the visual allowlist (YouTube/Getty/press FAIL);
tanggal_baca_lisensi must be an ISO date; file may not escape
--assets-dir, sha256 must match disk, orphans both ways; panel
entries need event_id, one image per event and one event per image,
no crop exception; display budget dipakai_di <= 2 or written
exception (non-panel only). Exit 0 = PASS (warns allowed), 1 = FAIL.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import sys
from urllib.parse import urlparse

VISUAL = {"still", "clip"}
DOMAINS = {"commons.wikimedia.org", "archive.org", "images.nasa.gov",
           "nasa.gov", "loc.gov", "dvidshub.net", "metmuseum.org",
           "si.edu", "rijksmuseum.nl", "pexels.com", "pixabay.com",
           "mixkit.co", "coverr.co"}
STOCK = {"pixabay": "pixabay.com", "pexels": "pexels.com",
         "mixkit": "mixkit.co", "coverr": "coverr.co"}
SHA_RE = re.compile(r"^[0-9a-f]{64}$")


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
    t = re.sub(r"^cc[ -]by[ -]sa[ -]([34]\.0)([ -]de)?$", r"cc-by-sa-\1", t)
    t = re.sub(r"^cc[ -]by[ -]([34]\.0)$", r"cc-by-\1", t)
    t = re.sub(r"^cc0[ -]1\.0$", "cc0", t)
    return t


ACCEPTED = {"cc0", "pd", "public domain", "pd-us-gov", "nasa-media",
            "cc-by-3.0", "cc-by-4.0", "pixabay", "pexels", "mixkit",
            "coverr", "buatan-sendiri", "own work"}
WARN_PENDING = {"cc-by-sa-3.0", "cc-by-sa-4.0", "no known restrictions"}


def host_of(url):
    try:
        return (urlparse(url).hostname or "").lower()
    except Exception:
        return ""


def domain_ok(host):
    return any(host == d or host.endswith("." + d) for d in DOMAINS)


def parse_catatan(e):
    cat = e.get("catatan") or ""
    file_m = re.search(r"file=([^\s]+)", cat)
    sha_m = re.search(r"sha256=([0-9a-fA-F]{64})", cat)
    return (e.get("file") or (file_m.group(1) if file_m else ""),
            (e.get("sha256") or (sha_m.group(1) if sha_m else "")).lower())


def check(entries, assets_dir, allowlist=None):
    fails, warns = [], []
    if not isinstance(entries, list) or not entries:
        return ["FAIL: manifest aset list missing or empty"], warns
    visual = [e for e in entries if (e.get("jenis") or "").lower() in VISUAL]
    if not visual:
        warns.append("WARN: no visual (still/clip) entries in manifest")
    seen_ids, seen_events, seen_sha, referenced = set(), {}, {}, set()
    for e in visual:
        eid = e.get("id") or "?"
        if eid in seen_ids:
            fails.append(f"FAIL {eid}: duplicate entry id")
        seen_ids.add(eid)
        if (e.get("status") or "") != "jelas":
            fails.append(f"FAIL {eid}: status {e.get('status')!r} is not exactly 'jelas'")
        lic = norm_licence(e.get("lisensi"))
        if not lic:
            fails.append(f"FAIL {eid}: lisensi missing (unstated = rejected)")
        elif lic in ACCEPTED:
            pass
        elif lic in WARN_PENDING:
            warns.append(f"WARN {eid}: licence {e.get('lisensi')!r} pending Skipper")
        else:
            fails.append(f"FAIL {eid}: licence {e.get('lisensi')!r} outside accepted (fail-closed)")
        if allowlist is not None and lic and lic not in allowlist:
            fails.append(f"FAIL {eid}: licence {lic!r} outside project allowlist input")
        if lic.startswith("cc-by") and not (e.get("atribusi") or "").strip():
            fails.append(f"FAIL {eid}: CC BY/SA without atribusi")
        own = lic in ("buatan-sendiri", "own work") or e.get("sumber_kelas") == "ai"
        sumber, lic_url = e.get("sumber") or "", e.get("lisensi_url") or ""
        if not own:
            if not sumber.startswith("https://") or not domain_ok(host_of(sumber)):
                fails.append(f"FAIL {eid}: sumber {sumber!r} not on visual source allowlist")
            if not lic_url.startswith("https://"):
                fails.append(f"FAIL {eid}: lisensi_url missing or not https")
            else:
                lh = host_of(lic_url)
                if lic.startswith("cc-by-") or lic.startswith("cc-by-sa-"):
                    ver = lic.rsplit("-", 1)[-1]
                    kind = "by-sa" if "by-sa" in lic else "by"
                    if lh != "creativecommons.org" or f"/licenses/{kind}/{ver}/" not in lic_url:
                        fails.append(f"FAIL {eid}: lisensi_url does not match {lic}")
                elif lic == "cc0":
                    if lh != "creativecommons.org" or "/publicdomain/zero/1.0/" not in lic_url:
                        fails.append(f"FAIL {eid}: lisensi_url does not match cc0")
                elif lic in STOCK:
                    if not (lh == STOCK[lic] or lh.endswith("." + STOCK[lic])):
                        fails.append(f"FAIL {eid}: lisensi_url not on {STOCK[lic]}")
                if re.search(r"/licenses/by-(nc|nd)", lic_url):
                    fails.append(f"FAIL {eid}: lisensi_url is NC/ND")
            tanggal = e.get("tanggal_baca_lisensi") or ""
            try:
                datetime.date.fromisoformat(tanggal)
            except ValueError:
                fails.append(f"FAIL {eid}: tanggal_baca_lisensi {tanggal!r} not ISO date")
        berkas, sha = parse_catatan(e)
        if not SHA_RE.match(sha):
            fails.append(f"FAIL {eid}: sha256 missing or malformed in catatan")
        elif sha in seen_sha:
            fails.append(f"FAIL {eid}: duplicate sha256 with {seen_sha[sha]} (DUP)")
        else:
            seen_sha[sha] = eid
        if assets_dir:
            if not berkas or os.path.isabs(berkas) or ".." in berkas.split("/"):
                fails.append(f"FAIL {eid}: file {berkas!r} escapes assets dir")
            else:
                referenced.add(os.path.normpath(berkas))
                path = os.path.join(assets_dir, berkas)
                if not os.path.isfile(path):
                    fails.append(f"FAIL {eid}: file {berkas!r} not found under assets dir")
                elif SHA_RE.match(sha):
                    if hashlib.sha256(open(path, "rb").read()).hexdigest() != sha:
                        fails.append(f"FAIL {eid}: sha256 does not match file on disk")
                sidecar = path + ".lisensi.json"
                if not os.path.isfile(sidecar):
                    warns.append(f"WARN {eid}: licence sidecar missing")
        dipakai = e.get("dipakai_di") or []
        panel = bool(e.get("panel")) or bool(e.get("event_id"))
        if panel:
            event = e.get("event_id")
            if not event:
                fails.append(f"FAIL {eid}: panel entry without event_id")
            elif event in seen_events:
                fails.append(f"FAIL {eid}: panel event {event} already served by {seen_events[event]}")
            else:
                seen_events[event] = eid
            if len(dipakai) > 1:
                fails.append(f"FAIL {eid}: panel image in {len(dipakai)} shots (one image per event, no crop exception)")
        elif len(dipakai) > 2 and not (e.get("crop_detail") and e.get("klaim_berbeda")):
            fails.append(f"FAIL {eid}: appears in {len(dipakai)} shots without written exception (ULG)")
        if e.get("sumber_kelas") == "ai":
            ai = e.get("ai") or {}
            if not ai.get("ai_generated"):
                fails.append(f"FAIL {eid}: ai entry without ai_generated flag")
            if (ai.get("label_layar") or "").strip().lower() != "ai generated":
                fails.append(f"FAIL {eid}: ai entry without 'AI generated' label_layar")
    if assets_dir and os.path.isdir(assets_dir):
        for dirpath, _dirs, files in os.walk(assets_dir):
            for name in files:
                rel = os.path.normpath(os.path.relpath(os.path.join(dirpath, name), assets_dir))
                if rel not in referenced and not name.endswith(".lisensi.json"):
                    fails.append(f"FAIL orphan file in package: {rel}")
    return fails, warns


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest")
    ap.add_argument("--assets-dir", required=True)
    ap.add_argument("--allowlist", help="JSON list of accepted normalised licence strings")
    args = ap.parse_args(argv[1:])
    with open(args.manifest, encoding="utf-8") as fh:
        data = json.load(fh)
    entries = data.get("aset") if isinstance(data, dict) else data
    allowlist = None
    if args.allowlist:
        with open(args.allowlist, encoding="utf-8") as fh:
            allowlist = {norm_licence(x) for x in json.load(fh)}
    fails, warns = check(entries, args.assets_dir, allowlist)
    for line in warns + fails:
        print(line)
    print(f"footage_ledger_check: {'FAIL' if fails else 'PASS'} "
          f"({len(fails)} fail, {len(warns)} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
