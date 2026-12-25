# Gate G-VO — voice-over review checklist

Automatic items run by `scripts/gvo_check.py --manifest <vo-manifest.json>
--vo-dir <VO folder> [--jendela-film <min,max>] [--leksikon <file>]
[--uji-dengar <3 ids> --pendengar user]`. Exit code 1 on any automatic
FAIL. G-VO never passes in full while manual items are open, even when
every automatic item passes; the script says so in its summary.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Completeness and sha256 | script | every unit file exists, sha256 matches manifest |
| 2 | Uniform format | script | same sample rate/channels/sample width on all files |
| 3 | Pace in band | script | aggregate script rate within ±band (default 5%) of target 2.20 words/s, canonical basis |
| 4 | Total duration gate | script | speech + designed gaps ≤ film window upper bound; leftover non-speech budget reported; no window = recorded, not judged |
| 5 | Gaps both sides | script | every script gap note recorded as designed gap; measured gap filled (assembly completes inserted-gap measurement) |
| 6 | Lexicon pronunciation | MANUAL (ASR + confirm) | units containing lexicon entries listed; word-level ASR on them: 0 mispronounced, recorded in production log |
| 7 | Skipper listening test | HUMAN | 3 sampled units — first, climax (largest gap/marked), last, plus a what-if unit when present — heard and recorded |
| 8 | Batch identity + retake log [TEST] | script | header batch recorded, one batch across units (mixed batch FAILs), retakes logged with reason |
| 9 | Normalisation lane + gap stats [TEST] | script | per-unit RMS within ±0.5 dB of batch median (outside = warning); gap/onset statistics reported, tails ≥1.5 s listed |
| 10 | ASR gate [TEST] | script + MANUAL | WhisperX/VAD transcript diff vs locked script (`references/asr-gate.md`, `scripts/asr_diff.py`): re-listen list cleared by Skipper's ear; heard pace/gaps audit the speed 88 + 0.50 s candidate |

The agent does not listen: numbers (pace, duration, ASR) are agent
evidence; how the voice sounds is Skipper's ear (or a labelled
cross-check inference).
