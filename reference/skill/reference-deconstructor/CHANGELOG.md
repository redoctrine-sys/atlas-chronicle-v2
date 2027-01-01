# Changelog — reference-deconstructor

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`.

## [0.9.3] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: `reference_check.py`: lisensi NC, ND, dan "not public domain" hanya lulus dengan tanda study-only; fixture ditambah.
- Why: audit B18.

## [0.9.2] - 2026-12-31

- Who: Claude Sonnet 5.6; diminta user 2026-12-31.
- What: uji membaca keluaran pemeriksa sebagai UTF-8.
- Why: gagal di Windows.
- Tests: run_fixtures.

## [0.9.1] - 2026-12-26

- Who: Kowalski, applying Opus fix-review findings (lane B
  round 2), on Skipper's order 2026-12-26 23:05 WIB.
- What: checker — all-NOT-MEASURED measurements FAIL (dates/
  section refs are not measurement numbers); verdict judged
  on its segment only with a decision word (a finding body
  containing "belum" no longer false-FAILs); licence logic
  both ways (open/public-domain passes, all-rights-reserved
  without study-only FAILs); detailed table needs header +
  separator + data row and Recommendation a smallest test;
  every finding needs a [TEST pending Skipper]/verdict tag;
  empty Status FAILs. Rules section 9 enforcement honesty.
  Fixtures 37 cases FAILURES 0. Shelf check still FAILs only
  Delacroix (unmeasured, untagged findings — honest).
  Open (not done, recorded): dated correction notes on old
  entries (flow doubt, Discrepancy wording, Vox hold
  timecode, LOCKED-labelled-TEST) pending Skipper's word on
  annotating history; references/ -> support/ rename;
  raw/result twin shelves; PySceneDetect install decision;
  flow re-measure; Pinterest lock confirmation.
- Why: round-1 checker could false-PASS empty measurement and
  false-FAIL honest findings. Patch bump. Revert: this commit.

## [0.9.0] - 2026-12-26

- Who: Kowalski, applying Opus review findings, on Skipper's
  order 2026-12-26 23:05 WIB (loop review Opus per skill, fix,
  review the fix). Raw review outside repo:
  `your_files/loop-malam-20261227/lane-b-opus-reference-deconstructor-review.md`.
- What: checker now enforces section 12 content, not just
  headings — sections in order and non-empty, Measurements
  table, confidence mark per finding; detailed trigger uses
  recorded OR filename date; `Recorded:` required (six Gemini
  entries completed from filename date); "awaiting Skipper"
  with a date is not a verdict; unknown/copyrighted licence
  needs a study-only mark (Baghdad Vox entries marked); Status
  vocabulary enforced; per-dimension NOT MEASURED/belum diukur
  WARNs instead of FAILing the whole entry (Delacroix still
  FAILs honestly on unmeasured evidence); self-referential
  evidence FAILs after 2026-12-25, WARNs before; CATALOG.md
  checked both ways. Measure scripts: flow pairs crossing a
  cut excluded+counted, coherence magnitude-weighted (NOT
  MEASURED near zero flow; pre-2026-12-26 flow/coherence
  numbers doubted in rules section 11), missing ffmpeg/Pillow
  = NOT MEASURED JSON exit 2, every script lists
  `not_measured` dimensions, text sentence stats exclude
  tables/code/lists. Rules: Pinterest twist + external-name
  pointer in section 4, checker-honesty wording, venv command
  in SKILL, README example name fixed, superseded recorded.
  Fixtures 33 cases, FAILURES 0. Note: changelog 0.8.0 said
  four integration items "deliberately not integrated yet";
  the long report records them integrated as [TEST] on
  2026-12-25 21:28 — history not rewritten, discrepancy noted
  here.
- Why: a detailed report could pass as empty headings, a
  summary without Recorded escaped section 12, and honest
  NOT MEASURED labels were punished. Minor bump: gate
  behaviour changed, findings stay [TEST pending Skipper].
  Revert: this commit.

## [0.8.0] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25
  21:27 WIB: make it a rule that reports must be detailed, and
  produce the long four-style report.
- What: rules section 12 Detailed report [LOCKED Skipper
  2026-12-25 21:27 WIB] — question and sample, complete
  measurements in tables, interpretation per finding with
  evidence and confidence mark, comparison across sources and
  consultants, recommendation in priority order with smallest
  test, limitations, do-not list; summary alone fails.
  Checker enforces the sections for findings declaring
  `Detailed report: yes` or recorded after 2026-12-25;
  fixtures 25/25. SKILL procedure and review checklist point
  at section 12. First detailed report shelved:
  laporan panjang empat gaya (map-based, Fern, Vox, Atlas
  klasik) under reference/episode/umum raw+result shot-plan,
  synthesising measured data, Gemini consultations, Opus
  review and Gemini review of Opus; catalog rows added for it
  and for the two earlier entries missing from CATALOG.md.
- Why: result cards were short summaries Skipper could not
  verdict from; he ordered detailed reports as a rule. Minor
  bump: new locked report contract plus first worked report,
  findings stay [TEST pending Skipper], four integration items
  deliberately not integrated yet.

## [0.7.0] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25
  20:48 WIB "Pasang" (install the visual deepening tools).
- What: OpenCV 5.1.0.95 headless, colorgram.py 1.2.0,
  ImageHash 5.0.3 installed in ~/workspace/tools/atlas-visual-venv;
  tesseract 5.3.4 system package. measure_image gains colorgram
  palette+HSL, OpenCV edge density/Laplacian texture, phash/
  dhash/ahash, OCR word count. measure_video gains optical-flow
  camera-motion proxy (12 pairs 0.5 s apart, direction coherence)
  and phash pair similarity. Each degrades to NOT MEASURED when
  its tool is absent. Four-style visual measure shelved under
  reference/episode/umum/result/video-creator/.
- Why: visual style breakdown rested on Pillow histogram only;
  Skipper asked which tools deepen it and ordered them installed.

## [0.6.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25
  19:59 WIB to deconstruct the four references for real.
- What: first end-to-end measured deconstructions shelved under
  `reference/episode/umum/` raw+result — map-based (Ollie Bye,
  HistoryMarche, Epic History TV), Fern, Vox, Atlas classic
  assets, plus four-style comparison; older episode cards for
  the same channels re-measured; beegnyc text card measured.
- Why: findings previously rested on unmeasured cataloguing;
  every finding now carries measured evidence, [TEST pending
  Skipper]. Delacroix card remains unmeasured, checker FAILs it
  honestly.

## [0.6.0] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's explicit approval
  2026-12-25 19:04 WIB to apply in repo v2.
- What: measurement scripts `creator/scripts/measure_video.py`
  (ffmpeg scdet shots, pacing, loudness, contact sheet),
  `measure_image.py` (Pillow palette/shares, histogram,
  metadata, OCR or NOT MEASURED), `measure_text.py` (structure,
  sentence lengths); rules section 11 recording open-source
  synthesis (Reverse-any-video MIT pattern, PySceneDetect BSD-3,
  faster-whisper MIT, Pillow MIT-CMU, tesseract Apache-2.0) and
  beegnyc as [TEST] trial proposal only. Tested on our own
  prolog clip and parchment still with real numbers.
- Why: the skill was written rules only; Skipper ordered it
  image/video based with working measurement, not a tool list.

## [0.5.0] - 2026-12-25

- Who: Kowalski (agent lane), applying the 2026-12-25 deepening
  research report on Skipper's order; beegnyc and open-source
  material enter as trial synthesis only.
- What: rules section 9 [TEST 2026-12-25 pending Skipper] —
  output format per mode (video shot table + distribution +
  sequential profile, image palette roles + small-size
  legibility, text counts + argument map + disclosure order),
  counting rules and discrepancy tolerance declared before
  measuring, claim discipline (confidence mark per finding,
  dead/failed material kept, single-reference labelled, locked
  rules pointed at not re-proposed); rules section 10 rejected
  list with reasons (generate/mimic, similarity/quality scores,
  authorship/AI-detection, readability grade as target,
  AGPL/GPL dependencies, brand-token extraction, other
  creators' engagement benchmarks, Argdown until its licence
  is verified); review checklist additions + machine-check
  target corrected to `../../episode`; recurring defects
  extended; SKILL.md procedure points at sections 9-10.
  Checker code unchanged in this bump; fixtures re-run.
- Why: a summary could pass as a deconstruction because no
  finished-output format existed, and counting/claim rules were
  decided after measuring. Findings stay [TEST] trial proposals,
  not rules, until Skipper's verdict on worked entries; no
  score is assigned (section 5). Minor bump: new trial output
  contract, no locked rule meaning changed.

## [0.4.1] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: reference_check per finding: [LOCKED] finding needs own Skipper verdict+date, result/ shelf checked (unknown file FAIL, findings without raw FAIL, raw without findings WARN); fixtures 19/19.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [0.4.0] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25
  17:36 WIB ("Boleh").
- What: Precision rules section 8 [TEST]: measure first then
  interpret (`## Measurements` before `## Findings`), two tools
  for the same measurement with `Discrepancy:` flagged never
  averaged (or `single-source` mark), every finding ends with an
  `Evidence:` pointer (video timestamp, image pixel region, text
  line). Checker enforces all three; finding without evidence
  FAILs, `Evidence: NOT MEASURED` FAILs too. Fixtures 10/10.
  Six pre-existing entries marked NOT MEASURED honestly; the
  gate now FAILs them until re-measured, by design.
