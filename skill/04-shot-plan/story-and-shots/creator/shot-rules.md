# Shot-plan rules — Atlas Chronicle

Single canonical home for shot-plan rules. On conflict the newer rule
wins [LOCKED Skipper 2026-12-25]; superseded items live in
`support/superseded.md`, one line each.
[TEST 2026-12-25, pending Skipper] Newer wins only between [LOCKED]
rules; [TEST] and [PROPOSAL] never override [LOCKED].
Selected 2026-12-25 from the 66 classified v1 materials in
`../*/CLASSIFICATION.md`; the disposition of every material is in
`support/selection-ledger.md`. Taste verdicts are Skipper's eye;
nothing below decides a pending verdict.

## Order of work: raw asset first

- [LOCKED Skipper 2026-12-25] Stage 03 raw assets are collected
  before stage 04 planning. Every beat names the raw material it
  depends on (still / footage / environment / typography / data
  sheet) by manifest reference. This inverts the v1 documentary
  order (lock a visual source class per shot, then search); that
  order is superseded, see `support/superseded.md`.
- [TEST 2026-12-25, integration gate] A missing raw asset is a recorded gap
  with a named fallback decision, never a silent substitution.
  Fallback frames in a plan ready for sheet/render = 0; a plan with
  fallback > 0 or duplicated content across beats of different context
  (a declared prologue echo is the only exception) is not ready. A
  multi-image unit without `potong_kata` WARNs [TEST] and does not
  hold the gate until Skipper locks it.
- [LOCKED Skipper 2026-12-23] One authoritative locked-asset
  manifest; still/asset status is read from the result manifest and
  the stale-asset check (`cek_aset_basi` equivalent), never typed by
  hand. A folder named "locked" is not proof of a lock.
- [LOCKED, date unknown] Data artifacts are the original file, never
  redrawn. Archive footage is used as collected in stage 03.
- [LOCKED, date unknown] Named-figure stills hide the face (from
  behind, far, or silhouette); anonymous figurants may face camera.
  A pop-up asset used fullscreen requires a recorded
  `vonis_fullscreen` [TEST 2026-12-25].

## Beat grammar

- [LOCKED Skipper 2026-12-21] Production tree:
  episode → act → block → shot → VO line. A block opens with a
  fullscreen interlude (Rel, below); acts are script structure, not
  an on-screen act card — an act title may only ride the breathing
  interlude.
- [LOCKED, date unknown] One beat per locked VO line; merging lines
  into one beat is explicit in that beat's `baris[]`. No orphan VO
  line, no narration beat without a source line.
- [TEST 2026-12-25, active in v1, lock untraced — pending Skipper] Tag each VO line before deciding visuals:
  MANUSIA / MASSAL / WILAYAH / TITIK / GERAK / TEMPUR / GLOBAL /
  ANGKA / KEMBALI / NAPAS. Decisions run in order: visual role →
  zoom → still/fullscreen → animation/effect → legend → caption.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Plan joins, not just shots: every beat
  [TEST] records how it is entered (`transisi_masuk{jenis, hubungan,
  alasan}`); stacked transitions are disliked [Skipper verdict
  2026-12-21] — one transition device per join unless written reason.
- [TEST 2026-12-25, agent-video-editor (MIT reported, unverified) + beegnyc 02/04/06 trial]
  Every join answers one closed-vocabulary reason in
  `transisi_masuk.alasan`: `info-baru` (the picture changes what the
  viewer knows), `ikut-gerak` (cut on movement, motion hides the cut),
  `orientasi` (new place/time/actor must be located), or `napas`
  (deliberate hold/silence at a boundary the script already marks).
  A join with none of the four is noise: merge the beats or record why
  it stays. Never cut mid-word; the trigger word is never split.
  G-SHOT item 15 WARNs on missing/free-text reasons; it does not hold
  the gate.
- [TEST 2026-12-25, beegnyc 02 trial] Eye-flow anchor: a beat may record
  `jangkar_mata{dari, ke}` (screen region where attention ends / begins,
  e.g. `kiri-tengah` → `kanan-tengah`). A join whose anchor jumps across
  the frame without `orientasi` as its reason WARNs at review; the
  anchor is recorded, never auto-fixed by moving locked furniture.
- [TEST 2026-12-25] Block breathing architecture (heaviest block not
  at minute 50+, block-opening hook) is an Opus suggestion recorded
  2026-12-21, not a Skipper rule; breathing attaches to the act.
  Arc completeness/strength is a loose diagnosis owned by stage 01,
  never a gate, score, or tier here.
