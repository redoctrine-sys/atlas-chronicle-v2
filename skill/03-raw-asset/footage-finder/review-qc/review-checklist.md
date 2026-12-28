# G-FOOTAGE — review checklist

Gate before production opens. Rules live in
`../creator/footage-rules.md`; this file only proves them.
[TEST] items report, never hold the gate. A locked-rule violation
FAILs here whoever owns the rule; not measured is NOT MEASURED,
never PASS.

## Machine checks (run, do not eyeball)

1. `candidate_check.py candidates.json --shot-list shot-list.json`
   PASS (shot list required; empty/unknown shape FAILs): every
   frozen shot present, asset_type in the search spec and in
   `searched_types` (painting-only for a non-painting type is an
   incomplete search), generative only with original-route
   evidence + brief + AI label, 3 candidates or supply note, one
   selected, backup held to the same licence/floor bar, panel slot
   declared, floors not input-lowered, clip duration recorded.
2. `footage_ledger_check.py manifest.json --assets-dir <dir>
   --allowlist allowlist.json` PASS (allowlist required): unknown
   `jenis` FAILs, licence evidence matches the licence class
   (PD/NASA/own-work included), CC BY attribution present, read
   date recorded and not future, sidecar per file present and
   matching, sha256 matches disk, display budget, one selected
   panel image per event (backup declared `peran: cadangan`),
   AI label, no `belum-jelas`.
3. Package consistency: every selected/backup file in the decision
   document exists in the package with the same name and sha256;
   no rejected candidate file inside the package. One combined
   manifest in one folder must pass this CLI and the 06-audio
   ledger CLI; audio files are not footage orphans and vice versa.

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
10. Data saja (LOCKED Skipper 2026-12-28 19:09): keluaran
    daftar calon + bukti lisensi, tidak diterapkan langsung ke
    video; still terpilih masuk lewat kategori `still`
    (inventaris beat `footage-finder` tidak-dipakai, gate 04
    FAIL dipakai).
11. Atlas panel originals: anachronism label recorded. The panel
    route/style rules live in `03-raw-asset/still` +
    `04-shot-plan` (pointed to here); the style verdict is judged
    there / in 08-qc, never PASS by citation from this skill.

## [TEST] diagnostics (report only)

12. Motion-direction / entry-exit tags present on selected clips.
13. Registry line per source, status in one place.
14. [TEST pending Skipper] items listed with counts, never decided
    here: CC BY-SA monetisation, "no known restrictions", jenis
    `clip`, image reuse (footage budget vs 07 duplicate ban),
    panel-floor lock date, frontal contemporary portrait/photo of
    a named figure as evidence, legacy 1204 manifest exemption.

Near-duplicate dhash and relevance columns are NOT MEASURED by
machine; they are human checks 5-6, reported as such, never PASS
by script.

## Verdict

`G-FOOTAGE: PASS / PASS WITH GAPS (n) / NOT YET`. Production does
not open on NOT YET. Replacing a selected asset mid-production
returns to this gate.
