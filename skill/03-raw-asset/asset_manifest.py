#!/usr/bin/env python3
"""Canonical stage-03 asset-manifest contract (one shape).

Contract doc: asset-manifest-contract.md (this folder). The manifest
is a PLAIN JSON LIST of entries -- the shape of the seven real
``*/result/MANIFEST.json`` files in this repo. The legacy
``{"items": [...]}`` wrapper is not a second shape; readers reject it
by name instead of crashing or guessing.

Two entry kinds share the one list shape:
- inventory entry (repo asset library): {name, size, sha256, licence,
  status[, source, old_name]}. ``name`` is the path under the result
  dir and the reference other stages cite (aset_ref).
- selection entry (episode slot proof): {id[, slot_id], path, sha256,
  status, licence_status, + the owning skill's domain fields}.
  ``id``/``slot_id`` is the reference other stages cite.

``status`` is free text in inventory entries (it carries the verdict
record) and an enum in selection entries. classify_status() derives
the one machine class both kinds are judged by:
  locked | test | unselected | superseded | unclassified
UNSELECTED means selection is pending Skipper: it is reported as
pending/HELD, never silently treated as locked and never decided
here. Unclassified means the text carries no verdict class: usage
fails NOT MEASURED until a human classifies it.
"""
import hashlib
import os
import re

ALLOWED_LICENCE = {"own-code", "own-generated", "generated-ledger",
                   "ofl-1.1", "cc-by-4.0", "cc0-1.0", "pd",
                   "public-domain", "eu-dem-copernicus", "mit-cmu",
                   "isc", "bsd-3-clause"}
# Free-text licence phrases in the real inventory manifests that map
# onto the allowlist. Anything else is pending/fail, never guessed.
_LICENCE_OK = ("project-proprietary", "own code", "own-generated",
               "generated imagery", "generated-ledger", "ofl 1.1",
               "cc by 4.0", "cc-by-4.0", "public domain",
               "eu-dem", "copernicus", "mit", "isc", "bsd")
_LICENCE_BAD = ("belum", "unclear", "unknown", "nc-sa", "nc-nd",
                "all rights reserved", "gpl", "no licence",
                "no license")
_LICENCE_PENDING = ("verify before reuse", "not recorded",
                    "licence not recorded", "license not recorded")
# "no third-party licence recorded" is a provenance statement about
# own/generated work, not an unresolved third-party licence.
_LICENCE_OK_OVERRIDE = ("no third-party licence recorded",
                        "no third-party license recorded")


def classify_status(status):
    """-> locked|test|unselected|superseded|unclassified."""
    t = " ".join(str(status or "").strip().lower().split())
    if not t:
        return "unclassified"
    if "unselected" in t:
        return "unselected"
    if t in ("superseded", "withdrawn") or t.startswith(
            ("superseded", "withdrawn")):
        return "superseded"
    if t.startswith("test") or "[test" in t or t == "candidate":
        return "test"
    if t.startswith("locked") or (
            ("locked" in t or "terkunci" in t)
            and "not locked" not in t and "belum kunci" not in t):
        return "locked"
    if re.search(r"\btest\b", t):
        return "test"
    return "unclassified"


def is_selection(entry):
    """Selection entries carry id/licence_status; inventory name/licence."""
    return isinstance(entry, dict) and (
        "licence_status" in entry or "id" in entry)


def entry_id(entry):
    if not isinstance(entry, dict):
        return None
    return entry.get("id") or entry.get("name")


def entry_path(entry):
    if not isinstance(entry, dict):
        return None
    return entry.get("path") or entry.get("name")


def entry_refs(entry):
    """Every reference other stages may cite for this entry."""
    refs = []
    for key in ("id", "slot_id", "name"):
        v = entry.get(key) if isinstance(entry, dict) else None
        if v and v not in refs:
            refs.append(v)
    return refs


