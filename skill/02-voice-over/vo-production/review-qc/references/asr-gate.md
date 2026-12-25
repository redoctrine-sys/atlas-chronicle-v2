# ASR gate — WhisperX + Silero VAD [TEST 2026-12-25]

Adopted from the enrichment review (Skipper verdict 2026-12-25).
WhisperX (BSD-2) and Silero VAD (MIT) are external tools run outside
this repo; nothing is downloaded or installed by this skill. The gate
produces evidence and a re-listen list — the pronunciation verdict
stays with Skipper's ear, and there is no score.

## Tool contract

- In: dry per-unit WAV stems (no BGM), `vo-manifest.json`, series
  lexicon. VAD runs on the dry stem only.
- Run: Silero VAD speech spans per unit (onset/offset, truncated-line
  check, anti-hallucination guard on silence), then WhisperX
  transcription + forced alignment. No diarization (single narrator).
- Record tool name, model, and version in the production log; a
  transcript without its model identity is not evidence.
- Out: transcripts JSON `{id_baris: {text, words[{word,start,end}]}}`
  plus VAD spans, fed to `scripts/asr_diff.py`.

## What the gate checks

1. **Pronunciation diff** — transcript vs locked canonical text
   (`asr_diff.py`): missing/substituted words become READ items,
   lexicon names are called out by name. Zero mispronounced
   names/numbers stays the target (vo-rules); ASR only builds the
   re-listen list, Skipper's ear decides each item.
2. **Word timestamps** — aligned words feed subtitle cues and
   trigger-word timing (zoom landings). They enter the manifest as
   `kata_ts` with `ts_sumber: asr` only after the calibration bar in
   `creator/references/manifest-contract.md` is met; a confident
   timestamp on a wrong transcript is a defect, so diff first,
   timestamps second.
3. **Pace/gap audit** — heard pace from the word span and inter-word
   gaps ≥0.30 s are reported per unit, verifying the [TEST]
   speed 88 + 0.50 s gap candidate and directed gaps with measured
   numbers instead of file durations alone.

## Failure handling

- A unit with no transcript fails the gate run (exit 1); the gate
  never passes blind.
- ASR disagreement on a lexicon name: fix the lexicon entry or
  re-record the unit (single-line retake rules in vo-rules), then
  re-run the diff on that unit.
- Spot-check 3 points of the transcript against the audio before
  trusting the diff (aligner mismatch is resolved before captions
  or timestamps are believed).
