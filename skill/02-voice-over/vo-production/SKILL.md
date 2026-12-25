---
name: vo-production
description: "Produce and measure voice-over from a locked Atlas script: run TTS per unit in the locked voice, hold pace against its target, apply the series pronunciation lexicon, and publish vo-manifest.json as the single timing ruler for every downstream stage."
---

# vo-production

Two lanes (Skipper, 2026-12-25):

- **Creator** — making the VO: `creator/vo-rules.md` (the single
  canonical home for voice-over rules), `creator/references/`
  (manifest contract, pace history, superseded), and
  `creator/scripts/vo_manifest.py`.
- **Review/QC** — checking the VO: `review-qc/review-checklist.md`
  (gate G-VO), `review-qc/references/` (recurring defects, ASR gate),
  and `review-qc/scripts/` (`gvo_check.py`, `asr_diff.py`).

This file holds only procedure and gates; rules are not copied here.

## Inputs and outputs

- In: locked script from `01-script/script-forge`, locked voice sheet,
  pace target (`creator/vo-rules.md`).
- Out: one VO file per unit plus `vo-manifest.json`.
- Downstream (shot plan timing, subtitles, BGM/SFX cues, assembly)
  reads the manifest; nothing recomputes timing.
- Not here: choosing/auditioning the voice, rewriting script text for
  duration, BGM/SFX mixing, master loudness (owned by assembly).

## Procedure

1. Confirm the script is locked and the event list was approved (G0);
   VO never runs before that.
2. Apply the series pronunciation lexicon to the TTS text only; the
   canonical script and subtitles keep canonical spelling.
3. Pace test: generate 20 spread units (at least 2 per act, including
   the opening block), measure with `vo_manifest.py`, adjust `speed`
   until aggregate pace is inside the band, then lock `speed`.
4. Generate the full batch: one voice, one `speed`, new folder per
   script version; old VO is never overwritten. The batch gets an
   identity (`--batch-id`); single-line retakes keep batch settings
   and are logged, never a silent re-record (`creator/vo-rules.md`).
5. Rewrite the manifest from the real WAV files; a pre-record manifest
   is never the timing ruler.
6. Run gate G-VO (`review-qc/review-checklist.md`): automatic items by
   `gvo_check.py`, pronunciation by the ASR gate
   (`review-qc/references/asr-gate.md`, diff by `asr_diff.py`),
   listening test by Skipper.
7. Hand the manifest downstream; word timestamps for tagged words are
   completed before final render (`creator/vo-rules.md`).
