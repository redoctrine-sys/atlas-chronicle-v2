# Gate G-AUDIO — BGM/SFX review checklist

Two phases, so the gate never waits on assembly while assembly waits
on the gate:

- **G-AUDIO-A (pre-assembly):** need decision, cue list, licence
  ledger, Content ID. Pass = CANDIDATE; the assets may be placed in
  an ANIMATIC premix only.
- **G-AUDIO-B (post-premix):** VO protection per line ID, designed
  silence placement, ambience, attribution placement, Skipper
  listening test. Pass = USABLE. [TEST 2026-12-25, pending Skipper]
  Assembly marks the render FINAL only with G-AUDIO-B PASS recorded
  in the decision document; otherwise ANIMATIC.

Rows marked [TEST] are reported and never hold G-AUDIO.

Paths are from the skill root (`skill/05-audio/bgm-sfx-creator/`):
automatic items run by `creator/scripts/cue_check.py` and
`review-qc/scripts/ledger_check.py` (commands in `../SKILL.md`);
fixtures: `python3 -I tests/run_fixtures.py`. Exit code 1 on any
automatic FAIL. G-AUDIO-B never passes while the manual listening
item is open, even when every automatic item passes.

| # | Phase | Item | Runner | Pass condition |
|---|---|---|---|---|
| 1 | A | Need decision recorded | MANUAL | bed / SFX / silence decided per lane with case reason before searching |
| 2 | A | Cue triggers pointable | script + MANUAL | every cue anchored to a line ID with a beat trigger; seconds in a cue, duplicate anchor+kind, missing description, or a dead anchor (with `--vo-manifest`) FAILs |
| 3 | A | SFX density [TEST] | script | READ only, never PASS/FAIL: density from `--onsets` (assembly `sfx_cues.json`, seconds or frame+fps, HENING filtered by kind; an unreadable onsets file FAILs), densest sliding 60 s window and <5 s pairs reported against the 6/minute and 1-per-5 s trial caps |
| 4 | A | Licence ledger complete | script | every music/SFX entry in the real `credits-manifest/1` schema has sumber, lisensi, lisensi_url, `status: jelas`, a verified-allowlist source, and sha256 matching the file under `--assets-dir` (required, recursive orphans both ways); audio filed as `aset lain`, unknown jenis, NC/ND/SA in any spelling or in `lisensi_url`, a licence form not accepted for its source, a substring-only allowlist match, or CC BY without version FAILs |
| 5 | A+B | Attribution exact, then placed | script + MANUAL | A: CC BY / attribution entries carry the exact credit text; empty attribution FAILs. B: placement verified in closing card AND description together (`--credit-card` + `--description`; one alone FAILs); before B it is READ, not checked |
| 6 | A | Content ID checked | MANUAL | marker read on each chosen track page; a marked track kept only with its licence certificate recorded |
| 7 | B | VO protection measured | MANUAL (assembly stems) | VO at least 6 LU above bed per VO window (window definition in `../creator/audio-rules.md`, method in `references/measurement.md`); bed 18-22 LU under VO working target; SFX/window figures [TEST] reported |
| 8 | A+B | Designed silence | script + MANUAL | A: every `HENING` cue anchored with duration. B: placement heard — bed/SFX/VO drop, ambience and room tone continue, -60 dB floor on the music bed only; episode 2+ silence only at act boundaries / heaviest punches |
| 9 | B | Ambience plausible | MANUAL | room tone under the whole cut, no digital silence, no audible modern elements for period/place |
| 10 | B | Skipper listening test (G-HUMAN) | HUMAN | bed heard under its segment, SFX heard in cue context under real narration; result recorded as heard |
| 11 | B | Mute / SFX-only / VO+BGM passes [TEST, beegnyc trial proposal] | MANUAL | three passes heard before lock; findings recorded, no dB figure from tutorials becomes a gate |
| 12 | B | Per-window VO-bed distribution [TEST] | MANUAL (assembly stems) | min/p10/median reported (hard minimum: see row 7); one canonical meter, cross-check tolerance written |
| 13 | A | Spotting + no-music test [TEST, beegnyc] | MANUAL | spotting sheet per act before search; one segment heard without music before lock |

The agent does not listen: numbers (density, ledger, measured LU
relations from assembly stems) are agent evidence; taste is Skipper's
ear at item 10.
