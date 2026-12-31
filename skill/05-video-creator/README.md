# 05-video-creator — Video creator

## What this stage is

Four function skills that turn the shot plan into moving frames,
slimmed 2026-12-25 (Skipper: video-creator was too fat) from ten
discipline skills plus four pointer folders. Each former discipline
keeps its own rule file inside its function skill — one rule, one
home; only the folders merged. The old pointer folders are
dissolved: engine executor record in
`motion/creator/support/engine-executor.md`, map-timeline split
index and map-creator pointer in `scene/creator/support/`,
map-code-animation pointer in `effects/creator/support/`.

## Contents

| Skill | Function (former disciplines) |
|---|---|
| [`scene/`](scene/README.md) | What the frame looks like: layout geometry, lighting direction, colour pipeline. |
| [`motion/`](motion/README.md) | How things move: camera continuous zoom, keyframe curves/effect declarations, troop/ship rigging, hard constraints. |
| [`effects/`](effects/README.md) | Effects and state: VFX look (flood, wash edge, dimming; fire dihapus semua 2026-12-27), beat/Rel state sequence. |
| [`sync/`](sync/README.md) | Audio-visual sync: beats bound to VO trigger words, subtitle cue timing. |

Each skill folder carries `SKILL.md`, `VERSION`, `CHANGELOG.md`,
its own `README.md`, `creator/`, `review-qc/`, `tests/` and a
`result/` folder. This stage README points; it does not restate
rules.

Render: `python3 skill/05-video-creator/motion/creator/scripts/render_blok.py
--naskah <naskah.md> --vo-dir <rekaman> --kerja <kerja di luar repo>
--cek`, lalu tanpa `--cek` (`--blok N`, `--video`, `--mode final`).
Full steps: `MULAI-DI-SINI.md`. `adapter_04_05.py` feeds the
checkers only, not the render.

Input adapter: `motion/creator/scripts/adapter_04_05.py` converts the real 04
shot plan + 02 vo-manifest + 03 asset manifest (plain list) into
the JSON each 05 checker reads, plus the combined per-unit
manifest 07 consumes. Geometry/flags 04 does not declare are
reported NOT MEASURED, never invented. Fixtures:
`motion/tests/adapter_fixtures.py`.

## Workflow position: parallel lanes, then two late passes

```text
after 04-shot-plan (sequential gate)
  PARALLEL per shot:  scene (layout+lighting) | motion | effects
                      (06-audio runs parallel with these, after VO)
  SEQUENTIAL late:    sync   — only after VO timing is locked
                      colour — LAST inside this stage (scene colour
                               pass judges the combined frame)
then 07-assembly (after shots + audio), then 08-qc (last)
```

- Scene, motion and effects never wait for each other; each shot
  can be worked by the three lanes in parallel once the shot plan
  declares it.
- Sync is sequential and late: it binds picture to measured VO
  timing, so it waits for locked VO timing.
- Colour is the final pass inside this stage: it grades the
  combined frame, so it runs after layout, lighting, motion and
  effects are in.
- Full pipeline order: root `README.md` (canonical home).

## Results and naming

```text
YYYYMMDD-<episode-or-project>-<skill>-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-sync-sync-cues-v1.1.0.md` (in
`sync/result/`). Canonical naming and versioning rules: repository
root `README.md` (`../../README.md`).

## Pending Skipper verdicts (not decided here)

- Vox zoom grammar feel on a voiced clip; base-resolution
  numbers; empty-map 3 s/6 s numbers (motion/camera).
- Rel: phase durations still TEST (effects/state-machine).
- Movement/rig feel, terrain model names, wake (motion/rigging).
