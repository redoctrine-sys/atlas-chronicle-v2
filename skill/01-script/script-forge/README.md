# script-forge

Stage: `skill/01-script/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Write and revise Atlas episode scripts from fact cards to numbered VO lines ready to lock.

The rules themselves live in `creator/script-rules.md` (one rule,
one home); `SKILL.md` holds procedure and gates only. This
README only explains the folder and points to them.

## Contents

- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — procedure, lanes and gates (rules: `creator/script-rules.md`)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: how the work is produced
- `lint_rules.py` — script lint rules
- `result/` — work results produced with this skill (see Results below)
- `review-qc/` — review/QC lane: how the work is checked

## How to use

1. Read `SKILL.md` first; it defines the lanes, inputs, outputs and
   gates for this skill.
2. Produce in the creator lane and check in the review-qc lane, as
   `SKILL.md` directs. Do not restate its rules elsewhere — point to
   them.
3. Put the work result in `result/` (below), and record any change
   to this skill in `CHANGELOG.md` with a version bump (canonical
   rules in the repository root `README.md`).

## Results

Work results of this skill go in `result/`, named:

```text
YYYYMMDD-<episode-or-project>-script-forge-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-script-forge-script-v4.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
