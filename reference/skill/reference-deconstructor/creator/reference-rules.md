# Reference rules — canonical home

Every rule dated and statused. Findings produced under these
rules are `[TEST pending Skipper]` until his verdict.

## 1. Shelves [LOCKED Skipper 2026-12-25]

- References live in root `reference/`: this skill under
  `reference/skill/reference-deconstructor/`, shelves under
  `reference/episode/` grouped by episode (`episode-01-1204/`,
  `episode-02-baghdad/`, `umum/` for cross-episode). Under each
  episode: `raw/` (source reference cards) and `result/`
  (deconstruction findings), both grouped by target skill
  (`script/`, `voice-over/`, `raw-asset/`, `shot-plan/`,
  `video-creator/`, `audio/`, `assembly/`, `qc/`).
- One entry, one home. A reference feeding several skills is
  catalogued once under its main target; `reference/CATALOG.md`
  carries the cross-pointers. Rule bodies are never copied here.

## 2. Naming [LOCKED Skipper 2026-12-25]

```text
episode/<episode>/raw/<target-skill>/YYYYMMDD-<episode>-<target-skill>-<mode>-<source-slug>-reference.md
episode/<episode>/result/<target-skill>/YYYYMMDD-<episode>-<target-skill>-<mode>-<source-slug>-findings.md
```

Raw card and its findings share date, episode, target skill, mode
(`video`, `image`, or `text`) and source slug; only the folder
(`raw/` vs `result/`) and suffix (`-reference` vs `-findings`)
differ.

Catalogue cards and findings only. No large files, no episode
assets, no unreleased material on the shelves.

## 3. Entry contract [TEST pending Skipper]

Every entry records: Source, Licence, Episode, Mode, Target skill,
Status, Verdict, recorded date, findings, and a do-not-copy note.
An entry missing any field fails G-REFERENCE; an empty shelf set
is NOT MEASURED, never PASS.

## 4. Licence [TEST pending Skipper]

- Licence is recorded before findings are written.
- Unknown or absent licence = study only: technique may be
  described, nothing copied, nothing redistributed.
- Copyrighted video/article/repo: findings describe technique
  and structure in our own words; no verbatim text, frames,
  artwork, music or code.
- Public-domain / CC material still needs per-file proof through
  footage-finder before it is used as an asset; a reference entry
  is not licence proof.

## 5. Status and verdict [LOCKED Skipper 2026-12-25]

- Findings are trial proposals (`[TEST pending Skipper]`), never
  active rules, however good they look.
- Conflicts with locked rules are listed on the entry, not
  resolved silently; newer [LOCKED] beats older [LOCKED], and a
  [TEST] finding never beats a [LOCKED] rule.
- On Skipper's verdict: record it on the entry with date; adopted
  findings are written as rules in the target skill's home with
  its changelog entry; rejected findings stay marked rejected.
  Status is per finding: a finding tagged [LOCKED] carries its
  own Skipper verdict + date in the bullet, and the checker
  FAILs it otherwise — a [TEST] tag elsewhere in the file
  exempts nothing. The result/ shelf is checked: findings pair
  with their raw card, unknown shelf files FAIL, a raw card
  without findings WARNs.
- No score without a rubric locked by Skipper.

## 6. Workflow position [LOCKED Skipper 2026-12-25]

Reference work enters before the stage it feeds and runs parallel
with research and earlier stages. It blocks only its target
stage's start, never the whole line.

## 7. Three modes [TEST 2026-12-25, Skipper correction 17:32 WIB]

One skill, three modes. The mode is named on the raw card
(`Mode: video|image|text`), in the filename, and in the catalog.
Tools below are a synthesis of open-source practice checked
2026-12-25; all of it is trial proposal, not locked rule, and no
tool code is vendored into this repository.

### Mode video — a sequence in time

Deconstruct: shot list and pacing curve (shot durations, cut
rhythm), transitions, camera movement, VO-to-picture sync,
hook/act structure, music/SFX/silence, moving typography.
Measured first, read second: cut detection gives the timeline,
keyframes are then deconstructed with mode image.