- [TEST 2026-12-25, active in v1, lock untraced] A new/changed VO line is read with its
  neighbours; dangling references are a script-stage defect reported
  back, never patched in the plan.

## Visual choice: map / still / data / rel

- [TEST Skipper-approved 2026-12-24] Map, still, and data sheet are equal
  information tools; the information in the VO beat chooses which
  appears. The map may be fullscreen or background to still/action.
- [LOCKED Skipper 2026-12-24] Principle: "I do not want an empty map
  without action for too long." [TEST 2026-12-25] The 3 s warning /
  6 s second-action-or-`alasan_peta_lama` figures and the
  frame-similarity threshold are diagnostic proposals, not measured
  gates. The same map frame does not run two beats in a row; fill
  alternates (fire/still/zoom).
- [TEST 2026-12-21, Skipper-approved trial] Hybrid still/keymap
  ratios per mode (region 55–70% keymap, ordinary life 80–95%,
  world 25–35%, tactical 35–45%, war 20–30%) are test targets, not
  fail gates. Stills are clean: an inset anchor belongs on data
  sheets, not over a still; a place-marking fullscreen still is
  preceded by a zoom to its location.
- [TEST 2026-12-25, production rule ep2+, lock untraced] Pop-up stills of important figures
  for the active named-figure sentence, never fullscreen as a pop-up; reusing a pop-up-origin asset as a
  full still is a different use and needs `vonis_fullscreen` [TEST].
  [TEST 2026-12-25 propagation] On map beats only, never over a still.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Fullscreen interlude 3–4 s inside a shot, conditional; block transitions are Rel and the breathing interlude rides it;
  the breathing interlude carries verified quote + act title + spoken
  block/act summary (summary is written in the script and spoken).
  Verified quotes only at act boundaries / heaviest punches.
- [TEST 2026-12-25, beegnyc trial proposal] Pointed evidence /
  question chain per block. beegnyc taste is a trial proposal, not
  an Atlas rule, until Skipper's eye verdict; parts already live in
  script-forge review-qc — do not duplicate them here.
- [TEST 2026-12-25, beegnyc case 05 / skill 32 trial] One map segment,
  one question: a run of consecutive map beats records
  `pertanyaan_peta` (one sentence the map answers) on its first beat.
  A second question starts a new segment or a still/data beat — it is
  not stacked on the same frame. Diagnostic only; the map/still/data
  equality rule above still decides each beat.
- [TEST 2026-12-25, beegnyc 32 trial + Mayer signaling/spatial
  contiguity, lab medians] A place label appears only if its name is
  spoken in this beat or the next; additional place labels never
  spoken stay hidden. This never hides the locked label hierarchy
  (region/city/river/sea) owned by 05 scene layout-rules.
  The label sits next to its object (leader line if needed), not in a
  far legend the eye must search. Signaling marks the next target
  only: everything highlighted = nothing highlighted. This decides
  place labels only, not the pending old-system furniture verdict.
