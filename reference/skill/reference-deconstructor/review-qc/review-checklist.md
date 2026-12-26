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
- [ ] Detailed report (rules section 12, LOCKED Skipper
      2026-12-25 21:27 WIB): question and sample, complete
      measurements in tables, interpretation per finding with
      evidence and confidence mark, comparison, recommendation
      in priority order with smallest test, limitations, do-not
      list. A summary alone FAILs; findings recorded after
      2026-12-25 must be detailed.
- [ ] Machine check passes:
      `python3 review-qc/scripts/reference_check.py ../../episode`

## Additions — output format and claim discipline (rules section 9)
[TEST 2026-12-25 pending Skipper]

Synthesis [TEST 2026-12-25] of beegnyc (trial proposal, not
Atlas rule) and open-source practice; findings checked here are
not rules without Skipper's verdict, and no score is assigned.
Items in this section are reported (WARN) and do not hold
G-REFERENCE until Skipper's verdict — except where they restate
section 12 (detailed report, LOCKED): for a detailed report,
question/sample, confidence marks and the do-not list hold the
gate under section 12, not WARN here.

- [ ] Narrow question, sample manifest (range studied, date,
      version/commit), and counting rules present before
      Measurements; discrepancy tolerance declared in advance.
- [ ] Output format of the mode present: video shot table +
      distribution + sequential profile; image palette roles +
      small-size legibility; text counts + argument map +
      disclosure order. A summary without the mode's table is
      reported (WARN) [TEST: does not hold G-REFERENCE].
- [ ] Every finding: Evidence pointer, confidence mark
      ([measured]/[inferred]/[unknown]), fixed-vs-flexible,
      imitate-vs-ignore; do-not list present; dead/failed
      material listed; single-reference findings labelled.
- [ ] No finding restates a [LOCKED] rule as [TEST]; locked
      material is pointed at, not re-proposed.
- [ ] Engagement dated and labelled attention signal; source
      interest recorded; unread parts declared unread.
- [ ] Nothing from the rejected list (rules section 10) used:
      no generate/mimic path, no similarity/quality score, no
      authorship/AI-detection, no readability grade as target.
