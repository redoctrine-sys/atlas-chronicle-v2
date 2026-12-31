# Gate G-LAYOUT — layout review checklist

Run on placed rects + contact sheet before assembly. [TEST] rows
report and never hold the gate; overlap/out-of-frame are data
defects and FAIL. Script:
`python3 -I scripts/layout_check.py --rects <rects.json>`; fixtures: `python3 -I tests/run_fixtures.py`.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Zero label overlap | script | no label rect intersects another label or furniture rect; all rects inside frame, kinds valid, list non-empty |
| 2 | Furniture geometry | MANUAL | inset/legend rects match declared geometry (272 wide family); furniture per zoom follows environment §1A [LOCKED Skipper 2026-12-26 13:46]: no permanent inset/legend on continuous zoom, conditional brief after war/micro cut. Script does not measure 272 |
| 3 | No timeline bar | MANUAL | episode-2+ frame carries no timeline/scroll; timeline only in Rel [LOCKED] |
| 4 | Title/year | MANUAL | title format/scale/aspect locked form, fades to year corner; timing [TEST] reported |
| 5 | Label placement truth | MANUAL | label not on another polity's wash, not covering its pin, one name per place, colour fixed per label class §1H/§1L, above wash, never follows wash colour |
| 6 | Shield honesty | MANUAL | shield = locked flag/CoA game asset per party (home 03-raw-asset/shield shield-rules), 50x61, dual credit fan source + Paradox Interactive; missing party reported, never invented plain shield/default cross/generic crescent; game CoA BELUM VERIFIED is not claimed as period arms |
| 7 | Panel keep-out | MANUAL | panel/still covers no event point/hard subject; data-sheet fullscreen-vs-panel by information amount [TEST] |
| 8 | Safe-area / signalling | script + MANUAL | rects inside declared safe area [TEST warn]; marker only on the next target [TEST, beegnyc] |
| 9 | Small-screen + freeze hierarchy | MANUAL | contact sheet downscaled to phone width: title, year, named label, legend still readable; frozen mid-beat frame hierarchy reads subject first [TEST, beegnyc case 05]. Report only |
| 10 | Label margin | MANUAL | polity label anchor margin (pole distance) recorded where wash geometry exists; hand-moved anchors carry a reason [TEST] |
