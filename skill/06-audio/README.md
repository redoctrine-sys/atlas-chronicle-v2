# 06-audio — Audio

## What this stage is

Chooses and proves background music and sound effects for an episode, including the per-asset licence audit.

## Contents

| Skill | What it does |
|---|---|
| [`bgm-sfx-creator/`](bgm-sfx-creator/README.md) | Choose and prove background music (bed) and sound effects for an Atlas episode: cue list from beats, library-first selection, licence audit per asset, and Skipper listening gate. Outputs a decision document and credit-manifest entries for assembly; it does not mix or master. |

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

Example: `20261225-baghdad-bgm-sfx-creator-cue-list-v2.3.1.md` (in `bgm-sfx-creator/result/`).

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: parallel lane.** BGM/SFX choice starts after VO (02) exists and runs in parallel with the 05-video-creator shot lanes; it does not wait for shots, and shots do not wait for it. Assembly (07) waits for both.

Full order (sequential / parallel / final): root `README.md`.
