---
name: vo-production
description: "Produce and measure voice-over from a locked Atlas script: run TTS per unit in the locked voice, hold pace against its target, apply the series pronunciation lexicon, and publish vo-manifest.json as the single timing ruler for every downstream stage."
---

# vo-production

Two lanes (Skipper, 2026-12-25):

- **Creator** — making the VO: `creator/vo-rules.md` (the single
  canonical home for voice-over rules), `creator/support/`
  (manifest contract, pace history, superseded), and
  `creator/scripts/vo_manifest.py`.
- **Review/QC** — checking the VO: `review-qc/review-checklist.md`
  (gate G-VO), `review-qc/support/` (recurring defects, ASR gate),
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
   VO never runs before that. Director notes (`jeda=`, `aksen=`, …)
   are filled in before the lock (`creator/vo-rules.md`).
2. Apply the series pronunciation lexicon to the TTS text only; the
   canonical script and subtitles keep canonical spelling.
3. Pace test: generate 20 spread units (at least 2 per act, including
   the opening block), measure the subset with `vo_manifest.py
   --hanya-id <ids> --target-pace <target>` and `gvo_check.py
   --uji-pace` on the aggregate `laju_naskah` (canonical basis,
   the G-VO item-3 basis; a subset sample is not the film —
   use a representative sample or the speed-ratio method in
   `creator/support/pace-history.md`). `speed` is locked only
   after Skipper's ear verdict, never by the band alone.
4. Generate the full batch: one voice, one `speed`, new folder per
   script version; old VO is never overwritten. The batch gets an
   identity (`--batch-id`); single-line retakes keep batch settings
   and are logged, never a silent re-record (`creator/vo-rules.md`).
5. Rewrite the manifest from the real WAV files; a pre-record manifest
   is never the timing ruler. Rewriting carries `kata_ts`/`retake_log`
   forward for unchanged units; a changed WAV needs a declared
   `--retake <ID>:<reason>` or the rewrite fails.
6. Run gate G-VO (`review-qc/review-checklist.md`): automatic items by
   `gvo_check.py`, pronunciation by the ASR gate
   (`review-qc/support/asr-gate.md`, diff by `asr_diff.py`),
   listening test by Skipper.
7. Hand the manifest downstream; word timestamps for tagged words are
   completed before final render (`creator/vo-rules.md`).

## Commands

`--bahasa` and `--speed` are required and explicit (no defaults).
`--napas-dtk` has no default (2.5 s was episode 1 only) and is
required when plain `[NAPAS]` appears; episode 2 = 1.8
[LOCKED, disetujui Skipper 2027-01-01].
`--jeda-antarunit <s>` records the inter-unit gap candidate in
the ruler [TEST pending Skipper]; unset = no inter-unit gap.

```text
V=skill/02-voice-over/vo-production
# pace test on a subset (partial manifest, recorded not gated)
python3 -I $V/creator/scripts/vo_manifest.py --naskah script.md --vo-dir vo/ \
  --hanya-id P01,B1-01,B1-02a,JN1 --bahasa en --speed <candidate> \
  --target-pace <target> --target-asal <origin> \
  --napas-dtk <candidate> --keluar vo-manifest-pace.json
python3 -I $V/review-qc/scripts/gvo_check.py --manifest vo-manifest-pace.json \
  --vo-dir vo/ --uji-pace
# full batch manifest + gate
python3 -I $V/creator/scripts/vo_manifest.py --naskah script.md --vo-dir vo/ \
  --tts-texts tts.txt --bahasa en --speed <locked> --target-pace <target> \
  --target-asal <verdict> --napas-dtk <approved> \
  --jeda-antarunit <approved> --batch-id <id> --keluar vo-manifest.json
python3 -I $V/review-qc/scripts/gvo_check.py --manifest vo-manifest.json \
  --vo-dir vo/ --naskah script.md --leksikon lexicon-<series>.tsv
python3 -I $V/review-qc/scripts/asr_diff.py --manifest vo-manifest.json \
  --transcripts transcripts.json --naskah script.md --leksikon lexicon-<series>.tsv
```

`--leksikon` is optional; leave it out while no lexicon file exists (none
is in the repo yet).
