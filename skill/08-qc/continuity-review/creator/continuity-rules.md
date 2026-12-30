# Continuity-review rules — Atlas Chronicle

Single canonical home for continuity-review rules. On conflict the
newer rule wins [LOCKED Skipper 2026-12-25]; superseded items live in
`support/superseded.md`, one line each. [TEST] and [PROPOSAL] never
override [LOCKED]. [TEST]/[PROPOSAL] items are WARN and never hold
a gate — including items labelled "integration gate", whose
gate-holding status is pending Skipper's verdict. An item FAILs
only under a [LOCKED] rule or as evidence integrity. No score without a rubric Skipper has locked;
gates pass or fail per written item, and a finding is recorded as
FAIL / WARN / INFO with its evidence, never folded into a number.

Research basis (2026-12-25): `riset-qc-continuity-20261225.md`,
`riset-qc-videoqa-20261225.md` and
`riset-qc-opensource-beegnyc-20261225.md` in `~/workspace/your_files/`
(v1 `review_kontinuitas` v1.1.0 read in full; the custom-skills copy
was byte-identical, one source, not two). Conflicts found there are
resolved below, newer wins, and recorded in `support/superseded.md`.

Visual rules are pointed to, never copied: map furniture, wash dose,
zoom grammar, still style, pop-up form and label geometry live in
their owner stages (`04-shot-plan`, `05-video-creator`) and the
episode's locked format file. This skill names the violated item and
gives the verdict. Where an owner-stage v2 home is not filled yet,
the pointer is to that stage plus the episode's locked format/shot
plan — the absence is stated, not papered over with a copied rule.

## Identity and boundary with video-qa

- [LOCKED, date unknown] Continuity review is the plausibility of
  frame **content** against the story, the fact sheet and sibling
  shots (script supervisor). It runs on every production image plus
  sample frames per block **before final render**. Three different
  measures: pixel audit = colour/mood, consistency = identity against
  the sheet, continuity = content makes sense.
- [LOCKED 2026-12-21, Skipper verdict] One check, one owner.
  Continuity (pre-render): story makes sense, wash/labels per fact
  and period, period/anachronism check, still style and face/glyph,
  planned transitions between shots correct. Video-qa (post-assembly):
  periodic frame QC, loudness/true peak, burned subtitles, joins
  between blocks (black/ghost frames), credits `--final` gate,
  on-screen claim vs rendered VO, rendered panel-rail-narration sync.
  Handover: verdict list per shot/still (PASS/FIX/FAIL plus defects
  Skipper accepted, recorded as his decision) to video-qa before
  final render.
- [LOCKED 2026-12-25] Render hold (owned by `07-assembly`, pointed
  to here): no full-episode render without a new Skipper order.
  QC-pack, contact-sheet and fixture work may proceed; a green
  G-CONT never lifts the hold and never authorises a render.
- [LOCKED, date unknown] One verdict per image: PASS / FIX (name the
  single variable changed) / FAIL (regenerate, prompt lock tightened).
  Recorded beside the pixel audit. Remaining defects are reported as
  they are, including generator-invented text left in place.
- [LOCKED, date unknown] A note is not a pass: a recorded defect is
  FAIL until fixed or explicitly accepted by Skipper; acceptance is
  recorded as a **Skipper decision**, not a QC pass. In a v1/episode
  QC pass (G4), FIX/FAIL only enter the revision notes — no
  regenerate/re-render until Skipper reviews v1 (G5); regenerate is
  only legitimate in pre-assembly asset review.
- [LOCKED, date unknown] Sticky defects: a defect class that recurs
  however tight the prompt lock (the nose-glyph case) is not
  re-rolled and not blind pixel-patched — redesign the shot to remove
  the failure surface. A feathered-ellipse patch is only for a small
  interior mark with coordinates measured from a zoom crop of the
  same image, verified at zoom.
