#!/usr/bin/env python3
"""Licence judge for visual entries in credits-manifest/1 (review-qc).

Shared schema (read by 06 audio and 07 assembly in this repo; the
story-and-shots home is not migrated yet, so no v1 pointer is cited
as its source): top-level {"aset": [...]}, entry id/jenis/nama/
sumber/lisensi/lisensi_url/atribusi/dipakai_di/status, file+sha256
in catatan as file=<relative/path> sha256=<64hex> [TEST pending
Skipper schema decision, same convention as 05]. jenis "clip" is
[TEST pending Skipper]. A backup is peran="cadangan" with
dipakai_di=[] (packaged, licence-proved, not used; a panel backup
shares the selected entry's event_id, at most one backup per event).

Fail-closed: --allowlist (project licence allowlist) is required and
must be a non-empty JSON list; unknown jenis FAILs, and a visual file
filed under a non-visual jenis FAILs instead of hiding; no visual
entries FAILs. Status exactly "jelas". Licence forms matched in full
(CC0 needs its 1.0 version; NC/ND/GFDL/SA-2.0/unknown FAIL; SA
3.0/4.0 and "no known restrictions" WARN [TEST pending Skipper]).
Evidence per licence class: CC BY/SA/CC0 -> matching
creativecommons.org page (www. counts); PD -> public-domain mark
page or a rights page on the source domain; PD-US-Gov / NASA-Media
-> source and licence page on a matching government/Commons/NASA
domain; stock -> source and licence page on the stock domain;
"own work" exempts nothing -- sumber_kelas must declare "ai"
(AI-generated label + tool/date/prompt required) or "sendiri"
(creator atribusi + recorded date + own/allowlisted source; an
external URL such as YouTube FAILs). tanggal_baca_lisensi required,
ISO, not in the future. Licence sidecar <file>.lisensi.json required
[LOCKED] and its licence/origin/licence-page must match the entry.
File may not escape --assets-dir (symlinks included), sha256 must
match disk, visual orphans FAIL (audio files are the 06 judge's, so
one combined manifest in one folder can pass both CLIs). Panel: one
selected image per event, one shot per panel image, no crop
exception. Non-panel display budget dipakai_di <= 2 or written
exception; any reuse WARNs [TEST pending Skipper: footage budget vs
07 assembly duplicate-across-lines ban]. Exit 0 = PASS, 1 = FAIL.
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
AUDIO = {"music", "musik", "bed", "sfx", "ambience"}
OTHER = {"data peta", "dem/elevasi", "font", "aset lain"}
KNOWN_JENIS = VISUAL | AUDIO | OTHER
VISUAL_EXT = (".jpg", ".jpeg", ".png", ".webp", ".gif", ".tif", ".tiff",
              ".bmp", ".avif", ".mp4", ".webm", ".mov", ".mkv", ".m4v")
AUDIO_EXT = (".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac",
             ".aif", ".aiff", ".opus")
DOMAINS = {"commons.wikimedia.org", "archive.org", "images.nasa.gov",
           "nasa.gov", "loc.gov", "dvidshub.net", "metmuseum.org",
           "si.edu", "rijksmuseum.nl", "pexels.com", "pixabay.com",
           "mixkit.co", "coverr.co"}
STOCK = {"pixabay": "pixabay.com", "pexels": "pexels.com",
         "mixkit": "mixkit.co", "coverr": "coverr.co"}
OWN_MARKERS = {"sendiri", "own", "own work", "buatan-sendiri", "ai-generated"}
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
    t = t.replace("stock video free license", "mixkit")
    t = t.replace("coverr license", "coverr").replace("coverr licence", "coverr")
    t = re.sub(r"^cc[ -]by[ -]sa[ -]([34]\.0)([ -]de)?$", r"cc-by-sa-\1", t)
    t = re.sub(r"^cc[ -]by[ -]([34]\.0)$", r"cc-by-\1", t)
    t = re.sub(r"^cc0[ -]1\.0$", "cc0-1.0", t)
    return t


ACCEPTED = {"cc0-1.0", "pd", "public domain", "pd-us-gov", "nasa-media",
            "cc-by-3.0", "cc-by-4.0", "pixabay", "pexels", "mixkit",
            "coverr", "buatan-sendiri", "own work"}
WARN_PENDING = {"cc-by-sa-3.0", "cc-by-sa-4.0", "no known restrictions"}


def host_of(url):
    try:
        return (urlparse(url).hostname or "").lower()
    except Exception:
        return ""


def on_domain(host, domain):
    return host == domain or host.endswith("." + domain)


def domain_ok(host):
    return any(on_domain(host, d) for d in DOMAINS)


def parse_catatan(e):
    cat = e.get("catatan") or ""
    file_m = re.search(r"file=([^\s]+)", cat)
    sha_m = re.search(r"sha256=([0-9a-fA-F]{64})", cat)
    return (e.get("file") or (file_m.group(1) if file_m else ""),
            (e.get("sha256") or (sha_m.group(1) if sha_m else "")).lower())


def iso_date_ok(s):
    try:
        d = datetime.date.fromisoformat(s or "")
    except ValueError:
        return False
    return d <= datetime.date.today()


def check(entries, assets_dir, allowlist=None):
    fails, warns = [], []
    if allowlist is None:
        fails.append("FAIL: project licence allowlist required "
                     "(--allowlist); licence judgement without it is "
                     "not the gate")
        allowlist = set()
    elif not allowlist:
        fails.append("FAIL: project licence allowlist is empty")
    if not assets_dir or not os.path.isdir(assets_dir):
        fails.append(f"FAIL: assets-dir {assets_dir!r} is not a directory")
    if not isinstance(entries, list) or not entries:
        return fails + ["FAIL: manifest aset list missing or empty"], warns
    visual = []
    for e in entries:
        if not isinstance(e, dict):
            fails.append(f"FAIL: manifest entry is not an object: {e!r}")
            continue
        jenis = (e.get("jenis") or "").strip().lower()
        eid = e.get("id") or "?"
        if jenis not in KNOWN_JENIS:
            fails.append(f"FAIL {eid}: unknown jenis {e.get('jenis')!r} "
                         "(fail-closed; a visual asset must not hide "
                         "under an unlisted kind)")
            continue
        berkas, _sha = parse_catatan(e)
        ext = os.path.splitext(berkas)[1].lower()
        if jenis in VISUAL:
            visual.append(e)
            if ext in AUDIO_EXT:
                fails.append(f"FAIL {eid}: audio file {berkas!r} filed "
                             f"as visual jenis {jenis!r}")
        elif ext in VISUAL_EXT or e.get("panel") or e.get("event_id"):
            fails.append(f"FAIL {eid}: visual asset filed as "
                         f"{jenis!r}; use still/clip so the licence "
                         "judge sees it")
    if not visual:
        fails.append("FAIL: no visual (still/clip) entries in manifest; "
                     "the footage gate proves nothing on an empty set")
    seen_ids, seen_events, seen_backups = set(), {}, {}
    seen_sha, referenced = {}, set()
    for e in visual:
        eid = e.get("id") or "?"
        if eid in seen_ids:
            fails.append(f"FAIL {eid}: duplicate entry id")
        seen_ids.add(eid)
        if (e.get("jenis") or "").strip().lower() == "clip":
            warns.append(f"WARN {eid}: jenis 'clip' [TEST pending Skipper]")
        if (e.get("status") or "") != "jelas":
            fails.append(f"FAIL {eid}: status {e.get('status')!r} is not exactly 'jelas'")
        lic = norm_licence(e.get("lisensi"))
        if not lic:
            fails.append(f"FAIL {eid}: lisensi missing (unstated = rejected)")
        elif lic in ACCEPTED:
            pass
        elif lic in WARN_PENDING:
            warns.append(f"WARN {eid}: licence {e.get('lisensi')!r} "
                         "[TEST pending Skipper]")
        else:
            fails.append(f"FAIL {eid}: licence {e.get('lisensi')!r} outside "
                         "accepted (fail-closed; CC0 needs its version)")
        if allowlist and lic and lic not in allowlist:
            fails.append(f"FAIL {eid}: licence {lic!r} outside project allowlist input")
        if lic.startswith("cc-by") and not (e.get("atribusi") or "").strip():
            fails.append(f"FAIL {eid}: CC BY/SA without atribusi")
        sumber = (e.get("sumber") or "").strip()
        lic_url = (e.get("lisensi_url") or "").strip()
        sh, lh = host_of(sumber), host_of(lic_url)
        kelas = (e.get("sumber_kelas") or "").strip().lower()
        own_lic = lic in ("buatan-sendiri", "own work")
        if kelas == "ai" and not own_lic:
            fails.append(f"FAIL {eid}: sumber_kelas ai with third-party "
                         f"licence {e.get('lisensi')!r}")
        if own_lic and kelas not in ("ai", "sendiri", "own", "buatan-sendiri"):
            fails.append(f"FAIL {eid}: 'own work' must declare sumber_kelas "
                         "ai or sendiri; it exempts no evidence")
        if own_lic or kelas == "ai":
            if sumber.lower() in OWN_MARKERS:
                pass
            elif sumber.startswith("https://") and domain_ok(sh):
                pass
            else:
                fails.append(f"FAIL {eid}: own/AI sumber {sumber!r} is not "
                             "an own-work marker or allowlisted page "
                             "(external source needs its real licence)")
            if kelas in ("sendiri", "own", "buatan-sendiri") \
                    and not (e.get("atribusi") or "").strip():
                fails.append(f"FAIL {eid}: own work without creator atribusi")
            if lic_url and not (lic_url.startswith("https://")
                                and (domain_ok(lh)
                                     or on_domain(lh, "creativecommons.org"))):
                fails.append(f"FAIL {eid}: lisensi_url {lic_url!r} not on an "
                             "allowlisted/CC domain")
        else:
            if not sumber.startswith("https://") or not domain_ok(sh):
                fails.append(f"FAIL {eid}: sumber {sumber!r} not on visual source allowlist")
            if not lic_url.startswith("https://") or not lh:
                fails.append(f"FAIL {eid}: lisensi_url missing or not https")
            else:
                path = urlparse(lic_url).path
                cc_host = lh in ("creativecommons.org",
                                 "www.creativecommons.org")
                if lic.startswith("cc-by-") or lic.startswith("cc-by-sa-"):
                    ver = lic.rsplit("-", 1)[-1]
                    kind = "by-sa" if "by-sa" in lic else "by"
                    if not cc_host or f"/licenses/{kind}/{ver}/" not in path:
                        fails.append(f"FAIL {eid}: lisensi_url does not match {lic}")
                elif lic == "cc0-1.0":
                    if not cc_host or "/publicdomain/zero/1.0/" not in path:
                        fails.append(f"FAIL {eid}: lisensi_url does not match cc0-1.0")
                elif lic in ("pd", "public domain"):
                    if not ((cc_host and "/publicdomain/mark/1.0/" in path)
                            or (sh and on_domain(lh, sh))
                            or (lh and sh and on_domain(sh, lh))):
                        fails.append(f"FAIL {eid}: PD lisensi_url is neither "
                                     "the public-domain mark page nor a "
                                     "rights page on the source domain")
                elif lic == "pd-us-gov":
                    gov = ("commons.wikimedia.org", "loc.gov",
                           "dvidshub.net", "nasa.gov", "archive.org")
                    if not any(on_domain(sh, d) for d in gov):
                        fails.append(f"FAIL {eid}: PD-US-Gov sumber {sumber!r} "
                                     "not on a US-gov/Commons domain")
                    if not (any(on_domain(lh, d) for d in gov)
                            or lh.endswith(".gov")):
                        fails.append(f"FAIL {eid}: PD-US-Gov lisensi_url not "
                                     "on a US-gov/Commons domain")
                elif lic == "nasa-media":
                    nasa = ("nasa.gov", "images.nasa.gov",
                            "commons.wikimedia.org")
                    if not any(on_domain(sh, d) for d in nasa):
                        fails.append(f"FAIL {eid}: NASA-Media sumber "
                                     f"{sumber!r} not NASA/Commons")
                    if not any(on_domain(lh, d) for d in nasa):
                        fails.append(f"FAIL {eid}: NASA-Media lisensi_url "
                                     "not NASA/Commons")
                elif lic in STOCK:
                    if not on_domain(sh, STOCK[lic]):
                        fails.append(f"FAIL {eid}: {lic} sumber not on {STOCK[lic]}")
                    if not on_domain(lh, STOCK[lic]):
                        fails.append(f"FAIL {eid}: lisensi_url not on {STOCK[lic]}")
                elif lic == "no known restrictions":
                    if not (on_domain(lh, "loc.gov") or (sh and on_domain(lh, sh))):
                        fails.append(f"FAIL {eid}: 'no known restrictions' "
                                     "lisensi_url not on loc.gov/source domain")
                if re.search(r"/licenses/by-(nc|nd)", lic_url):
                    fails.append(f"FAIL {eid}: lisensi_url is NC/ND")
        tanggal = e.get("tanggal_baca_lisensi") or ""
        if not iso_date_ok(tanggal):
            fails.append(f"FAIL {eid}: tanggal_baca_lisensi {tanggal!r} "
                         "missing, not ISO, or in the future")
        berkas, sha = parse_catatan(e)
        if not SHA_RE.match(sha):
            fails.append(f"FAIL {eid}: sha256 missing or malformed in catatan")
        elif sha in seen_sha:
            fails.append(f"FAIL {eid}: duplicate sha256 with {seen_sha[sha]} (DUP)")
        else:
            seen_sha[sha] = eid
        if assets_dir and os.path.isdir(assets_dir):
            if not berkas or os.path.isabs(berkas) or ".." in berkas.split("/"):
                fails.append(f"FAIL {eid}: file {berkas!r} escapes assets dir")
            else:
                rel = os.path.normpath(berkas)
                if rel in referenced:
                    fails.append(f"FAIL {eid}: file {berkas!r} claimed by "
                                 "two entries")
                referenced.add(rel)
                path = os.path.join(assets_dir, berkas)
                if not os.path.isfile(path):
                    fails.append(f"FAIL {eid}: file {berkas!r} not found under assets dir")
                else:
                    root = os.path.realpath(assets_dir)
                    if os.path.commonpath([root, os.path.realpath(path)]) != root:
                        fails.append(f"FAIL {eid}: file {berkas!r} resolves "
                                     "outside assets dir (symlink escape)")
                    elif SHA_RE.match(sha) and hashlib.sha256(
                            open(path, "rb").read()).hexdigest() != sha:
                        fails.append(f"FAIL {eid}: sha256 does not match file on disk")
                    sidecar = path + ".lisensi.json"
                    if not os.path.isfile(sidecar):
                        fails.append(f"FAIL {eid}: licence sidecar missing "
                                     "[LOCKED: sidecar per file]")
                    else:
                        try:
                            sc = json.load(open(sidecar, encoding="utf-8"))
                        except Exception:
                            sc = None
                        if not isinstance(sc, dict):
                            fails.append(f"FAIL {eid}: licence sidecar is "
                                         "not a JSON object")
                        else:
                            sc_lic = norm_licence(sc.get("licence")
                                                  or sc.get("lisensi"))
                            sc_origin = (sc.get("origin_url")
                                         or sc.get("sumber")
                                         or sc.get("source_url") or "")
                            sc_page = (sc.get("licence_page")
                                       or sc.get("lisensi_url") or "")
                            if sc_lic != lic:
                                fails.append(f"FAIL {eid}: sidecar licence "
                                             f"{sc_lic!r} != entry {lic!r}")
                            if sc_origin != sumber:
                                fails.append(f"FAIL {eid}: sidecar origin "
                                             f"{sc_origin!r} != sumber")
                            if lic_url and sc_page != lic_url:
                                fails.append(f"FAIL {eid}: sidecar licence "
                                             "page != lisensi_url")
        dipakai = e.get("dipakai_di")
        if dipakai is None:
            dipakai = []
        if not isinstance(dipakai, list) \
                or any(not isinstance(x, str) or not x.strip() for x in dipakai):
            fails.append(f"FAIL {eid}: dipakai_di must be a list of shot IDs")
            dipakai = []
        backup = (e.get("peran") or "").strip().lower() == "cadangan" \
            or e.get("backup") is True
        if backup and dipakai:
            fails.append(f"FAIL {eid}: backup (peran cadangan) with "
                         "dipakai_di non-empty; a used asset is selected, "
                         "not backup")
        if not backup and not dipakai:
            fails.append(f"FAIL {eid}: packaged visual asset used nowhere "
                         "and not declared peran cadangan")
        panel = bool(e.get("panel")) or bool(e.get("event_id"))
        if panel:
            event = e.get("event_id")
            if not event:
                fails.append(f"FAIL {eid}: panel entry without event_id")
            elif backup:
                if event in seen_backups:
                    fails.append(f"FAIL {eid}: second panel backup for "
                                 f"event {event} ({seen_backups[event]})")
                else:
                    seen_backups[event] = eid
            elif event in seen_events:
                fails.append(f"FAIL {eid}: panel event {event} already served by {seen_events[event]}")
            else:
                seen_events[event] = eid
            if len(dipakai) > 1:
                fails.append(f"FAIL {eid}: panel image in {len(dipakai)} shots (one image per event, no crop exception)")
        elif len(dipakai) > 2 and not (e.get("crop_detail") and e.get("klaim_berbeda")):
            fails.append(f"FAIL {eid}: appears in {len(dipakai)} shots without written exception (ULG)")
        if len(dipakai) >= 2:
            warns.append(f"WARN {eid}: image reuse across {len(dipakai)} "
                         "shots [TEST pending Skipper: footage display "
                         "budget vs 07 duplicate-across-lines ban]")
        if kelas == "ai":
            ai = e.get("ai") or {}
            if not ai.get("ai_generated"):
                fails.append(f"FAIL {eid}: ai entry without ai_generated flag")
            if (ai.get("label_layar") or "").strip().lower() != "ai generated":
                fails.append(f"FAIL {eid}: ai entry without 'AI generated' label_layar")
            for field in ("tool", "prompt_ref"):
                if not str(ai.get(field) or "").strip():
                    fails.append(f"FAIL {eid}: ai entry without ai.{field}")
            if not iso_date_ok(ai.get("tanggal") or ""):
                fails.append(f"FAIL {eid}: ai entry without ISO ai.tanggal")
    for event, bid in seen_backups.items():
        if event not in seen_events:
            fails.append(f"FAIL {bid}: panel backup for event {event} "
                         "with no selected panel image")
    if assets_dir and os.path.isdir(assets_dir):
        root = os.path.realpath(assets_dir)
        for dirpath, _dirs, files in os.walk(assets_dir):
            for name in files:
                rel = os.path.normpath(os.path.relpath(
                    os.path.join(dirpath, name), assets_dir))
                if name.endswith(".lisensi.json"):
                    if rel[:-len(".lisensi.json")] not in referenced:
                        fails.append(f"FAIL orphan licence sidecar: {rel}")
                elif os.path.splitext(name)[1].lower() in VISUAL_EXT \
                        and rel not in referenced:
                    fails.append(f"FAIL orphan file in package: {rel}")
                full = os.path.join(dirpath, name)
                if os.path.islink(full) and os.path.commonpath(
                        [root, os.path.realpath(full)]) != root:
                    fails.append(f"FAIL symlink escapes assets dir: {rel}")
    return fails, warns


def parse_allowlist(raw):
    if not isinstance(raw, list) or not raw \
            or any(not isinstance(x, str) or not x.strip() for x in raw):
        raise ValueError("allowlist must be a non-empty JSON list of "
                         "licence strings")
    return {norm_licence(x) for x in raw}


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest")
    ap.add_argument("--assets-dir", required=True)
    ap.add_argument("--allowlist", required=True,
                    help="JSON list of accepted licence strings "
                         "(required project input)")
    args = ap.parse_args(argv[1:])
    with open(args.manifest, encoding="utf-8") as fh:
        data = json.load(fh)
    entries = data.get("aset") if isinstance(data, dict) else data
    with open(args.allowlist, encoding="utf-8") as fh:
        raw_allow = json.load(fh)
    try:
        allowlist = parse_allowlist(raw_allow)
    except ValueError as exc:
        print(f"FAIL: {exc}")
        print("footage_ledger_check: FAIL (1 fail, 0 warn)")
        return 1
    fails, warns = check(entries, args.assets_dir, allowlist)
    for line in warns + fails:
        print(line)
    print(f"footage_ledger_check: {'FAIL' if fails else 'PASS'} "
          f"({len(fails)} fail, {len(warns)} warn)")
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
