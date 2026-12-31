# Review checklist — still (gate G-STILL)

Run per still at generation, then per batch. Findings are MUST-FIX
or SUGGESTION; no score without a Skipper-locked rubric. The
reviewer does not regenerate; the creator does.

| # | Check | How | Pass |
|---|---|---|---|
| 1 | Route + licence | ledger route; originals carry footage-finder proof | no unproven original |
| 2 | One style | batch sheet vs style anchor | no style break / `GAYA` |
| 3 | Named faces | full-size inspection, brief figure list | no frontal/three-quarter named face; side profile allowed, same face and dress across images |
| 4 | Period + glyphs | episode period profile (ST-57) per party; heraldry ST-58; boundary ST-59; glyph + AI-tell scan ST-60 | FAIL = regenerate |
| 5 | Non-graphic + violence IDs | violence-line list exists before generation | consequence, not wound |
| 6 | Artefact honesty | ST-08/ST-09 | no faked artefact/glyph/seal |
| 7 | AI label + ledger | badge present; `log-usage.md` complete incl. failures (ST-64); `qc_glif`/`qc_wajah_bernama`/`qc_anakronisme` all present (ST-61) | missing badge/field = not handed over |
| 8 | Presentation | hard-subject collision, keyword lag ≤1 s, war-still enum; dimensions recorded, no 2:3, crop area ≥ slot (ST-62) | no covered contact/troops; below floor = `RES` |
| 9 | Batch sheet | ST-51 combined gate, all stills verdict-recorded | empty/label-mismatch = FAIL |
| 10 | Manifest | `still_check.py` + credits-manifest/1, unclear licence blocks | machine PASS |
| 11 | [TEST] diagnostics | ST-21/22/23/34/35/38/39/54–56 reported as warnings | never presented as locked, never holds gate alone pending Skipper |
