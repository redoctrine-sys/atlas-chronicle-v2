# 05-video-creator — Video creator

## What this stage is

The discipline skills that turn the shot plan into moving frames: lighting, camera, layout, rigging, constraint, keyframe-curve, vfx-shaders, color-pipeline, state-machine and audio-visual-sync. Pointer folders (engine executor, map-timeline index, map-creator, map-code-animation) are records, not rule homes.

## Contents

| Skill | What it does |
|---|---|
| [`audio-visual-sync/`](audio-visual-sync/README.md) | Audio-visual synchronisation for Atlas Chronicle: visual beats bound to VO trigger words, subtitle cue timing against locked VO text, accent-word holds, estimated vs measured word timing honesty. Subtitle style lives in 03-raw-asset/typography; subtitle burn-in gate lives in 07-assembly; music/SFX choice lives in 06-audio. |
| [`camera/`](camera/README.md) | Map camera for Atlas Chronicle: Vox world map with continuous zoom levels (region/tactical frame categories deleted 2026-12-25), zoom bound to the VO place word, one slow move per transition, war/micro framing, and camera transitions between shots. Beat choice lives in 04-shot-plan; effect curves live in keyframe-curve; sync measurement lives in audio-visual-sync. |
| [`color-pipeline/`](color-pipeline/README.md) | Colour for Atlas Chronicle: parchment bases, wash dose +1 territory colouring, polity palette and readable troop colours, regrading by re-rendering the base, sea/river colour. Base production is the map-creator raw-asset pointer; master loudness-style final grade of the assembled file is not here. |
| [`constraint/`](constraint/README.md) | Hard constraints for Atlas shots: acting troops only, vassal blocks, visible contact, castle exit only on script, legend only for appearing parties, encircled sieges, locked-asset manifest and anti-revert gate, schematic marking, and the prohibition list. Movement itself lives in rigging; placement lives in layout. |
| [`keyframe-curve/`](keyframe-curve/README.md) | Data-driven map animation for Atlas: effect declarations bound to VO trigger words, territory/route/label/data-sheet effects from masks and data, easing and duration tokens per role, anti-slide and tells gates. Camera moves live in camera; effect look (fire/flood/wash) lives in vfx-shaders; troop phases live in rigging. |
| [`layout/`](layout/README.md) | Frame layout for Atlas Chronicle: torn-book border, inset/legend furniture geometry, title and year corner, label hierarchy and placement, shield tokens, data-sheet panel placement. Font/plaque style lives in 03-raw-asset/typography; which visual a beat uses lives in 04-shot-plan. |
| [`lighting/`](lighting/README.md) | Shot lighting for Atlas Chronicle: relief/hillshade direction consistency, war/micro terrain shading with landscape always present, and light direction/quality vocabulary for generative terrain and still direction. Still generation itself lives in 03-raw-asset/still; colour grading lives in color-pipeline. |
| [`rigging/`](rigging/README.md) | Troop/ship movement rigs for Atlas war and micro shots: five war-model profiles (open plain, open plain terrain A-D, naval, castle siege, micro 20 km), squad/phase data bound to VO words, anti-stiff movement. Which troops may appear at all lives in constraint; curves live in keyframe-curve; ship v4 asset is a locked asset, home icons-tokens I2 pointer. |
| [`state-machine/`](state-machine/README.md) | Shot/beat state sequence for Atlas Chronicle: Rel Fullscreen block transitions, breathing pauses and quote holds, information-beat state choice, cut/scene state rules. Which beat exists lives in 04-shot-plan; camera move inside a state lives in camera; assembly execution lives in 07-assembly. |
| [`vfx-shaders/`](vfx-shaders/README.md) | Map effects look for Atlas Chronicle: fire points, irregular flood wash, territory wash edge, dimming, seam guards. Effect declaration/timing lives in keyframe-curve; wash colour values live in color-pipeline; terrain assets live in 03-raw-asset/environment. |

Each skill folder carries `SKILL.md` (the rules), `VERSION`,
`CHANGELOG.md`, its own `README.md`, and a `result/` folder for
work results. One rule, one home: this stage README points to the
skills, it does not restate their rules.

## How to use

Work the skills in the order `SKILL.md` files and the episode's
shot plan require; each skill's README explains its folder, and
`SKILL.md` defines its lanes, inputs, outputs and gates. Results
go in the producing skill's `result/` folder.

## Results and naming

```text
YYYYMMDD-<episode-or-project>-<skill>-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-audio-visual-sync-sync-cues-v1.0.1.md` (in `audio-visual-sync/result/`).

Unreleased episode material (MP4, VO audio, episode assets) never
enters this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

---

# 05-video-creator — stage index

Selection of the 102 classified v1 items (19 catalogues) into
discipline skills, Skipper's order 2026-12-25. One rule, one
home; newer [LOCKED] wins; [TEST] never overrides [LOCKED];
taste verdicts remain Skipper's.

## Discipline skills (creator + review-qc)

| Skill | Owns | Gate |
|---|---|---|
| `lighting/` | relief direction, war landscape, brief light line | G-LIGHTING |
| `camera/` | Vox continuous zoom, move discipline, transitions | G-CAMERA |
| `layout/` | furniture/label/panel geometry | G-LAYOUT + rect script |
| `rigging/` | five war-model movement profiles | G-RIGGING |
| `constraint/` | acting troops, vassals, contact, manifest | G-CONSTRAINT + script |
| `keyframe-curve/` | data-driven effects, curves, tokens, tells | G-EFFECT + script |
| `vfx-shaders/` | fire/flood/dim look, seam guard | G-VFX |
| `color-pipeline/` | wash dose +1, palette, regrading | G-COLOR |
| `state-machine/` | Rel Fullscreen, silence/quote placement | G-STATE + script |
| `audio-visual-sync/` | trigger-word binding, cue timing | G-SYNC + script |

## Pointers, not rule homes

- `atlas-chronicle-engine/EXECUTOR.md` — executor record; no
  engine code copied; ship v4 asset home is 03-raw-asset/
  icons-tokens, pointed to as executor input.
- `map-timeline/INDEX.md` — split index of the v1 monolith.
- `map-creator/POINTER.md` — base production pointed to
  03-raw-asset/environment; this folder moves nothing.
- `map-code-animation/POINTER.md` — merged into keyframe-curve /
  vfx-shaders / camera.

Each folder's `CLASSIFICATION.md` is its selection record:
every classified item marked SELECTED (with home), TEST,
POINTER, or REJECTED with reason. Subtitle: style in
03-raw-asset/typography, sync in audio-visual-sync, gate in
07-assembly.

## Pending Skipper verdicts (not decided here)

- Zoom-frame furniture: inset parent chain, legend, banner,
  parchment at depth (layout).
- Vox zoom grammar feel on a voiced clip; base-resolution
  numbers; empty-map 3 s/6 s numbers (camera).
- Sea tone per continuous-zoom band (color-pipeline).
- Rel: map-entry style, rail over fullscreen still, phase
  durations, block opens on sheet or still (state-machine).
- Movement/rig feel, terrain model names, wake (rigging).
