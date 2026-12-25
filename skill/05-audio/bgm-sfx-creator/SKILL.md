---
name: bgm-sfx-creator
description: "Choose and prove background music (bed) and sound effects for an Atlas episode: cue list from beats, library-first selection, licence audit per asset, and Skipper listening gate. Outputs a decision document and credit-manifest entries for assembly; it does not mix or master."
---

# bgm-sfx-creator

Two lanes (Skipper, 2026-12-25):

- **Creator** — deciding the sound: `creator/audio-rules.md` (the
  single canonical home for BGM/SFX rules), `creator/references/`
  (library sources, episode music map, superseded), and
  `creator/scripts/cue_check.py`.
- **Review/QC** — proving the sound: `review-qc/review-checklist.md`
  (gate G-AUDIO), `review-qc/references/recurring-defects.md`, and
  `review-qc/scripts/ledger_check.py`.

This file holds only procedure and gates; rules are not copied here.

## Inputs and outputs

- In: locked script / beat list, production case, target duration,
  VO manifest when it exists (`02-voice-over/vo-production`).
- Out: `bgm-sfx-<slug>.md` decision document (need decision, cue list,
  bed map per act, gate results) plus one credit-manifest entry per
  asset. Assembly places cues from measured VO onsets; cue anchors are
  script line IDs, never seconds.
- Not here: VO production, voice casting, final mixing/mastering and
  the master loudness number (owned by `06-assembly`), tier-1
  synthetic beds and in-app music (source doctrine, not this skill).

## Procedure

1. Gate 0 — need decision per lane (bed / SFX / silence) with the
   case reason recorded (`creator/audio-rules.md`). Silence is a
   valid result; stop there when the case forbids added sound.
2. Cue list from beats: one cue = one sound, anchored to a script
   line ID + offset, trigger pointable in the beat. Designed silence
   is a cue of its own. Run `cue_check.py` on the cue list.
3. Library first: every cue and bed need is searched in the verified
   library table (`creator/references/library-sources.md`) before any
   generate/synthesise idea; those routes are locked off.
4. Bed choice per act: one track per act, mood follows the beat, no
   competing vocals, Content ID marker checked before a track is
   called chosen.
5. Licence audit: every asset gets a credit-manifest entry with
   source, URL, licence, sha256 and exact attribution text when the
   licence requires it. Run `ledger_check.py`.
6. Gate G-AUDIO (`review-qc/review-checklist.md`): licence audit
   clean, VO-protection numbers measured, Skipper listening test
   recorded. No asset is "usable" before this gate.
7. Hand the decision document + manifest entries to assembly, which
   computes cue seconds from measured VO onsets.

## Commands

```text
A=skill/05-audio/bgm-sfx-creator
python3 -I $A/creator/scripts/cue_check.py --cues cues.json
python3 -I $A/review-qc/scripts/ledger_check.py --manifest credits-manifest.json --assets-dir audio/
```