- PySceneDetect (BSD-3-Clause) — shot/cut detection, scene list.
- ffmpeg/ffprobe (LGPL/GPL by build; external tool only) — probe,
  scdet cut detection as cross-check, keyframes, contact sheets.
- faster-whisper / Whisper (MIT) — transcript with word timing.
- librosa (ISC) — tempo, beat, audio energy curve.
- OpenCV (Apache-2.0) — motion scoring, optical flow.
- Reverse-any-video (MIT) — pattern only: probe, cuts, keyframes,
  style-spec structure. Deconstruct style, never copy content.

### Mode image — one frame, whole

Deconstruct: composition (grid, hierarchy, negative space),
palette with proportions, light/contrast, static typography,
metadata/provenance, near-duplicates. No time dimension.

- colorgram.py / Color Thief (MIT) — dominant palette + shares.
- ExifTool (Artistic/GPL; external tool only) — EXIF/IPTC/XMP
  metadata and provenance.
- Tesseract (Apache-2.0) — OCR of text inside the image.
- ImageHash (BSD-2-Clause) — perceptual hash, duplicate check.
- OpenCV / scikit-image (Apache-2.0 / BSD-3-Clause), Pillow
  (MIT-CMU) — edges, saliency, histogram, luminance.

### Mode text — writing: article, script, repository, document

Deconstruct: structure (sections, order, openings/closings),
argument (claim, evidence, counterpoint), language style
(sentence length, register, recurring patterns), and for a
repository also folder/rule organisation. Findings paraphrase
technique in our own words; short quoted fragments only where
the licence allows and the point needs the exact wording.

- trafilatura (Apache-2.0) — main-text and metadata extraction
  from web articles.
- Mozilla Readability (Apache-2.0) — article isolation in JS.
- pandoc (GPL-2.0-or-later; external tool only, never vendored)
  — document format conversion to a readable text form.
- Structure/argument/style reading is done by the deconstructor;
  extraction tools give clean text, they do not give findings.

### Bridges between modes

- Video keyframes are deconstructed with mode image.
- A video transcript or an image's OCR text may feed mode text
  for structure/style, catalogued as its own entry only when it
  feeds a different target skill; otherwise it stays a finding
  on the parent entry (one entry, one home).
- Numbers from tools carry their origin; a vision/reading pass
  gives meaning. Numbers without reading are dry, reading
  without numbers invents.

## 8. Precision: measure first, evidence per finding [TEST 2026-12-25, Skipper approval 17:36 WIB]

Trial proposal, not locked rule, until Skipper's verdict on
worked entries.

- **Measure first, interpret second.** Tool numbers are recorded
  in a `## Measurements` section before `## Findings` is written:
  video cut list/pacing/word timing, image palette shares/
  histogram/OCR positions, text extraction/section and sentence
  counts. A vision or reading interpretation cites the measurement
  it rests on; an interpretation with no measurement under it is
  an impression, marked as such, never a finding.
- **Two tools for the same measurement.** Where a second tool can
  measure the same thing (PySceneDetect vs ffmpeg `scdet`,
  colorgram vs Color Thief, trafilatura vs Readability), run both.
  A disagreement is flagged on the entry (`Discrepancy: ...`),
  never averaged away silently; the finding resting on a disputed
  measurement says so. Where only one tool exists, the measurement
  is marked `single-source`.
- **Every finding points at its evidence.** Each finding bullet
  ends with `Evidence:` naming where in the source it was seen:
  video a timestamp or range (`Evidence: 00:42-00:47`), image a
  pixel region (`Evidence: region x=120-640 y=80-300 px`), text a
  line or short quoted fragment where the licence allows
  (`Evidence: line 132`). A finding without an evidence pointer
  fails G-REFERENCE in the machine checker. `Evidence: NOT
  MEASURED` is honest bookkeeping for entries catalogued before
  this rule; it also fails the gate until the entry is re-measured
  — it never passes as evidence.
