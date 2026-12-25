# Assembly rules — Atlas Chronicle

Single canonical home for assembly-and-delivery rules. On conflict
the newer rule wins [LOCKED Skipper 2026-12-25]; superseded items
live in `references/superseded.md`, one line each. [TEST] and
[PROPOSAL] never override [LOCKED]. No score without a rubric
Skipper has locked; gates pass or fail per written item.

Research basis (2026-12-25): v1 skill + scattered rules + beegnyc
report and open-source report in `~/workspace/your_files/`
(`riset-assembly-v1-tersebar-20261225.md`,
`riset-assembly-opensource-20261225.md`). Internal v1 conflicts
K1–K8 from that report are resolved below, newer wins, and recorded
in `references/superseded.md`.

## Hold and honest stage labels

- [LOCKED 2026-12-25] No full-episode render without a new Skipper
  order ("Jangan render full dulu"). Skill, manifest, contact-sheet
  and fixture work may proceed; the hold is not lifted by approvals
  of other work.
- [LOCKED, date unknown] Stage labels are honest: draft / animatic /
  assembly / render / SIAP TINJAU. Never claim "finished" or
  "assembly done" before the file, VO/BGM and QC exist. NOT MEASURED
  is reported as NOT MEASURED, never as PASS. Every deviation,
  fallback and QC warning is written in the log and review sheet.

## Inputs and refusal (pre-assembly gate)

[TEST] items in this file that are marked "integration gate" are
still mandatory gates: assembly refuses / the segment is rejected
exactly as written. The [TEST] label only records that Skipper has
not yet locked them as rules (pending his verdict on a sounded
clip); it never makes the check optional.

- [TEST 2026-12-25, integration gate, pending Skipper] The combined
  per-unit manifest is the only
  assembly source: ordered images per unit, `potong_kata` (word cut
  point) where an image changes mid-line, kind/display/owner per
  image, and text exactly equal to the locked script. Assembly
  refuses to start when: text != script, fallback tier > 0,
  duplicate image content in different contexts, a unit has >1 image
  without `potong_kata` or a written reason, cross-package conflicts
  > 0, or a unit is still waiting on its owner stage.
- [LOCKED, date unknown] Inputs: shot plan JSON carrying the script
  sha256, VO manifest with real WAV durations (estimates replaced
  before frames are built), BGM/SFX decision document, credits
  manifest, gate-passed stills/panels/maps. A gate result covers
  only the range, plan hash and builder it names; rendering a range
  requires a pass covering the whole range at the current hash.
- [LOCKED, date unknown] Assembly rejects segments whose visual gate
  failed and returns them to the owning stage; it never patches
  visuals with overlays, never re-times VO, and never edits locked
  script wording. Stale plan fields (fullscreen outside conditional
  interludes, rail/timeline field pointing left, a thumbnail field)
  mean the plan is stale: return it to 03-shot-plan. The plan gate
  must accept continuous-zoom plans [2026-12-25]; do not reject them
  with retired region/tactical level rules (war/micro remain their
  own categories).
- [LOCKED 2026-12-14, geometry updated 2026-12-22] Any builder,
  including sample/test scripts, reads the episode's locked format
  file and the Alegreya / Alegreya Sans fonts from the episode font
  folder explicitly; no new style/layout/font, no silent system-font
  fallback, missing font = stop. The gate reads whatever format
  version the active episode locks; assembly does not freeze episode
  geometry numbers (resolves K6: ep1 720p geometry vs ep2+ 1080p
  furniture).

## Master format

- [LOCKED 2026-12-21] Episode 2+ final: 1920x1080, 16:9, 30 fps,
  rendered natively at 1080p. Test/QC renders: 960x540 only.
  Episode 1 stays 1280x720 as published; no re-render, no upscale
  (no 720p->1080p transcode presented as 1080p).
- [LOCKED 2026-12-21] No 9:16 / 1:1 derivatives and no watermark
  without a Skipper decision; the locked layout fills every corner.
- [TEST 2026-12-25, per machine] Serial rendering with cache kept,
  finished blocks never re-rendered, full resolution only for
  product/final/detail checks; contact sheet before full render.
  Numbers here are machine procedure, not quality gates.

