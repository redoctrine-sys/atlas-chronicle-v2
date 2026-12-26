# Engine map — v1 split per v2 stage

Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
23:21 WIB ("Oke coba pecah dulu").
Why: engine v1 was one block per episode (1204, 1258, Rel,
ship, thumbnail); v2 is split per stage 01-08. Each module now
lives in the `creator/scripts/` of the skill that owns its
rules; its tests live in that skill's `tests/`.

Source: v1 working tree `engines/` (HEAD 6268ab1 plus
uncommitted working files, incl. the code-animation modules).
106 of 131 Python files moved, byte-identical (sha256
verified), compile-checked. No behaviour changed in this split.

## Split

| Stage / skill | Files | What |
|---|---|---|
| 01-script/script-forge | 0 | no engine code; script gate already in v2 |
| 02-voice-over/vo-production | 0 | no engine code; VO manifest/gate already in v2 |
| 03-raw-asset/environment | 18 | map base builders: world/region/tactical/war, DEM terrarium, terrain, parchment, sea/river, masks, zoom base |
| 03-raw-asset/{troop,panah-gerak,shield,ship,banner-label,flag,coa} | 18 | specific asset code per folder (Skipper 2026-12-26): troop, panah_gerak, shield+shield_flag_coa+shield_castle_banner, banner_* (9); ship code deleted with ship v4 Skipper 2026-12-26, single generative ship alpha only, ambil_flag, ambil_coa; terrain folder deleted Skipper 2026-12-26, its glyph/frame/region code is git history at a8933f5 |
| 03-raw-asset/data-sheets | 5 | data-sheet panel, info, family tree (pohon_keluarga), claim sheet + test |
| 03-raw-asset/typography | 2 | label hierarchy, subtitle plaque |
| 03-raw-asset/rel-timeline | 3 | Rel Timeline collage code (rel_timeline_collage.py) + per-arc/reference predecessors; old thumbnail engine deleted with thumbnail/ Skipper 2026-12-26 |
| 04-shot-plan/story-and-shots | 9 | beat map, ep2 shot-data conversion, prologue prep, thin-config merge + 5 tests |
| 05-video-creator/scene | 13 | landscape, frame furniture, inset/keymap, ep2 frame, kit, views, frame/sheet beat + 2 tests |
| 05-video-creator/motion | 13 | block_engine, movement, rigging, war anim, beat, motion taste, perf, world camera + 5 tests |
| 05-video-creator/effects | 11 | code animation: animasi_efek, animasi_wilayah, efek_beat, cut scene, regrading + examples + 4 tests |
| 05-video-creator/sync | 2 | apply_selingan + test |
| 06-audio/bgm-sfx-creator | 1 | build_audio_v4 |
| 07-assembly/assembly-and-delivery | 6 | assemble full episode, credits, effect assembly, Rel Fullscreen engine + config + test |
| 08-qc/video-qa | 18 | pixel QC, visual/panel gates, audits, preflight, proof/measure tools, contact sheet + 2 tests |

## Not migrated (25 files, superseded experiments)

- `peta/regional/*uji90*`, `render_jalur_e`, `render_r1/r2`,
  `gate_peta_putaran7` (14): regional test renders 2026-12-14.
- `buat_mockup_layout{,_v5,_v6}.py` (3), `render_90s{,_v3,_v4}.py`
  (3), `render_peta_dunia_1204{,_v2,_v3}.py` (3): superseded by
  v4/v6.5 layout and the locked world map.
- `mapstyle/__init__.py`, `palet_peta.py` (2): package marker /
  test palette.
- Episode data/config/assets (shot JSON, block configs, PNG
  bases) did not move as code: assets already live in
  03-raw-asset `result/` (migrated assets; no `assets/` folder
  since Skipper 2026-12-25 23:32 WIB), episode data stays with
  the episode.

## Adjustments recorded, not yet applied

1. **Continuous zoom** [LOCKED Skipper 2026-12-25]: region and
   tactical are no longer frame categories; they are zoom
   levels of the one locked world map. `build_region16.py`,
   `build_tactical16.py`, `region_v17.py`, `tactical_v17.py`
   moved as-is for reference/history but must not be called as
   separate frame levels; shot plan writes a zoom level, not a
   level name. War 350 km and micro 20 km remain.
2. **Import wiring**: v1 modules import each other by bare name
   (`from sym16 import *`) assuming one folder. After the split
   those names live in different skills, so running the engine
   from v2 needs a path adapter (add each owning
   `creator/scripts/` to `sys.path`) or import rewrites. Not done
   here: this split changed location only, not behaviour.
3. Tree/pohon: there is no tree image asset; trees were drawn
   by code. `pohon_keluarga.py` (family tree) is in data-sheets.
