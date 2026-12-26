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
Status, Verdict, Recorded date, findings, and a do-not-copy note.
An entry missing any field (Recorded included) fails
G-REFERENCE; an empty shelf set is NOT MEASURED, never PASS.
Status vocabulary: `[TEST pending Skipper]`, `[LOCKED …]` with
verdict, or rejected — anything else fails. "Awaiting/pending
Skipper" with a date is still not a verdict.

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
- Unknown/copyrighted licence without a study-only mark fails
  the checker. External source assets keep their credit naming
  (root README external-name exception, pointed to here).
  Pinterest is reference only: twist it, never copy 100%
  [LOCKED Skipper 2026-12-26].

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
  — it never passes as evidence. A per-dimension `NOT MEASURED`
  / `belum diukur` inside Measurements (with other dimensions
  measured) WARNs, never FAILs the whole entry — honest labels
  must not be punished into euphemisms; findings must not rest
  on an unmeasured dimension. Self-referential pointers
  (`line N of this card/result file`) FAIL for entries recorded
  after 2026-12-25 and WARN on older ones.

## 9. Output format per mode, counting rules, claim discipline
[TEST 2026-12-25 pending Skipper]

Synthesis [TEST 2026-12-25] of beegnyc editing-taste (trial
proposal, not Atlas rule) and open-source practice checked
2026-12-25 (patterns only, no code vendored; licences as reported
in the research report, verify the LICENSE file before adopting
any tool). Trial proposal, not locked rule: findings under this
section are not rules without Skipper's verdict, and no score is
assigned anywhere in it (section 5). It answers the missing piece
in section 7: what a finished deconstruction looks like, so a
summary cannot pass as one. Machine enforcement is partial:
for detailed reports the checker verifies sections, table and
confidence marks (section 12); the per-mode output tables of
this section are not machine-verified, so a checker PASS alone
never proves section 9. Numbers proposed by beegnyc or
open-source sources are local trial values, not Atlas gates,
until Skipper judges worked entries.

### 9.1 Before measuring (all modes)

