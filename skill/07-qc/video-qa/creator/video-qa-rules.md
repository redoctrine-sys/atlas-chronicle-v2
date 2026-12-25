# Video-QA rules — Atlas Chronicle

Single canonical home for video-qa rules. On conflict the newer rule
wins [LOCKED Skipper 2026-12-25]; superseded items live in
`references/superseded.md`, one line each. [TEST] and [PROPOSAL] never
override [LOCKED]. No score without a rubric Skipper has locked;
findings are FAIL / WARN / INFO per layer, each timestamped and
pointable in the timeline, never folded into a quality number.

Research basis (2026-12-25): `riset-qc-videoqa-20261225.md`,
`riset-qc-continuity-20261225.md` and
`riset-qc-opensource-beegnyc-20261225.md` in `~/workspace/your_files/`
(v1 `video-qa` v1.1.9 read in full; the custom-skills copy was
identical, one source). Open-source and beegnyc synthesis is [TEST]
throughout (`references/open-source-synthesis.md`,
`references/beegnyc-test-creator.md`); nothing was installed.

Visual rules are pointed to, never copied: map furniture, wash, zoom
grammar, furniture geometry, subtitle plaque form and still style
live in their owner stages (`03-shot-plan`, `04-video-creator`,
`06-assembly`) and the episode's locked format file. The long v1
copies of pilot/furniture gates are not revived here; this skill
names the violated item and gives the verdict. Episode-1 rules
(layout v6.5, right rail, 720p) never judge an episode-2+ frame, and
episode-2+ rules never re-judge the published episode 1.

## Identity and boundary with continuity-review

- [LOCKED 2026-12-21, Skipper verdict] One check, one owner.
  Video-qa judges the **rendered/assembled file**: periodic frame QC,
  loudness/true peak re-measurement, burned subtitles, joins between
  blocks (black/ghost frames), credits `--final` evidence, on-screen
  claim vs rendered VO, rendered sync. Pre-render frame-content
  plausibility (period, face/glyph, still style, wash per fact) is
  continuity-review; video-qa does not repeat it — it verifies the
  continuity verdict list is attached and the credit/AI label is
  visible at final size in the rendered frame. A content defect first
  found here returns to continuity-review as a continuity finding,
  fixed in data/assets + skill, not re-judged as a new check here.
- [LOCKED, date unknown] The brief is the spec: a clip is judged
  against its shot brief / shot plan, not against "a good clip". A
  plan line that conflicts with the owner stage's active rules is a
  stale-plan defect; the active rules win, and matching the stale
  line never passes the shot.

## Ship / fix / cut

- [LOCKED, date unknown] Written verdict per clip/shot: **ship** /
  **fix** (one variable) / **cut**. There is no fourth option and no
  "probably fine in the edit". Log: clip id, verdict, defect, what
  changed — the log is the project's failure-mode list. Vocabulary is
  shared with continuity-review: ship = PASS, fix = FIX one variable,
  cut = FAIL-and-remove; WARN is reserved for [TEST]/trial items and
  is never mixed into FAIL.
- [LOCKED, date unknown] Ship requires: the per-shot checklist
  passes (story job readable in the first 2 s, subject/wardrobe/
  signature marks match the registry, framing and camera per brief,
  light matches neighbours, no gibberish text or watermark, action
  completes inside the clip, no morph/warp/sliding, the last 2 s
  hold, audio on the beat), the claim sentence is proven by the
  frame, and both joins pass. Any recorded defect cancels ship.
- [LOCKED, date unknown] The tail is checked hardest: the last 2 s of
  every clip (AI clips decay at the tail).
- [LOCKED, date unknown] Fix changes one slot/variable, named from
  the defect taxonomy (`identity_drift`, `part_loss`,
  `lineup_invention`, `count_drift`, `wardrobe_change`, `face_morph`,
  `text_gibberish`, `physics_break`, `screen_flip`, `light_break`,
  `audio_mismatch`, `tail_decay`), then regenerate once and re-verify
  from the top gate. Two "do not re-prompt" classes: gibberish text
  and physics break are model limits — route around them (remove the
  text / composite in post; simplify to one object, one action).
