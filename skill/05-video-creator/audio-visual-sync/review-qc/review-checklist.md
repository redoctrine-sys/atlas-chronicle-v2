# Gate G-SYNC — audio-visual sync review checklist

Run on bindings + cues against the VO manifest before assembly.
[TEST] deltas warn only; dead anchors, absent trigger words, and
overlapping cues FAIL. Script: `scripts/sync_check.py`; fixtures:
`python3 -I tests/run_fixtures.py`. Final subtitle burn-in proof
is 07-assembly's gate, pointed to not repeated.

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
