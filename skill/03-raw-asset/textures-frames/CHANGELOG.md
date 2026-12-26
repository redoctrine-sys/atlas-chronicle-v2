# Changelog — textures-frames

## [4.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:46 WIB
  ("Oke. Kunci deh untuk furniture").
- What: Furniture-per-zoom behaviour pointed to environment §1A [LOCKED Skipper 2026-12-26]; surfaces stay here, compass/scale-bar final form stays [TEST].
- Why: one rule, one home — environment §1A is canonical,
  neighbouring folders point there instead of restating.

## [4.2.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 09:34 WIB
  (script/code in creator/, jpg/image results in result/,
  for all raw-asset folders).
- What: code files moved from `result/` to `creator/scripts/`;
  their entries removed from `result/MANIFEST.json`. Canonical
  rule in `../../README.md`, enforced by ownership checker.
- Why: one kind of material, one home.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [4.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 08:02 WIB
  ("Nah iya. Lock ini").
- What: Rel Thumbnail wash map locked T2b — full world
  blurred-brush ghost silhouette, asset in result/wash/,
  MANIFEST entry added.
- Why: map layer above the locked plain parchment, in the
  blurred brush silhouette effect of Rel Fullscreen v1.

## [4.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 07:31 WIB
  ("Ini lock sebagai background").
- What: plain parchment sheet (no font, no map silhouette)
  generated from the Rel title background, locked as Rel
  Thumbnail background T2a in creator/textures-frames-rules.md,
  asset in result/rel-background/, MANIFEST entry added.
- Why: Rel Thumbnail layers font and map silhouette above a
  plain parchment background (Skipper 2026-12-26); T2 one-sheet
  rule remains for the Rel Fullscreen transition background.

## [4.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 5 file(s) regrouped by type: `wash-reference/` merged into `wash/`; `parchment/code/` flattened into `parchment/`.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [3.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:35 WIB ("rename menjadi jenisnya. Ga ada folder calon xxx").
- What: 11 file(s) renamed out of `calon-20261225/`
  into type folder(s) `result/contact-sheet/`, `result/frame/`, `result/ink-trail/`, `result/mask/`, `result/parchment/`, `result/plaque/`, `result/wash/`;
  `calon` also removed from file names (status stays in
  MANIFEST.json, `old_name` keeps the previous path).
- Why: folders are named by asset type, never `calon-xxx`.
  Major bump: asset paths changed (incompatible).

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: 38 migrated asset file(s) moved `assets/` -> `result/` (subfolders and file names unchanged, MANIFEST.json now in `result/`); `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/`. This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [1.1.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 21:41 WIB.
- What: 10 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.0.3] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Wash numbers stay home here; vassal-peak strength marked pending Skipper.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [1.0.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 10 migrated asset file(s) under `assets/` to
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
