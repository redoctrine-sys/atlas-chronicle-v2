# Gate G-SYNC — audio-visual sync review checklist

Run on bindings + cues against the VO manifest before assembly.
[TEST] deltas warn only; dead anchors, absent trigger words, and
overlapping cues FAIL. Script: `scripts/sync_check.py`; fixtures:
`python3 -I tests/run_fixtures.py`. Final subtitle burn-in proof + pemilik burn-in is
07-assembly's gate (`subtitle_dibakar_di: "07-assembly"`,
segmen 05 `subtitle_terbakar: false` kecuali `mode_uji:
true` [LOCKED 2026-12-28 vonis 3]; fps ep2+ 24 vonis 1),
pointed to not repeated.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Trigger exists | script | every binding's trigger word present in its VO line; no dead anchors |
| 2 | Delta measured | script | visual-minus-word delta reported per binding; outside 0–0.3 s warns [TEST] |
| 3 | Estimate honesty | script + MANUAL | proportional timing declared estimated wherever used [LOCKED] |
| 4 | Subtitle cues | script | every VO line has a cue inside its onset..end range (quote-card lines excepted), every cue inside its line's range, zero overlap; cue text, when declared, equals its VO line text [LOCKED] |
| 5 | Quote hiding | MANUAL | subtitle hidden only during quote card; sidecar complete (assembly gate) |
| 6 | Contiguity audit | MANUAL | sampled lines: visual change within one word after key word [TEST, beegnyc] |
| 7 | Silence picture | MANUAL | no picture change inside designed silence except declared rail/quote state |
| 8 | Accent hold | MANUAL | accent-word visual holds 0.8–1.2 s [TEST] |
| 9 | Aligner licence + model | MANUAL | alignment model named with weight licence; NC weights absent; digit-trigger words marked normalised-copy timing [TEST] |
| 10 | Delta distribution | MANUAL (script concept [TEST], not in checker) | median + worst-decile delta and estimated-binding count reported from rendered onsets only (planned onsets = NOT MEASURED); no score, no new gate [TEST] |
| 11 | Silence freeze check | MANUAL (script concept [TEST], not in checker) | inside designed silence, picture change only in declared rail/quote state (freezedetect report as evidence) [TEST] |