- [LOCKED, date unknown] Lock upstream: a new failure caught by
  review must birth a lock in the owner stage (shot plan / map /
  still generation), not merely a new check item here. Readable text
  inside a still is FAIL (no glyphs).

## Creator: preparing the QC pack

The creator lane makes no stills and no maps. It prepares evidence so
the gate can judge from proof, not from claims. Formats:
`support/frame-manifest.md` and
`support/contact-sheet-and-fact-pack.md`.

- [TEST 2026-12-25, integration gate, pending Skipper] The frame
  manifest is the single integration source, one entry per unit:
  ordered final images + `potong_kata` + kind/display/owner **per
  image** + text exactly the locked script. Fullscreen/panel branch
  is per image, not per code/tier. Cross-lane/package conflicts must
  be 0; a waiting unit (visual not yet existing) is refused with a
  clear message, never invented. Key frames are whole 1080p PNGs at
  final frame numbers from the production engine, not from a separate
  layout script, each with a state fingerprint (hash of beat data /
  assets / config / code / frame number); a passed beat is not
  re-judged unless its fingerprint changes, and a missing
  fingerprint refuses (without it the exemption cannot be proven).
  Every image/sheet file is opened: dimensions parsed (PNG, JPEG
  any SOF, WebP VP8/VP8L/VP8X, GIF), structural integrity checked
  (PNG chunks/CRC, legal IHDR colour-type/bit-depth, IDAT
  decoding to exactly the declared raster size, Adam7 passes
  included; JPEG DQT/DHT/SOF/SOS structure plus an operational
  minimum entropy-scan size for the declared dimensions; WebP
  RIFF/chunk sizes plus a real image chunk), and operational
  minimum dimensions per display kind enforced (fullscreen
  960x540, panel 480x270, inset/pop-up 240x135, sheet 240x135 —
  operational floors, not Skipper numbers). A header-only, stub
  (1-byte IDAT/scan under a large header), truncated or
  thumbnail-size file refuses; unreadable dimensions are FAIL
  plus NOT MEASURED, never a silently skipped size check.
  JPEG/WebP pixel data is not decoded by the audit (no stdlib
  decoder); their integrity check is structural plausibility
  only, never claimed as decode. Manifest types are exact:
  `complete` a JSON boolean (`"false"` refuses), `display`/
  `kind` schema values (a `full-screen` typo refuses, never
  lowers the floor), `fallback_tier` the integer 0.
- [LOCKED 2026-12-24] Contact sheet before render, and the sheet
  shown to Skipper passes the sheet gate below before it may be
  called QC-passed.
- [TEST 2026-12-25, integration gate mechanics, pending Skipper]
  Sheet format mechanics (not part of the lock above): per block
  (about 12 beats/page [PROPOSAL]), maximum 4 columns, panel width
  measured from the sheet image (480 px on a 1920 px sheet is an
  operational [TEST] threshold, WARN only, not a Skipper number),
  labels outside the image (beat code, VO trigger word, estimated
  second before ASR, map role, zoom state, asset status), two
  panels where state changes, inset at real size plus a phone-size
  version. A sheet is declared complete or incomplete explicitly;
  a placeholder only ever appears on an incomplete sheet, and an
  incomplete sheet cannot pass G-CONT.
- [TEST 2026-12-25, pending Skipper] Rel transition sheet and
  effect specimen formats: Rel sheet 2 panels per transition (rail
  phase + still-fullscreen phase), no empty slot; specimen one row
  per candidate at fractions 0 / 0.5 / 1, labelled kind + purpose
  class + trigger word, verdict column left blank for Skipper; an
  effect without a specimen verdict does not enter a large block,
  and rejection is recorded with its reason. Findings are WARN
  until Skipper locks the format.
