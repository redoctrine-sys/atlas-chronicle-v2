# Gate G-CAMERA — camera review checklist

Run on shot data + sequential frames before assembly. Rows marked
[TEST] are reported and never hold the gate, except data-integrity
rows (undeclared move, dead trigger word)
which FAIL as NOT MEASURED / false claim. Feel is Skipper's eye.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Move declared per beat | MANUAL | centre, numeric `zoom.dari_km`/`ke_km` [disetujui Skipper 2027-01-01], move kind, trigger word in shot data; no region/tactical category in new data [LOCKED 2026-12-25] |
| 2 | Zoom depth vs base | MANUAL | upscale softness declared, not hidden; 5–8x/3840 px figures WARN only [TEST] |
| 3 | Empty map duration | MANUAL | principle [LOCKED 2026-12-24]; >3 s warn, >6 s written reason [TEST numbers pending Skipper] |
| 4 | One slow move | MANUAL | one move per transition, zoom on place word, still on event word [TEST] |
| 5 | No same framing twice | MANUAL | map framing differs from previous beat; content alternates [TEST] |
| 6 | War->micro join | MANUAL | clean cut; no zoom-through faking contact [LOCKED] |
| 7 | Smooth zoom | MANUAL | eased full-rate zoom, no stepping [LOCKED] |
| 8 | Return framing | MANUAL | same region returns on same base/framing; region change zooms out first [TEST, beegnyc] |
| 9 | Not-in-engine honesty | MANUAL | push-through / punch-in / parallax marked [NOT IN ENGINE] or verdicted test, never claimed as rendered |
| 10 | Zoom path declared | MANUAL | start/end viewport + curvature in shot data; centre and width interpolate as one path [TEST] |
| 11 | Speed report | MANUAL | peak zoom/pan rate printed per move; no threshold claimed [TEST] |
| 12 | Label ramp | MANUAL | labels/roads ramp with frame span during the zoom (camera-rules, model 30s); not held until settle on model-30s beats |
| 13 | Zoom anchor readable | MANUAL | `jangkar_lokasi` named in shot plan (§1B) is readable in the stopped frame [LOCKED 2026-12-26] |