- One narrow question, one sentence, written on the raw card before
  the source is opened ("why does the map stay readable while it
  zooms?", not "Vox style"). Findings that answer no question are
  notes, not findings.
- Sample manifest: source, URL or file identity, date accessed,
  version/commit for a repository, and the exact range studied
  (video timecode range, image file, text lines). A finding outside
  the studied range does not exist.
- Counting rules written before measuring: what counts as a shot,
  whether title/credit cards count, playback speed, what counts as
  one new piece of information, the tolerance inside which two
  tools agree (section 8 Discrepancy is judged against this, set in
  advance, never after seeing both numbers).
- Engagement, if recorded, is recorded as-is with its date and
  labelled attention signal, never evidence that a technique works.
  The source's interest (vendor, agency, platform, SEO) is recorded
  beside it.
- What could not be read is declared not read. An unread source is
  never reconstructed from its title, snippet, or reputation.

### 9.2 Claim discipline (all modes)

- Every finding carries, beside its Evidence pointer (section 8),
  one confidence mark: [measured] tool number under it, [inferred]
  reading of measured material, [unknown] not enough information.
  Inventing a value is worse than writing [unknown].
- Adjectives without a pointer are banned in findings ("dynamic",
  "cinematic", "engaging"). A finding is a testable statement:
  what happens, where, how often, under what condition.
- Dead and failed material stays in: shots/frames/lines that do
  nothing or break the pattern are listed, not trimmed away to make
  the conclusion clean. A pattern and its breaks are both findings.
- One reference yields opinion. A pattern seen in two or more
  references of the same format and absent in one different format
  may be proposed as a candidate pattern [TEST]; anything from a
  single reference is labelled single-reference on the entry.
  Numbers are never imported from another context (ad, short,
  film) as Atlas numbers; they enter only as local trial values.
- Fixed vs flexible: each finding says whether the reference holds
  it fixed or varies it, and what to imitate vs ignore is written
  per finding, not once for the whole source. The do-not list
  (what this reference must not teach us) is a required section.
- Provenance is not truth: metadata or Content Credentials present
  does not prove a claim; absent does not prove fake or AI-made.
- A finding that restates an already [LOCKED] Atlas rule is not a
  finding: the entry points at the locked rule's home instead.
  Reference work must not reopen locked rules by relabelling them
  [TEST], nor claim our own rules as outside findings.

### 9.3 Mode video — output

Measurements, in this order: probe; counting rules; cut list from
two detectors (section 8) with disputed boundaries listed for human
check — cut detection is a measurement, never timeline truth,
least of all under continuous zoom; shot table (one row per shot:
start, end, duration, transition in, camera movement, on-screen
text and its dwell time, VO words over the shot); distribution
(count, ASL, median, longest, percent under 1 s) per segment, not
ASL alone; sequential profile (shot lengths in order per segment);
audio (loudness, silence spans, music/SFX onsets against cuts);
colour flow per shot (dominant palette change between shots);
zoom rate and easing where the camera moves, with the method
named; information density under the counting rule declared in
9.1. A trendline claim must survive the shuffle test: if shuffled
shot lengths wiggle the same way, the structure claim is dropped.
Outliers (long takes) are kept and named as decisions, not trimmed
for a tidy distribution.

Findings rest on a contact sheet of one frame per beat/decision,
timestamped, read mute as a silent story before the video is
re-watched with sound; frames that change nothing are marked dead.
Rhythm and sound conclusions are never drawn from the sheet alone.
VO-to-picture sync is reported as measured offset against the word
timing, not as an impression of tightness.

### 9.4 Mode image — output

Measurements: dimensions and provenance (EXIF/IPTC/XMP, Content
Credentials if present); palette with shares and roles (what each
colour does — ground, entity, accent, text — not a hex list);
histogram/luminance; OCR text with positions; perceptual hash
against near-duplicates; negative-space and hierarchy measured by
named method (region shares, focal point position), not asserted.
Legibility is tested at small size: the frame downscaled to the
sizes viewers actually see, what survives recorded.
Findings cover subject and iconography, depth, brushwork/texture
where relevant, and period accuracy — the last as a fact-check
list handed to the target skill, never settled by looking.
A reference that is a series of works is deconstructed as a corpus:
per-work rows plus what is fixed across the series vs what varies
per work; one frame never speaks for the series. Permanent style
traits are separated from one-off/episode traits before either
becomes a finding.

### 9.5 Mode text — output

Measurements: extraction by two tools (section 8); section and
sentence counts; sentence-length distribution (median, spread,
longest), paragraph shape, transition and hedging rates, register
markers — counted before read. Readability formulas, if recorded,
are descriptive numbers with their origin named, never a quality
judgement and never a target.
Findings cover structure, argument (claim, evidence, counterpoint,
in plain-text argument-map form), disclosure order (what is
revealed when, and what the reader is made to wait for), language
style as a DO/DON'T checklist a writer can violate, and rhythm
when read aloud (sentence lengths against breath, checked by
reading, not only counting). Source quality is recorded per claim
the reference makes, not once for the document. A repository
reference records the exact version/commit read and deconstructs
folder/rule organisation, not just prose. Voice is profiled,
content is not extracted: arguments and facts of the source never
become our material. Sample size is stated; a profile from few
samples is labelled low-confidence.

## 10. Rejected in the 2026-12-25 synthesis [TEST pending Skipper]

Not adopted, with reasons, so they do not re-enter through another
door. This list is itself a trial synthesis, not a locked ban,
except where it restates an already [LOCKED] rule (section 5, no
score without a rubric locked by Skipper).

- **Generate/mimic from a reference** (clipmimic `--generate`,
  replicate rebuild, anydesign rebuild-prompt, Reverse-any-video
  style-spec as a production prompt): reverses this skill's
  direction. The deconstructor produces [TEST] findings for
  Skipper's verdict; a path that directly produces an imitation
  skips the verdict and blurs style vs content. The measurement
  patterns are taken, the production path is not.
- **Style-similarity scores/rankings** (CLIP semantic ranking,
  palette score, quality score, taste-model QC score): no rubric
  locked by Skipper exists; a score without a rubric is banned by
  section 5. Measured similarity is not a taste verdict.
- **Authorship/AI-detection** (pystylometry modules): answers a
  question this skill does not ask, and its output is easily read
  as a provenance verdict. Rejected, not postponed.
- **Readability grade as quality/target**: the formulas were built
  for English school text; a history VO script is not that.
  Descriptive numbers are allowed, gates are not.
- **Essentia (AGPL + non-commercial weights) and aubio (GPL-3.0)
  as dependencies**: licence burden out of proportion; librosa
  (ISC) + external ffmpeg already cover tempo/energy/coarse
  onsets. VIAN/Advene (GPL) likewise: pattern allowed, vendoring
  not.
- **DESIGN.md/brand tokens as findings**: extracting another
  site's design system for reuse copies the surface; only the
  "role + evidence" pattern and its stability classification may
  enter, tested on our own material.
- **Other creators' retention/engagement benchmarks**: platform
  definitions are recorded as definitions, not targets; someone
  else's curve is not our data.
- **One reference → rule, ASL alone, trendline without the shuffle
  test, numbers from another context imported raw**: each already
  rejected by its own source (beegnyc, trial proposal); recorded
  here so they do not enter through the open-source door.
- **Argdown as a dependency now**: its licence is unclear from the
  2026-12-25 search (README says MIT, no LICENSE file found).
  Study-only until verified; the argument-map pattern needs no
  tool.

## 11. Measurement scripts and open-source synthesis [TEST 2026-12-25, Skipper order 19:04 WIB]

The skill is image/video/text based, not text-only. Measure with
`creator/scripts/` before interpreting:

- `measure_video.py` — ffmpeg `scdet` shot detection, shot
  durations and pacing distribution, loudnorm loudness, optional
  contact sheet (uniform-time sampling, labelled as such), and
  OpenCV optical flow + ImageHash when installed. Flow pairs
  crossing a detected cut are excluded and counted; direction
  coherence is magnitude-weighted and reports NOT MEASURED at
  near-zero flow. Flow/coherence numbers recorded before
  2026-12-26 used unweighted coherence and cut-crossing pairs —
  treat them as doubted, re-measure before resting a finding
  on them. Pattern synthesised from Reverse-any-video
  (MIT, github.com/rahul-kumbhar0/Reverse-any-video):
  probe -> cut detection -> keyframes/contact sheet -> pacing.
  No code copied.
- `measure_image.py` — Pillow (MIT-CMU) palette with shares,
  luminance histogram, metadata keys, OCR via tesseract
  (Apache-2.0), colorgram palette, OpenCV edges/texture,
  ImageHash — each degrading to `NOT MEASURED` when absent
  (including Pillow itself: run the visual venv python).
- `measure_text.py` — stdlib structure, sentence lengths
  (tables/code/lists excluded from sentence statistics and
  counted separately), heading outline, question share.
- Every measure script lists its `not_measured` dimensions in
  the JSON; a missing tool is `NOT MEASURED` + reason (exit 2),
  never a traceback. Install status lives in
  `skill/00-tools/TOOLS.md`, pointed to here.

Other open-source tools recorded for optional adoption, licences
checked 2026-12-25: PySceneDetect BSD-3, faster-whisper MIT,
librosa ISC, trafilatura Apache-2.0, Readability Apache-2.0.
OpenCV, colorgram and ImageHash are installed in the visual
venv since 2026-12-25 (status: `skill/00-tools/TOOLS.md`). ffmpeg and
ExifTool are external tools only (build/licence dependent),
never vendored. beegnyc-editing-taste (redoctrine-sys, no
licence file) enters as trial proposal only [TEST pending
Skipper], never as rule: question chain, leak-point taxonomy,
audio-only pass. Findings must cite script output as evidence;
a finding without an Evidence pointer FAILs the checker;
whether the pointer matches the measure-script JSON is checked
by the reviewer, not the checker.

## 12. Detailed report [LOCKED Skipper 2026-12-25 21:27 WIB]

Skipper's order, verbatim in substance: a report must be
detailed — "Kalau buat laporan itu harus detail". A short card
may catalogue an entry, but the report delivered for Skipper's
verdict is never a summary alone. Every deconstruction report
(synthesis, comparison, or single-reference report presented for
verdict) carries all of the following, in this order:

1. **Question and sample** (`## Question and sample`): the narrow
   question, every source with its exact studied range, date
   accessed, counting rules declared before measuring, and what
   was not read or not measured.
2. **Complete measurements** (`## Measurements`): the full numbers
   per source in tables, not only the numbers the conclusion
   uses — method and tool named per measurement, two-tool
   `Discrepancy:` flagged or `single-source` marked (section 8),
   ranges reported as ranges, never silently averaged.
3. **Interpretation per finding** (`## Findings`): every finding
   states what happens, where, how often, under what condition;
   ends with its `Evidence:` pointer; carries a confidence mark
   ([measured] / [inferred] / [unknown], section 9.2); says
   fixed-vs-flexible and imitate-vs-ignore. Adjectives without a
   pointer are not findings.
4. **Comparison** (`## Comparison`): when more than one source or
   style is involved, a side-by-side comparison on the same
   measured dimensions, including where consultants or reviewers
   (Gemini, Opus, beegnyc) agree and disagree — and whether a
   consultant saw the same numbers, in which case it is not
   independent evidence.
5. **Recommendation** (`## Recommendation`): what to adopt, adapt,
   defer, and reject, in priority order, with the smallest test
   that would prove or kill each item and its visible pass/fail
   signs. No score without a rubric locked by Skipper (section 5).
6. **Limitations** (`## Limitations`): sample size and range,
   single-reference status, tool artefacts, unmeasured
   dimensions, and every claim the data does not prove. A report
   that hides its limits fails this section even if its numbers
   are right.
7. **Do-not list** (`## Do not copy`): what this reference must
   not teach us, beside the licence note.

Enforcement: a findings file that declares `Detailed report: yes`
in its header, or whose recorded/filename date is after
2026-12-25, must carry the sections above — in order, non-empty,
Measurements with a table, every finding with a confidence
mark — or `reference_check.py` FAILs it. The checker also
verifies raw cards against `reference/CATALOG.md` both ways.
Entries recorded on or before 2026-12-25 keep the gate they were
written under; expanding them into detailed reports is done by
adding a detailed report entry, not by silently rewriting history.
Findings in a detailed report stay `[TEST pending Skipper]`
until his verdict, exactly as in section 5 — detail does not
promote a finding into a rule.
