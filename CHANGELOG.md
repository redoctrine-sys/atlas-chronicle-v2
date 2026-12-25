# Changelog — repository root

Root-level changes only (README, structure). Skill changes
live in each skill's own `CHANGELOG.md`. Every entry records the
date, who changed it, what changed, and why.

## 2026-12-25 — skill/00-tools/ simplified to a list

- Who: Kowalski, on Skipper's order (2026-12-25 17:59 WIB).
- What: Removed `result/`, `VERSION`, and `CHANGELOG.md` from
  `skill/00-tools/`; the folder now holds only a short `README.md`
  and `TOOLS.md`, the list of tools used and the stage/skill each
  is used at. Root README pointer updated. List content unchanged.
- Why: Skipper: the tools folder needs no result/version/changelog
  machinery — it is only a list of which tools are used where.
  Tool-list changes are logged here in the root changelog again,
  superseding the note in the entry below.

## 2026-12-25 — TOOLS.md moved to skill/00-tools/

- Who: Kowalski, on Skipper's order (2026-12-25 17:38 WIB).
- What: Install list moved from root `TOOLS.md` to
  `skill/00-tools/TOOLS.md`, with `README.md`, `result/`,
  `CHANGELOG.md` and `VERSION` 0.1.0 in that folder; root README
  pointer and structure tree updated. List content unchanged.
- Why: Skipper asked for the tool list inside the skill root as
  `00-tools`, before the production stages, instead of a loose
  root file. Further tool-list changes are logged in
  `skill/00-tools/CHANGELOG.md`, not here.

## 2026-12-25 — TOOLS.md added

- Who: Kowalski, on Skipper's order (2026-12-25 17:37 WIB).
- What: `TOOLS.md` at the repository root — per stage/skill list
  of tools to install, with version, licence, install command,
  required/optional/concept-only status, and measured VM status;
  README points to it.
- Why: tool names were scattered across each skill's open-source
  synthesis file with no single install list; one rule, one home.
