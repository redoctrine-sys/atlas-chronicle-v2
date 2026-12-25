# Atlas classic taste — still and parchment

- Source: Atlas Chronicle own still (Baghdad episode still-v27) and Skipper-approved prologue contact sheet laneH2, measured 2026-12-25
- Licence: Own work, Atlas Chronicle; no external licence
- Episode: umum
- Mode: image
- Target skill: raw-asset
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25, deconstructed with reference-deconstructor
  measure scripts (measure_image.py); study copy kept outside
  this repository, nothing copied in.

## Measurements

- Counting rule declared before measuring: Pillow palette of 6
  colours on 200 px-wide downscale, luminance histogram full frame.
- Still 1920x1088 (measure_image.py): olive-brown palette
  #655e37 19.8%, #343217 19.0%, #4a4725 17.4%, #574e27 17.0%,
  #797251 16.0%, #979173 remainder; aspect 1.765.
- Approved prologue contact sheet 1920x2364: parchment creams
  #d6c8a6 21.8%, #ecd4a9 19.8%, #f2dcb1 11.4% against ink brown
  #4b3c2a 21.7%; mean luminance 162.88/255, bright share 54.0%,
  dark share 13.4%.
- Discrepancy: single still reads dark olive (painting), sheet
  reads bright parchment (map/data panels); classic taste is the
  alternation, neither alone. OCR not run, tesseract absent.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Classic taste alternates dark olive painting stills with bright parchment map/data panels; bright share 54.0% on the sheet vs dark olive still. Evidence: region 1920x2364 px contact sheet
- [TEST pending Skipper] Ink brown #4b3c2a at 21.7% is the dark anchor Vox gets from teal and Fern from grey; keep it ink, not a colour pop. Evidence: region 1920x2364 px contact sheet
- [TEST pending Skipper] Still palette has no saturated accent colour in top 6; accents must come from code-drawn wash/blocks, measured separately. Evidence: region 1920x1088 px still

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from this source enters Atlas output or this repo
unless its licence above explicitly allows it and the credit is
recorded in the episode credits manifest.
