# Review checklist — gate G-REFERENCE

- [ ] Entry on the right shelf: episode × target skill, one home,
      catalog row present in `reference/CATALOG.md`.
- [ ] Mode named (`video`/`image`/`text`) on card, filename, catalog.
- [ ] Source and licence recorded; unknown licence marked
      study-only.
- [ ] No copied source material: no verbatim text, frames,
      artwork, music, code, or large files.
- [ ] Every finding `[TEST pending Skipper]`; none presented as
      a rule; conflicts with locked rules listed.
- [ ] Numbers carry their origin; no score without a locked
      rubric.
- [ ] Precision (rules section 8 [TEST]): Measurements recorded
      before Findings; same measurement run with two tools where
      possible, Discrepancy flagged not averaged, or marked
      single-source; every finding ends with an Evidence pointer
      (timestamp / pixel region / line). No evidence = FAIL.
- [ ] Machine check passes:
      `python3 review-qc/scripts/reference_check.py ..`