def _paradox_credit_state(entry, text):
    """Locked CK3/EU4 game-art route (Skipper 2026-12-26 credit rule,
    flag/creator/flag-rules.md): Paradox art passes ONLY with both
    credits recorded — the fan web source (ck3db.com / eu4db.com)
    and a Paradox Interactive mention / credit obligation in the
    entry. Anything less fails; this is not a blanket allowlist
    entry and claims no licence beyond the recorded statement."""
    t = text.lower()
    if "paradox interactive" not in t:
        return None
    haystack = " ".join(str(entry.get(f) or "") for f in
                        ("licence", "licence_status", "source",
                         "attribution", "status")).lower()
    fan_source = "ck3db.com" in haystack or "eu4db.com" in haystack
    credit = ("credit" in haystack or "paradox mention" in haystack
              or "attribution" in haystack)
    if fan_source and credit:
        return "ok", ("paradox-credit conditional: fan source + "
                      "Paradox Interactive credit recorded "
                      "(locked credit rule 2026-12-26)")
    return "fail", ("Paradox game art without both recorded credits "
                    "(fan source ck3db.com/eu4db.com + Paradox "
                    "Interactive credit) fails the locked credit rule")


def licence_state(entry):
    """-> (state, detail): state ok|pending|fail."""
    if not isinstance(entry, dict):
        return "fail", "not an object"
    ls = entry.get("licence_status")
    if ls is not None:
        if str(ls).strip().lower() in ALLOWED_LICENCE:
            return "ok", str(ls)
        if str(ls).strip().lower() == "paradox-credit":
            return _paradox_credit_state(
                entry, "Paradox Interactive " +
                str(entry.get("attribution") or ""))
        return "fail", f"licence not in allowlist: {ls}"
    text = str(entry.get("licence") or "").strip()
    if not text:
        return "fail", "licence missing"
    paradox = _paradox_credit_state(entry, text)
    if paradox is not None:
        return paradox
    t = text.lower()
    if any(p in t for p in _LICENCE_BAD) and not any(
            p in t for p in _LICENCE_OK_OVERRIDE):
        return "fail", f"licence not in allowlist: {text}"
    if any(p in t for p in _LICENCE_PENDING) and not any(
            p in t for p in _LICENCE_OK_OVERRIDE):
        return "pending", text
    if any(p in t for p in _LICENCE_OK):
        return "ok", text
    return "pending", text


def load_manifest(data):
    """Validate the one shape. -> (entries, error_or_None)."""
    if isinstance(data, dict) and "items" in data:
        return None, ("legacy {\"items\": [...]} wrapper rejected: "
                      "canonical asset manifest is a plain list "
                      "(asset-manifest-contract.md)")
    if not isinstance(data, list) or not data:
        return None, "manifest has no items list (plain list required)"
    return data, None


def verify_asset_file(path, entry):
    """None if the file matches sha256 (+size when declared).

    A Git LFS pointer file is verified against its oid/size: the
    pointer is the repo's real stored form for large assets, and its
    oid is the sha256 of the object it names. A pointer whose oid or
    size differs from the manifest FAILs exactly like a bad hash.
    """
    if not isinstance(path, str) or not path or not os.path.isfile(path):
        return "asset file missing under --assets-dir"
    with open(path, "rb") as fh:
        blob = fh.read()
    want_sha = entry.get("sha256")
    want_size = entry.get("size")
    if blob.startswith(b"version https://git-lfs.github.com/spec/v1"):
        m = re.search(rb"oid sha256:([0-9a-f]{64})", blob)
        s = re.search(rb"size (\d+)", blob)
        if not m or not s:
            return "LFS pointer unreadable (oid/size missing)"
        if m.group(1).decode() != want_sha:
            return "sha256 mismatch with file (LFS oid)"
        if want_size is not None and int(s.group(1)) != want_size:
            return "size mismatch with file (LFS size)"
        return None
    if hashlib.sha256(blob).hexdigest() != want_sha:
        return "sha256 mismatch with file"
    if want_size is not None and len(blob) != want_size:
        return "size mismatch with file"
    return None
