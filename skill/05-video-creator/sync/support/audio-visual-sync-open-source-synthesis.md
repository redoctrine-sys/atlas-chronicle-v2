# Audio-visual sync — open-source + beegnyc synthesis [TEST]

Concepts adopted as [TEST], tools not installed, no code copied.
Engagement checked 2026-12-25 on project/search pages.

| Source | Stars | Licence | Adopted concept | Lane |
|---|---:|---|---|---|
| wavesurfer.js | ~10.5k | BSD-3-Clause | Waveform + regions as the audit surface for trigger-word placement; player not adopted | review-qc |
| WhisperX | ~23k | BSD-2-Clause | Forced-alignment word timestamps as the measured-timing upgrade path; ASR audits timing, never authors subtitle text | review-qc |
| beegnyc 24 (signaling) | no licence file in source repo — study only | trial proposal | Temporal contiguity (change fires on its word) + spatial contiguity (label near object); coherence — cut text that repeats VO word-for-word outside subtitles | creator + review-qc |
| beegnyc 05 (beats) | no licence file in source repo — study only | trial proposal | Beat answers/opens a question; pulse follows VO sentence length | creator |

Rejected: ASR-authored captions, karaoke word-highlight subtitle
style (plaque style is typography's locked form), cursor-click
beat grammar, sound-reactive zoom as law.
## Deepening 2026-12-25 [TEST]

| Source | Licence | Adopted concept | Lane |
|---|---|---|---|
| ctc-forced-aligner | code BSD-2; default MMS weights CC-BY-NC 4.0 | Forced-alignment concept + digit/name normalisation on a copy; NC weights rejected for monetised production | creator + review-qc |
| Montreal Forced Aligner | code MIT; models CC BY 4.0 / CC0 per source | Commercial-safe aligner path beside the WhisperX English wav2vec2 path; model + weight licence declared, else timing stays estimated | creator + review-qc |
| FFmpeg `freezedetect` | LGPL-2.1+ / GPL by build | Silence-freeze evidence report; not in the checker yet | review-qc |

Sync quality is reported as a delta distribution (median +
worst-decile + estimated-binding count), never a score. Rejected in
this deepening: MMS CC-BY-NC weights for production alignment;
karaoke word-highlight or VO-repeating caption overlays against the
locked subtitle plaque (beegnyc 24 coherence applies to overlay/
data-sheet text, never to mandatory subtitles).
