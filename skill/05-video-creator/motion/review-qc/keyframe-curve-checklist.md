# Gate G-EFFECT — keyframe/curve review checklist

Run on effect declarations + sequential frames (0/0.5/1) before
assembly. [TEST] rows report only, except false-claim rows
(unknown kind, no trigger, no data, claimed-but-absent effect)
which FAIL. Script: `scripts/effect_check.py`; fixtures:
`python3 -I tests/run_fixtures.py`.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Declaration complete | script | known kind, trigger word, driving data, positive duration |
| 2 | Data-driven, not pasted | MANUAL | split/wash/hatch visibly from mask; labels after split; no pasted-label claim |
| 3 | One lit point | MANUAL | named party saturated, others dim; no two large effects per beat [TEST] |
| 4 | Curve discipline | script + MANUAL | easing by role, linear only mechanical [TEST warn], one clock, easing once |
| 5 | Duration tokens | script | far-from-token duration carries written reason [TEST warn] |
| 6 | Tells | MANUAL | no circular wash, pulsing pin/chase, inset over still, invented duration |
| 7 | Anti-slide | MANUAL | map differs from previous beat or carries effect/move/reason |
| 8 | Not-in-engine honesty | MANUAL | contact-pop/rout-in-beat/punch-in/parallax/cadence/boiling marked [NOT IN ENGINE] until connected + verdicted |
| 9 | Sequential proof | MANUAL | 0/0.5/1 frames from real base/locked assets, diffed vs locked reference |
| 10 | Mid-frame truth | MANUAL | frozen fraction-0.5 frame reads as true data (beegnyc 25 trial); an interpolated state that never existed is labelled schematic or dissolved, never presented as a snapshot [TEST] |
| 11 | Counter mechanics | MANUAL | tabular digits, reserved width, no overshoot on serious numbers [TEST, beegnyc 35] |
