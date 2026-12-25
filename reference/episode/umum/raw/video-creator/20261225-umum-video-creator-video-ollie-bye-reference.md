# Ollie Bye — continuous morphing map

- Source: Ollie Bye, 'History of the World: Every Year' (YouTube, 996 s), first 180 s measured 2026-12-25, study download outside repo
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
  threshold 10, cross-checked at thresholds 3 and 5; first
  180.00 s of 640x360 study copy.
- measure_video.py t10: 1 shot, 0 cuts in 180.00 s, loudness
  -20.62 LUFS (music bed, no narration in sample).
- measure_video.py t5: 3 shots, median 34.16 s, 0.67 cuts/min.
  t3: 5 shots, median 7.36 s, max 137.72 s, 1.33 cuts/min.
- Discrepancy: thresholds disagree because there are no editorial
  cuts to count; the map morphs continuously and only large
  territory changes trip scdet. Zero at t10 is the measurement.
- Frame at 1:30 (measure_image.py): white #ffffff 36.2%, ocean
  blue #7293b8 30.7%, near-black #181518 21.0%, mean luminance
  164.81/255, bright share 47.9%.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Zero editorial cuts in 180 s at standard threshold: one continuous morphing map is the whole grammar. Evidence: 0:00-3:00 single shot
- [TEST pending Skipper] Territory change itself is the event; no camera cut, label step or still interrupts the sweep. Atlas borrows continuity for world-map zoom, not the unbroken single shot. Evidence: 0:42-2:18 longest span 137.72 s at t3
- [TEST pending Skipper] Flat white/blue/black palette, no parchment, no furniture; Atlas classic taste is the differentiator, not a copy. Evidence: region 640x360 px frame at 1:30
- [TEST pending Skipper] Loudness -20.62 LUFS music-only bed sits far under Atlas -16 LUFS narration master. Evidence: 0:00-3:00 loudnorm measure

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
