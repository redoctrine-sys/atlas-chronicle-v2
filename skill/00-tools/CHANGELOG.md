# Changelog — 00-tools

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../README.md`).

## [0.1.0] - 2026-12-25

- Who: Kowalski, on Skipper's order (2026-12-25 17:38 WIB).
- What: Moved the install list from root `TOOLS.md` to
  `skill/00-tools/TOOLS.md` (content unchanged except its update
  pointer, now this folder's `CHANGELOG.md`), and gave the folder
  the standard unit files: `README.md`, `result/` (with
  `result/README.md`), this `CHANGELOG.md`, and `VERSION` 0.1.0.
  Root `README.md` pointer and structure tree updated in the same
  commit.
- Why: Skipper asked for the tool list inside the skill root as
  `00-tools`, before the production stages, instead of a loose
  file at the repository root — setup precedes stage 01, and the
  list now documents and versions itself like every other unit.
