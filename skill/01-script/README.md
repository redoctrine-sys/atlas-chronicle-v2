# 01-script — Script

## What this stage is

Turns fact cards into a locked, numbered VO script for an episode. Everything downstream (voice-over, assets, shot plan) consumes this stage's locked output, so ambiguity is removed here, not later.

## Contents

| Skill | What it does |
|---|---|
| [`script-forge/`](script-forge/README.md) | Write and revise Atlas episode scripts from fact cards to numbered VO lines ready to lock. |

Each skill folder carries `SKILL.md` (procedure/gates; rules in
its `creator/` home), `VERSION`,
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

Example: `20261225-baghdad-script-forge-script-v4.0.1.md` (in `script-forge/result/`).

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: first, sequential.** Nothing starts before the script; VO (02) waits for the locked script. No parallel lane feeds this stage.

Full order (sequential / parallel / final): root `README.md`.
