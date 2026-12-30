#!/usr/bin/env python3
"""Check music/SFX credit-manifest entries against creator/audio-rules.md.

This is the single licence judge for Atlas audio (06-audio). Assembly
(06) delegates licence judgement here; it must not re-implement a
looser catalog check of its own.

Reads the real credits-manifest/1 schema (story-and-shots): top-level
{"aset": [...]}, each entry jenis/nama/sumber/lisensi/lisensi_url/
atribusi/status, with sha256 (and file, until the schema decision
lands [TEST pending Skipper]) in catatan as `sha256=<64hex>` /
`file=<relative/path>`. The English alias shape ({"entries": [...]},
kind/source/licence/url/file/sha256) is also accepted so old fixtures
keep working; it is not a second schema.

Audio kinds: music, musik, bed, sfx, ambience. Known non-audio kinds:
data peta, dem/elevasi, font, still, aset lain -- but an audio asset
filed under a non-audio kind FAILs, as does any unknown kind.
--assets-dir is required: sha256 is verified against the named file and
orphans are checked both ways, recursively, by relative path. A `file`
that is absolute or escapes --assets-dir FAILs; duplicate entry ids and
duplicate files FAIL.

Allowlist: a source is its real domain (mixkit.co, uppbeat.io,
pixabay.com, incompetech.com, bensound.com, zapsplat.com,
freesound.org; subdomains of those count) or the bare source name
("Mixkit SFX"). A substring never counts, and a look-alike domain
(mixkit.com, uppbeat.com, not-pixabay.example) is UNVERIFIED.

Licence forms are fail-closed per source and matched in full: no
wildcard tail, so "Pixabay Content License GPL-3.0", "Uppbeat NC" or
"Bensound NoDerivs" FAIL exactly like a bare NC licence. The catalog's
own licence texts are accepted verbatim ("Creative Commons: By
Attribution 4.0" normalises to CC-BY-4.0 with a READ line; "Mixkit
Sound Effects Free License (tanpa atribusi)" is a Mixkit form).
`lisensi_url` must match the licence: CC BY/CC0 point at the matching
creativecommons.org licence page (same version), every other accepted
licence points at a page on the source's own domain. A CC0 claim with
a /licenses/by/ URL, or any licence with a non-URL lisensi_url, FAILs.

Phase B placement: pass BOTH --description and --credit-card (text
files) to verify exact attribution placement (one alone FAILs);
without them placement is READ, not checked. NOT MEASURED is never
reported as PASS. Exit 1 on any FAIL.
"""
import argparse, hashlib, json, pathlib, re, sys
from urllib.parse import urlparse

AUDIO = {"music", "musik", "bed", "sfx", "ambience"}
OTHER = {"data peta", "dem/elevasi", "font", "still", "clip", "aset lain"}
# Verified allowlist with each source's real domain (Sonnet2 P1-1,
# 2026-12-25: mixkit.co and uppbeat.io were rejected by a .com/.org-only
# pattern, which pushed users to delete the source URL).
DOMAINS = {"pixabay": "pixabay.com", "mixkit": "mixkit.co",
           "incompetech": "incompetech.com", "uppbeat": "uppbeat.io",
           "bensound": "bensound.com", "zapsplat": "zapsplat.com",
           "freesound": "freesound.org"}
ALLOWLIST = tuple(DOMAINS)
ATTR_SOURCES = ("incompetech", "uppbeat", "bensound", "zapsplat")
AUDIO_EXT = (".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac",
             ".aif", ".aiff", ".opus")
EMPTY = {"", "none", "-", "null", "n/a"}
# Fail-closed accepted licence forms per allowlisted source, matched in
# full (Sonnet P0 2026-12-25; Sonnet2 P1-2/P1-4: catalog texts accepted,
# wildcard tails removed). The only permitted tail is a bounded
# attribution qualifier; anything else -- GPL, NC, NoDerivs, editorial
# use only -- is not an accepted form.
_CC_BY = (r"(?:CC[ -]BY|Creative Commons:?[ -](?:By[ -])?Attribution)"
          r"[ -]([34]\.0)(?: International)?")
