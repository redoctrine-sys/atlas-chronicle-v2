# Changelog — icons-tokens

## [5.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 10:05 WIB on the
  per-asset shield image ("Shield ini. Coba kamu perkaya dengan
  menggunakan ck3 atau eu4 data shield").
- What: shield set enriched as [UNSELECTED candidate, awaiting
  Skipper verdict]: new `creator/scripts/shield.py` redraws 18
  party shields as alpha PNGs in `result/shield/`
  (`*-ck3eu4-alpha.png`) from CK3/EU4-referenced heraldic facts.
  No Paradox game asset copied (game content copyright Paradox
  Interactive; Paradox Wikis text CC BY-SA 3.0, images separate
  licence). Verified charge for 1251–1264 for 8 parties
  (Byzantium, Castile, England, Georgia, Latin, Mamluk, Rum,
  Teutonic); 10 parties BELUM VERIFIED stay plain party colour
  with no invented charge (Abbasid, Dai Viet, Dali, Delhi,
  Goryeo, Iceland, Mongol, Nizari, Novgorod, Song). Per-party
  sources in the script registry + MANIFEST; rules §1 +
  checklist row 12 record the candidate. Not locked.
- Why: letter-emblem schematic shields enriched with real
  heraldic data before Skipper locks shield per asset. Minor
  bump: new candidate assets + code, no rule meaning broken.

## [5.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 09:55 WIB on the
  per-asset panah-gerak image ("Kumci" = kunci).
- What: panah-gerak model locked [LOCKED Skipper 2026-12-26] in
  `creator/icons-tokens-rules.md` §2 (I6) + checklist row 11:
  gradient-A five types (serang solid gradient, flank thin curved,
  mundur dashed + gradient, rout hollow reversed gradient,
  tembakan growing dots), code `creator/scripts/panah_gerak.py`
  (locked recipe `war_anim._draw_arrow_gradasi`). Locked types
  delivered as transparent alpha PNGs in `result/panah-gerak/`
  (one per type), rendered by new
  `creator/scripts/panah_gerak.py --alpha-dir`, rerun
  byte-identical; MANIFEST entries status locked. Import fallback
  added so the script also runs in the v2 layout (sibling
  `troop.py`, `war_anim` in 05-video-creator/motion). Specimen
  colour/path in the alpha files only; production route, colour
  and width stay shot data.
- Why: Skipper locked the movement-arrow model per asset. Minor
  bump: new locked model + assets, no path or rule meaning broken.

## [5.1.1] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 09:54 WIB on the
  per-asset glyph-terrain image ("Glyph terrain aku ga cocok.
  Sepertinya better generatif").
- What: recorded [REJECTED Skipper 2026-12-26] in
  `creator/icons-tokens-rules.md` §3 (I11) + checklist row 10:
  code-drawn terrain glyphs (tree/clump/rock/house/church/castle
  illustration) do not suit Skipper and are not locked; the
  replacement direction is generative. This sharpens the existing
  retired/not-production glyph status with Skipper's own verdict.
  No new generative terrain asset made (awaiting order); glyph
  code/assets kept in place, nothing deleted.
- Why: Skipper judged the glyph-terrain image per asset and
  rejected it in favour of generative terrain. Patch bump:
  verdict recorded, no asset or path change.

## [5.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 09:54 WIB on the
  per-asset troop image ("Aku kunci ini. Jadikan alpha png ya").
- What: troop model locked [LOCKED Skipper 2026-12-26] in
  `creator/icons-tokens-rules.md` §2 (I8) + checklist row 9:
  wash dot block grid 5×13, badge top-right (infantry none,
  leader solid shield no banner, cav/arch outline badge),
  vassal different colour with origin label in the shot;
  acting-troops law 2026-12-24 unchanged. Locked variants
  delivered as transparent alpha PNGs in `result/troop/`
  (infanteri/leader/cav/arch/vassal), rendered by new
  `creator/scripts/troop.py --alpha-dir` from the same
  `wash_dot_block`, rerun byte-identical; MANIFEST entries
  status locked. Schematic candidates troop-maju/mundur/rout
  stay [UNSELECTED], explicitly not part of this lock.
- Why: Skipper locked the troop model per asset and ordered it
  as alpha PNG. Minor bump: new locked model + assets, no path
  or rule meaning broken.

## [5.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 09:48 WIB
  ("Ganti namanya asset spesifik. Misal troop maka troop, panah
  gerak maka panah gerak, panah contact maka panah contact dll.
  Coba lakukan penataan folder asset icon itu").
- What: every code file in `creator/scripts/` renamed for the
  specific asset it draws (micro_dot→troop, movement→panah_gerak,
  symbols→banner_troop, kit→shield_castle_banner,
  sym16→glyph_terrain, ship_v4_terkunci→ship,
  venice_symbol→ship_venesia, label_hierarki→label_kota_negara,
  kota_region→kota_kecil_region, info→wash_label,
  ep2_frame→frame_peta, region_v17→peta_region); internal imports
  updated. Result images regrouped/renamed by specific asset
  (troop-maju/mundur, panah-contact/, pin-api/, ship-<faction>-<size>
  without the repeated ship-v4-terkunci prefix, shield-kinds/removed
  without the doubled shield prefix); `result/MANIFEST.json`
  `old_name` records each previous path. Index in `README.md`.
  No asset content, status or locked rule changed; candidate
  shield/troop assets stay [UNSELECTED] as they were.
- Why: an asset's name says what the asset is. Major bump: asset
  and module paths changed (incompatible).

## [4.0.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 09:34 WIB
  (script/code in creator/, jpg/image results in result/,
  for all raw-asset folders).
- What: code files moved from `result/` to `creator/scripts/`;
  their entries removed from `result/MANIFEST.json`. Canonical
  rule in `../../README.md`, enforced by ownership checker.
- Why: one kind of material, one home.

## [4.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 33 file(s) regrouped by type: `ship-v4-terkunci/` merged into `ship/`, `shield/atlas-chronicle-*/` flattened into `shield/`, `code/mapstyle/` flattened into `code/`.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [3.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:35 WIB ("rename menjadi jenisnya. Ga ada folder calon xxx").
- What: 26 file(s) renamed out of `calon-20261225/`
  into type folder(s) `result/castle/`, `result/contact-sheet/`, `result/pin/`, `result/shield/`, `result/ship/`, `result/troop/`;
  `calon` also removed from file names (status stays in
  MANIFEST.json, `old_name` keeps the previous path).
- Why: folders are named by asset type, never `calon-xxx`.
  Major bump: asset paths changed (incompatible).

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: 60 migrated asset file(s) moved `assets/` -> `result/` (subfolders and file names unchanged, MANIFEST.json now in `result/`); `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/`. This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 6 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): kota_region.py, micro_dot.py, ship_v4_terkunci.py, sym16.py, symbols.py, venice_symbol.py. Byte-identical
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
- What: 25 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.0.3] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Acting-troops law + faction colours deduped to pointers (05 constraint / scene color homes).
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [1.0.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 23 migrated asset file(s) under `assets/` to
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
