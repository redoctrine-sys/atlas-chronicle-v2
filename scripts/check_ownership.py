#!/usr/bin/env python3
"""Cross-folder ownership checker for Atlas Chronicle v2.

Prevents wrong-foldering: one kind of material, one home (the
ownership map in the root README is the human-readable home of
that rule; this script is its machine enforcement).

FAILs when:
  1. The same rule sentence (>= 80 normalised chars, wrapped
     lines joined, so re-wrapping a copied bullet does not hide
     it) appears in the creator/*-rules.md files of two
     different skills -- a rule copied into a second home
     instead of pointed to. Shared header boilerplate (newer-
     wins / superseded-pointer / gate-level template sentences,
     BOILERPLATE below) is template, not rule text.
  2. A file/folder sits in the wrong room:
     - unknown top-level entry, unknown stage, unknown skill folder
     - binary asset files outside skill/03-raw-asset/*/result/
       (migrated assets live in result/; Skipper 2026-12-25 23:32)
       and outside skill/09-block-result/ (rendered results:
       uji/, blok-final/, episode-final/; Skipper 2026-12-30)
     - a raw-asset or shot-plan skill folder other than creator/,
       result/, review-qc/ (shot-plan: Skipper 2026-12-25 23:41)
     - a raw-asset result/ folder named for status, episode or
       candidacy instead of asset type (calon-*, locked, test,
       *-terkunci, episode-*; Skipper 2026-12-25 23:38), an
       assets/ folder anywhere in raw-asset, or a loose file in
       result/ root other than MANIFEST.json/README.md
       (specific asset folders flag/coa/troop/panah-gerak/
       panah-contact/shield/ship/city-pin/pin-api/banner-label
       are themselves the type folder, Skipper
       2026-12-26 10:56, so their result/ root holds the
       images directly)
     - *-rules.md outside a skill's creator/
     - script/code in raw-asset result/ (creator/scripts/ owns
       code; result/ owns jpg/image results; Skipper 2026-12-26)
     - reference raw cards outside reference/episode/*/raw/,
       findings outside reference/episode/*/result/
     - a skill folder missing SKILL.md/VERSION/CHANGELOG.md/
       README.md/result/ (00-tools excepted: list only)
     - TOOLS.md anywhere except skill/00-tools/
     - a references/ folder inside skill/ (supporting documents
       live in support/; references/ is only root reference/)

Usage: python3 scripts/check_ownership.py [repo-root]
Exit 0 = PASS, 1 = FAIL (findings printed), 2 = NOT MEASURED.
"""
import re
import sys
from pathlib import Path

STAGES = {
    "00-tools": set(),
    "01-script": {"script-forge"},
    "02-voice-over": {"vo-production"},
    "03-raw-asset": {"still", "footage-finder", "environment",
                     "typography", "data-sheets", "rel-thumbnail",
                     "rel-timeline", "flag", "coa", "troop",
                     "panah-gerak", "panah-contact", "shield",
                     "ship", "city-pin", "pin-api",
                     "banner-label", "kepung"},
    "04-shot-plan": {"story-and-shots"},
    "05-video-creator": {"scene", "motion", "effects", "sync"},
    "06-audio": {"bgm-sfx-creator"},
    "07-assembly": {"assembly-and-delivery"},
    "08-qc": {"continuity-review", "video-qa"},
}
SPECIFIC_ASSET = {"flag", "coa", "troop", "panah-gerak",
                  "panah-contact", "shield", "ship", "city-pin",
                  "pin-api", "banner-label", "kepung"}
TOP_OK = {
    "CHECKLIST-EPISODE-BARU.md", "MANIFEST-DATA-LUAR.md", "MULAI-DI-SINI.md",
    "requirements.txt", "requirements-mask.txt","README.md", "CHANGELOG.md", "LICENSE", ".gitignore",
          ".gitattributes", "reference", "skill", "scripts"}
BINARY = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".zip",
          ".ttf", ".otf", ".tif", ".tiff", ".psd", ".mp4", ".wav"}
