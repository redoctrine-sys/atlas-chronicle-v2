# Gate G-AUDIO — BGM/SFX review checklist

Automatic items run by `creator/scripts/cue_check.py --cues <cues.json>`
and `scripts/ledger_check.py --manifest <credits-manifest.json>
--assets-dir <audio folder>`. Exit code 1 on any automatic FAIL.
G-AUDIO never passes in full while the manual listening item is open,
even when every automatic item passes.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Need decision recorded | MANUAL | bed / SFX / silence decided per lane with case reason before searching |
| 2 | Cue triggers pointable | script + MANUAL | every cue anchored to a line ID with a beat trigger; cue in seconds, duplicate anchor+kind, or missing description FAILs |
| 3 | SFX density [TEST] | script | episode cues within 6/minute and 1 per 5 s when cue seconds are supplied; without seconds the count is reported, not judged |
| 4 | Licence ledger complete | script | every music/SFX entry has source, licence, URL, sha256 matching the file; missing or mismatched FAILs |
| 5 | Attribution exact | script + MANUAL | CC BY / attribution entries carry exact credit text for closing card + description; empty attribution on an attribution licence FAILs |
| 6 | Content ID checked | MANUAL | marker read on each chosen track page; a marked track kept only with its licence certificate recorded |
| 7 | VO protection measured | MANUAL (assembly stems) | VO at least 6 LU above bed per VO window; bed 18-22 LU under VO working target; SFX/window figures [TEST] reported |
| 8 | Designed silence placed | script + MANUAL | every `HENING` cue anchored with duration; episode 2+ silence only at act boundaries / heaviest punches |
| 9 | Ambience plausible | MANUAL | room tone under the whole cut, no digital silence, no audible modern elements for period/place |
| 10 | Skipper listening test (G-HUMAN) | HUMAN | bed heard under its segment, SFX heard in cue context under real narration; result recorded as heard |
| 11 | Mute / SFX-only / VO+BGM passes [TEST, beegnyc trial proposal] | MANUAL | three passes heard before lock; findings recorded, no dB figure from tutorials becomes a gate. Does not hold G-AUDIO pending Skipper's verdict |
| 12 | Per-window VO-bed distribution [TEST] | MANUAL (assembly stems) | min/p10/median reported, minimum at least 6 LU; one canonical meter, cross-check tolerance written |
| 13 | Spotting + no-music test [TEST, beegnyc] | MANUAL | spotting sheet per act before search; one segment heard without music before lock |

The agent does not listen: numbers (density, ledger, measured LU
relations from assembly stems) are agent evidence; taste is Skipper's
ear at item 10.
