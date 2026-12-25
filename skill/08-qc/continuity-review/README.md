# continuity-review

Stage: `skill/08-qc/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Pre-render continuity QC for Atlas: prepare the QC pack (frame manifest, contact sheets, fact pack, one claim sentence per shot) and judge frame content against story, fact sheet and sibling shots before final render. Verdicts PASS / FIX (one variable) / FAIL per image; hands the verdict list to video-qa.

The rules themselves live in `SKILL.md` (one rule, one home); this
README only explains the folder and points to them.

## Contents

- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — the skill itself: rules, lanes and gates (canonical; this README only points to it)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: how the work is produced
- `result/` — work results produced with this skill (see Results below)
- `review-qc/` — review/QC lane: how the work is checked
- `tests/` — tests for the skill's scripts/gates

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
YYYYMMDD-<episode-or-project>-continuity-review-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-continuity-review-qc-report-v1.3.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
