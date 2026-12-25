# G-FOOTAGE — review checklist

Gate before production opens. Rules live in
`../creator/footage-rules.md`; this file only proves them.
[TEST] items report, never hold the gate. A locked-rule violation
FAILs here whoever owns the rule; not measured is NOT MEASURED,
never PASS.

## Machine checks (run, do not eyeball)

1. `candidate_check.py` PASS on the candidate set: 3 candidates or
   supply note, one selected, backup or WARN, medium recorded,
   page URL + licence string on selected/backup, floor respected
   or visible below-floor decision.
2. `footage_ledger_check.py --assets-dir <dir>` PASS on the
   manifest entries: fail-closed licence strings, CC BY attribution
   present, verification record complete, sha256 matches the file
   on disk, display budget, one panel image per event, AI label,
   no `belum-jelas`.
3. Package consistency: every selected/backup file in the decision
   document exists in the package with the same name and sha256;
   no rejected candidate file inside the package; sidecar per file.

## Human checks (signed)

4. Licence read on the file page for selected AND backup, read date
   is the download day. Search snippets were not used as proof.
5. Subject cross-check at full size: variant, geography, signage,
   date, uploader provenance. `ERA`/`SUB`/`AIP` decisions written.
6. Relevance: `klaim_narasi` + `bukti_terlihat` filled per shot by a
   human who saw the selected file; signature + date in the gate
   block. Empty column = shot stays a gap.
7. Hero grid choice recorded when a grid was shown; clip contact
   sheets actually viewed, not first frames.
8. Gap report: every gap has ladder rung + reason; rung 6 proposals
   are addressed to the script owner, not decided here.
9. Reference/production separation: no study file in the package,
   no production asset in the study folder.
10. Atlas panel originals: style verdict (`GAYA`) and anachronism
    label recorded; panel route order was not skipped. The style
    rules themselves live in story-and-shots.

## [TEST] diagnostics (report only)

11. Motion-direction / entry-exit tags present on selected clips.
12. Registry line per source, status in one place.
13. CC BY-SA entries listed as pending Skipper, count stated.

Near-duplicate dhash and relevance columns are NOT MEASURED by
machine; they are human checks 5-6, reported as such, never PASS
by script.

## Verdict

`G-FOOTAGE: PASS / PASS WITH GAPS (n) / NOT YET`. Production does
not open on NOT YET. Replacing a selected asset mid-production
returns to this gate.
