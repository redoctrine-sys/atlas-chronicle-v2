# HistoryMarche — one continuous map move

- Source: HistoryMarche, 'The Desperate Stand That Saved Europe: Siege of Vienna 1683' (YouTube, 2035 s), first 180 s measured 2026-12-25, study download outside repo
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
  threshold 10, cross-checked at threshold 20 and by raw scdet
  score dump; first 180.00 s of 640x360/30fps study copy.
- measure_video.py t10 and t20 identical: 1 shot, 0 cuts,
  0.0 cuts/min, loudness -15.90 LUFS, true peak +0.09.
- Verification: 5400 frames read, maximum scdet score 1.54 at
  0.033 s, next 0.841 at 175.0 s; zero cuts is real, not a parse
  failure. Discrepancy: none between tools; contact sheet holds
  1 tile because shot_count is 1.
- Frame at 1:30 (measure_image.py): slate #3d4a63 23.4%, olive
  #70785c 17.7%, brick #7b4b42 17.2%, red #be4e45 13.6%, mean
  luminance 110.39/255, bright share 1.2%, dark share 5.1%.

- Transition measure (frame-diff 5 fps): mean diff 4.69, median
  1.76; hard-change only opening 0.2-0.8 s fade-in; 17 gradual
  runs median 3.8 s (camera travel/zoom over one map).
- Shot sequence: one coloured territory map, portrait cards and
  labels appear over it; no cutaway type in sample.
- VO beat: 72 caption onsets in 180 s over zero cuts; camera
  travel, not editing, marks the beat.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Opening 180 s is one continuous map move with zero hard cuts; camera travel over one map replaces editing. Evidence: 0:00-3:00 single shot, max scdet score 1.54
- [TEST pending Skipper] Portrait cards with labels sit over the coloured territory map inside the same shot; Atlas pop-up stills over world map follow this, in classic plaque form. Evidence: region 640x360 px frame at 1:30
- [TEST pending Skipper] Territory palette is muted slate/olive/brick with bright share only 1.2%; Atlas parchment bright field is the differentiator. Evidence: region 640x360 px frame at 1:30
- [TEST pending Skipper] Loudness -15.90 LUFS close to Atlas locked -16; map narration level transfers directly. Evidence: 0:00-3:00 loudnorm measure

- [TEST pending Skipper] Sambungan gerak kamera 2.4-5.6 s per travel, median gradual run 3.8 s, tanpa hard cut sesudah fade-in. Evidence: 0:42-0:50
- [TEST pending Skipper] Pola shot satu peta + kartu potret di atasnya; pop-up Atlas mengikuti pola ini. Evidence: region 640x360 px frame at 1:30
- [TEST pending Skipper] 72 onset VO tanpa satu pun cut: beat ditandai gerak kamera/label, bukan sambungan. Evidence: 0:00-3:00

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