## VO placement per block

- [LOCKED, date unknown] VO is produced per line and assembled per
  block from the VO manifest, which is the timing ruler: assembly
  places each line WAV at its timeline onset (`onset_s` in the
  assembly manifest, from the final onsets file — not `onset_dtk`,
  which is the first voiced frame inside the WAV; field mapping in
  `references/manifest-and-ffmpeg.md`) plus designed pause,
  inserts designed silence, and completes measured pauses; it never
  recomputes line timing. SRT/ASS cues are built from the same final
  onsets (sync gate).
- [TEST 2026-12-25, integration gate, pending Skipper] Final
  onsets are used as-is. When a final
  `--onsets-json` (or manifest phase list) is supplied, no extra
  shift parameters (`--extra-per-jn`, `--quote-hold`, `--extra-at`
  or equivalents) may be combined with it; silence/quote/zoom/dip
  cues are read from the Rel manifest `fase`, never recomputed. The
  integrator hands the final onsets file to the audio lane unchanged.
- [TEST 2026-12-25] Directed pauses ([NAPAS]/[HENING]) are mapped
  from measured placement; a mapped pause of 0 s is a recorded FAIL
  for that transition, and the 20-unit spread pace check runs before
  assembly. Pace/speed choices themselves belong to 02-voice-over.
- [LOCKED, date unknown] `kata_ts` word timestamps from a real
  source are required for tagged words before a final. The
  `ts_sumber` vocabulary is owned by 02-voice-over
  (`asr` / `listened` / `estimated`, vo-rules); assembly points
  there, never restates its own tokens, and `estimated` is WARN,
  animatic only — `manifest_check.py --final` rejects it.

## Rel Fullscreen transitions, JN, quote, silence

- [LOCKED 2026-12-23] Every block transition is Rel Fullscreen:
  zoom out -> rail moves/zooms -> next still fullscreen with the rail
  still visible -> into the map within 1.4 s. The timeline exists
  only in transitions. Background is one whole parchment sheet
  generated per episode; patching or stacking backgrounds is
  forbidden — a defective background means regenerating the whole
  sheet. Motion is code-drawn without crossfade (ghosting).
- [LOCKED 2026-12-23] Five-input checklist — Background, Rel,
  Script, original Still, Map — one failure and the final render
  refuses. Small description text comes from the script in full;
  each still is unique to its block; block list in config equals
  script headings; on-screen quote matches the script [QUOTE LAYAR]
  entry; watermarked previews are rejected by the gate.
- [LOCKED 2026-12-23 17:40] The block summary (JN) is spoken over
  rail movement, not over a still. JN lines are ordinary manifest
  `lines` entries (text, VO file, onset, duration) and are
  subtitled like any line; `rel_in.jn_line_id` only points at the
  entry. Phase timing (silence/quote/zoom/dip) lives in the timed
  `rel_in.fase` entries, the single home — no separate
  `silence_s`/`quote` fields. 3 s silence only at act
  boundaries and the heaviest beats; ordinary transitions have no
  silence. A verified quote is held 7.0 s, separately, only at an
  act boundary / heaviest beat. Act titles appear only at act
  boundaries, with the quote. Room tone/ambience fills silence;
  digital silence is forbidden.
- Pointer (2026-12-25): the aligned digital-silence FAIL
  threshold is 0.5 s at/below -80 dB, recorded in
  `07-qc/video-qa/creator/video-qa-rules.md` (newer/tighter);
  `assembly_qc.py` detects at 0.5 s (flipped 2026-12-25,
  Sonnet S5).
- [LOCKED 2026-12-23] Which transitions carry silence/quote is read
  from the episode head / Rel phase manifest; episode-specific JN
  codes are instances, never frozen into this rule.
- [TEST 2026-12-25] Prolog->first-block and epilog Rel patterns, and
  the open conflict where a block opens on a data sheet/still instead
  of a map: record `peta_jenis` as-is and record checklist item 5 as
  FAIL for that transition until Skipper rules. Do not silently
  decide it.
