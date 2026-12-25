# Epic History TV — continuous map camera

- Source: Epic History TV, 'Napoleonic Wars: Battle of Austerlitz 1805' (YouTube, 1007 s), first 180 s measured 2026-12-25, study download outside repo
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
  threshold 10, cross-checked at threshold 20; first 180.00 s of
  640x360/25fps study copy.
- measure_video.py t10: 2 shots, one cut at 143.76 s, shot
  durations 143.76 s and 36.24 s, 0.33 cuts/min, loudness
  -18.25 LUFS, true peak -1.18.
- Discrepancy: none expected between thresholds for a single
  hard cut; the long first shot is continuous map camera work,
  same pattern as HistoryMarche zero cuts and Ollie Bye zero
  cuts at t10 in this same sample set.
- Frame at 1:30 (measure_image.py): grey #afafa8 25.5%, slate
  #56586f 23.6%, steel blue #677e9c 15.7%, mean luminance
  140.58/255, bright share 5.5%, dark share 2.0%.

- Transition measure (frame-diff 5 fps): mean diff 7.41, median
  4.32; gradual runs 29 median 1.4 s; black samples 81 in the
  character-lineup section; one scdet hard cut at 143.76 s.
- Shot sequence from contact sheet (2 tiles only): battle
  painting pan, then labelled character lineup on black; battle
  map proper starts after the sample window.
- VO beat: captions not retrieved for this sample; relation
  unmeasured here, do not rest a verdict on it.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Map-based grammar is continuous camera over one map: 143.76 s before the first hard cut. Atlas zoom play on one world base follows this, with VO-unit cuts added. Evidence: 0:00-2:23 first shot
- [TEST pending Skipper] Muted grey/slate terrain palette, bright share 5.5%; Atlas parchment field plus wash is brighter and warmer by design. Evidence: region 640x360 px frame at 1:30
- [TEST pending Skipper] Loudness -18.25 LUFS under Atlas locked -16; narration presence is ours to keep. Evidence: 0:00-3:00 loudnorm measure

- [TEST pending Skipper] Sambungan pan lukisan ke lineup tokoh berlatar hitam, satu hard cut 143.76 s dalam 180 s. Evidence: 2:23
- [TEST pending Skipper] Pola urutan pembuka: lukisan pertempuran, lineup tokoh berlabel, baru peta; Atlas prolog membalik urutan ini, peta dulu. Evidence: 0:00-2:23
- [TEST pending Skipper] Hubungan shot-VO sampel ini belum terukur, caption gagal diambil. Evidence: 0:00-3:00 sample window

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
