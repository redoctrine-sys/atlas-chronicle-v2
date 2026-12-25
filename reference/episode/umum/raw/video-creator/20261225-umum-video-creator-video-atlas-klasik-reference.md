# Atlas classic taste — prologue proof

- Source: Atlas Chronicle own prologue proof prolog-baghdad-vo88-540p-20261225.mp4 (Skipper-approved laneH2 model), measured 2026-12-25
- Licence: Own work, Atlas Chronicle; no external licence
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
  threshold 10; full 156.63 s prologue proof, 960x540.
- measure_video.py: 14 shots, mean 11.188 s, median 9.367 s,
  min 4.4 s, max 24.8 s, 4.98 cuts/min, loudness -16.45 LUFS.
  Cuts at 5.40, 9.80, 15.43, 24.53, 48.63, 58.27, 66.87,
  91.67, 100.17, 111.87, 120.83, 130.83, 141.20 s.
- single-source: own render, shot list known (18 VO lines);
  scdet merges stepped zooms inside one shot, so 14 shots under
  18 VO units is expected, not a discrepancy to average away.

- Transition measure (frame-diff 5 fps): mean diff 2.99, median
  0.01; hard-change samples at VO-unit cuts 5.4, 9.8, 15.4,
  24.6, 48.6, 58.2, 66.8, 91.6, 100.2, 111.8, 120.8, 130.8,
  141.2 s plus in-shot label steps; only 2 gradual runs, 0.6 s.
- Shot sequence: world map zoom, still, data sheet, map flashes
  west to east, return to map; type rotates per VO unit.
- VO beat: 18 VO lines over 14 shots; cuts land on unit
  boundaries, zoom lands on the place word inside the shot.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Atlas classic pace is an order slower than Fern/Vox editorial medians (9.37 s vs 1.4-1.6 s): breathing room is the taste, risk is empty-map dwell. Evidence: 0:24-0:48 longest shot 24.8 s
- [TEST pending Skipper] Cuts land on VO unit boundaries, zoom steps inside shots do the annotation work Vox does with label steps. Evidence: 0:48-1:06 two shots carrying zoom play
- [TEST pending Skipper] Loudness -16.45 LUFS inside locked -16 +/-0.5, unlike Vox -14.65 and Ollie -20.62 samples. Evidence: 0:00-2:36 loudnorm measure

- [TEST pending Skipper] Sambungan hard cut antar unit VO, gerak zoom di dalam shot; gradual/dissolve nyaris tidak ada (2 runs 0.6 s). Evidence: 0:05-0:24
- [TEST pending Skipper] Pola urutan rotasi peta/still/data-sheet per unit VO, bukan per detik seperti Fern/Vox. Evidence: 0:48-1:30
- [TEST pending Skipper] Beat VO menggerakkan cut dan zoom: 13 cut scdet untuk 18 baris VO. Evidence: 0:00-2:36

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