- [TEST 2026-12-25, pending Skipper] Fact pack per shot: the
  slice of fact sheet / period profile / visual reference sheet relevant to that shot, the
  named figures in it, source status ([BELUM VERIFIED] stays
  visible), and **one claim sentence per shot** written from narration
  plus shot intent, one line per shot id in one file, so every QC
  layer checks the same claim. The fact pack excerpts the fact sheet;
  it never rewrites it (owned by `01-script`). A missing claim
  sentence or fact reference is WARN [TEST], never silently passed;
  a frame internally implausible is judged under the content
  checks below.
- [TEST 2026-12-25, pending Skipper] The pack carries a structured
  blank verdict list per shot/still/sheet (PASS/FIX/FAIL, evidence, thesis question)
  ready for review-qc and for handover to video-qa.

## Content checks (verdicts; rules pointed to)

Each item failing is FAIL, not a note, unless marked [TEST] (WARN for
Skipper's eye, never silently upgraded or hidden).

- [LOCKED, date unknown; wash scope 2026-12-27] Map plausibility
  against the fact sheet: wash, where the beat declares it,
  covers only the VO-named/event territory correct per the
  fact sheet (non-wash elsewhere is correct);
  city/faction labels in the correct position; an estimated border
  is dashed and labelled, a firm border without a source is FAIL;
  territory state follows the VO date (a future state coloured in is
  leaking the future = FAIL); the event location is not covered by
  panel/fact sheet while the panel shows; the marker stays on the
  location after the panel fades. Panel position is dynamic per shot;
  a fixed position is not a gate. Episode-1-only geometry (right
  rail, marker sizes, layout v6.5) never judges an episode-2+ frame.
- [LOCKED 2026-12-08] Period/anachronism check on **every** still
  (panel, fullscreen interlude, war map), new or reused: open at full
  size; compare each period-profile category per side (civil and
  clerical dress, armour/weapons, cavalry, fleet/ships,
  buildings/castle/city, heraldry, everyday objects) with the event's
  period/region per the period profile and visual reference sheet —
  not a fixed range, not the reviewer's guess. Style anachronism also
  fails: 19th-century Orientalist dress from a Delacroix anchor is
  FAIL even when the brushwork is right (style is not content). An
  anachronistic generated still is FAIL and remade; it cannot be
  saved by a label — a date label is only for a real painting/portrait.
  Batches are checked whole, not sampled: labelled contact sheet for
  the eye verdict plus full-size check per still, verdict recorded
  per still before handover. The prompt-side lock for this check
  lives upstream in `04-shot-plan`; the verdict lives here — one home
  each, pointers both ways, no second copy of the wording.
- [LOCKED, date unknown] Panel credit line: real painting = painter +
  year (which is also its anachronism label); generated still =
  "AI generated"; missing = FAIL. Correctness of the credit is judged
  here; visibility at final size in the rendered frame is video-qa.
- [LOCKED Skipper 2026-12-30 "B", replaces the older faceless rule]
  Named figure's face frontal or three-quarter = FAIL; a side profile
  is allowed, and the same figure keeps the same face and dress in
  every image. Any glyph (letter, digit, signature, book/scroll
  writing) = FAIL.
- [Skipper 2026-12-30] Figures who interact (offering, speaking,
  receiving) face each other on one line of action; a figure turned
  away from the person it deals with = FAIL. Judged by eye.
- [LOCKED 2026-12-11] A dominant anonymous group with backs to camera
  without a narration reason = FAIL (except fully hooded/helmeted or
  far and faceless): from-behind is only for named figures, anonymous
  figurants may face camera.
- [TEST 2026-12-24, pending Skipper] Clean still + inset only on data
  sheets: fullscreen still carries no inset; a place-marking still is
  preceded by a zoom to its location; inset anchor only on a data
  sheet, pin + name per beat, readable at phone width, content a
  territory cut-out not the whole world. Still content matches its
  event words: who acts in the VO reads as acting in the image.
  Fire/api is deleted everywhere incl. Baghdad [LOCKED
  2026-12-27, home shot-rules prolog]: any fire marker FAILs,
  it is not a label form. Other findings here are WARN for
  Skipper's eye; the period/face/glyph checks above stay full FAIL.
  Inset on a map surface and inset on a still/data sheet are
  different surfaces; do not flatten the distinction.
- [LOCKED 2026-12-24] Acting-troops law: home
  `05-video-creator/motion/creator/constraint-rules.md`, pointed
  to here, never restated. Continuity consequence only: a frame
  breaking that law is a FAIL finding here, judged against the
  constraint home (readable troop colours / anti-near-black
  gate: home `05-video-creator/scene` color-rules); the verdict
  list and tells catalogue
  (`../review-qc/support/tells-anti-ppt.md`) live here.
- [LOCKED Skipper 2026-12-24 08:02] Flood form home:
  `05-video-creator/effects/creator/vfx-rules.md` (irregular wash,
  circle/oval forbidden). Continuity consequence only:
  `wash-lingkaran` is a FAIL finding here.
- [TEST 2026-12-25, pending Skipper] Pop-up only on a map shot,
  never over a clean still; pop-ups are re-mapped to the active
  script sentence, dropped/doubled pop-ups recorded; a pop-up does
  not cover label, legend, contact label, pin/arrow/troops/shield/
  contact — collision (`popup-menutup-legend` tell) is fixed by
  position/size from the clean base before integration, recorded
  as a reviewer finding in the verdict list (never a
  creator-manifest field). Findings are WARN until Skipper locks
  the rule.
- [TEST 2026-12-25, pending Skipper] Vox-style-classic grammar as
  judged here: zoom lands on the place word, clean still, one slow
  camera move, the same map never two beats running (WARN at sheet
  level; the beat-data dispatcher refusing it upstream is a different
  layer, do not equalise the levels without a verdict). Empty-map
  principle + figures: home `04-shot-plan` shot-rules, pointed to
  here, never restated. Region/tactical are deleted as frame categories
  [LOCKED Skipper 2026-12-25 10:28-10:29; rule home
  `04-shot-plan` shot-rules, pointed to here]: continuous zoom
  from the Vox world map is the grammar, so no per-level gate may
  fail a correct continuous-zoom frame, and a frame declared
  region/tactical is stale data, not a category to judge. War/micro
  remain their own categories.

## Sheet gate and integration gate

- [LOCKED 2026-12-24] Combined contact-sheet gate: per-asset QC is
  not enough; one item failing fails the sheet even if every still
  passes at full size. Gate result recorded per sheet (file name,
  panel count, panel width, failed items); a failed sheet is
  never shown as pass evidence. The mechanics below are not part
  of this lock.
- [TEST 2026-12-25, integration gate mechanics, pending Skipper]
  The sheet file is opened and hashed, dimensions and integrity
  checked (above), panel width measured from the sheet image, and
  every panel matched to a manifest unit (`panels_detail`:
  unit_id + displayed label) with every unit appearing on a sheet
  — self-confessed booleans are not evidence. Empty/placeholder
  panel on a sheet claimed complete, a sheet declared incomplete,
  panel count differing from the manifest, an unknown/swapped
  panel label, or a unit on no panel = FAIL; label-vs-content
  beyond the displayed code (stale caption, map panel labelled
  still or the reverse) is a reviewer verdict-list finding, FAIL
  when recorded; still panel under 480 px measured = WARN
  (operational [TEST], never holds the gate).
  `panels_detail` matching proves the manifest agrees with
  itself, not that the sheet image shows those panels/labels:
  the in-image panel/label check is MANUAL and mandatory
  (checklist B), and the audit WARNs it on every sheet so a
  plain/blank sheet never passes silently.
- [LOCKED 2026-12-27, homes environment §1D + shot-rules
  prolog] Wash only for VO-named polities / the event area of
  that beat; a non-wash frame/panel (`negara_vo=[]` +
  `mask=[]`) is CORRECT, never a finding — the old
  `region-tanpa-wash` tell is superseded. Wash/mask for a
  polity the VO does not name, or wash declared but unreadable,
  FAILs. Wash adalah highlight wilayah [LOCKED Skipper
  2026-12-27 15:55 WIB, canonical home environment §1M]:
  pigmen wash jangan mendekati warna land/sea palet v4
  (ΔE CIE76 >= 35 terhadap ramp darat/sea/inti sungai v4;
  beat ber-wash/mask wajib deklarasi_warna.wash=[{negara,rgb,model,tint,border,garis_temu,reveal,giliran,hilang_setelah_detik}] (reveal sesudah-kamera-settle, giliran bergantian-sesuai-vo, hilang_setelah_detik 2-5; level dunia tint saja tanpa border (border/garis_temu tanpa-border-tint-saja)),
  kosong/bukan rgb/ΔE<35 FAIL gate 04 + 08 dari satu modul
  wash_warna.py; ambang operasionalisasi checker, pigmen
  deklarasi bukan tint 0,20 opsi C). Label power/city/river
  boleh tampil saat zoom per §1A/§1H — highlight tetap wash,
  label bukan highlight, label tampil di area non-wash bukan
  temuan. Model wash area aktif opsi C [LOCKED Skipper
  2026-12-27 18:24, canonical home environment §1M]: border
  tebal tinta warna area + tint 0,20, garis temu satu border
  bersama tinta gelap netral, label di atas wash; motif D
  fill / dua tinta berdampingan di garis temu = FAIL.
  Region/tactical are deleted as frame categories
  [LOCKED 2026-12-25]; zoom is continuous `frame_km`. The
  same locked set is gated mechanically in video-qa
  `gate_aturan.py` (palet v4 sea hangat (204,195,169) rejecting
  blue sea/opsi B, pigmen wash ΔE>=35 dari land/sea v4 §1M,
  api/crossfade FAIL, inventaris per beat,
  tile prolog world map, environment <=5%, subtitle light,
  red year pop-up on change, landmark anchor, compass
  world-only, inset/legend conditional war/micro).
  Urutan layer peta [LOCKED Skipper 2026-12-27 17:23,
  canonical home environment §1N]: base-map terbawah ->
  base-wash -> wash-area-aktif opsi C -> sungai-jalan ->
  pin-kota -> troop-banner -> label -> furniture ->
  chip-tahun -> subtitle paling atas; beat peta tanpa
  `deklarasi_layer` urutan kanonik itu, atau layer
  hilang/tertukar, FAIL (gate `layer_peta` video-qa +
  shotplan_check, satu modul layer_peta.py). Frame yang
  labelnya tertimpa wash/pasukan atau subtitlenya tertutup
  furniture adalah pelanggaran urutan ini, bukan selera.
- Integration items, proven by real draft defects. FAIL under
  their [LOCKED] homes / evidence integrity, never under a
  [TEST] label alone: fallback tier 0 everywhere before render
  (fallback > 0 refuses render); duplicate image content across
  units in different contexts, checked by hash/content not path,
  legitimate only as a prolog echo declared in writing in the
  manifest; manifest unit text equals the active script word for
  word (JN lines without the pause-marker prefix). [TEST pending
  Skipper, WARN, does not hold the gate] multi-image units carry
  `potong_kata` for every second-and-later image or a written
  single-image reason, the trigger word present in the unit text;
  after a script revision, shifted codes mean panel two, Rel,
  pace sample, manifest, music onsets and subtitles are all
  re-mapped before assembly. Whether the purely [TEST] items
  should hold the gate is pending Skipper's verdict.
- [TEST 2026-12-25, pending Skipper] Fullscreen map reaches the
  frame edge; a cream/white box margin on the **assembled frame**
  (not the source panel) is WARN. **This bullet is the one home
  for the numbers**: edge strip 24 px; near-cream is within 16 per
  channel of `0xF2E1B8`, plain white is every channel >= 250;
  near-cream + white fraction over 0.45, or white alone over 0.10,
  is the finding (operational thresholds [TEST]). Executor:
  video-qa `video_qc.py` samples the assembled file and prints the
  worst fractions; `07-assembly` points here and restates no
  numbers. One verdict owner (continuity), one executor
  (video-qa), stated explicitly so it is not double-judged.

## Mechanical audit and tells

- [TEST 2026-12-24, pending Skipper] One audit script, findings
  addressed `panel:beat` in the form **evidence + thesis question**:
  evidence is measured (number/field/hash/colour), motion criticism
  carries a number, not a feeling. [TEST] findings are WARN for
  Skipper's eye and never hold the gate; an item FAILs only
  under a [LOCKED] rule or as evidence integrity. Passing the audit is
  not proof of taste and never replaces the eye/ear verdict; a defect
  the eye catches that the audit passed must birth a new tell/check
  entry plus an upstream lock. In v2 the shipped mechanical layer is
  `../review-qc/scripts/manifest_audit.py` (manifest, sheet, label,
  pop-up, duplicate, fallback, `potong_kata`, text==script); the
  13 anti-PPT codes and the tells catalogue are specified in
  `../review-qc/support/tells-anti-ppt.md` — codes whose inputs
  (beat timing, text levels, zoom factors) are not in the frame
  manifest are MANUAL there, not claimed as script-checked.
- [TEST 2026-12-24, pending Skipper] A new tell only enters the
  catalogue from a real caught defect with its case named; never
  import an outside repo's list raw. Tells that also live in the
  effect dispatcher are two deliberate layers (plan/sheet vs effect)
  with cross-pointers, not a duplication to delete.

## Deferred item 15 and FINAL pointer

- [TEST 2026-12-25, pending Skipper] vo-production checklist item 15
  is DEFERRED to 08-qc (screen labels only exist after the shot plan,
  which waits on the G-VO manifest). Its pre-render half lives here:
  the creator puts the on-screen label list per unit (fire label,
  polity/city label, panel/card title, important names) into the
  frame manifest (the `important_names` field is declared per
  unit, possibly empty; an absent field and a declared-empty list
  are both reported WARN, never silently passed — whether an
  absent field or a missing important name holds G-CONT or is
  report-only is [TEST pending Skipper], undecided), and
  review-qc matches each label's wording against the unit's
  `teks_kanon` by word-boundary phrase (a substring inside another
  word is not a match); an important name spoken in the VO but not
  shown on screen is reported WARN [TEST pending Skipper: whether
  it holds G-CONT or is report-only is undecided]. One pre-render
  verdict owner here; video-qa only
  verifies the label is visible in the final frame and runs the
  muted pass on the assembled file (cross-pointer in
  `../../video-qa/creator/video-qa-rules.md`). Subtitles stay
  mandatory [LOCKED], never optional. Reported, does not hold G-CONT
  pending Skipper's verdict.
- [TEST 2026-12-25, pending Skipper] G-AUDIO-B pointer only: a render
  is FINAL only with G-AUDIO-B = PASS (USABLE) recorded in the
  decision document (owned by `06-audio/bgm-sfx-creator`, applied by
  `07-assembly`); otherwise ANIMATIC. The handover list records the
  G-AUDIO-B status (PASS/FAIL/not yet run + open items) as a FINAL
  condition; continuity does not measure audio, does not verdict
  FINAL, and copies no VO-protection numbers. The binding pointer for
  the assembled file sits in video-qa; this note keeps the status
  visible in the QC pack. An ANIMATIC label does not change per-shot
  continuity verdicts.

## Handover

- [LOCKED 2026-12-21] Handover itself (the blank-list format
  above is [TEST]): the verdict list per shot/still/sheet, with
  Skipper-accepted defects recorded as his decision, is handed to
  video-qa before final render, together with the claim-sentence file
  and the G-AUDIO-B status line. A content defect first found in the
  assembled file returns here as a continuity finding.
