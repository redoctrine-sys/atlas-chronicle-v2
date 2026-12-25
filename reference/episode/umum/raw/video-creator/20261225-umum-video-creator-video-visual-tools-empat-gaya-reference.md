# Visual deepening tools — four styles reference

- Source: study clips already measured 2026-12-25 (Epic History
  Austerlitz, Fern Kids Who Hacked The CIA, Vox wall of eyes,
  Atlas prologue proof), re-measured with the visual tool stack
- Licence: study only, nothing copied into this repo
- Episode: umum
- Mode: video
- Target skill: video-creator
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25, Skipper order 20:48 WIB to install the
  visual deepening tools: OpenCV 5.1.0.95 headless (Apache-2.0),
  colorgram.py 1.2.0 (MIT), ImageHash 5.0.3 (BSD-2-Clause) in
  ~/workspace/tools/atlas-visual-venv; tesseract 5.3.4
  (Apache-2.0) system package.

## Measurements

- Counting rule declared before measuring: image frame at 60 s
  (Epic 90 s, its 60 s frame is black), video optical flow on
  12 frame pairs 0.5 s apart spread over the clip, Farneback on
  320 px-wide grayscale; phash distance within each pair.
- Image (colorgram top share, mean luminance, Canny edge
  density, Laplacian variance, OCR words):
  Epic #a7a69f 47.7%, lum 140.6, edge 0.0924, lap 3495, OCR 2
  ("AUSTRIAN EMPIRE"); Fern #a3a6aa 41.7%, lum 124.8, edge
  0.0805, lap 1735, OCR 0; Vox #cafcd0 29.4%, lum 175.3, edge
  0.0114, lap 17, OCR 0; Atlas #f0d8aa 35.7% + #c19471 34.3%,
  lum 184.1, edge 0.0920, lap 1855, OCR 20 (subtitle plaque).
- Video optical flow mean magnitude px / direction coherence /
  phash pair distance mean: Epic 1.38 / 0.32 / 2.5; Fern
  4.24 / 0.45 / 17.5; Vox 3.84 / 0.32 / 10.8; Atlas
  0.49 / 0.67 / 2.0.
- single-source per tool; Pillow palette vs colorgram agree on
  dominant family per frame (parchment cream Atlas, grey Fern),
  no discrepancy to average away.

## Findings (trial proposals, not rules)

- [TEST pending Skipper] Atlas camera motion is the slowest and
  most direction-coherent of the four (flow 0.49 px, coherence
  0.67): one slow move per shot is measurable, Fern/Vox motion is editorial stepping (4.24 / 3.84 px). Evidence: 0:00-3:00 flow pairs over each clip
- [TEST pending Skipper] Vox frames are flat graphic (edge
  density 0.0114, Laplacian 17) against textured map/still
  frames (Epic 0.0924/3495, Atlas 0.0920/1855): classic taste
  keeps texture, Vox technique enters as plaque, not flatness. Evidence: 1:00 frames, Epic 1:30
- [TEST pending Skipper] OCR reads Epic map label and Atlas
  subtitle plaque but no text in Fern/Vox sample frames: label
  legibility is checkable by OCR word count per frame. Evidence: 1:00 frames tesseract 5.3.4

## Do not copy

Technique and structure only. No verbatim text, frames, artwork,
music or code from these sources enters Atlas output or this repo.
