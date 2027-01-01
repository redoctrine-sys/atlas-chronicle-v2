# Gate G-AUDIO — BGM/SFX review checklist

Two phases, so the gate never waits on assembly while assembly waits
on the gate:

- **G-AUDIO-A (pre-assembly):** need decision, cue list, licence
  ledger, Content ID. Pass = CANDIDATE; the assets may be placed in
  an ANIMATIC premix only.
- **G-AUDIO-B (post-premix):** VO protection per line ID, designed
  silence placement, ambience, attribution placement, Skipper
  listening test. Pass = USABLE. [TEST pending Skipper] Whether
  assembly may mark a render FINAL only with G-AUDIO-B PASS recorded
  in the decision document (otherwise ANIMATIC) is Skipper's
  decision, not settled here.

Rows marked [TEST] are reported and never hold G-AUDIO. A [TEST]
measurement that cannot be read is not a pass either: unreadable or
partial input FAILs as NOT MEASURED (row 3), which is a
data-integrity verdict, not the [TEST] cap holding the gate.

Paths are from the skill root (`skill/06-audio/bgm-sfx-creator/`):
automatic items run by `creator/scripts/cue_check.py` and
`review-qc/scripts/ledger_check.py` (commands in `../SKILL.md`);
fixtures: `python3 -I tests/run_fixtures.py`. Exit code 1 on any
automatic FAIL. G-AUDIO-B never passes while the manual listening
item is open, even when every automatic item passes.

| # | Phase | Item | Runner | Pass condition |
|---|---|---|---|---|
| 1 | A | Need decision recorded | MANUAL | bed / SFX / silence decided per lane with case reason before searching |
| 2 | A | Cue triggers pointable | script + MANUAL | every cue anchored to a line ID with a beat trigger; seconds in a cue, duplicate anchor+kind, missing description, or a dead anchor (with `--vo-manifest`) FAILs |
| 3 | A | SFX density [TEST] | script | Caps READ only, never PASS/FAIL: density from `--onsets` (assembly `sfx_cues.json`, seconds or frame+fps, HENING filtered by kind), densest sliding 60 s window and <5 s pairs reported against the 6/minute and 1-per-5 s trial caps. Data integrity does FAIL: a partially read onsets file (row without readable time, unknown/renamed cue id, kind contradicting the cue list, NaN) is NOT MEASURED, never a pass; a subset of cue ids is fine (scope [TEST pending Skipper]) |
| 4 | A | Licence ledger complete | script | every music/SFX entry in the real `credits-manifest/1` schema has id, sumber, lisensi, lisensi_url, `status: jelas`, a verified-allowlist source (real domain or bare name; mixkit.co/uppbeat.io pass, look-alikes FAIL), and sha256 matching the file under `--assets-dir` (required, recursive orphans both ways, `file` may not escape it, duplicate ids/files FAIL); audio filed as `aset lain`, unknown jenis, NC/ND/SA/GPL in any spelling, as a licence tail, or in `lisensi_url`, a licence form not accepted in full for its source, a `lisensi_url` not matching the licence claimed, or CC BY/CC0 without version FAILs. `ledger_check.py` is the single licence judge; assembly delegates here |
| 5 | A+B | Attribution exact, then placed | script + MANUAL | A: CC BY / attribution entries carry the exact credit text; empty attribution FAILs. B: placement verified in closing card AND description together (`--credit-card` + `--description`; one alone FAILs); before B it is READ, not checked |
| 6 | A | Content ID checked | MANUAL | marker read on each chosen track page; a marked track kept only with its licence certificate recorded |
| 7 | B | VO protection measured | MANUAL (assembly stems) | VO at least 10 LU above bed per VO window (window definition in `../creator/audio-rules.md`, method in `support/measurement.md`); musik sekitar 13 LU di bawah VO, dan mengalir menurut audio-rules, diukur `suara_check.py`; SFX/window figures [TEST] reported |
| 8 | A+B | Designed silence | script + MANUAL | A: every `HENING` cue anchored with duration. B: placement heard — bed/SFX/VO drop, ambience and room tone (when used) continue, -60 dB floor on the music bed only; episode 2+ silence only at act boundaries / heaviest punches |
| 9 | B | Hening digital; suara tempat bila dipakai | MANUAL | no digital silence; room tone / suara tempat tidak wajib, bila ada: rekaman asli berlisensi, no audible modern elements for period/place |
| 10 | B | Skipper listening test (G-HUMAN) | HUMAN | bed heard under its segment, SFX heard in cue context under real narration; result recorded as heard |
| 11 | B | Mute / SFX-only / VO+BGM passes [TEST, beegnyc trial proposal] | MANUAL | three passes heard before lock; findings recorded, no dB figure from tutorials becomes a gate |
| 12 | B | Per-window VO-bed distribution [TEST] | MANUAL (assembly stems) | min/p10/median reported (hard minimum: see row 7); one canonical meter, cross-check tolerance written |
| 13 | A | Spotting + no-music test [TEST, beegnyc] | MANUAL | spotting sheet per act before search; one segment heard without music before lock |

The agent does not listen: numbers (density, ledger, measured LU
relations from assembly stems) are agent evidence; taste is Skipper's
ear at item 10.