- [LOCKED, date unknown] Two mapped fixes failing means replan the
  shot (simplify / shorten / image-to-video / cut), never a third
  prompt tweak. Cut is also the verdict when a join cannot be held:
  one of the two shots goes.
- [LOCKED, date unknown] A note is not a pass: a recorded defect is
  FAIL until fixed, or accepted explicitly by Skipper and recorded as
  a Skipper decision, not a QC pass.
- [LOCKED, date unknown] In an episode v1 QC pass (G4), fix/cut are
  written to the revision notes only; no regenerate/re-render until
  Skipper reviews v1 (G5). The fix-regenerate loop runs directly only
  in pre-assembly asset review. Assembly refuses to join a
  gate-failed segment and returns it for re-render; it never patches
  with an overlay, and neither does video-qa.

## Evidence discipline

- [LOCKED, date unknown] Cheap gates first: (1) ffprobe
  codec/resolution/duration; (2) contact sheet first frame vs last;
  (3) boundary frames ±1 s around each join; (4) full watch with
  sound, only for what passed 1–3.
- [LOCKED 2026-12-18] Contact sheet before render; episode frame QC
  is 1 frame / 6 s across the whole episode, 960x540 cells, two
  columns, delivered to Skipper as a labelled file stating the
  verdict asked for. Six-second sampling hides defect duration: a
  duration claim is measured from the video or consecutive frames,
  never from the sheet. Evidence format:
  `references/evidence-pack.md`.
- [LOCKED, date unknown] Claim discipline: state what the evidence
  shows ("frames show the same jacket in shots 2–4"); "looks
  consistent" is not a claim; unchecked is "Unverified"; one piece of
  evidence never certifies the whole clip (a sheet is not audio
  sync). Motion needs a slowed clip, audio needs an ear, pacing needs
  an uninterrupted full watch. Timestamps come from the tool, offsets
  are reported measured, never rounded into a pass.
- [LOCKED 2026-12-21] Resolution: test/QC renders 960x540; episode 1
  final stays 1280x720 as published; episode 2+ final is native
  1920x1080, upscale forbidden. The technical script judges against
  the `--expect` the caller declares from the episode lock; it does
  not freeze episode geometry itself.

## Join continuity

- [LOCKED, date unknown] Five continuities at every join, checked
  from boundary frames (last of A beside first of B, ±1 s), never
  from memory: (1) identity — face/wardrobe/product; (2) geography —
  exit right, enter left, a time/place jump carries an establishing
  cue; (3) light/grade/light direction; (4) screen direction —
  movement keeps its direction, a reversal needs motivation plus a
  neutral buffer; (5) sound — room tone continuous, a hard audio cut
  over a soft visual (or the reverse) reads as damage. Fixes:
  regenerate the weak side with a Preserve slot naming exactly what
  must match; bridge with cutaway/insert/2 black frames; or cut one
  shot.
- [LOCKED, date unknown] Map joins additionally: facing direction
  equals movement direction through the clip; blocks/arrows/ships head
  to the narration's destination; the marker stays on location after
  the panel fades; marker colour equals legend colour; the legend is
  honest (no entry for an undrawn symbol). Rendered panel-rail-
  narration sync is judged here; the sync numbers and furniture
  geometry are pointed to in the owner stages, not copied.
- [LOCKED 2026-12-23] Every block transition is Rel Fullscreen
  (zoom out, rail moves, next still fullscreen with rail visible,
  into the map): the transition is judged against that sequence and
  its five inputs, owned by `06-assembly`; a hard cut or interlude
  card as the block transition is FAIL. Timeline exists only in
  transitions.

## Publish blockers and FINAL

- [LOCKED, date unknown] Four publish blockers — one present means
  not public: (1) a wrong fact, or VO contradicting on-screen
  text/visual; (2) visible/audible damage; (3) an important name
  spoken but not shown on screen; (4) copyright violation or missing
  AI label. Everything else is a recorded warning. Monetisation audit
  per episode (violence lines scanned, non-graphic stills,
  documentary tone, small/subtle AI badge, Altered/synthetic label,
  Unlisted first) is pointed to in `06-assembly`; video-qa records
  that it was done and judges blockers 1–4 on the file.
