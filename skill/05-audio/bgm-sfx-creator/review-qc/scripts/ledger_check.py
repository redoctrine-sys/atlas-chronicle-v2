#!/usr/bin/env python3
"""Check music/SFX credit-manifest entries against creator/audio-rules.md.

Manifest JSON: list of entries, or {"entries": [...]}. Audio entries have
kind/type music|sfx (or musik). Each needs source, licence, url, sha256;
attribution licences (CC BY etc.) need exact attribution text. With
--assets-dir, sha256 is verified against the named file. Exit 1 on FAIL.
"""
import argparse, hashlib, json, pathlib, re, sys
ATTRIBUTION = ("cc by", "cc-by", "attribution", "incompetech", "bensound", "uppbeat", "zapsplat")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--assets-dir")
    a = ap.parse_args()
    data = json.loads(open(a.manifest, encoding="utf-8").read())
    entries = data.get("entries", []) if isinstance(data, dict) else data
    audio = [e for e in entries if str(e.get("kind", e.get("type", e.get("jenis", "")))).lower()
             in ("music", "sfx", "musik", "bed")]
    if not audio:
        print("FAIL: no music/SFX entries in manifest"); return 1
    fails = []
    for e in audio:
        tag = str(e.get("id", e.get("name", e.get("nama", "?"))))
        for field in ("source", "licence", "url", "sha256"):
            val = e.get(field) or e.get({"licence": "license", "source": "sumber"}.get(field, ""))
            if not str(val or "").strip():
                fails.append(f"{tag}: missing {field}")
        lic = str(e.get("licence", e.get("license", ""))).lower()
        src = str(e.get("source", e.get("sumber", ""))).lower()
        if any(k in lic or k in src for k in ATTRIBUTION):
            attr = str(e.get("attribution", e.get("atribusi", ""))).strip()
            if not attr:
                fails.append(f"{tag}: attribution licence without exact attribution text")
        if re.search(r"cc[ -]by(?![ -]\d)", lic) or lic in ("cc by", "creative commons"):
            fails.append(f"{tag}: licence {lic!r} is not a canonical SPDX-style identifier (e.g. CC-BY-4.0)")
        if a.assets_dir and e.get("file"):
            p = pathlib.Path(a.assets_dir) / e["file"]
            if not p.exists():
                fails.append(f"{tag}: asset file missing: {p}")
            elif e.get("sha256") and hashlib.sha256(p.read_bytes()).hexdigest() != e["sha256"]:
                fails.append(f"{tag}: sha256 does not match {p.name}")
    if a.assets_dir:
        listed = {e.get("file") for e in audio if e.get("file")}
        for f in sorted(pathlib.Path(a.assets_dir).iterdir()):
            if f.is_file() and f.suffix.lower() in (".mp3",".wav",".ogg",".flac",".m4a",".aac") and f.name not in listed:
                fails.append(f"orphan asset file with no ledger entry: {f.name}")
    for f in fails:
        print("FAIL:", f)
    print(f"{'FAIL' if fails else 'PASS'}: {len(fails)} fail(s), {len(audio)} audio entr(ies)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
