# Recurring assembly defects — claim tests

Each defect was real (v1 history / v2.9 draft, 2026-12-25 research).
A PASS needs the claim test named here, not trust in the builder.
Rules live in `../../creator/assembly-rules.md`.

1. **1-frame segment.** Image not held for the segment duration
   (missing `zoompan=...:d={frames}`) collapses video to one frame.
   Test: per-segment frame count == duration x fps; freezedetect on
   the joined file.
2. **Double onset shift.** Final onsets combined with extra shift
   parameters (`--extra-per-jn`/`--quote-hold`/`--extra-at`) moves
   silence/quote twice. Test: command log shows final onsets used
   as-is; cue seconds equal manifest `fase`.
3. **Concat filter eats the first segment.** ffmpeg concat filter
   dropped/trimmed segment one. Test: uniform `.ts` + demuxer in log;
   joined duration == sum of segments; first block present at 00:00.
4. **Silent intro.** Music track with a silent intro makes a VO-less
   opening near-silent. Test: per-second levels of the assembled
   opening; offset + 1.2 s fade-in recorded per track.
5. **False FINAL.** Placeholder or unledgered asset shipped as FINAL
   — including through the asset-catalog shape, an SFX cue with no
   `asset_id` link, a bed list under an unknown audio key, or a
   status that merely starts with "verified".
   Test: `manifest_check.py --final` with description + credit
   card; ledger and catalog both judged by 05 `ledger_check.py`,
   every used asset entered, attribution in both places
   clean — else `_ANIMATIC` name + reasons in manifest.
6. **Black joins / edge strips.** Black frames at block joins; cream/
   white edge strip where a fullscreen map should reach the edge.
   Test: blackdetect at joins; edge-margin fraction [TEST].
7. **Fallback and duplicate images.** Fallback tier > 0 or the same
   image reused in different contexts slipped into a draft. Test:
   manifest audit counts are 0 before assembly starts.
8. **Text drift.** Manifest/subtitle text != locked script (incl.
   dropped em dashes, sub-2-word lines, TTS lexicon leaking into
   cues). Test: `assembly_qc.py --srt --manifest --script` (SRT vs
   manifest timing/text, manifest vs locked script + sha256) and
   `manifest_check.py --script` before assembly.
9. **Loudness claimed from target.** Reporting loudnorm `output_i`
   or the target figure instead of re-measuring the encoded file.
   Test: ebur128 summary of the final file in the log.
10. **Stale locks regress.** Old card/band/banner/geometry reappears
    in a new sheet. Test: diff against the locked format + previous
    base; only the ordered dimension may change.
11. **A/V drift per segment.** Stream durations differ by more than
    1 frame (+ recorded AAC priming). Test: ffprobe per segment.
12. **Ghost transitions.** Stacked crossfades leave ghosts; Rel
    motion must be code-drawn without crossfade. Test: frame samples
    mid-transition.
13. **Hidden subtitles / skipped Rel.** A fake or misplaced quote
    `fase` hides burned-in subtitles for a whole block, or blocks
    are merged so a Rel transition disappears. Test:
    `manifest_check.py --script` — quote text == script [QUOTE],
    `burn_in:false` only overlapping that fase, blocks == script
    headings.
14. **Measured claim without measurement.** QC reports PASS while
    burn-in, attribution placement, VO binding or block mapping
    was never checked, or CLI expectations quietly replace the
    manifest's. Test: NOT MEASURED items listed, exit 3; "all
    items measured" only with frame evidence + placement files +
    manifest-governed expectations.
