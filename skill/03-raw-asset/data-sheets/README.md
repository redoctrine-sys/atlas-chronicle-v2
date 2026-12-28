# data-sheets

Stage: `skill/03-raw-asset/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Select and prove Atlas data sheets: sepia scroll, kartu tokoh, family tree, test comparison/timeline/chain types, Vox-classic display model, claim states and inset anchor. Stills/vignettes live in still, type in typography, plaque surface in typography. `result/` holds locked files only (49) in three groups — `family-tree/` (8), `scroll-fact/` (38), `kartu-tokoh/` (3) — Skipper 2026-12-28 17:31/18:07/18:08/18:09 WIB; test types keep [TEST] rules without example files. The three groups are not closed: a future data sheet may be recreated in a new folder with Skipper's verdict, recorded in CATALOG + rules + gate (Skipper 2026-12-28 18:13 WIB).

The rules themselves live in `SKILL.md` (one rule, one home); this
README only explains the folder and points to them.

## Contents

- `CATALOG.md` — catalogue of the material this skill selects from
- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — the skill itself: rules, lanes and gates (canonical; this README only points to it)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: how the work is produced (incl. `creator/support/`)
- `result/` — migrated asset files + work results (see Results below)
- `review-qc/` — review/QC lane: how the work is checked (incl. `review-qc/tests/`)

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
YYYYMMDD-<episode-or-project>-data-sheets-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-data-sheets-data-sheet-selection-v1.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