- [TEST 2026-12-25, beegnyc case 05 trial] Map↔ground toggle states its
  function in `catatan` (bird's-eye concept vs ground consequence),
  not merely its duration. A route line gets a human at at least one
  end within the same block where the script supplies one; where it
  does not, the absence is recorded, not invented.

## Zoom: continuous Vox, war/micro remain

- [LOCKED Skipper 2026-12-25 10:28–10:29; active decision, production proof pending] The
  Vox-style world map is the map; its differentiator is the zoom
  play. Region and tactical are deleted as frame categories. A map
  beat writes continuous zoom from the world map + trigger word +
  move kind (zoom-in landing on the place word / zoom-out flash /
  pan / hold). War (350 km) and micro (20 km) remain their own
  categories. This newer decision beats the five-level system
  (world / region 2000 / tactical 1000 / war 350 / micro 20 km,
  locked 2026-12-22/23), which is superseded as a category system;
  its war/micro scales survive inside this rule.
- [TEST 2026-12-25] Readability zoom figures (≈1× world, 2–3×
  area, 5–8× local, conditional on a large base) are proposals,
  not Skipper numbers.
[TEST 2026-12-25, active in v1, lock untraced] Zoom is economical: change zoom on arc/area
  change, not up-down every line; choose the scale at which the
  event is readable and record canvas + reason per map beat.
  `frame_km` must equal `kanvas.frame_km` where a canvas is named.
- [TEST 2026-12-25, pending Skipper] Old-system furniture (inset
  272×154, legend, banner only on region/tactical) is in tension
  with continuous zoom and awaits Skipper's verdict on the zoom
  proof; do not present either furniture set as locked for zoom
  beats.
- [TEST 2026-12-25, beegnyc 32 trial + iart-ai map-animation
  (MIT reported, unverified from repo — idea only)]
  Continuous-zoom orientation chain: recognisable shape first, then
  highlight (target bright, context dimmed — never recoloured to a new
  meaning), then the zoom move, then a label hold. Moving to a
  different area zooms out before zooming in; close-up to close-up of
  another area without re-orientation WARNs. The consequence beat
  returns wide. This is a move order, not a level system: region and
  tactical stay deleted.
- [TEST 2026-12-25, beegnyc case 05 trial] Do not zoom while the viewer
  must read: a zoom move and a new label's reading hold do not overlap.
  Label reading floor is reported, not gated, by both candidate
  formulas until Skipper judges a sheet: beegnyc trial `words/3 + 1 s`
  and agent-video-editor house floor `max(1.5 s; words × 0.33 s + 0.5 s)`.
  The plan records which formula each label beat was checked against
  (`label_baca{teks, rumus, lantai_detik}`); the two figures are never
  averaged into one.
- [TEST 2026-12-25, beegnyc 32 trial] Route timing is owned by
  05 motion rigging-rules (speed follows the sentence, stop dot +
  label on the spoken place word, finished route fades only when
  a comparison needs the frame); the shot plan records the
  destination trigger word and does not restate the rule.

Source/licence table for trial figures in this file:
`support/open-source-synthesis.md` (study only where no licence).

## VO trigger and timing

- [LOCKED, date unknown] The plan is built after G-VO. Duration and
  onset per line come from `vo-manifest.json`, never from script
  estimates. Visual non-speech time (sweeps, transitions) is owned by the shot
  plan; VO gaps stay stage 02's. Episode duration = speech +
  directed silence (02) + visual time (04).
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Every effect/panel binds to `kata_pemicu`,
  an exact substring of that beat's VO text. An effect not installed
  in the engine is marked `[BELUM ADA DI ENGINE]` and cannot enter
  a render.
- [TEST 2026-12-25, active in v1, lock untraced] Panels appear tied
  to their VO keyword; pause kinds are distinguished and keyword lag
  recorded. Stage 02 owns VO gaps; this stage only adds visual time
  and references the manifest gaps.
- [TEST 2026-12-24] Zoom on the place word, still on the event word,
  one slow camera move (prologue/Vox test rules).
- [TEST 2026-12-23, beegnyc origin] Cut/scene test rules: clean cut
  on the same anchor, beat tied to the VO word. Trial only.
- [LOCKED, date unknown] VO–subtitle–visual sync is measured on the
  assembled file (stage 08); subtitle plaque design is typography's,
  subtitles themselves are mandatory.
- [TEST 2026-12-25, agent-video-editor house rule, MIT reported unverified] A graphic is
  never empty: a panel/effect enters at most 0.5 s before its trigger
  word, carries content within 1 s of entering, and each element
  enters within 0.6 s of the word that names it. `lag_detik` outside
  these figures WARNs with the measured lag printed (G-SHOT item 17);
  it does not hold the gate. Two distinct quantities, never
  conflated: G-SHOT item 17 measures panel/effect entry vs its
  trigger word (early entry allowed, content deadline after
  entry); 05 sync-rules owns visual onset vs word onset
  (0-300 ms after, never before). A beat can pass one and warn
  on the other; both are reported.
  (Temporal contiguity, Mayer lab median
  d≈1.31, is the study-side reason; the figures themselves are house
  practice.)
- [TEST 2026-12-25, Mayer pre-training/segmenting, lab context] Name
  before mechanism: a new actor/place/mechanism is named and shown
  (pop-up, label, or still) in the beat that introduces it, before a
  later beat asks the viewer to follow it acting. One new mechanism
  per beat; a beat introducing two records why they cannot split.
  Shown means pop-up/label/still only — never as an idle troop
  block or legend entry; acting-troops law (05 constraint) wins.
  Script-side naming home: 01-script script-rules.

## Pacing distribution [TEST]

- [TEST 2026-12-25] Pacing is reported per block as a distribution,
  never a score and never a target: median beat duration, longest
  hold, count of beats, and the longest run without new information
  (no role change, no triggered action, no new label/actor). Film
  average shot length ≈4–5 s [Cutting 2011, study, narrative film] is
  printed as a labelled reference only; Atlas beats are VO lines, so
  the comparison is diagnostic, not a norm. This complements, and
  does not change, the empty-map 3 s / 6 s figures above.
- [TEST 2026-12-25, beegnyc 02/18 trial] Varied, not metronomic: three
  consecutive beats of near-equal duration (±10%) with the same role
  WARN as a monotony candidate; a long hold after the heaviest beat
  is breathing, not a defect, when the script marks it. A run over
  45 s without new information [beegnyc 18 trial figure] is flagged
  for Skipper's eye with its beat codes — flagged, not cut by rule.

## Rel transitions

Transition grammar lives here. JN content (what the summary
says) is owned by `01-script` script-rules; the legal state
sequence by `05-video-creator/effects` state-rules; execution
and timing enforcement by `07-assembly`. Those stages point
here for the transition and are pointed to for their own part —
no stage restates another's rule.

- [LOCKED Skipper 2026-12-23] Every block transition is Rel
  Fullscreen: coloured rail per arc, still cards with leader lines,
  zoom out → travel the rail → next still fullscreen with the rail
  still visible → map. One whole parchment background sheet, never
  patched; the timeline appears only in transitions.
- [LOCKED Skipper 2026-12-23] Block opening: the JN summary is spoken
  over the Rel motion, then the destination still, then the map
  within 1.4 s. 3 s of silence only at act boundaries and after the
  heaviest block; the JN list is written at the episode head. A JN
  is never a map or a data sheet.
- [LOCKED, date unknown] Rel checklist, five inputs — Background,
  Rel, Script, Still, Map; a final render refuses on any failure.
  **Item 5 ("enter the map") is in conflict and PENDING Skipper's
  verdict — do not decide it here:** blocks opening on a data sheet
  or still have no levelled-map first frame, so the five-level
  reference-colour gate cannot run. Until judged: record the
  destination frame kind honestly (`peta_jenis`), never fake a map
  label, and record item 5 as HELD/pending for that transition (stage 07
  records WARN; aligning the two is part of the pending verdict).
  (Opus recommendation on file: data-sheet/still opening allowed if
  recorded, map gate only when the destination is a map.)
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] On every script version change, recheck the
  Rel block list, rail descriptions, plant/payoff, and the JN
  silence list before the plan is used. A locked description list is
  valid only with a matching script sha256; a different fingerprint
  voids the list, it does not pass it. Shifted unit codes remap
  panels, trigger words, Rel, pace samples, combined manifest,
  music onsets, and global subtitles together; old codes are never
  silently reused.
