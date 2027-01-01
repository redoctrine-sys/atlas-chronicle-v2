# Gate G-STATE — state-machine review checklist

Run on the declared sequence before assembly. Locked violations
FAIL; [TEST] rows report only. Script: `scripts/state_check.py`;
fixtures: `python3 -I tests/run_fixtures.py`.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Rel between blocks | script | every block change passes through a rel state [LOCKED 2026-12-23] |
| 2 | Quote placement | script | verified only + hold 7 s [LOCKED], other value only with `kutipan.vonis_tahan` + `kutipan.tahan_detik` [LOCKED, disetujui Skipper 2027-01-01]; placement act-boundary vs heaviest punch [TEST pending Skipper] WARN, tidak menahan |
| 3 | Silence placement | script + MANUAL | silence exactly 3 s, only at boundary/heaviest, after spoken summary [LOCKED] |
| 4 | Rel five inputs | MANUAL | Background/Rel/Script/Still/Map complete or final render refuses [LOCKED]; opener order = rel-timeline-rules "Pembuka blok": timeline first, then still [LOCKED, disetujui Skipper 2027-01-01]; phase durations [TEST] |
| 5 | Background whole | MANUAL | regenerated whole per episode, title inside generation, no patch/stack [LOCKED] |
| 6 | Rail clean | MANUAL | no year numbers on rail; year in still caption [LOCKED] |
| 7 | Summary over rail | MANUAL | JN over a frozen still only when preceded by rail (timeline) or match-zoom movement [LOCKED, disetujui Skipper 2027-01-01] |
| 8 | One visual per beat | MANUAL | information-beat state legal, four-question test recorded [TEST] |
| 9 | Join purpose | MANUAL | every join purpose declared (04 alasan) or reported + clean cut; Rel only at block change [TEST, beegnyc trial] |
| 10 | Map entry | MANUAL | map enters by hard cut after the held still; no time limit [Skipper 2026-12-29] |
| 11 | Rendered joins = declared joins | MANUAL (script concept [TEST], not in checker) | cut detection on the rendered clip (PySceneDetect BSD-3 / ffmpeg scdet concept) reconciles with the declared join list; extra, missing, or flash joins reported with timecodes [TEST]. Rel transitions are declared joins, not defects. Post-render audit surface only; final freeze/black/cut audit home is 07-assembly/08-qc — this row reports, never duplicates that gate |
| 12 | Freeze/black audit | MANUAL (script concept [TEST], not in checker) | freezedetect/blackdetect report on the rendered clip; designed stillness and quote holds are declared exceptions, undeclared freeze/black reported [TEST]; final audit owned by 08-qc, pointer only here |
