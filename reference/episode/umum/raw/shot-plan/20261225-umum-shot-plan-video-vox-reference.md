# Vox — stepped annotation over held graphic

- Source: Vox, 'The wall of eyes trained on the US - Mexico border' (YouTube, 322 s), first 180 s measured 2026-12-25, study download outside repo
- Licence: Copyrighted video; study only, nothing copied
- Episode: umum
- Mode: video
- Target skill: shot-plan
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25, deconstructed with reference-deconstructor
  measure scripts (measure_video.py); study copy kept outside
  this repository, nothing copied in.

## Measurements

- Counting rule declared before measuring: ffmpeg scdet cuts at
  threshold 10, cross-checked at threshold 20; first 180.01 s of
  640x360 study copy.
- measure_video.py t10: 88 shots, mean 2.046 s, median 1.397 s,
  min 0.041 s, max 20.563 s, 29.0 cuts/min, loudness -14.65 LUFS.
  First cuts at 1.71, 4.55, 5.92, 7.47, 8.68, 9.93 s, then a
  9.09 s hold to 19.02 s.
- measure_video.py t20: 64 shots, median 1.606 s, 21.0 cuts/min.
- Discrepancy: t10 counts highlight/annotation steps as cuts;
  editorial median sits between 1.397 s and 1.606 s, both reported.
- Frame at 1:00 (measure_image.py): dark teal #1a3431 28.4%,
  near-white #fdfef8 28.3%, mint #d1fed6 17.1%, mean luminance
  175.25/255, bright share 62.3%.

- Transition measure (frame-diff 5 fps): mean diff 18.73, median
  8.9, highest of the set; 258 hard-change samples; 55 gradual
  runs median 1.2 s; zero black frames, luminance min 55.1.
- Shot sequence from contact sheet: aerial, presenter to camera,
  subject interview, wall/vehicle b-roll, numbered title cards
  (1. Aerostats, 2. Raid Towers), night-vision insert.
- VO beat: 80 caption onsets in 180 s, median distance to a cut
  0.7 s, 30/80 within 0.5 s; presenter pieces carry longer holds.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Annotation steps land about every 0.7-1.5 s inside a held graphic (cuts 26.69-35.20 s), the stepped label rhythm Atlas converts to classic plaques. Evidence: 0:26-0:35
- [TEST pending Skipper] One long graphic hold (max shot 20.563 s) carries the map argument while labels step over it; zoom/annotation, not cutting, moves the eye. Evidence: 0:09-0:19 hold
- [TEST pending Skipper] High bright share (62.3%) with one dark anchor colour; Atlas parchment already gives the bright field, dark anchor becomes ink/border. Evidence: region 640x360 px frame at 1:00
- [TEST pending Skipper] Loudness -14.65 LUFS sits above Atlas locked -16 LUFS; technique borrowed, level not. Evidence: 0:00-3:00 loudnorm measure

- [TEST pending Skipper] Sambungan hard cut + stepped graphic, tanpa fade ke hitam (0 black frame); transisi adalah cut atau langkah label. Evidence: 0:26-0:35
- [TEST pending Skipper] Pola urutan shot: aerial, presenter, subjek, b-roll, kartu judul bernomor — struktur daftar bernomor yang Atlas ganti rel/arc. Evidence: 1:00-2:00 contact sheet tile 6-7
- [TEST pending Skipper] Hubungan shot-VO longgar dibanding Fern: median 0.7 s onset ke cut, presenter menahan shot. Evidence: 0:08-0:22 onset 8.41, 13.37, 16.25 s

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