- [LOCKED 2026-12-18, narrowed 2026-12-21] Conditional fullscreen
  interludes inside a shot (3–4 s; ep2+ some post-contact war action,
  max 3 s) remain conditional; they do not replace Rel block
  transitions (resolves K5). Subtitle stays visible; the rail
  appears only in Rel transitions (ep1: as published). AI label
  stays on generative stills.

## Segment integrity and concat

- [TEST 2026-12-25, integration gate, pending Skipper] A
  still/image is held for the full segment
  duration (`zoompan=...:d={frames}` or equivalent); without the hold
  the segment collapses to 1 frame — a known defect class.
- [TEST 2026-12-25, integration gate, pending Skipper] Per
  segment, video–audio stream duration
  difference <= 1 frame (plus recorded AAC priming tolerance); more
  = segment rejected.
- [TEST 2026-12-25, integration gate, pending Skipper] Montage
  uses uniform intermediate `.ts`
  segments + the concat demuxer, never the ffmpeg concat filter
  (proven to drop/trim the first segment). Segments must share
  codec/size/fps/pix_fmt fingerprint before joining (resolves K7;
  the old 0.5 s duration tolerance is superseded).
- [TEST 2026-12-25] Edge-margin check: fullscreen maps reach the
  frame edge; a cream/white box margin on the assembled frame is
  WARN. The numbers' one home is continuity-review
  (`07-qc/continuity-review/creator/continuity-rules.md`), pointed
  to here and never restated; the executor is video-qa
  `video_qc.py` on the assembled file. Assembly does not re-judge
  it with a second copy of the numbers.
- [LOCKED, date unknown] Locked joins win over taste: clean
  war->micro cuts as locked in the visual stages; stacked
  transitions are disliked (ghost crossfade). The same-anchor
  0.8 s region->tactical join belongs to legacy level plans only —
  region/tactical as frame levels are retired [2026-12-25] in
  favour of continuous zoom from the world map (see
  `references/superseded.md`); do not apply it to continuous-zoom
  plans.
- [TEST 2026-12-25] The beegnyc transition ladder may be tried on
  joins nothing else locks; never a pass/fail condition (see
  `references/beegnyc-test-creator.md`).

## Subtitles

- [LOCKED, date unknown] Burned-in subtitles are mandatory on every
  episode; SRT/VTT sidecars accompany, never replace, the burn-in.
- [LOCKED 2026-12-22] Episode 2+ form is subtitle A: parchment
  plaque, Alegreya, bottom-centre, on every level and still. The
  plaque geometry's home is the visual stage (04); assembly owns cue
  text, timing and burn-in, and checks the locked config/gate passed
  plus frame evidence. Episode 1's 97 px band is historical (K4).
- [LOCKED 2026-12-08] Cue rules: max 42 characters per line, max
  2 lines per cue, <= 20 characters/second, cue duration 1.0–7 s,
  2-frame gap between cues, break at sentence/clause boundaries,
  names never split, lower line longer than upper. Timing from
  `kata_ts` when present, else proportional character estimate
  (animatic-grade; see kata_ts rule above).
- [LOCKED, date unknown] Punctuation and phrasing: an em dash is kept
  or becomes a comma, never dropped without replacement, including
  at cue boundaries; no line under 2 words, including the last line;
  never break verb–object or preposition–object; prefer breaking at
  punctuation.
- [LOCKED, date unknown] Subtitle text is the locked VO text exactly,
  generated from the manifest — never from ASR. ASR is a QC ear only
  (see open-source synthesis). Canonical spelling in subtitles;
  TTS lexicon forms never leak into cue text.
- [LOCKED, date unknown] Exceptions: during a quote card (max 2 per
  episode — ep1 instance; ep2+ Rel quotes are governed by the Rel
  rules above and counted in the episode head) the burned-in
  subtitle hides while the SRT stays complete
  (`"burn_in": false` on the line);
  act curtains without VO carry no cue. The AI badge is never covered
  by the subtitle plaque.

## Final mix and master loudness (owned here)

