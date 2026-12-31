"""Verify locked kepung generative alpha symbols against MANIFEST.json.

Locked by Skipper 2026-12-26 19:56 WIB: ponton, tanggul, mesin
kepung only (general symbols, not story-specific). Panah-contact,
kompas and scale-bar from the same generative sheet were explicitly
not locked by that verdict and must not appear here as locked.
"""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
from asset_manifest import verify_asset_file

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
RESULT = os.path.join(ROOT, "result")
LOCKED = {
    "20261226-umum-kepung-ponton-alpha.png",
    "20261226-umum-kepung-tanggul-alpha.png",
    "20261226-umum-kepung-mesin-kepung-alpha.png",
}

def main():
    fails = []
    manifest = json.load(open(os.path.join(RESULT, "MANIFEST.json"), encoding="utf-8"))
    by_name = {e["name"]: e for e in manifest}
    for name in sorted(LOCKED):
        path = os.path.join(RESULT, name)
        if not os.path.exists(path):
            fails.append(f"{name}: missing"); continue
        entry = by_name.get(name)
        if entry is None:
            fails.append(f"{name}: no manifest entry"); continue
        verr = verify_asset_file(path, entry)  # LFS pointer via oid/size
        if verr:
            fails.append(f"{name}: {verr}")
        if not entry["status"].startswith("locked"):
            fails.append(f"{name}: status not locked")
        if open(path, "rb").read(64).startswith(b"version https://git-lfs"):
            fails.append(f"{name}: NOT MEASURED, file masih pointer LFS (git lfs pull)")
            continue
        from PIL import Image
        im = Image.open(path)
        if im.mode != "RGBA":
            fails.append(f"{name}: mode {im.mode}, not RGBA"); continue
        corners = [im.getpixel(p)[3] for p in
                   [(0, 0), (im.width - 1, 0), (0, im.height - 1),
                    (im.width - 1, im.height - 1)]]
        if any(corners):
            fails.append(f"{name}: corner alpha {corners}, not 0")
    for name in by_name:
        if any(k in name for k in ("panah-contact", "kompas", "scale")):
            fails.append(f"{name}: not locked by the 2026-12-26 verdict")
    if fails:
        print("FAIL"); [print(" -", f) for f in fails]; return 1
    print(f"PASS kepung locked generative alpha symbols: {len(LOCKED)}/3")
    return 0

if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
