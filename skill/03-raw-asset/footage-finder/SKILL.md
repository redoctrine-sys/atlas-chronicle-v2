---
name: footage-finder
description: "Data saja (LOCKED Skipper 2026-12-28 19:09): candidate list + licence proof per file per shot; tidak diterapkan langsung ke video, still terpilih masuk lewat kategori still. Supporting skill: licence guard and era check for original images; footage is not mandatory in the Atlas format. It does not write the shot plan, generate stills, or assemble video."
---

# footage-finder

Two lanes (Skipper, 2026-12-25):

- **Creator** — finding the asset: `creator/footage-rules.md` (the
  single canonical home for footage rules), `creator/support/`
  (source map, provenance registry, output contract, superseded,
  and the checked source-route catalog; routes checked 2026-12-25,
  not verified assets), and
  `creator/scripts/candidate_check.py`.
- **Review/QC** — proving the asset: `review-qc/review-checklist.md`
  (gate G-FOOTAGE), `review-qc/support/recurring-defects.md`, and
  `review-qc/scripts/footage_ledger_check.py`.

This file holds only procedure and gates; rules are not copied here.
`creator/support/` holds cross-lane synthesis notes.

## Inputs and outputs

- In: frozen shot list from the locked script / shot plan (shot ID,
  visual intent, narration claim), the project licence allowlist,
  format spec (frame size, panel slot size), subject fact sheet when
  it exists. An unlocked, still-moving shot list is returned, not
  searched.
- Out (data saja, LOCKED Skipper 2026-12-28 19:09):
  `footage-<slug>.md` decision document (per-shot candidate
  list, rejection table, gap report, gate status), licence
  proof per candidate file, and one credit-manifest entry per
  selected asset. Bukan aset tayang: still terpilih diserahkan
  ke kategori `still` dan masuk video lewat inventaris
  `still` dipakai+ref; inventaris beat `footage-finder` selalu
  tidak-dipakai (alasan data saja), gate 04 FAIL dipakai.
- Panel-image route and still style live in this repo:
  `03-raw-asset/still` still-rules (panel/style) and
  `04-shot-plan` shot-rules (which visual per beat), pointed to
  here. This skill proves licence + era floor for panel
  originals; the style verdict itself is judged under the still
  rules / 08-qc, never re-decided here. The
  `credits-manifest/1` shape used here is the one the 06-audio
  and 07-assembly judges in this repo read.
- Not here: shot planning (story-and-shots), still generation,
  map creation, assembly, style study (reference footage is a
  separate folder and separate rules, `creator/footage-rules.md`).

## Procedure

1. Gate 0 — freeze the shot list; write a one-line search spec per
   shot (asset_type, subject, era, distinguishing variant, medium,
   narration context) and record `searched_types` actually searched.
   Record allowlist + format spec in the output document. The frozen
   shot list and the project allowlist are required gate inputs:
   missing, empty, or unrecognised-shape inputs FAIL, never skip.
2. Candidate set per shot: at least 3 ranked candidates when supply
   allows, one SELECTED + one BACKUP; thin supply is recorded as a
   fact, never as a reason to lower the floor silently. Run
   `candidate_check.py` on the candidate set.
3. Search by the source map (`creator/support/source-map.md`):
   synonyms, era terms, local-language variants, category walking
   on Commons, 4-dimension stock queries in small reviewed sets.
   Every query that produced a candidate is recorded.
4. Licence verification, subject cross-check, quality floor,
   rejection codes, gap ladder: per `creator/footage-rules.md`.
5. Package: systematic names, sha256 at packaging, licence sidecar
   per file, package index. Files are not re-encoded or trimmed here.
6. Gate G-FOOTAGE (`review-qc/review-checklist.md`): every shot is
   FILLED or GAP-DECIDED, relevance columns signed by a human, and
   both machine checks pass with their required inputs (below).
   Production does not open on BELUM.

## Commands

```text
python3 creator/scripts/candidate_check.py candidates.json --shot-list shot-list.json
python3 review-qc/scripts/footage_ledger_check.py manifest.json --assets-dir <dir> --allowlist allowlist.json
python3 review-qc/tests/run_fixtures.py
```
