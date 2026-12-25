# 02-voice-over — Voice-over

## What this stage is

Produces and measures the voice-over from the locked script and publishes the vo-manifest that later stages time against.

## Contents

| Skill | What it does |
|---|---|
| [`vo-production/`](vo-production/README.md) | Produce and measure voice-over from a locked Atlas script: run TTS per unit in the locked voice, hold pace against its target, apply the series pronunciation lexicon, and publish vo-manifest.json as the single timing ruler for every downstream stage. |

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

Example: `20261225-baghdad-vo-production-vo-manifest-v0.7.1.json` (in `vo-production/result/`).

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: sequential, after 01-script.** VO waits for the locked script. Its locked timing later unlocks two parallel consumers: 06-audio and 05-video-creator/sync.

Full order (sequential / parallel / final): root `README.md`.