- [LOCKED, date unknown] Master loudness: **-16 LUFS ±0.5 integrated,
  true peak <= -1.0 dBTP, measured on the final encoded file.**
  Pre-encode true-peak target -1.5 dBTP. This is this skill's own
  lock, not a YouTube rule; not -14 (platform figure), not -18
  (other format). Other stages point here and never restate their
  own target. Two-pass measurement: measure, apply with measured
  values, re-measure the encoded result with `ebur128=peak=true`;
  a loudnorm `output_i` figure is never reported as the result.
- [LOCKED, date unknown] One episode gain, `gain = -16 -
  vo_ref_lufs`, identical across all segments and acts; per-act or
  per-segment gain and per-piece loudnorm are forbidden. VO ceiling
  `C = -1.5 - gain - 0.3` is frozen. Peak excess is
  `input_tp + gain - (-1.5)`, not loudnorm `target_offset`. Retry
  limits the SFX stem first, then the premaster (alimiter), max
  3 retries. The premaster stem is saved before mastering. Stereo
  BGM is preserved channel-for-channel; mono VO is duplicated, never
  downmixed away.
- [LOCKED 2026-12-25] VO-to-bed separation numbers (working target
  and hard floor) are owned by 05-audio
  (`05-audio/bgm-sfx-creator/creator/audio-rules.md`, VO
  protection); assembly points there and measures the result in
  the mix — the numbers are not restated here. The mechanism is
  free, including sidechain ducking (resolves K2: the v1 "no
  ducking" lint is removed, replaced by measuring the result).
  Music is placed per act (resolves K3: the old 7-unique-tracks /
  10-placements lint is superseded).
- [LOCKED, date unknown] SFX cue gain safe
  band -18…-14 dB (outside = manifest warning); per-cue variation
  `gain_db` + `pitch_semitones` -2…+2. Identical SFX cues < 3 frames
  apart merge. `sfx_cues.json` is hand-written for key moments only.
  Room tone runs across the whole cut.
- [LOCKED, date unknown] A VO-less opening must not be near-silent:
  measure each music track's intro level; a track with a silent intro
  starts after its measured silent intro (per-track offset) with a
  1.2 s fade-in, proven by per-second levels of the assembled file.
- [LOCKED, date unknown] Raw VO peaking above -1.0 dBTP is recorded
  and its source checked before mixing. An animatic need not be
  normalised, and must be labelled animatic.

## FINAL / ANIMATIC asset gate

- [LOCKED 2026-12-12] Output is FINAL only when every BGM+SFX asset
  has a verified licence ledger entry (source, URL, licence, sha256
  matching the file, attribution recorded where required) and no
  asset is a placeholder of any kind. Otherwise the output is
  ANIMATIC: the filename carries `_ANIMATIC`, reasons are written in
  the output manifest, synthetic room tone is acceptable, and the
  listening test remains owed. A false FINAL is a gate failure, not
  a labelling choice. Exit-code convention for mix tooling: 0 FINAL,
  3 ANIMATIC with meters passing, 1 FAIL, 2 cannot run;
  `--wajib-final` turns 3 into 1; missing VO refuses (exit 2).

- [TEST 2026-12-25, pending Skipper] FINAL additionally requires
  G-AUDIO-B = PASS (USABLE) recorded in the decision document
  (gate owned by `05-audio/bgm-sfx-creator`, pointed to here;
  assembly copies no VO-protection numbers). Without that record
  the output is ANIMATIC however clean the assembly QC is. The
  binding pointer for the assembled file is checked again in
  `07-qc/video-qa`; continuity-review records the status in the QC
  pack.

  Status note (not part of the lock above, 2026-12-25): the mix
  tool carrying this convention and a standalone credits gate
  (`--final` binary) are not shipped in v2 yet; until they ship,
  FINAL evidence is `manifest_check.py --final` — which judges the
  real 05 ledger (`aset[]`) through 05's `ledger_check.py`, or the
  05 asset catalog fail-closed — plus the checklist ledger items,
  and without that evidence the output cannot be called FINAL.
- [LOCKED, date unknown] One credits manifest (`credits-manifest/1`)
  covers all assets and is required before a final render; an asset
  without a source or marked unclear holds the final render and
  publication (preview with warning only). Licences are verified at
  the official source, never guessed. A new asset gets its entry the
  moment it appears.

## Monetisation audit

- [LOCKED, date unknown] Before a final render the monetisation
  audit is recorded in the review sheet: stills non-graphic,
  documentary tone, violence lines scanned in the script, AI badge
  present. A missing audit refuses FINAL. The checklist points
  here; it does not restate the rule.

## Credits, attribution, AI disclosure

- [LOCKED, date unknown] Closing credit card is mandatory, generated
  from the same credits manifest as the description text; without the
  card the package is incomplete. Attribution appears in two places —
  credit card and description — in the manifest's exact text.
- [LOCKED 2026-12-25] CC BY tracks (ep2 instance: 5 Incompetech /
  Kevin MacLeod tracks) enter the credit card and the description
  before publication.
- [LOCKED, date unknown] AI disclosure: small, subtle AI badge on
  generative stills (size by Skipper's eye), "AI generated" label on
  generative panels, Altered/synthetic label ticked at upload, and
  written AI disclosure in the description. Description **and
  channel About** also note the schematic-map caveat and the
  CK3/EU4 (Paradox Interactive) inspiration. Violence trigger
  words in the description's first 500 characters are governed by
  01-script script-rules (pointer only; the word list lives
  there, never restated here).

## Chapters

- [LOCKED 2026-12-21] Chapters are per act (per block when needed),
  computed from block onsets of the final file — not from the shot
  plan alone — and verified by jumping in the final file. First
  chapter at 00:00. Chapter titles are poetic with a year range;
  wording is Skipper's verdict, assembly only computes and verifies
  the timestamps (resolves K8: chapters live here, not only in the
  upload checklist).

## Delivery package and upload

- [LOCKED, date unknown] Skipper is the final reviewer; his
  eye/ear verdict overrides any gate result. Assembly hands the
  assembled file **plus its `assembly_qc.py` report** (sha256 +
  RESULT) to `07-qc/video-qa` (G-VIDEO-QA) — assembly does not go
  straight to SIAP TINJAU. One morning package after 07: final
  file + SRT/VTT + chapters + description draft + review sheet +
  log, stopping at SIAP TINJAU. No "finished" claim and no upload
  until Skipper has watched the whole thing with sound and
  approved explicitly. Title/thumbnail are checked as locked
  (present, verified from the image, not the filename); their rules
  live in 03-shot-plan, assembly does not create them.
- [LOCKED, date unknown] Pre-upload QA on the exact file: duration
  vs shot plan, 1920x1080 30 fps (ep2+), loudness gate above, no
  black frames at joins, sha256 + byte size recorded, credit gate
  `--final` PASS, pronunciation check clean, unreleased mp4 never
  pushed to a public repo.
- [LOCKED, date unknown] Upload Unlisted first; tick the
  Altered/synthetic label; attach the locked custom thumbnail and
  the subtitle sidecar; category Education, language English, tags
  from real content (tag proposals are Skipper's verdict). Watch the
  Unlisted upload whole, with sound — block joins, subtitles,
  loudness, credits, chapter jumps. Defects are fixed before public
  (engine/data + skill + checklist together). Public release only on
  Skipper's explicit order; record date/URL/hash afterwards.
  Retention/views are monitoring only, never an assembly gate.
- [LOCKED, date unknown] Stop rule: after the last review round only
  factual or normally-visible defects reopen assembly. Every fix
  updates engine/data, the owning skill and the checklist in the
  same package; usage logging per generate stays in the project log.

## Tooling stance

- [LOCKED 2026-12-25] FFmpeg/ffprobe are external CLI binaries, never
  linked, bundled or committed; filtergraphs are built as data from
  the manifest, inspected before running, and the exact command is
  logged (see `references/manifest-and-ffmpeg.md`). Nothing is
  downloaded or installed by this skill; adopting a new dependency
  needs its own decision. Open-source synthesis and rejections:
  `references/open-source-synthesis.md`. Beegnyc editing taste enters
  only as [TEST] clusters (`references/beegnyc-test-creator.md`,
  review counterpart in review-qc); tutorial numbers are never gates.
