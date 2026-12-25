# Changelog — story-and-shots

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:41 WIB (shot-plan folder still mixed; a skill folder holds
  only creator/, review-qc/, result/).
- What: the 9 migrated v1 classification catalogs
  (beat-shot-grammar, visual-choice, vo-trigger-timing,
  zoom-levels, rel-transitions, contact-sheet-review,
  shot-manifest, motion-thesis-effects, raw-asset-dependency)
  and their CLASSIFICATION.md index moved into result/ by kind;
  tests/ moved to review-qc/tests/; stray .gitkeep removed.
  Skill folder now holds only creator/, result/, review-qc/
  (plus SKILL/VERSION/CHANGELOG/README). References updated
  (SKILL.md, README.md, fixture runner path, motion adapter
  fixture paths); ownership checker now FAILs any other folder
  in 04-shot-plan. Fixtures: shot-plan 3/3 + probes 25/25,
  ownership 17/17.
- Why: same canonical layout Skipper ordered for raw-asset
  23:32 WIB — migrated material is a result, not a fourth room.
  Major bump: paths changed.

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 9 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): beat_map.py, gabung_config.py, konversi_data_shot_ep2.py, siapkan_prolog.py, test_audit_shotplan_qc.py, test_beat_map.py, test_gabung_config.py, test_konversi_data_shot_ep2.py, test_siapkan_prolog.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  21:28 WIB, applying the Opus + Gemini four-style review
  (map-based / Fern / Vox / Atlas classic, measured deconstructions
  in `reference/episode/umum/`).
- What: [TEST] scene cuts slow, internal visual beats ordered one action per VO trigger word, simultaneous-action exception for contact, empty-map duration reported separately from shot duration, Fern/Vox cut rates rejected for Atlas texture.
- Why: Skipper ordered both reviewers' suggestions applied, in
  Gemini's priority order (data-sheets, shot-plan, motion stepped,
  ink trail last), all as [TEST] with Gemini's modifications; no
  locked rule changed, no score, no new gate. Minor bump: new test
  rules added.

## [1.1.0] - 2026-12-25

- Who: Kowalski (subagent lane pendalaman shot-plan), on Skipper's
  order 2026-12-25, from research report
  `riset-pendalaman-shot-plan-20261225.md` §4–§6.
- What: [TEST 2026-12-25] creator synthesis beegnyc trial + open
  source (agent-video-editor/iart-ai MIT, Mayer lab medians, ideas
  only from GPL sources): closed join-reason vocabulary + eye anchor,
  one map question, spoken-only place labels, continuous-zoom
  orientation chain + label reading floors (both formulas recorded,
  never averaged) + route-at-sentence-speed, graphic-never-empty lag,
  name-before-mechanism, pacing distribution reported (no score, no
  target), non-Rel transition grammar + deletion test, optional
  manifest fields + timed animatic, data-motion congruence. G-SHOT
  items 15–21 added WARN/manual only (15–18 in checker, 19–21 manual);
  §6 rejections recorded in `creator/support/superseded.md`.
- Why: deepen shot-plan auditability (join reasons, labels, pacing
  evidence) without touching any [LOCKED] rule, deciding any pending
  taste/furniture verdict, or adding a score. Minor bump: new [TEST]
  rules + gate items, no locked meaning changed.

## [1.0.2] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: [TEST] gate items WARN (effect kata_pemicu, teks_layar/efek.data codes, frame_km vs kanvas, alasan_zoom); troops deduped to 05 constraint pointer; Rel home statement; CLASSIFICATION stale banner to selection ledger.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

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
