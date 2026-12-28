# footage-finder

Stage: `skill/03-raw-asset/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Data saja [LOCKED Skipper 2026-12-28 19:09 WIB "Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?"]: find and prove candidates (archive photos, stock clips, document images, original artwork) per shot — ranked candidate list + licence proof per file + credit record. Tidak diterapkan langsung ke video; still terpilih masuk lewat kategori `still`. Footage assets are not locked as a set (LOCKED Skipper 2026-12-26 13:03 WIB); this search skill is what carries over, each episode searches and proves its own assets. Supporting skill: licence guard and era check for original images; footage is not mandatory in the Atlas format. It does not write the shot plan, generate stills, or assemble video.

Aturan ada di `creator/footage-rules.md` (rumah tunggal); `SKILL.md` hanya
memuat prosedur dan gate. README ini hanya menunjuk.

## Contents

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
YYYYMMDD-<episode-or-project>-footage-finder-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-footage-finder-candidate-set-v1.2.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
