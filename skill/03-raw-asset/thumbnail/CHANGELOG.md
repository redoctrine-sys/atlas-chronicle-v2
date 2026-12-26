# Changelog — thumbnail

## [4.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 08:05 WIB
  ("Oh gitu baik. Ini dikunci ya").
- What: Rel Thumbnail composition locked (parchment + wash map
  + font centred large, multiply composite); Baghdad cover in
  result/cover/, MANIFEST entry added.
- Why: three locked layers combined and verdicted by Skipper.

## [4.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 07:23 WIB
  ("Rel fullscreen pertama kita ganti nama menjadi rel thumbnail").
- What: §3 Rel Thumbnail added to creator/thumbnail-rules.md —
  the episode-title parchment background is renamed Rel Thumbnail
  and is the thumbnail surface; Rel Fullscreen name stays with
  the block-transition rail, which Skipper plans to tear down
  and rebuild (design verdict first). Composition verdict open.
- Why: one name, one surface — the title background and the
  transition rail were both called Rel Fullscreen.

## [4.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 18 file(s) regrouped by type: `baghdad/` renamed `cover/`; loose `result/` root files grouped into `border/`, `map/`, `config/`, `docs/`, `code/`.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [3.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:35 WIB ("rename menjadi jenisnya. Ga ada folder calon xxx").
- What: 5 file(s) renamed out of `calon-20261225/`
  into type folder(s) `result/baghdad/`, `result/contact-sheet/`;
  `calon` also removed from file names (status stays in
  MANIFEST.json, `old_name` keeps the previous path).
- Why: folders are named by asset type, never `calon-xxx`.
  Major bump: asset paths changed (incompatible).

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: 20 migrated asset file(s) moved `assets/` -> `result/` (subfolders and file names unchanged, MANIFEST.json now in `result/`); `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/`. This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 2 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): render_map_thumbnail_terkunci.py, thumbnail_engine.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.1.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 21:41 WIB.
- What: 4 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.0.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 12 migrated asset file(s) under `assets/` to
  `YYYYMMDD-<episode>-<skill>-<type>-<short-name>`; manifest entries
  record `old_name`, sha256 unchanged, LFS objects not re-uploaded.
  Python module files, `LICENSE-*` and `MANIFEST.json` keep their
  standard names (renaming them would break imports/licence/index).
- Why: Migrated v1 assets still carried v1 names; Skipper ordered
  all assets renamed to the naming rule.

## [1.0.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