REF_TARGETS = {"script", "voice-over", "raw-asset", "shot-plan",
               "video-creator", "audio", "assembly", "qc"}
# Header template sentences repeated by design in every rules
# file; matched as substrings of the normalised sentence.
BOILERPLATE = (
    "newer wins only between locked rules",
    "test and proposal never override locked",
    "on conflict the newer rule wins",
    "superseded items live in",
    "an undated locked rule counts as older",
    "items are warn and never hold a gate",
    "single canonical home",
    "no score without a rubric",
)


def skill_home(rel: Path):
    """Return the owning skill id for a path, or None."""
    p = rel.parts
    if len(p) >= 3 and p[0] == "skill" and p[1] in STAGES and p[2] in STAGES[p[1]]:
        return f"{p[1]}/{p[2]}"
    if len(p) >= 3 and p[:2] == ("reference", "skill"):
        return f"reference/{p[2]}"
    return None


def main(root: Path) -> int:
    if not (root / "skill").is_dir() or not (root / "reference").is_dir():
        print("NOT MEASURED: repo root has no skill/ + reference/")
        return 2
    fails = []

    for entry in sorted(root.iterdir()):
        if entry.name != ".git" and entry.name not in TOP_OK:
            fails.append(f"wrong room: top-level {entry.name} not in ownership map")

    skill_root = root / "skill"
    for stage in sorted(skill_root.iterdir()):
        if stage.name == "09-block-result":
            for sub in sorted(stage.iterdir()):
                if sub.is_dir() and sub.name not in ("uji", "blok-final", "episode-final"):
                    fails.append(f"wrong room: unknown 09-block-result folder {sub.name}")
            continue  # result shelf, not a production stage
        if stage.name not in STAGES:
            fails.append(f"wrong room: unknown stage skill/{stage.name}")
            continue
        for child in sorted(stage.iterdir()):
            if child.name == "__pycache__":
                continue  # gitignored build residue, not a room
            if child.is_dir() and child.name not in STAGES[stage.name]:
                fails.append(f"wrong room: unknown skill {stage.name}/{child.name}")
            if child.is_dir() and child.name in STAGES[stage.name]:
                for need in ("SKILL.md", "VERSION", "CHANGELOG.md", "README.md"):
                    if not (child / need).is_file():
                        fails.append(f"incomplete skill {stage.name}/{child.name}: missing {need}")
                if not (child / "result").is_dir():
                    fails.append(f"incomplete skill {stage.name}/{child.name}: missing result/")
                if stage.name in ("03-raw-asset", "04-shot-plan"):
                    for subdir in sorted(child.iterdir()):
                        if subdir.is_dir() and subdir.name not in (
                                "creator", "result", "review-qc"):
                            fails.append(
                                f"wrong room: {stage.name} skill folder "
                                f"{child.name}/{subdir.name} (only creator/, "
                                f"result/, review-qc/)")
                    for path in sorted(child.rglob("*")) if stage.name == "03-raw-asset" else []:
                        rel = path.relative_to(child)
                        if path.is_dir() and "assets" in rel.parts:
                            fails.append(
                                f"wrong room: assets/ folder in raw-asset "
                                f"{child.name}/{rel}")
                        if rel.parts[0] == "result" and path.is_dir():
                            for part in rel.parts[1:]:
                                if (part.startswith("calon")
                                        or part in ("locked", "test")
                                        or part.endswith("-terkunci")
                                        or part.startswith("episode-")):
                                    fails.append(
                                        f"wrong room: raw-asset result folder "
                                        f"named for status/episode, not type: "
                                        f"{child.name}/{rel}")
                                    break
                        if (rel.parts[0] == "result" and path.is_file()
                                and path.suffix.lower() in (".py", ".js", ".sh")):
                            fails.append(
                                f"wrong room: script/code in raw-asset "
                                f"result/, belongs in creator/scripts/: "
                                f"{child.name}/{rel}")
                        if (rel.parts[0] == "result" and len(rel.parts) == 2
                                and child.name not in SPECIFIC_ASSET
                                and path.is_file()
                                and path.name not in ("MANIFEST.json",
                                                      "README.md")):
                            fails.append(
                                f"wrong room: loose file in raw-asset "
                                f"result/ root, not in a type folder: "
                                f"{child.name}/{rel}")

    ref_ep = root / "reference" / "episode"
    if ref_ep.is_dir():
        for ep in sorted(ref_ep.iterdir()):
            if not ep.is_dir():
                continue
            for shelf in ("raw", "result"):
                d = ep / shelf
                if d.is_dir():
                    for child in sorted(d.iterdir()):
                        if child.is_dir() and child.name not in REF_TARGETS:
                            fails.append(f"wrong room: reference target {ep.name}/{shelf}/{child.name}")

    # Duplicate rule lines across different skill homes.
    seen = {}
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root)
        if ".git" in rel.parts:
            continue
        is_rule = path.name.endswith("-rules.md") and "creator" in rel.parts
        if path.name.endswith("-rules.md") and "creator" not in rel.parts:
            fails.append(f"wrong room: rules file outside creator/: {rel}")
        if path.name == "TOOLS.md" and rel.as_posix() != "skill/00-tools/TOOLS.md":
            fails.append(f"wrong room: TOOLS.md outside skill/00-tools/: {rel}")
        if "-findings" in path.name and not (
                rel.parts[:2] == ("reference", "episode") and "result" in rel.parts):
            fails.append(f"wrong room: findings outside reference result shelf: {rel}")
        if path.name.endswith("-reference.md") and not (
                rel.parts[:2] == ("reference", "episode") and "raw" in rel.parts):
            fails.append(f"wrong room: reference card outside raw shelf: {rel}")
        if not is_rule:
            continue
        home = skill_home(rel)
        if home is None:
            fails.append(f"wrong room: rule file with no skill home: {rel}")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        # Per rule item, not per physical line: join wrapped
        # lines into bullets/paragraphs, then judge sentences,
        # so a copied rule re-wrapped at another width still
        # collides with its home.
        for block in re.split(r"\n(?=- |# )", text):
            flat = re.sub(r"\s+", " ", block.replace("\n", " "))
            flat = flat.strip(" -*#>")
            if flat.startswith("|"):
                continue
            for sent in re.split(r"(?<=[.!?])\s+", flat):
                norm = re.sub(r"[^a-z0-9 ]", "", sent.lower())
                norm = re.sub(r"\s+", " ", norm).strip()
                if len(norm) < 80:
                    continue
                if any(b in norm for b in BOILERPLATE):
                    continue
                if norm in seen and seen[norm][0] != home:
                    fails.append(
                        f"duplicate rule in two homes: {seen[norm][0]} "
                        f"({seen[norm][1]}) and {home} ({rel}): "
                        f"{norm[:90]}...")
                else:
                    seen.setdefault(norm, (home, rel.as_posix()))

    for path in sorted(skill_root.rglob("references")):
        if path.is_dir():
            fails.append(f"wrong room: references/ inside skill, "
                         f"use support/: {path.relative_to(root)}")

    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        rel = path.relative_to(root)
        if path.suffix.lower() in BINARY:
            ok = (len(rel.parts) >= 4 and rel.parts[0] == "skill"
                  and rel.parts[1] == "03-raw-asset" and rel.parts[3] == "result") or (
                  len(rel.parts) == 4 and rel.parts[0] == "skill"
                  and rel.parts[1] == "09-block-result"
                  and rel.parts[2] in ("uji", "blok-final", "episode-final"))
            if not ok:
                fails.append(f"wrong room: binary asset outside raw-asset result/: {rel}")

    if fails:
        print(f"FAIL ({len(fails)}):")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS: ownership map holds (no duplicate rule homes, no wrong-room files)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(Path(sys.argv[1]).resolve() if len(sys.argv) > 1
                  else Path(__file__).resolve().parent.parent))
