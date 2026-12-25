# Fern — cold open and stepped reconstruction

- Source: Fern, 'The Kids Who Hacked The CIA' (YouTube, 1384.93 s), first 180 s measured 2026-12-25 from existing study copy
- Licence: Copyrighted video; study only, nothing copied
- Episode: umum
- Mode: video
- Target skill: video-creator
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25, deconstructed with reference-deconstructor
  measure scripts (measure_video.py); study copy kept outside
  this repository, nothing copied in.

## Measurements

- Counting rule declared before measuring: ffmpeg scdet cuts at
  threshold 10, cross-checked at threshold 20; first 180.04 s of
  854x364/25fps study copy.
- measure_video.py t10: 119 shots, mean 1.513 s, median 0.84 s,
  min 0.04 s, max 16.32 s, 39.32 cuts/min, loudness -16.01 LUFS,
  true peak +0.65. First cuts at 3.88, 6.20, 7.84, 10.68 s.
- measure_video.py t20: 58 shots, median 1.60 s, 19.0 cuts/min.
- Prior full-video scene pass (2026-12-02, 1384.9 s): 304 cuts,
  median gap 2.52 s, 13.2 cuts/min, longest static 44.04 s.
- Discrepancy: t10 counts stepped 3D/animation increments as cuts
  (median 0.84 s) where t20 and the prior pass read editorial cuts
  (median 1.60-2.52 s); both reported, not averaged.
- Frame at 0:10 (measure_image.py): palette grey #7d796e 21.6%,
  #938c8b 18.1%, mean luminance 124.77/255, bright share 0.0%.
- Transcript (measure_text.py): 3770 words, 309 sentences, mean
  14.26 words/sentence, median 13, question share 5.83%.

- Transition measure (frame-diff 5 fps, grey 160x90): mean diff
  15.21, median 4.69; 192 samples above hard-change 22; 30 gradual
  runs median 1.1 s (camera moves/dissolves inside 3D scene);
  black frames 46 samples incl. opening 0.0-1.6 s fade-in.
- Shot sequence from contact sheet: 3D reconstruction, document
  highlight, location exterior, archive/news, diagram, crowd —
  type rotates almost every shot.
- VO beat: 82 caption onsets in 180 s, median distance to a cut
  0.5 s, 41/82 within 0.5 s of a cut.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Cold open runs on short stepped shots before the first long hold: 16 shots in the first 56.56 s, then one 16.32 s shot. Evidence: 0:03-0:56 cuts, long shot 0:56-1:12
- [TEST pending Skipper] Editorial pace is roughly one cut per 1.6-2.5 s median, far faster than Atlas prologue median 9.37 s; borrow the cold-open promise, not the cut rate. Evidence: 1:45-1:54 stepped sequence
- [TEST pending Skipper] Palette is desaturated grey with zero bright pixels in the sampled frame; Atlas classic taste keeps parchment brightness instead. Evidence: region 854x364 px frame at 0:10
- [TEST pending Skipper] Narration sentences run long (median 13 words) against Atlas 1-2 sentence VO lines; clinical case-file tone is structure, not sentence length, to borrow. Evidence: line 1 of transcript measure, 309 sentences

- [TEST pending Skipper] Sambungan dominan hard cut/stepped 3D move, bukan dissolve panjang: gradual runs median 1.1 s di tengah 192 sampel hard-change. Evidence: 0:03-0:07
- [TEST pending Skipper] Pola urutan shot rotasi tipe tiap shot (3D, dokumen, eksterior, arsip, diagram); Atlas rotasi peta/still/data-sheet mengikuti prinsip sama lebih lambat. Evidence: 0:00-3:00 contact sheet 12 tile
- [TEST pending Skipper] Shot mengikuti beat VO rapat: 41/82 onset VO dalam 0.5 s dari cut. Evidence: 0:01-0:18 onset 1.52, 4.15, 6.55 s

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
