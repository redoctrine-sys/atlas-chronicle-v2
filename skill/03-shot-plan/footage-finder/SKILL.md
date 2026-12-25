---
name: footage-finder
description: "Find and prove visual assets (archive photos, stock clips, document images, original artwork) per shot for an Atlas episode: ranked candidate set, licence verification per file on its own page, quality floor, gap ladder, credit-manifest entries. Supporting skill: licence guard and era check for original images; footage is not mandatory in the Atlas format. It does not write the shot plan, generate stills, or assemble video."
---

# footage-finder

Two lanes (Skipper, 2026-12-25):

- **Creator** — finding the asset: `creator/footage-rules.md` (the
  single canonical home for footage rules), `creator/references/`
  (source map, provenance registry, output contract, superseded),
  `creator/assets/` (verified visual-source catalog), and
  `creator/scripts/candidate_check.py`.
- **Review/QC** — proving the asset: `review-qc/review-checklist.md`
  (gate G-FOOTAGE), `review-qc/references/recurring-defects.md`, and
  `review-qc/scripts/footage_ledger_check.py`.

This file holds only procedure and gates; rules are not copied here.
Skill-level `references/` holds cross-lane synthesis notes.

## Inputs and outputs

- In: frozen shot list from the locked script / shot plan (shot ID,
  visual intent, narration claim), the project licence allowlist,
  format spec (frame size, panel slot size), subject fact sheet when
  it exists. An unlocked, still-moving shot list is returned, not
  searched.
- Out: `footage-<slug>.md` decision document (per-shot decision,
  rejection table, gap report, gate status), the asset package
  (selected + backup files, systematic names, sha256), and one
  credit-manifest entry per asset in the exact shape of
  `creator/references/output-contract.md`.
- Until 03 story-and-shots is migrated, the panel-image route
  (original / generate / card), the still style rules, and the
  credit-manifest schema live in the v1 repo skill of that name
  (read-only). This skill points there; it does not copy them.
- Not here: shot planning (story-and-shots), still generation,
  map creation, assembly, style study (reference footage is a
  separate folder and separate rules, `creator/footage-rules.md`).

## Procedure

1. Gate 0 — freeze the shot list; write a one-line search spec per
   shot (subject, era, distinguishing variant, medium, narration
   context). Record allowlist + format spec in the output document.
2. Candidate set per shot: at least 3 ranked candidates when supply
   allows, one SELECTED + one BACKUP; thin supply is recorded as a
   fact, never as a reason to lower the floor silently. Run
   `candidate_check.py` on the candidate set.
3. Search by the source map (`creator/references/source-map.md`):
   synonyms, era terms, local-language variants, category walking
   on Commons, 4-dimension stock queries in small reviewed sets.
   Every query that produced a candidate is recorded.
4. Licence verification on the file's own page, on the download
   day, for selected AND backup. Search-result labels are pointers,
   not proof. No licence statement that can be pointed at = reject.
5. Subject cross-check at full size: variant, geography, signage,
   date, uploader provenance; suspected AI fake-archive is coded
   `AIP`, not argued with.
6. Quality floor and rejection taxonomy (`creator/footage-rules.md`):
   every rejected candidate carries one code in the rejection table.
7. Gap ladder, in order, with the rung and reason written in the gap
   report. A gap is a visible decision, never a silent substitution.
8. Package: systematic names, sha256 at packaging, licence sidecar
   per file, package index. Files are not re-encoded or trimmed here.
9. Gate G-FOOTAGE (`review-qc/review-checklist.md`): every shot is
   FILLED or GAP-DECIDED, relevance columns signed by a human, and
   `footage_ledger_check.py` passes on the manifest entries with
   `--assets-dir`. Production does not open on BELUM.

## Commands

```text
python3 creator/scripts/candidate_check.py candidates.json
python3 review-qc/scripts/footage_ledger_check.py manifest.json --assets-dir <dir>
python3 tests/run_fixtures.py
```
