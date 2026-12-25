#!/usr/bin/env python3
"""Check music/SFX credit-manifest entries against creator/audio-rules.md.

Reads the real credits-manifest/1 schema (story-and-shots): top-level
{"aset": [...]}, each entry jenis/nama/sumber/lisensi/lisensi_url/
atribusi/status, with sha256 (and file, until the schema decision lands)
in catatan as `sha256=<64hex>` / `file=<relative/path>`. The English
alias shape ({"entries": [...]}, kind/source/licence/url/file/sha256)
is also accepted so old fixtures keep working; it is not a second schema.

Audio kinds: music, musik, bed, sfx, ambience. Known non-audio kinds:
data peta, dem/elevasi, font, still, aset lain -- but an audio asset
filed under a non-audio kind FAILs, as does any unknown kind.
--assets-dir is required: sha256 is verified against the named file and
orphans are checked both ways, recursively, by relative path.
Phase B placement: pass BOTH --description and --credit-card (text files)
to verify exact attribution placement (one alone FAILs); without them placement is READ,
not checked. Exit 1 on any FAIL.
"""
import argparse, hashlib, json, pathlib, re, sys

AUDIO = {"music", "musik", "bed", "sfx", "ambience"}
OTHER = {"data peta", "dem/elevasi", "font", "still", "aset lain"}
ALLOWLIST = ("pixabay", "mixkit", "incompetech", "uppbeat", "bensound",
             "zapsplat", "freesound")
ATTR_SOURCES = ("incompetech", "uppbeat", "bensound", "zapsplat")
AUDIO_EXT = (".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac",
             ".aif", ".aiff", ".opus")
EMPTY = {"", "none", "-", "null", "n/a"}
# Fail-closed accepted licence forms per allowlisted source (Sonnet P0,
# 2026-12-25): a licence written out long must still match one of these
# exactly, so "Attribution NonCommercial 4.0" / "BY-NC 4.0" never pass.
_CC_BY = r"(?:CC[ -]BY|Creative Commons[ -]Attribution)[ -][34]\.0(?: International)?"
ACCEPTED = {
    "pixabay": r"Pixabay Content License\b.*",
    "mixkit": r"(?:Mixkit )?(?:Stock Music|Sound Effects) Free License\b.*",
    "incompetech": _CC_BY,
    "freesound": r"(?:CC0(?:[ -]1\.0)?|Creative Commons Zero(?: 1\.0)?|" + _CC_BY + r")",
    "uppbeat": r"Uppbeat\b.*",
    "bensound": r"Bensound\b.*",
    "zapsplat": r"Zapsplat\b.*",
}
NC_WORDS = re.compile(r"non[ -]?commercial|no[ -]?derivatives|share[ -]?alike|"
                      r"\b(?:BY|CC)[ -](?:NC|ND|SA)\b|\b(?:NC|ND|SA)[ -]\d", re.I)


def source_key(source):
    """Allowlist key from a source: its host, or the bare name. Substring
    matches never count (not-pixabay.example is not Pixabay)."""
    m = re.match(r"https?://(?:www\.)?([^/\s]+)", source.lower())
    return m.group(1) if m else source.lower().strip()


def allowlisted(source):
    key = source_key(source)
    return next((s for s in ALLOWLIST
                 if re.match(rf"{s}(\.(com|org))?(\s|$)", key)), "")


def pick(e, *keys):
    for k in keys:
        v = e.get(k)
        if v is not None and str(v).strip().lower() not in EMPTY:
            return str(v).strip()
    return ""


def note_field(note, name):
    m = re.search(rf"\b{name}\s*[:=]\s*(\S+)", note)
    return m.group(1).strip(";,") if m else ""


def normalise_licence(tag, lic, fails, reads):
    """Return canonical SPDX-style id or '' ; append FAIL/READ as needed."""
    raw = lic.strip()
    up = raw.upper().replace("_", " ")
    m = re.search(r"\b(?:CC|CREATIVE COMMONS)\b[\s-]*(BY|0)?"
                  r"((?:[\s-](?:NC|ND|SA))*)(?:[\s-](\d\.\d))?", up)
    if not m or (not m.group(1) and not m.group(2)):
        return raw  # non-CC licence (Pixabay/Mixkit/...): judged by source
    parts = [p for p in re.split(r"[\s-]+", m.group(2).strip()) if p]
    for bad in ("NC", "ND", "SA"):
        if bad in parts:
            fails.append(f"{tag}: licence {raw!r} contains {bad}; "
                         f"{bad} licences never enter a monetised episode")
    if m.group(1) == "0":
        canon = "CC0-1.0"
        if not m.group(3):
            fails.append(f"{tag}: licence {raw!r} has no version; use CC0-1.0")
    else:
        if not m.group(3):
            fails.append(f"{tag}: licence {raw!r} has no version; "
                         "CC BY without a version is not accepted (e.g. CC-BY-4.0)")
            return raw
        canon = "CC-BY" + "".join(f"-{p}" for p in parts) + f"-{m.group(3)}"
    if raw != canon:
        reads.append(f"{tag}: licence {raw!r} normalised to {canon}")
    return canon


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
    for e in entries:
        if not isinstance(e, dict):
            fails.append(f"manifest entry is not an object: {e!r}"); continue
        kind = pick(e, "jenis", "kind", "type").lower()
        tag = pick(e, "id", "nama", "name") or "?"
        if kind in AUDIO:
            audio.append(e)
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
        if lic_raw and NC_WORDS.search(lic_raw):
            fails.append(f"{tag}: licence {lic_raw!r} names an NC/ND/SA "
                         "component; NC/ND/SA licences never enter a "
                         "monetised episode, however spelled")
        if lic_raw and src and not re.fullmatch(ACCEPTED[src], lic_raw, re.I):
            fails.append(f"{tag}: licence {lic_raw!r} is not an accepted "
                         f"form for {src} (fail-closed; use the canonical "
                         "licence name, e.g. CC-BY-4.0)")
        if re.search(r"/by(-[a-z]+)*-(nc|nd|sa)\b", url, re.I):
            fails.append(f"{tag}: lisensi_url points to an NC/ND/SA licence")
        canon = normalise_licence(tag, lic_raw, fails, reads) if lic_raw else ""
        needs_attr = canon.startswith("CC-BY") or src in ATTR_SOURCES or \
            ("attribution" in lic_raw.lower()
             and "no attribution" not in lic_raw.lower())
        if "no attribution" in lic_raw.lower() and not canon.startswith("CC-BY"):
            needs_attr = False
        attr = pick(e, "atribusi", "attribution")
        if needs_attr and not attr:
            fails.append(f"{tag}: attribution licence without exact attribution text")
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
            listed.add(pathlib.PurePosixPath(rel).as_posix())
            p = pathlib.Path(a.assets_dir) / rel
            if not p.is_file():
                fails.append(f"{tag}: asset file missing: {rel}")
            elif re.fullmatch(r"[0-9a-f]{64}", sha.lower()) and \
                    hashlib.sha256(p.read_bytes()).hexdigest() != sha.lower():
                fails.append(f"{tag}: sha256 does not match {rel}")
    root = pathlib.Path(a.assets_dir)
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
    sys.exit(main())
