---
name: data-sheets
description: "Select and prove Atlas data sheets: sepia scroll, kartu tokoh, family tree, test comparison/timeline/chain types, Vox-classic display model, claim states and inset anchor. Stills/vignettes live in still, type in typography, plaque surface in typography."
---

# data-sheets

Two lanes (Skipper, 2026-12-25):

- **Creator** — making/selecting the material: `creator/data-sheets-rules.md`
  (the single canonical home for these rules; every rule dated and
  statused), `creator/support/superseded.md` (replaced material,
  recorded so it is not revived).
- **Review/QC** — proving it: `review-qc/review-checklist.md`
  (gate G-DATA-SHEETS), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/data_sheets_check.py` with `review-qc/tests/run_fixtures.py`.
- `creator/support/open-source-synthesis.md` holds cross-lane
  synthesis notes [TEST]. `CATALOG.md` is the current locked-only
  inventory of `result/` (49 locked files in three groups:
  family-tree/, scroll-fact/, kartu-tokoh/, Skipper 2026-12-28
  18:09 WIB; a future data sheet may add a new folder group
  with Skipper's verdict recorded in CATALOG + rules + gate,
  18:13 WIB);
  it is evidence, not an active rule.

This file holds only procedure and gates; rules are not copied here.
Status words: [LOCKED Skipper <date>] is Skipper's verdict carried
from v1; [TEST pending Skipper] is a trial/proposal awaiting his
eye/ear verdict and never overrides a [LOCKED] rule; superseded
material lives only in `creator/support/superseded.md`. Newer
[LOCKED] beats older [LOCKED] (2026-12-25). No score without a
rubric locked by Skipper.

## Procedure

1. Choose card type by information shape (figure/event/numbers/date/
   kinship/claims), never by decoration. [LOCKED Skipper
   2026-12-28 18:33 WIB "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree"]
   Kartu tokoh saat tokoh penting pertama diperkenalkan,
   generate baru per tokoh, tokoh sama kartu sama sepanjang
   video; family tree saat silsilah menentukan keputusan,
   generate baru per silsilah, silsilah sama tree sama
   sepanjang video; acuan QC style terkunci §9/§10
   (rules §11, gate-enforced). Numbers/relations verified
   or hedged/empty — never invented to fill a column.
2. Locked cards render as locked; test types/models are marked
   [TEST pending Skipper] on the sheet package.
3. Gate G-DATA-SHEETS: machine check + sheet proof at final size.

## Commands

```text
python3 review-qc/scripts/data_sheets_check.py manifest.json slots.json --assets-dir <dir>
python3 review-qc/tests/run_fixtures.py
```

Gate G-DATA-SHEETS does not pass on missing, empty, or unrecognised-shape
input, and does not pass on BELUM/undecided items presented as done.
Taste verdicts are Skipper's; this skill marks them
[TEST pending Skipper] instead of deciding them.