_CC0 = r"(?:CC0|Creative Commons Zero)[ -](1\.0)(?: Universal)?"
_NOATTR = r"(?:\s*[,;(]\s*(?:no attribution(?: required)?|tanpa atribusi)\s*\)?)?"
_ATTRREQ = r"(?:\s*[,;(]\s*attribution required\s*\)?)?"
ACCEPTED = {
    "pixabay": r"Pixabay Content License" + _NOATTR,
    "mixkit": r"(?:Mixkit )?(?:Stock Music|Sound Effects) Free License" + _NOATTR,
    "incompetech": _CC_BY,
    "freesound": r"(?:%s|%s)" % (_CC0, _CC_BY),
    "uppbeat": r"Uppbeat(?: free)?(?: plan)? (?:license|licence)" + _ATTRREQ +
               r"|Uppbeat free plan" + _ATTRREQ,
    "bensound": r"Bensound (?:Free )?(?:License|Licence)"
                r"(?: with Attribution)?" + _ATTRREQ,
    "zapsplat": r"Zapsplat (?:Standard )?(?:License|Licence)"
                r"(?:,? Basic tier)?" + _ATTRREQ,
}
# Forbidden components, however spelled, anywhere in the licence text.
FORBIDDEN = [
    (re.compile(r"non[ -]?commercial|\b(?:BY|CC)[ -]NC\b|\bNC\b", re.I), "NC"),
    (re.compile(r"no[ -]?deriv\w*|\b(?:BY|CC)[ -]ND\b|\bND\b", re.I), "ND"),
    (re.compile(r"share[ -]?alike|\b(?:BY|CC)[ -]SA\b|\bSA\b", re.I), "SA"),
    (re.compile(r"\b[AL]?GPL(?:[ -]?\d(?:\.\d)?)?\b", re.I), "GPL"),
    (re.compile(r"editorial use only|all rights reserved|sampling\+", re.I),
     "editorial/reserved"),
]
_BARE_SUFFIX = r"(?:\s+(?:music|sfx|sound effects?|stock music|free))*"


def host_of(text):
    """Hostname if text is a URL or a bare domain/path, else ''."""
    m = re.match(r"https?://([^/\s]+)", text.lower())
    if m:
        return m.group(1).split(":")[0]
    m = re.match(r"((?:[a-z0-9-]+\.)+[a-z]{2,})(?:/\S*)?$", text.lower().strip())
    return m.group(1) if m else ""


def allowlisted(source):
    """Allowlist key from a source: its real domain (or a subdomain of
    it), or the bare name. Substring matches never count."""
    host = host_of(source)
    if host:
        return next((s for s, d in DOMAINS.items()
                     if host == d or host.endswith("." + d)), "")
    name = source.lower().strip()
    return next((s for s in ALLOWLIST
                 if re.fullmatch(s + _BARE_SUFFIX, name)), "")


def pick(e, *keys):
    for k in keys:
        v = e.get(k)
        if v is not None and str(v).strip().lower() not in EMPTY:
            return str(v).strip()
    return ""


def note_field(note, name):
    m = re.search(rf"\b{name}\s*[:=]\s*(\S+)", note)
    return m.group(1).strip(";,") if m else ""


def judge_licence(tag, src, lic, fails, reads):
    """Return (canon, accepted). canon is the SPDX-style id for CC
    licences ('CC-BY-4.0', 'CC0-1.0'), '' otherwise. Appends FAIL/READ.
    One judge: forbidden components, version, accepted form."""
    for pattern, label in FORBIDDEN:
        if pattern.search(lic):
            fails.append(f"{tag}: licence {lic!r} contains {label}; "
                         f"{label} licences never enter a monetised episode")
            return "", False
    if re.fullmatch(r"(?:CC[ -]BY|Creative Commons:?[ -](?:By[ -])?"
                    r"Attribution|CC0|Creative Commons Zero)", lic, re.I):
        fails.append(f"{tag}: licence {lic!r} has no version; "
                     "CC BY/CC0 without a version is not accepted "
                     "(e.g. CC-BY-4.0, CC0-1.0)")
        return "", False
    canon = ""
    m = re.fullmatch(_CC_BY, lic, re.I)
    if m:
        canon = f"CC-BY-{m.group(1)}"
    elif re.fullmatch(_CC0, lic, re.I):
        canon = "CC0-1.0"
    if canon and lic != canon:
        reads.append(f"{tag}: licence {lic!r} normalised to {canon}")
    if src and not re.fullmatch(ACCEPTED[src], lic, re.I):
        fails.append(f"{tag}: licence {lic!r} is not an accepted "
                     f"form for {src} (fail-closed, matched in full; "
                     "use the canonical licence name, e.g. CC-BY-4.0)")
        return canon, False
    return canon, bool(src)