- [TEST 2026-12-25] Prologue→first-block Rel pattern (no origin
  card, prologue marker line spoken over the rail, act I boundary)
  and epilogue-without-JN using punch silence: feel/duration not yet
  judged by Skipper's eye/ear.
- [LOCKED Skipper 2026-12-11] A stale fact card is emptied in
  montage/rotation beats.

## Non-Rel joins [TEST]

- [TEST 2026-12-25, beegnyc 06/09 trial] Non-Rel joins use one device
  per join kind per episode, written as a small table in the block
  header (`grammar_sambungan`: join kind → device → duration).
  Deletion test: a transition that can be deleted with nothing
  breaking is decoration and is removed or justified in `catatan`.
  Rel Fullscreen block transitions are exempt — they are [LOCKED]
  and are not re-decided by this table.
- [TEST 2026-12-25] Audio lead/lag (J/L) may soften a non-Rel join only
  where it does not move a `kata_pemicu`, a JN silence, or a Rel
  boundary; the offset is recorded in `jeda[]`, owned as visual time
  here, never by re-timing VO (stage 02).

## Troops and contact

- [LOCKED Skipper 2026-12-24] Acting-troops law (idle garrison,
  VO-named vassal block, visible contact, castle exit, legend):
  home `05-video-creator/motion/creator/constraint-rules.md`,
  pointed to here, never restated. Shot-plan consequence only:
  a beat declares `pasukan[]` for acting parties alone, so the
  plan never asks the frame to draw a party the law forbids.

## Motion thesis and effects

- [TEST 2026-12-24, open-source synthesis] Per-block motion thesis:
  nothing on screen unjustified by the thesis (genjutsu origin).
  Effect purpose classes: decoration is a tell unless a written
  reason exists (Fluke-Motion taxonomy). Block concept menu: the
  same concept two blocks running is an audit warning (bang-motion
  origin). Through-line per block with an inter-block fingerprint;
  generic candidates are struck. Act motion budget: if every block
  climaxes, none does. All of these are test integrations, not
  locked rules; extra beat fields they imply
  (`transisi_masuk`, `kelas_tujuan`, `kaitan_tesis`,
  `alasan_dekorasi`, `anggaran_gerak`, …) are recorded when present
  and reported missing on old beat data, never retro-faked.
