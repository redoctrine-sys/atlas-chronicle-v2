---
name: reference-deconstructor
description: "Break an outside reference in one of three modes — video, image, or text (article, script, repository, document) — into findings grouped by episode and target skill, shelved under reference/episode/ (raw cards, result findings) with licence and trial status. It never copies source material raw and never turns a finding into a rule; only Skipper's verdict does that, in the target skill's home."
---

# reference-deconstructor

Two lanes (Skipper, 2026-12-25):

- **Creator** — deconstructing: `creator/reference-rules.md` (the
  single canonical home for these rules; every rule dated and
  statused), `creator/references/superseded.md`.
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-REFERENCE), `review-qc/references/recurring-defects.md`,
  and `review-qc/scripts/reference_check.py` with
  `tests/run_fixtures.py`.

Status words: findings are `[TEST pending Skipper]` trial
proposals until Skipper's eye/ear verdict; a verdict is recorded
on the entry and the adopted rule is written in the target
skill's home, never here. No score without a rubric locked by
Skipper.

## Procedure

1. Name the episode, mode (`video`, `image`, or `text`) and target
   skill(s) before opening the source;
   one entry, one home (`reference/episode/<episode>/raw/<target-skill>/`
   card, findings in `.../result/<target-skill>/`),
   cross-pointers in `reference/CATALOG.md` only.
2. Record source and licence first; unknown licence = study only.
3. Deconstruct in the entry's mode (rules §7): video as a timed
   sequence, image as one whole frame, text as structure,
   argument and language style. Precision (rules §8 [TEST]):
   measure first (`## Measurements` before `## Findings`), two
   tools for the same measurement with discrepancies flagged,
   every finding ends with an `Evidence:` pointer (timestamp,
   pixel region, or line); no evidence fails the gate. Output
   format per mode, counting rules declared before measuring,
   and claim discipline (confidence mark per finding, dead/failed
   material kept, single-reference labelled) are rules §9
   [TEST 2026-12-25 pending Skipper], synthesised from beegnyc
   (trial proposal, not Atlas rule) and open-source practice;
   §10 lists what that synthesis rejected and why (no
   generate/mimic path, no score, no AI-detection). Findings
   per target skill: technique, structure, numbers with their
   origin. No verbatim copying.
4. Mark every finding `[TEST pending Skipper]`; list conflicts
   with locked rules instead of resolving them silently.
   The report delivered for verdict is detailed, never a summary
   alone (rules §12, LOCKED Skipper 2026-12-25 21:27 WIB):
   question and sample, complete measurements in tables,
   interpretation per finding with evidence and confidence mark,
   comparison across sources and consultants, recommendation in
   priority order with the smallest test, limitations, do-not
   list. Declare `Detailed report: yes` in the header; the
   checker FAILs a detailed report missing a section, and every
   findings file recorded after 2026-12-25 must be detailed.
5. Gate G-REFERENCE: entry complete, licence recorded, status
   honest, catalog updated, machine check passes.
6. On Skipper's verdict: record it on the entry; adopted findings
   move as rules into the target skill (its changelog), rejected
   ones stay marked rejected here.

## Commands

```text
python3 review-qc/scripts/reference_check.py ../../episode
python3 tests/run_fixtures.py
```


Measure first per mode with the visual venv python (system
python reads installed visual tools as NOT MEASURED):
`~/workspace/tools/atlas-visual-venv/bin/python creator/scripts/measure_video.py|measure_image.py|measure_text.py`.
Findings cite that JSON output as evidence; each script lists
its `not_measured` dimensions.
