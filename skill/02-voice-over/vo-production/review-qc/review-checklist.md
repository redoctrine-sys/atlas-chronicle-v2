# Gate G-VO — voice-over review checklist

Automatic items run by `scripts/gvo_check.py --manifest <vo-manifest.json>
--vo-dir <VO folder> [--jendela-film <min,max>] [--leksikon <file>]
[--uji-dengar <ids> --pendengar user] [--uji-pace]`. Exit code 1 on any
automatic FAIL. G-VO never passes in full while manual items 6, 7 and 10
are open, even when every automatic item passes; the script says so in
its summary and prints every manual/deferred item. [TEST] items 11–14
do not hold G-VO pending Skipper's verdict; item 15 is DEFERRED to
08-qc and is not part of G-VO.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Completeness and sha256 | script | every unit file exists, sha256 present and matches manifest; old `baris[]` schema, empty sha256, zero units, partial manifest without `--uji-pace`, or a silent WAV (no onset on a text unit) FAIL |
| 2 | Uniform format | script | same sample rate/channels/sample width on all files |
| 3 | Pace in band | script | aggregate script rate within ±5% band of the episode target recorded in the manifest (episode 1 target was 2.20 words/s; later episodes record their own with origin), canonical basis; band >5% or empty origin FAILs; no target pace FAILs unless the run is an explicit pace test (`--uji-pace`, recorded, never a full pass) |
| 4 | Total duration gate | script | speech + designed gaps ≤ film window upper bound; leftover non-speech budget reported; no window = recorded, not judged |
| 5 | Gaps both sides | script | every script gap note/marker recorded as designed gap (`penanda_jeda` with designed gap 0 FAILs); measured gap filled (assembly completes inserted-gap measurement) |
| 6 | Lexicon pronunciation | MANUAL (ASR + confirm) | units containing lexicon entries listed; word-level ASR on them: 0 mispronounced, recorded in production log |
| 7 | Skipper listening test | HUMAN | at least 3 sampled units — first, climax (largest gap/marked), last, plus a what-if unit when present — heard by `user`/`skipper` only and recorded |
| 8 | Batch identity + retake log [TEST] | script | header batch recorded (missing identity FAILs), one batch across units (mixed batch FAILs), retakes logged with reason; a WAV changed since the previous manifest without a declared `--retake` already fails the manifest rewrite |
| 9 | Normalisation lane + gap stats [TEST] | script | per-unit RMS within ±0.5 dB of batch median (outside = warning); gap/onset statistics reported, tails ≥1.5 s listed |
| 10 | ASR gate [TEST] | script + MANUAL | WhisperX/VAD transcript diff vs locked script (`support/asr-gate.md`, `scripts/asr_diff.py`; zero units compared FAILs): re-listen list cleared by Skipper's ear; heard pace and in-unit gaps audited (0.50 s inter-unit candidate verified on assembled timeline, not here) |
| 11 | Audio-only pass per act [TEST, beegnyc trial proposal] | MANUAL | each act heard without picture; flat, rushed or unclear delivery are findings; text problems are reported to Skipper, never patched here. Does not hold G-VO pending Skipper's verdict |
| 12 | Pulse report per act [TEST, beegnyc trial proposal] | script + MANUAL | per-act (`babak` field) pace, directed-gap count/total and medians reported from manifest statistics; a report, never a gate. Does not hold G-VO pending Skipper's verdict |
| 13 | Same-kind silence audit [TEST, beegnyc trial proposal] | script | three or more consecutive directed gaps of one `jeda_jenis` (units without a gap do not break the run) are reported as a warning; unrecorded kind/function and values outside the `breath\|silence\|curtain\|quote` / `rest\|punch\|transition\|act_boundary` vocabulary are listed; `kata_aksen` words missing from `teks_kanon` warn, accented-unit count reported. Does not hold G-VO pending Skipper's verdict |
| 14 | Small-speaker clarity [TEST, beegnyc trial proposal] | MANUAL | sampled units heard on a small speaker; unclear words are findings (no dB gate; mixing stays in assembly). Does not hold G-VO pending Skipper's verdict |
| 15 | Mute / label = spoken cross-check [TEST, beegnyc trial proposal] | DEFERRED to 08-qc, not part of G-VO | screen labels only exist after the shot plan, which waits on this gate's manifest; pre-render half in `08-qc/continuity-review` (label wording vs `teks_kanon`, `important_names` declared/reported WARN [TEST pending Skipper: holds G-CONT or report-only]); assembled-file half in `08-qc/video-qa` (muted pass, label visible at final size; important name not shown is a publish blocker there); subtitles stay mandatory [LOCKED], never optional |

The agent does not listen: numbers (pace, duration, ASR) are agent
evidence; how the voice sounds is Skipper's ear (or a labelled
cross-check inference).