def judge_licence_url(tag, src, canon, url, fails):
    """lisensi_url must be evidence for the licence actually claimed
    (Sonnet2 P1-5): CC licences point at the matching
    creativecommons.org page; other accepted licences point at a page
    on the source's own domain."""
    if not url:
        return  # missing field already FAILed by the caller
    if re.search(r"/by(-[a-z]+)*-(nc|nd|sa)\b", url, re.I):
        fails.append(f"{tag}: lisensi_url points to an NC/ND/SA licence")
        return
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("http", "https") or not host:
        fails.append(f"{tag}: lisensi_url {url!r} is not a licence page URL; "
                     "licence evidence must be a real page, not a placeholder")
        return
    if canon.startswith("CC-BY-"):
        version = canon.rsplit("-", 1)[1]
        if host not in ("creativecommons.org", "www.creativecommons.org") or \
                not re.fullmatch(rf"/licenses/by/{re.escape(version)}"
                                 r"(?:/(?:legalcode|deed(?:\.[a-z-]+)?))?/?",
                                 parsed.path):
            fails.append(f"{tag}: lisensi_url {url!r} does not match licence "
                         f"{canon} (expected creativecommons.org/licenses/"
                         f"by/{version}/)")
    elif canon == "CC0-1.0":
        if host not in ("creativecommons.org", "www.creativecommons.org") or \
                not re.fullmatch(r"/publicdomain/zero/1\.0"
                                 r"(?:/(?:legalcode|deed(?:\.[a-z-]+)?))?/?",
                                 parsed.path):
            fails.append(f"{tag}: lisensi_url {url!r} does not match licence "
                         "CC0-1.0 (expected creativecommons.org/"
                         "publicdomain/zero/1.0/)")
    elif src:
        domain = DOMAINS[src]
        if host != domain and not host.endswith("." + domain):
            fails.append(f"{tag}: lisensi_url host {host!r} is not the {src} "
                         f"licence domain {domain}; licence evidence must "
                         "sit on the source domain (or creativecommons.org "
                         "for a CC licence)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--assets-dir", required=True,
                    help="folder holding the audio asset files (required: "
                         "sha256 and orphans are verified against it)")
    ap.add_argument("--description", help="phase B: description text file")
    ap.add_argument("--credit-card", help="phase B: closing credit card text file")
    a = ap.parse_args()
    if bool(a.description) != bool(a.credit_card):
        print("FAIL: placement needs both --description and --credit-card "
              "(attribution is fulfilled on the closing card AND in the "
              "description; one alone proves nothing)")
        return 1
    data = json.loads(open(a.manifest, encoding="utf-8").read())
    entries = data if isinstance(data, list) else data.get("aset", data.get("entries", []))
    if not isinstance(entries, list):
        print("FAIL: manifest has no aset/entries list"); return 1
    fails, reads, audio = [], [], []
    seen_ids = set()
    for e in entries:
        if not isinstance(e, dict):
            fails.append(f"manifest entry is not an object: {e!r}"); continue
        kind = pick(e, "jenis", "kind", "type").lower()
        tag = pick(e, "id", "nama", "name") or "?"
        eid = pick(e, "id")
        if eid:
            if eid in seen_ids:
                fails.append(f"{tag}: duplicate manifest entry id {eid!r}; "
                             "one entry per asset, ids are the link cues follow")
            seen_ids.add(eid)
        if kind in AUDIO:
            audio.append(e)
            if not eid:
                fails.append(f"{tag}: audio entry without id; cues link to "
                             "aset[].id, an id-less entry is untraceable")
        elif kind not in OTHER:
            fails.append(f"{tag}: unknown kind {kind!r}")
        else:
            text = " ".join(pick(e, k) for k in ("id", "nama", "name", "sumber", "source"))
            if re.search(r"\b(sfx|music|musik|sound effects?|ambience)\b", text, re.I):
                fails.append(f"{tag}: audio asset filed as {kind!r}; use musik/sfx "
                             "(one entry per asset, never a bundled 'aset lain')")
    placement = {}
    for label, path in (("description", a.description), ("credit card", a.credit_card)):
        if path:
            placement[label] = " ".join(open(path, encoding="utf-8").read().split())
    root = pathlib.Path(a.assets_dir)
    listed = set()
    for e in audio:
        tag = pick(e, "id", "nama", "name") or "?"
        note = pick(e, "catatan", "note", "notes")
        source = pick(e, "sumber", "source")
        lic_raw = pick(e, "lisensi", "licence", "license")
        url = pick(e, "lisensi_url", "url")
        sha = pick(e, "sha256") or note_field(note, "sha256") or \
            (re.search(r"\b[0-9a-f]{64}\b", note).group(0)
             if re.search(r"\b[0-9a-f]{64}\b", note) else "")
        rel = pick(e, "file", "berkas") or note_field(note, "file")
        for field, val in (("source/sumber", source), ("licence/lisensi", lic_raw),
                           ("url/lisensi_url", url)):
            if not val:
                fails.append(f"{tag}: missing {field}")
        if not re.fullmatch(r"[0-9a-f]{64}", sha.lower()):
            fails.append(f"{tag}: missing or invalid sha256 "
                         "(field, or catatan sha256=<64hex>)")
        if not rel:
            fails.append(f"{tag}: missing file "
                         "(field, or catatan file=<relative/path>; "
                         "schema addition pending Skipper)")
        status = pick(e, "status").lower()
        if status != "jelas":
            fails.append(f"{tag}: status {status or '(missing)'!r} is not 'jelas'; "
                         "licence clarity unproven")
        src = allowlisted(source) if source else ""
        if source and not src:
            fails.append(f"{tag}: source {source!r} is not in the verified "
                         f"allowlist {list(ALLOWLIST)} (UNVERIFIED)")
        canon, accepted = ("", False)
        if lic_raw:
            canon, accepted = judge_licence(tag, src, lic_raw, fails, reads)
        if url:
            judge_licence_url(tag, src if accepted else "", canon, url, fails)
        needs_attr = canon.startswith("CC-BY") or src in ATTR_SOURCES
        attr = pick(e, "atribusi", "attribution")
        if needs_attr and not attr:
            fails.append(f"{tag}: attribution licence without exact attribution text")
        if needs_attr and attr and (len(attr) < 10 or " " not in attr):
            fails.append(f"{tag}: attribution text {attr!r} is not an exact "
                         "credit line (too short to be one); record the "
                         "source's exact required text")
            attr = ""
        if needs_attr and attr:
            if placement:
                flat = " ".join(attr.split())
                for label, text in placement.items():
                    if flat not in text:
                        fails.append(f"{tag}: exact attribution text not found "
                                     f"in {label} (placement, phase B)")
            else:
                reads.append(f"{tag}: attribution placement not checked "
                             "(pass --description/--credit-card at G-AUDIO-B)")
        if rel:
            pure = pathlib.PurePosixPath(rel)
            if pure.is_absolute() or ".." in pure.parts:
                fails.append(f"{tag}: file {rel!r} escapes --assets-dir; "
                             "file must be a relative path inside it")
            elif pure.as_posix() in listed:
                fails.append(f"{tag}: file {rel!r} is claimed by two ledger "
                             "entries; one entry per asset file")
            else:
                listed.add(pure.as_posix())
                p = root / rel
                if not p.is_file():
                    fails.append(f"{tag}: asset file missing: {rel}")
                elif root.is_dir() and \
                        root.resolve() not in p.resolve().parents:
                    fails.append(f"{tag}: file {rel!r} resolves outside "
                                 "--assets-dir (symlink escape)")
                elif re.fullmatch(r"[0-9a-f]{64}", sha.lower()) and \
                        hashlib.sha256(p.read_bytes()).hexdigest() != sha.lower():
                    fails.append(f"{tag}: sha256 does not match {rel}")
    if not root.is_dir():
        fails.append(f"assets-dir is not a directory: {a.assets_dir}")
    else:
        for f in sorted(root.rglob("*")):
            if f.is_file() and f.suffix.lower() in AUDIO_EXT:
                rel = f.relative_to(root).as_posix()
                if rel not in listed:
                    fails.append(f"orphan asset file with no ledger entry: {rel}")
    if not audio:
        fails.append("no music/SFX entries in manifest")
    for r in reads:
        print("READ:", r)
    for f in fails:
        print("FAIL:", f)
    print(f"{'FAIL' if fails else 'PASS'}: {len(fails)} fail(s), {len(audio)} audio entr(ies)")
    return 1 if fails else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
