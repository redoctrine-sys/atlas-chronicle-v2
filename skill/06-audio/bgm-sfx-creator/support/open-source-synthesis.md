# Open-source synthesis — 2026-12-25 [TEST]

Concepts adopted, tools not installed, no music downloaded.
Engagement checked 2026-12-25 on the project pages.

| Source | Stars | Licence | Adopted concept | Lane |
|---|---:|---|---|---|
| pyloudnorm | 805 | MIT | per-VO-window loudness distribution (min/p10/median), one canonical meter | review-qc |
| Silero VAD | 10,981 | MIT | objective speech windows only when VO onsets are missing; seconds stay in measurement, reported per line ID, version pinned | review-qc |
| REUSE / SPDX | 603 | multi | canonical licence identifiers, orphan check both ways | review-qc |
| librosa | 10,429 | ISC | pre-listening flags only (busy bed, possible vocal) — never replaces G-HUMAN; not adopted as a dependency yet | creator |
| beegnyc remainder | — | trial proposal | spotting sheet, layer order, moment leader, no-music segment test, impact diagnostic | creator |

Rejected: Openverse as a source (UNVERIFIED until Skipper adds it
to the verified table; NC/ND/SA never enter), essentia (AGPL +
non-commercial model weights), pedalboard (GPL, mixing is
assembly), ffmpeg-normalize as a tool (mastering is assembly;
only its before/after summary idea), auto-editor silence cutting
(designed silence is a cue), audio-ducking defaults 12-18 dB /
-14 LUFS (conflicted with the 18-22 LU target of that date, replaced
2026-12-29, and with assembly loudness),
generated SFX/BGM packs (generate route locked off), QCTools
whole (preservation scope, GPL).
