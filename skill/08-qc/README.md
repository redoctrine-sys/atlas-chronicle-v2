# 08-qc — QC

## What this stage is

Quality control before and after rendering: continuity-review judges frame content pre-render, video-qa verdicts the assembled file.

## Contents

| Skill | What it does |
|---|---|
| [`continuity-review/`](continuity-review/README.md) | Pre-render continuity QC for Atlas: prepare the QC pack (frame manifest, contact sheets, fact pack, one claim sentence per shot) and judge frame content against story, fact sheet and sibling shots before final render. Verdicts PASS / FIX (one variable) / FAIL per image; hands the verdict list to video-qa. |
| [`video-qa/`](video-qa/README.md) | Post-assembly video QA for Atlas: build the evidence pack (per-shot contact sheets, boundary frames, claim list, detector whitelist) and verdict the rendered file ship / fix (one variable) / cut per shot, with join continuity, technical QC and the four publish blockers before any upload. |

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

Example: `20261225-baghdad-continuity-review-qc-report-v1.3.1.md` (in `continuity-review/result/`).

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: last.** QC runs after assembly (07) and closes the line; nothing ships before QC. Per-shot QC checks may run during production, but the final QC verdict is sequential and last.

Full order (sequential / parallel / final): root `README.md`.
