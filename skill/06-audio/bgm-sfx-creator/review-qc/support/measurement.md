# Measurement method — VO protection [TEST]

Method only; the thresholds (hard gate 6 LU, musik sekitar
13 LU di bawah VO dan paling dekat 10 LU) are rules in `../../creator/audio-rules.md`, and
the VO-window definition lives there too. This method is [TEST]
until it passes a listening test in a real production.

- [TEST 2026-12-25, open-source synthesis: pyloudnorm concept, MIT]
  Gate evidence is a per-VO-window distribution (minimum, p10,
  median of VO-minus-bed), never one integrated average that can
  hide a failing window. Report per line ID: LU VO, LU bed
  (post-ducking stem), difference.
- One canonical meter only (ffmpeg ebur128 unless assembly declares
  another); a second meter may cross-check with a written tolerance,
  never silently replace the number.
- Speech windows come from measured VO onsets; a VAD (e.g. Silero,
  MIT) is only a fallback when onsets are missing, its seconds stay
  in the measurement layer and are reported per line ID, model
  version pinned in the gate report.
- How very short lines are measured is assembly's to fix [pending];
  until then, report them separately instead of silently dropping
  or padding them.
