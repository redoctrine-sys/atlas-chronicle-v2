# Open-source synthesis — video QA [TEST 2026-12-25]

Review-side home (detector/tool synthesis judges the rendered
file; moved from creator 2026-12-25, Opus review wrong-room fix).

From `riset-qc-opensource-beegnyc-20261225.md` (read-only research;
nothing downloaded or installed). Stars are a 2026-12-25 snapshot
signal of adoption, not proof of quality or fit; no score without a
rubric. Adopting any dependency needs its own decision.

## Adopted as procedure [TEST]

1. **FFmpeg/ffprobe, already in the render path, is the technical QC
   backbone** — `ffprobe` (container/streams), `blackdetect`,
   `freezedetect`, `silencedetect`, `signalstats`, `scdet`,
   `ebur128`/`loudnorm` measure-only, `astats`, `cropdetect`. One
   existing dependency, timestamped findings, each detector answering
   one narrow claim-testable question. Shipped here as
   `../scripts/video_qc.py` (probe, black/freeze/silence against a
   written whitelist, loudness and edge-margin measurement,
   checked against the 07-assembly report + sha256/bytes [TEST
   pending Skipper ownership undecided; missing/INCOMPLETE
   report = 07-only items NOT MEASURED, measured [LOCKED]
   violation FAILs in 08 whoever owns the check]). Licence:
   main code LGPL-2.1-or-later, optional components can make a build
   GPL-2.0-or-later — the build used is what counts; external
   subprocess use is recorded in the licence log, the binary is never
   bundled or committed.
2. **PySceneDetect (BSD-3-Clause) as a cut-detection comparator** for
   pace/ASL curves, not a single truth: `scdet` first; adopt only if
   `scdet` measurably misses on Atlas continuous zoom/pan. Automatic
   cut lists are always human-verified on a sample.
3. **OpenCV (Apache-2.0) as a measuring tool for chosen frames** —
   frame diff inside freeze ranges, per-shot colour histogram for
   wash/entity consistency, label-edge sharpness for a measured
   small-screen check, contact-sheet assembly. Never a taste judge.
4. **Whisper (MIT code + weights) as a back-transcription ear**:
   transcribe the final file, diff word by word against the locked
   script and subtitles. A word difference is a re-listen list, never
   an automatic FAIL — foreign medieval names are expected mishears.
   Model size / run cost to be tested before it becomes a mandatory
   step. (The ASR pattern and diff tooling are owned by
   `02-voice-over`; pointed to, not copied.)

## Rejected (recorded, do not re-propose without new evidence)

- Single QC/taste score without a rubric written and locked before
  judging — unauditable, and already Skipper's recorded rule.
  Replacement: FAIL/WARN/INFO findings per layer, timestamped.
- VMAF as an episode quality gate — full-reference: it compares a
  distorted video against its perfect reference; an Atlas render has
  no reference outside itself. Sole legitimate role: encode
  regression (upload file vs the same master render), L0/L1 optional.
- PSNR/SSIM/MS-SSIM as a gate — same full-reference reason, weaker
  perceptual correlation; encode regression only.
- Naive detectors without a whitelist as FAIL — Atlas grammar
  deliberately holds stills, designed silence, fades and Rel; a naive
  gate punishes correct decisions and trains the team to ignore QC.
- `blurdetect`/`blockdetect`/broadcast `signalstats` limits as
  absolute gates — painterly stills and flat parchment deviate from
  broadcast norms by design; INFO/WARN relative markers only.
- PySceneDetect/`scdet` as cut truth — continuous zoom and dissolve
  are not hard cuts; human verification on a sample first.
- Whisper as subtitle/VO truth — see above; re-listen list only.
- QCTools as a new dependency — small engagement, GPLv3 GUI, and its
  core wraps FFmpeg filters already available; the idea (per-frame
  graphs, saveable QC report) is taken, the tool is not.
- MediaInfo as a new dependency — redundant against ffprobe for L0.
- OpenCV/ML as taste judge (aesthetic score, retention prediction) —
  no locked rubric, no Atlas training data; adjectives must become
  measurable rules with contrast examples first.
- Importing other formats' numbers as Atlas gates (short hooks, ad
  gaps, large-channel ASL) — trial proposals only, recalibrated in
  Atlas context.
- Retention/CTR as a pre-publication gate — the data exists only
  after publication; episode-1 retention is monitoring only.
- Identity-embedding triage (CLIP/face) — archived generic, not used
  for Atlas (named figures from behind/far/silhouette).

## Trial order [TEST]

Run L0+L1 on one existing final file with a shot-plan-derived
whitelist and count true vs legitimate WARNs; compare `scdet` vs
PySceneDetect vs shot plan on one continuous-zoom block; test a
Whisper diff on one VO block; write the L0–L5 rubric page before any
score exists; take the results to Skipper as one [TEST] package.