- Why: Skipper asked what makes deconstruction more precise and
  approved: tool numbers before vision/reading interpretation,
  cross-checking tools, and evidence pointers per finding, so a
  deconstruction is measurement with meaning, not impression.

## [0.3.0] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's correction 2026-12-25
  17:32 WIB.
- What: Three official modes — `video`, `image`, `text` — in rules
  §7 [TEST], synthesised from open-source practice checked
  2026-12-25 (video: PySceneDetect BSD-3, ffmpeg external,
  faster-whisper MIT, Reverse-any-video pattern MIT; image:
  colorgram MIT, ExifTool external, Tesseract Apache-2.0,
  ImageHash BSD-2; text: trafilatura Apache-2.0, Mozilla
  Readability Apache-2.0, pandoc GPL-2.0-or-later external only).
  Mode token added to raw/result naming, raw cards, and CATALOG
  (six existing entries renamed and moded); checker requires a
  valid mode and matching filename token; fixtures extended.
- Why: Skipper corrected the two-mode proposal — references are
  video, image, and writing; text references (article, script,
  repository, document) are deconstructed for structure, argument
  and language style, not summarised.

## [0.2.0] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 17:30 WIB.
- What: Restructured root `reference/` into `skill/` (this
  deconstructor skill) and `episode/` (episode-01-1204,
  episode-02-baghdad, umum); under each episode, existing shelves
  moved to `raw/<target-skill>/` (source cards) and new
  `result/<target-skill>/` folders hold deconstruction findings.
  Naming split raw `-reference.md` vs result `-findings.md`;
  README/CATALOG/rules/SKILL pointers and fixtures updated.
- Why: Skipper ordered: reference folder holds skill and episode,
  and under episode there is raw and result — source material and
  deconstruction output must not share one shelf.

## [0.1.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 17:29 WIB.
- What: Moved this skill from `skill/00-reference/` into root
  `reference/reference-deconstructor/`, beside the shelves it
  fills; deleted the empty `skill/00-reference/` stage folder and
  updated every path pointer (root README, reference README,
  CATALOG, episode READMEs, SKILL.md commands).
- Why: Skipper asked why the skill lived inside `skill/` while its
  source shelves lived outside, and chose one door: skill and
  shelves together in `reference/`, before the skill stages.

## [0.1.0] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's plan 2026-12-25 17:19 WIB.
- What: New skill created with the root `reference/` shelves
  (episode × target skill), creator/review-qc lanes, gate
  G-REFERENCE, fixtures, and the first catalog entries (Vox,
  beegnyc, Epic History, HistoryMarche, Ollie Bye, Delacroix).
- Why: References were scattered across stages and memory;
  Skipper ordered one reference folder plus a deconstructor skill,
  grouped per episode and per target skill, so findings are
  trial proposals in one place until his verdict.