- [TEST 2026-12-25, beegnyc trial proposal] beegnyc editing taste
  for war/micro beats, until Skipper's eye verdict.
- [LOCKED Skipper 2026-12-24] Family-tree / data-sheet pruning shot
  states follow the data sheet as collected in stage 03; the plan
  records which pruning state each beat shows.

## Data-motion congruence [TEST]

- [TEST 2026-12-25, beegnyc 25 trial] Every animated change claims a
  change that exists in the data. A frozen mid-transition frame must
  still read as true data; interpolated values that never existed are
  labelled as moving or dissolved, not morphed. Rescaling an
  axis/frame is a separate stage from changing values. A mark
  (colour, block, icon) is never reused for a different party without
  a visible identity change. Without a shared dimension,
  cut/dissolve — do not morph. `schematic: true` remains the locked
  exit for approximation; the acting-troops law stays pointed to
  stage 05, not restated here.

## Manifest

- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] The block JSON is the source of truth; the
  Markdown table is generated from it. Mandatory beat fields and the
  header contract are in `support/manifest-contract.md`. A plan
  with 0 beats examined fails.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] On-screen text is English, for viewers.
  Panel codes, verification status, and production notes live only
  in `catatan`. A hedge is written as plain words ("Mamluk accounts
  say"), never as a status code on screen.
- [TEST 2026-12-25, ep2+ contract/active in v1, Skipper lock untraced] Credits use the shared `credits-manifest/1`
  schema across stages; licence data is not re-invented per block.
- [TEST 2026-12-25] One combined manifest entry per image (order,
  cut word, kind, decision owner); fullscreen/panel branch per image.
  All blocks use the same beat-JSON shape — a block in a different
  shape is unfinished, not a variant.
- [TEST 2026-12-25] Optional beat fields, recorded when present and
  reported missing on old data, never retro-faked: `pertanyaan_peta`
  (first beat of a map segment), `jangkar_mata{dari,ke}`,
  `label_baca{teks, rumus, lantai_detik, tahan_detik?, baru?,
  mulai_detik?}`, `zoom.selesai_detik?` (seconds from beat start).
  Header may carry
  `grammar_sambungan`. Pacing distribution figures are generated from
  the manifest by the checker, never typed by hand.

## Contact sheets

- [LOCKED Skipper 2026-12-25] Contact sheets are judged one by one
  by Skipper; an unjudged sheet is not locked. [TEST 2026-12-24]
  Frame claim test per frame: named parties visibly present, contact
  visible where claimed. Style proof before sheets, one visual change
  per beat card, at most two revision rounds per gate [general craft,
  adopted as procedure].
- [TEST 2026-12-25, visual-notes (MIT) / OpenShotDesigner
  (GPL-3.0) idea only, no code copied] Before contact sheets, a block may be
  played as a timed animatic (still frames + VO timing from the
  manifest) to judge rhythm; the animatic judges pacing only and
  locks nothing — sheets are still judged one by one by Skipper.

## Scene cuts and internal visual beats [TEST]

- [TEST 2026-12-25, Opus+Gemini four-style review, Skipper order
  21:28 WIB; priority 2 of 4] Scene cuts stay slow; pace is made
  inside the shot by an ordered sequence of internal visual beats,
  one visual action per VO trigger word. What is new here is the
  beat-order discipline only — the VO trigger word itself is
  already owned by vo-trigger-timing and is not restated.
- [TEST 2026-12-25] Simultaneous-action exception: where the
  story event is simultaneous (contact, clash, a gate opening as
  troops exit), the actions stay simultaneous so contact remains
  whole; sequencing must never split one event into false order.
- [TEST 2026-12-25] Empty-map duration and shot duration are
  separate metrics and are reported separately: a long shot with
  internal beats is not an empty map, and a short empty map is
  not excused by a fast cut rate. Neither metric is a score or
  a target; both are reported for Skipper's eye verdict.
- [TEST 2026-12-25] Risk recorded: micro-keyframing every word
  turns the shot into a slide. Internal beats follow spoken
  claims, not every word; a beat with no claim change does not
  move. Fern/Vox cut rates (19-39 and 21-29 cuts/min measured)
  are rejected for Atlas texture; Atlas measured 4.98 cuts/min,
  median shot 9.37 s, on the locked prologue sample only.