- [TEST 2026-12-25, pending Skipper] FINAL requires G-AUDIO-B:
  assembly marks a render FINAL only with G-AUDIO-B = PASS (USABLE)
  recorded in the decision document (gate owned by
  `05-audio/bgm-sfx-creator`); otherwise the file is ANIMATIC.
  Video-qa checks that record before the word FINAL is used anywhere
  in the QA report or package, and copies no audio numbers. A clean
  picture QC never upgrades an ANIMATIC to FINAL.
- [LOCKED 2026-12-21] Upload Unlisted first, Altered/synthetic label
  ticked, whole Unlisted file watched with sound, public only on
  Skipper's explicit order. Retention is monitoring only, never a
  gate. Delivery mechanics are owned by `06-assembly`.

## Deferred item 15 (assembled-file half) and muted pass

- [TEST 2026-12-25, pending Skipper] vo-production checklist item 15
  is DEFERRED to 07-qc. Its pre-render half (label wording =
  `teks_kanon`, important name on screen) is judged in
  continuity-review; its assembled-file half lives here: the **muted
  pass** over the assembled file (watch silent: who does what and
  what changes must read within seconds) plus verification that each
  label is actually visible at final size in the rendered frame.
  Findings about content return to continuity-review. Subtitles stay
  mandatory [LOCKED], never optional. Reported, does not hold
  G-VIDEO-QA pending Skipper's verdict.

## Technical QC layers [TEST synthesis]

- [TEST 2026-12-25, pending Skipper] Six layers, cheap and automatic
  first, human last; findings per layer with timestamps, no combined
  score: L0 container (ffprobe vs episode lock), L1 automatic
  technical (black/freeze/silence/clipping/loudness outside the
  whitelist), L2 visual continuity (entity colour, small-screen
  label, freeze-frame hierarchy, missing/duplicate shot), L3
  audio/VO/subtitle (spoken = locked script = subtitle; designed
  silence and accents per spotting), L4 taste and structure (muted
  pass, pace as new information, hold, what-breaks, one map one
  question), L5 fact and monetisation (names/dates/borders correct
  or hedged, non-graphic stills, AI/synthetic label, licence log).
  Maximum status per layer and tool mapping:
  `references/open-source-synthesis.md`.
- [TEST 2026-12-25, pending Skipper] Every automatic detector carries
  a written exception whitelist, derived from the shot plan **before**
  final render (legitimate still/hold ranges, designed silence,
  legitimate fades, Rel Fullscreen). The detector reports everything;
  whitelisted findings drop to INFO, the rest are WARN/FAIL. Without
  a whitelist a detector may only WARN, never FAIL — Atlas grammar
  deliberately contains stills, holds, designed silence and flat
  parchment that a naive detector reads as damage.
- [TEST 2026-12-25, pending Skipper] Trial thresholds, to calibrate
  on one real episode before any status rise: black interval over
  0.5 s outside a registered fade = WARN, over 2 s = FAIL; freeze
  over 3 s outside the whitelist = WARN, over 6 s without a written
  reason = FAIL; silence over 3 s outside registered designed
  silence = WARN (noise floor calibrated to the episode's bed, not a
  universal number). Loudness and true peak are not trial numbers:
  they are re-measured against the master lock owned by
  `06-assembly` (-16 LUFS ±0.5, TP <= -1.0, an Atlas skill lock, not
  a YouTube rule) and FAIL outside it. `signalstats`-style figures
  are reported as per-block distributions against the episode median,
  never as an absolute broadcast gate.
- [TEST 2026-12-25, pending Skipper] One lever per fix pass; after a
  fix, re-run only the affected layer and record it in the decision
  log. The agent that rendered never verdicts L4 alone: L4 goes to
  Skipper's eye/ear with the contact sheet and findings list, not an
  impression. The per-episode QC report is saved as its own file
  (findings per layer + whitelist + rule version), not only stated in
  chat. Editing-taste numbers stay [TEST] clusters
  (`../review-qc/references/beegnyc-test-review.md`); they never hold
  the technical gate.
