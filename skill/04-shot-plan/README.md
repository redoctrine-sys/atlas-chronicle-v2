# 04-shot-plan — Shot plan

## What this stage is

Plans the episode shot by shot from the locked script, the vo-manifest and the stage-03 assets: one beat per VO line, a visual role per beat, and the manifest stage 05 executes.

## Contents

| Skill | What it does |
|---|---|
| [`story-and-shots/`](story-and-shots/README.md) | Plan an Atlas episode shot by shot from the locked script, the G-VO vo-manifest, and the raw assets collected in stage 03: one beat per VO line, visual role (map/still/data/rel) per beat, VO-word triggers, continuous Vox zoom, Rel transitions, and a gated shot manifest. Use after raw assets exist and before video creation or contact sheets. |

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

Example: `20261225-baghdad-story-and-shots-shot-plan-v1.0.1.md` (in `story-and-shots/result/`).

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: sequential, after 03-raw-asset.** The shot plan waits for script, VO timing and real assets. It is the gate that unlocks the parallel shot lanes of 05-video-creator.

Full order (sequential / parallel / final): root `README.md`.
