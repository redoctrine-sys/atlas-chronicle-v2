# Four styles compared — findings and classic-taste recommendation

- Source: Four-style comparison from measured entries in this folder: map-based (Ollie Bye, HistoryMarche, Epic History TV), Fern, Vox, Atlas classic assets; all measured 2026-12-25
- Licence: Mixed: external entries copyrighted study-only; Atlas assets own work
- Episode: umum
- Mode: video
- Target skill: shot-plan
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25, deconstructed with reference-deconstructor
  measure scripts (measure_video.py); study copy kept outside
  this repository, nothing copied in.

## Measurements

- Counting rule declared before measuring: same measure_video.py
  scdet t10 on first 180 s of each reference (Atlas: full 156.63 s
  prologue); numbers below are those measurements, re-stated.
- Map-based: Ollie Bye 1 shot 0 cuts/min -20.62 LUFS; HistoryMarche
  1 shot 0 cuts/min -15.90 LUFS; Epic History 2 shots 0.33 cuts/min
  -18.25 LUFS, first cut 143.76 s.
- Fern: 119 shots t10 / 58 t20, median 0.84-1.60 s, 39.32-19.0
  cuts/min, -16.01 LUFS, frame bright share 0.0%.
- Vox: 88 shots t10 / 64 t20, median 1.397-1.606 s, 29.0-21.0
  cuts/min, -14.65 LUFS, frame bright share 62.3%.
- Atlas classic: 14 shots, median 9.367 s, 4.98 cuts/min,
  -16.45 LUFS, sheet bright share 54.0%, ink brown 21.7%.
- Discrepancy: scdet counts stepped animation as cuts for Fern/Vox
  (t10 vs t20 medians differ about 2x); map-based zero/low counts
  verified by score dump for HistoryMarche. Ranges reported.

- Transition comparison (frame-diff 5 fps mean/median): Vox
  18.73/8.9, Fern 15.21/4.69, Epic 7.41/4.32, Marche 4.69/1.76,
  Atlas 2.99/0.01, Ollie 1.06/0.02.
- Gradual-run median duration: Marche 3.8 s camera travel, Vox
  1.2 s, Fern 1.1 s, Atlas 0.6 s (2 runs only).
- VO-onset to cut: Fern median 0.5 s (41/82 within 0.5 s), Vox
  0.7 s (30/80), Marche 72 onsets over 0 cuts, Atlas cuts on
  VO-unit boundaries, Ollie no VO.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Recommendation: keep Atlas cut pace (median 9.37 s) between map-based continuity (0-0.33 cuts/min) and Fern/Vox stepping (19-39 cuts/min); borrow continuity inside the shot, stepping only as label/zoom beats. Evidence: 0:24-0:48 Atlas longest shot vs 0:00-3:00 Marche single shot
- [TEST pending Skipper] Recommendation: from map-based take one-base continuous zoom and visible contact; from Fern take cold-open promise and human consequence close; from Vox take stepped annotation as classic plaques. Evidence: 0:26-0:35 Vox label steps, 0:03-0:56 Fern cold open
- [TEST pending Skipper] Recommendation: classic taste anchor is bright parchment (54.0% bright) plus ink brown, against Fern grey 0.0% bright and Marche muted 1.2% bright; do not darken toward Fern. Evidence: region 1920x2364 px Atlas sheet vs region 640x360 px Marche frame
- [TEST pending Skipper] Recommendation: hold locked -16 LUFS; samples span -20.62 to -14.65, Atlas -16.45 already sits with Fern/Marche narration level. Evidence: 0:00-2:36 Atlas loudnorm measure

- [TEST pending Skipper] Rekomendasi sambungan Atlas: hard cut antar unit + zoom kontinu di dalam shot (pola Atlas/Marche), bukan dissolve dan bukan stepped cut Fern/Vox. Evidence: 0:42-0:50 Marche travel vs 0:26-0:35 Vox steps
- [TEST pending Skipper] Rekomendasi durasi transisi: gerak kamera 2.4-5.6 s ala Marche untuk perpindahan area, cut seketika untuk ganti tipe visual. Evidence: 0:00-3:00 Marche gradual runs
- [TEST pending Skipper] Rekomendasi shot plan: rotasi tipe per beat VO ala Fern/Vox tetapi pada tempo Atlas, satu tipe per unit, tidak dua peta sama berurutan. Evidence: 0:48-1:30 Atlas rotation

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
