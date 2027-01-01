# Assembly rules — Atlas Chronicle

Single canonical home for assembly-and-delivery rules. On conflict
the newer rule wins [LOCKED Skipper 2026-12-25]; superseded items
live in `support/superseded.md`, one line each. [TEST] and
[PROPOSAL] never override [LOCKED]. No score without a rubric
Skipper has locked; gates pass or fail per written item.

Research basis (2026-12-25): v1 skill + scattered rules + beegnyc
report and open-source report in `~/workspace/your_files/`
(`riset-assembly-v1-tersebar-20261225.md`,
`riset-assembly-opensource-20261225.md`). Internal v1 conflicts
K1–K8 from that report are resolved below, newer wins, and recorded
in `support/superseded.md`.

## Hold and honest stage labels

- [LOCKED 2026-12-25] No full-episode render without a new Skipper
  order ("Jangan render full dulu"). Skill, manifest, contact-sheet
  and fixture work may proceed; the hold is not lifted by approvals
  of other work. Enforced in code (paket 1 Lane C 2026-12-28,
  `creator/scripts/assemble_ep2.py`, ep2+ satu jalur manifest
  input render tunggal): output FINAL atau `cakupan:
  "episode-penuh"` (default bila cakupan tidak dinyatakan) wajib
  file perintah tertulis Skipper `--skipper-order` JSON
  `{tanggal: YYYY-MM-DD, kutipan: <kata Skipper>, episode: 2}`;
  tanggal+kutipan+sha256 file dicatat di assembly report, dan
  perintah tidak mem-bypass gate mana pun. Klip ANIMATIC/UJI
  `cakupan: "klip-uji"/"sebagian"` boleh tanpa perintah, output
  berlabel `_ANIMATIC`/`_UJI` + label terlihat di frame. Bentuk
  file perintah adalah [keputusan Skipper tertunda] — format
  sederhana ini dicatat, bukan dikunci.
- [LOCKED Skipper 2027-01-01, disetujui di sesi] **FINAL blok**
  jenis tersendiri: `output.kind: "FINAL"` + `cakupan: "blok"` =
  tepat satu blok naskah LENGKAP (plus JN penutup blok sebelumnya
  di pembukanya), VO asli, aset final berlisensi, semua gate yang
  berlaku bagi blok lulus, tanpa bahan UJI/placeholder. Keluaran
  `<nama>_BLOK.mp4`, satu-satunya yang diterima 05
  `kunci_blok.py`. Klip sebagian atau banyak blok tidak memenuhi.
  FINAL episode penuh tetap menuntut seluruh naskah. Perintah
  `--skipper-order` tetap wajib.
- [LOCKED, date unknown] Stage labels are honest: draft / animatic /
  assembly / render / SIAP TINJAU. Never claim "finished" or
  "assembly done" before the file, VO/BGM and QC exist. NOT MEASURED
  is reported as NOT MEASURED, never as PASS. Every deviation,
  fallback and QC warning is written in the log and review sheet.

## Inputs and refusal (pre-assembly gate)

[TEST pending Skipper] Whether "integration gate" items hold the
gate or only WARN is awaiting Skipper's verdict and is not decided
here. Until he rules: an item that is also [LOCKED] elsewhere FAILs
under the locked rule; an item that is only [TEST] is recorded as
WARN and does not hold the gate. [LOCKED] FAIL, [TEST] does not
hold, NOT MEASURED is never PASS.

- The combined per-unit manifest is the only assembly source:
  ordered images per unit, `potong_kata` (word cut point) where
  an image changes mid-line, kind/display/owner per image, and
  text exactly equal to the locked script. Assembly refuses to
  start under [LOCKED] / evidence integrity when: text != script,
  fallback tier > 0, duplicate image content in different
  contexts, or a unit is still waiting on its owner stage.
  [TEST pending Skipper, WARN, does not hold the gate] a unit
  with >1 image without `potong_kata` or a written reason, and
  cross-package conflicts > 0, are reported until Skipper rules
  whether the purely [TEST] integration items hold the gate.
- [Paket 1 2026-12-28] Ep2+ assembly consumes ONE input: the
  assembly manifest with `segments[]` {id,file,sha256,width,
  height,fps,frames/durasi_s,onset_s,subtitle_bersih,deklarasi+
  deklarasi_sha256,status,status_aset} (schema + procedure:
  `support/manifest-and-ffmpeg.md`). No shot_plan.json,
  --assets/--render-dir/--config on the ep2+ path; ep1 legacy
  stays separate (720p, explicit --config, no repo default).
  Segment declared clean but deklarasi 05 `subtitle_terbakar:
  true` is refused; FINAL ep2+ segments assert 1920x1080@24
  yuv420p by probe, joined duration == manifest. `cue_sfx`
  deklarasi 05 {detik lokal,jenis,momen} is consumed only by
  `creator/scripts/jembatan_cue_sfx.py` -> `sfx_cues.json`
  {fps:24} via cues.json `jenis_sfx` (06 output-contract),
  validated `cue_check.py --onsets`; unknown jenis refused.
- [2026-12-29, scope L] `segments[]` ep2+ ditulis
  `creator/scripts/tulis_segments.py` dari mp4 + deklarasi render 05
  (diukur ffprobe + sha, tidak diketik). PNG ditolak: war/micro belum
  segmen video (gerak menunggu vonis Skipper).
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
  mean the plan is stale: return it to 04-shot-plan. The plan gate
  must accept continuous-zoom plans [2026-12-25]; do not reject them
  with retired region/tactical level rules (war/micro remain their
  own categories).
- [LOCKED 2026-12-14, geometry updated 2026-12-22] Any builder,
  including sample/test scripts, reads the episode's locked format
  file and the fonts named by typography rules (Alegreya family;
  AlegreyaSans-Bold only as the §1O year-chip exception in
  environment-rules, file in typography
  `result/font/alegreya-sans/`) from the episode font folder explicitly;
  no new style/layout/font, no silent system-font fallback,
  missing font = stop. The gate reads whatever format
  version the active episode locks; assembly does not freeze episode
  geometry numbers (resolves K6: ep1 720p geometry vs ep2+ 1080p
  furniture).

## Master format

- [LOCKED 2026-12-21; fps LOCKED Skipper 2026-12-28 07:03
  "Kunci kelimanya sesuai saranmu" vonis 1] Episode 2+ final:
  1920x1080, 16:9, **24 fps** (`fps` wajib 24, konstanta
  tunggal `model_30s.FPS_KANONIK` environment; 30 fps lama
  superseded), rendered natively at 1080p. Test (UJI)
  renders: 1920x1080 like final; no downscaled test renders (decided
  by the user 2026-12-31, replaces "960x540 only"). Jalur renderer sah ep2+ `jalur_renderer:
  "render_frame_peta.py"` [vonis 2]; engine v1 hanya
  riwayat/episode 1, segmen ep2+ dari jalur v1 ditolak
  assembly (gate `manifest_check.py`/`assembly_qc.py` item
  lima-vonis, cek bersama `model_30s.cek_lima_vonis`).
  Episode 1 stays 1280x720 as published; no re-render, no upscale
  (no 720p->1080p transcode presented as 1080p). Producing the 1204
  story again is a new episode number (3), not a re-render of 1.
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
  `support/manifest-and-ffmpeg.md`) plus designed pause,
  inserts designed silence, and completes measured pauses; it never
  recomputes line timing. SRT/ASS cues are built from the same final
  onsets (sync gate).
- [TEST pending Skipper, integration gate] Final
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
  Enforced in code against the locked script (the script marker is
  the instruction): next onset − line end >= script `jeda` and >=
  `pause_after_s`, `pause_after_s` equals the script jeda where one
  is written, a directed silence has a covering silence `fase`, and
  line order by listing and by onset equals script order — all via
  the official 02 parser rows, never a second parser.
- [LOCKED, date unknown] `kata_ts` word timestamps from a real
  source are required for tagged words (`kata_aksen`) before a
  final. Per the 02 manifest contract `ts_sumber` lives per word,
  `kata_ts[{kata,i,mulai_s,selesai_s,ts_sumber}]`; a line-level
  `ts_sumber` field is an invented shape and FAILs. The vocabulary
  is owned by 02-voice-over (`asr` / `listened` / `estimated`);
  assembly points there. FINAL rejects `estimated`, empty/unknown
  `ts_sumber`, and missing `kata_ts` on a tagged line; without the
  locked script, tagged-ness is NOT MEASURED, never PASS. Each line
  WAV is bound to the 02 VO manifest (`berkas`, `sha256`,
  `teks_kanon`, `durasi_dtk`, `jeda_sesudah_rancang`); FINAL
  without `--vo-manifest` is NOT MEASURED, so a stale or swapped
  WAV of equal duration never passes.

## Rel Fullscreen transitions, JN, quote, silence

- [LOCKED 2026-12-23] Every block transition is Rel Fullscreen:
  zoom out -> rail moves/zooms -> next still fullscreen with the rail
  still visible -> into the map. The timeline exists
  only in transitions. Background is one whole parchment sheet
  generated per episode; patching or stacking backgrounds is
  forbidden — a defective background means regenerating the whole
  sheet. Motion is code-drawn without crossfade (ghosting).
  [2026-12-29] Map order here is superseded for block openings; see
  `04-shot-plan/story-and-shots/creator/shot-rules.md`; JN is spoken
  over the opening and the 1.4 s limit is dropped.
- [LOCKED 2026-12-23] Five-input checklist — Background, Rel,
  Script, original Still, Map — one failure and the final render
  refuses. Small description text comes from the script in full;
  each still is unique to its block; block list in config equals
  script headings; on-screen quote matches the script [QUOTE]
  entry; watermarked previews are rejected by the gate. Enforced in
  code: manifest blocks (heading text + line membership) equal the
  script `## PROLOG` / `### Blok n` segments, so merging blocks to
  skip a Rel FAILs; a quote `fase` whose text matches no script
  [QUOTE ...] entry FAILs, and every script quote needs its fase;
  every `fase` lies inside its block's time span; a silence `fase`
  never overlaps VO, and a quote `fase` overlaps only the hidden
  quote-card line. A script without Blok headings leaves block/Rel
  mapping NOT MEASURED.
- [LOCKED 2026-12-23 17:40; revised by the user 2027-01-01] The block
  summary (JN) starts on rail or match-zoom movement; after that
  movement it may continue over the held still. A summary over a still
  with no preceding movement is refused. JN lines are ordinary manifest
  `lines` entries (text, VO file, onset, duration) and are
  subtitled like any line. Placement (01 template, enforced in
  code): the JN summary stays the **last line of the finished
  block** in script and manifest (heading equality), while the
  **destination** block's `rel_in.jn_line_id` points back at it,
  the destination `onset_s` is the transition start (at or before
  the JN onset), and the destination `jn`/`gerak` fase covers the
  whole JN interval. A script JN closing a block that no
  destination Rel references FAILs; so does a rail fase ending
  mid-JN. Phase timing (silence/quote/zoom/dip) lives in the timed
  `rel_in.fase` entries, the single home — no separate
  `silence_s`/`quote` fields. 3 s silence only at act
  boundaries and the heaviest beats; ordinary transitions have no
  silence. A verified quote is held 7.0 s, separately, only at an
  act boundary / heaviest beat. At an act boundary the template
  writes both markers in sequence after the JN
  (`[NAPAS — hening 3 s]` then `[QUOTE 7 s — ...]`): the designed
  gap totals 10 s, but each sub-gap needs its own fase covering
  it in marker order (02 `penanda_jeda_rinci`), never one 10 s
  silence fase. Act titles appear only at act
  boundaries, with the quote. Room tone/ambience fills silence;
  digital silence is forbidden.
- Pointer: digital silence is forbidden [LOCKED]; the 0.5 s at/below
  -80 dB interval threshold is agent-origin [TEST pending Skipper]
  (home `08-qc/video-qa/creator/video-qa-rules.md`): WARN in
  `assembly_qc.py`, never FAIL on the number alone.
- [LOCKED 2026-12-23] Which transitions carry silence/quote is read
  from the episode head / Rel phase manifest; episode-specific JN
  codes are instances, never frozen into this rule.
- [TEST pending Skipper] Prolog->first-block and epilog Rel
  patterns, and the open conflict where a block opens on a data
  sheet/still instead of a map: record `peta_jenis` as-is and WARN
  for that transition until Skipper rules — [TEST] does not hold
  the gate, and the question is not silently decided either way.
- [LOCKED 2026-12-18, narrowed 2026-12-21] Conditional fullscreen
  interludes inside a shot (3–4 s; ep2+ some post-contact war action,
  max 3 s) remain conditional; they do not replace Rel block
  transitions (resolves K5). Subtitle stays visible; the rail
  appears only in Rel transitions (ep1: as published). The text
  "AI generated" is inside every generative image (still-rules
  ST-47, Skipper 2026-12-29 11:44 WIB), and the closing credit card
  and the description say it too; `manifest_check.py` checks both
  texts.

## Segment integrity and concat

- [TEST 2026-12-25, pending Skipper — WARN/report, does not
  hold the gate] A still/image is held for the full segment
  duration (`zoompan=...:d={frames}` or equivalent); without the hold
  the segment collapses to 1 frame — a known defect class.
- [TEST 2026-12-25, pending Skipper — WARN/report, does not
  hold the gate] Per segment, video–audio stream duration
  difference <= 1 frame (plus recorded AAC priming tolerance);
  more is reported for Skipper's verdict (gross missing coverage
  still FAILs as audible damage [LOCKED]).
- [TEST 2026-12-25, pending Skipper — WARN/report, does not
  hold the gate] Montage
  uses uniform intermediate `.ts`
  segments + the concat demuxer, never the ffmpeg concat filter
  (proven to drop/trim the first segment). Segments must share
  codec/size/fps/pix_fmt fingerprint before joining (resolves K7;
  the old 0.5 s duration tolerance is superseded).
- [TEST 2026-12-25] Edge-margin check: fullscreen maps reach the
  frame edge; a cream/white box margin on the assembled frame is
  WARN. The numbers' one home is continuity-review
  (`08-qc/continuity-review/creator/continuity-rules.md`), pointed
  to here and never restated; the executor is video-qa
  `video_qc.py` on the assembled file. Assembly does not re-judge
  it with a second copy of the numbers.
- [LOCKED, date unknown] Locked joins win over taste: clean
  war->micro cuts as locked in the visual stages; stacked
  transitions are disliked (ghost crossfade). The same-anchor
  0.8 s region->tactical join belongs to legacy level plans only —
  region/tactical as frame levels are retired [2026-12-25] in
  favour of continuous zoom from the world map (see
  `support/superseded.md`); do not apply it to continuous-zoom
  plans.
- [TEST 2026-12-25] The beegnyc transition ladder may be tried on
  joins nothing else locks; never a pass/fail condition (see
  `support/beegnyc-test-creator.md`).

## Subtitles

- [LOCKED, date unknown] Burned-in subtitles are mandatory on every
  episode; SRT/VTT sidecars accompany, never replace, the burn-in.
- [LOCKED Skipper 2026-12-28 07:03 "Kunci kelimanya sesuai
  saranmu" vonis 3] **Burn-in subtitle pemiliknya assembly 07**:
  manifest wajib `subtitle_dibakar_di: "07-assembly"`. Segmen
  masuk dari 05 wajib bersih subtitle (`subtitle_terbakar:
  false` di manifest/segmen); `subtitle_terbakar: true` hanya
  sah sebagai pratinjau UJI eksplisit `mode_uji: true`, selain
  itu assembly menolak segmennya (gate lima-vonis). Font/plakat
  tetap rumah typography, geometri plakat tetap format
  terkunci — yang dikunci di sini pemilik burn-in-nya.
- [LOCKED 2026-12-22] Episode 2+ form is subtitle A: parchment
  plaque, Alegreya, bottom-centre, on every level and still. The
  plaque geometry's home is the visual stage (05); assembly owns cue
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
  (`"burn_in": false` on the line) — only while that line's interval
  overlaps the quote `fase` in its block; a quote fase elsewhere on
  the timeline, or one matching no script [QUOTE] entry, hides
  nothing and the hidden line FAILs in both `manifest_check.py` and
  `build_subtitles.py`. Act curtains without VO carry no cue. The
  AI badge is never covered by the subtitle plaque.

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
- [TEST 2026-12-29] Limiter bisa membuat master lebih pelan dari
  target: suara blok 5 dengan rumus di atas berakhir -17,0 LUFS. Bila
  master terukur di luar -16 +/- 0,5, `assemble_ep2.py` mengoreksi gain
  yang satu itu dari hasil ukur dan mengulang (maks 4 kali); tetap satu
  gain untuk seluruh episode. `loudness.gain_db` = rumus terkunci,
  `gain_db_akhir` = yang dipakai. Limiter bekerja di 192 kHz supaya
  puncak sejati tetap di -1,5 dBTP (di 48 kHz lolos sampai -0,6). Klip potongan hasil render uji belum
  lewat langkah ini, jadi keras suaranya bukan patokan.
- [LOCKED 2026-12-25] VO-to-bed separation numbers (working target
  and hard floor) are owned by 06-audio
  (`06-audio/bgm-sfx-creator/creator/audio-rules.md`, VO
  protection); assembly points there and measures the result in
  the mix — the numbers are not restated here. The mechanism is
  free, including sidechain ducking (resolves K2: the v1 "no
  ducking" lint is removed, replaced by measuring the result).
  Music is placed per scene through `audio.peta_suara`, mixed by
  `campur_suara.py` [Skipper 2026-12-29 "Boleh ganti"]; `beds[]` still
  works for the old per-act placement (resolves K3: the old 7-unique-tracks /
  10-placements lint is superseded).
- [LOCKED, date unknown] SFX cue gain safe
  band -18…-14 dB (outside = manifest warning); per-cue variation
  `gain_db` + `pitch_semitones` -2…+2. Identical SFX cues < 3 frames
  apart merge. Room tone (`audio.room_tone`) is optional, also in
  FINAL: absent or a silent placeholder (all-zero WAV, no licence
  entry) passes; a real room recording still needs its licence
  [Skipper 2027-01-01, disetujui di sesi]. A bed (`audio.bed`, or `audio.beds[]` one entry
  per act) is required unless a written Gate 0 decision
  (`audio.gate0_decision`) records no bed. Unknown `audio` keys
  FAIL — an unrecognised bed list is never silently ignored.
- [TEST pending Skipper] `sfx_cues.json` scope (hand-written for
  key moments only, as recorded here, vs all cues) awaits Skipper's
  verdict and is not decided in this file. Whatever its scope,
  every placed cue is licence-checked in code: `sfx_cues[].id` ->
  `cues.json` `asset_id` -> credits entry id (06 output contract),
  and a cue file or unchosen asset (`empty_reason`) never ships
  FINAL.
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

- [Usulan rencana paket 1 2026-12-28, keputusan Skipper
  tertunda — dicatat, bukan dikunci] Aset/segmen status TEST/UJI
  (mask TEST, banner UJI, segment status) yang tampil menolak
  FINAL saja; output ANIMATIC/UJI berlabel boleh. Enforced in
  `manifest_check.py` segments[] + assembler; status_kunci
  declaration alone (vonis 5) is not a FINAL claim.
- [Keputusan tertunda, nilai existing repo dipakai + dicatat di
  report] AAC final 320k (manifest-and-ffmpeg final sequence;
  ep1 code 192k — konflik belum divonis) dan crf master 17
  (renderer 05 + assembler ep1), preset medium [LOCKED §1O].
- [TEST 2026-12-25, pending Skipper] FINAL additionally requires
  G-AUDIO-B = PASS (USABLE) recorded in the decision document
  (gate owned by `06-audio/bgm-sfx-creator`, pointed to here;
  assembly copies no VO-protection numbers). Without that record
  the output is ANIMATIC however clean the assembly QC is. The
  binding pointer for the assembled file is checked again in
  `08-qc/video-qa`; continuity-review records the status in the QC
  pack.

  Whether G-AUDIO-B is enforced in code or stays a checklist item
  is [TEST pending Skipper]; assembly does not decide it and adds
  no code check for it until he rules.

  Status note (updated paket 1 2026-12-28): the ep2+ mix tool
  ships as `creator/scripts/assemble_ep2.py` (exit 0 FINAL /
  3 ANIMATIC-UJI / 1 FAIL / 2 hold-cannot-run, `--wajib-final`
  turns 3 into 1); a standalone credits gate (`--final` binary)
  is not shipped yet; until it ships,
  FINAL evidence is `manifest_check.py --final` plus the checklist
  ledger items, and without that evidence the output cannot be
  called FINAL. The credits gate has ONE licence judge, 06's
  `ledger_check.py`, for both shapes: the real ledger (`aset[]`)
  directly, and the 06 asset catalog (`assets[]`) by converting the
  used entries to ledger shape and running the same judge — no
  second, looser judge lives in 07. Catalog status must be exactly
  `verified-provenance` (anything else, e.g. an ear verdict still
  pending, FAILs FINAL); `attribution_required` is never trusted,
  the licence decides in the judge. Every used non-VO asset —
  beds per act, room tone, SFX cue assets — needs its entry, and
  attribution placement in description AND credit card is checked
  in code (`--description` + `--credit-card`); FINAL without both
  files is NOT MEASURED.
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
  RESULT, saved with `--report assembly-qc-report.txt`) to
  `08-qc/video-qa` (G-VIDEO-QA) — assembly does not go straight to
  SIAP TINJAU. The loudness numbers above are [LOCKED] and owned
  here; 08 points to this rule and to that report and never
  restates or waives them — a missing or non-PASS 07 report leaves
  loudness unproven downstream, never WARN-passed. (Enforcement
  inside 07's own executor is the 07 lane's to land; the numbers
  and the pointer are recorded here.) One morning package after 08-qc: final
  file + SRT/VTT + chapters + description draft + review sheet +
  log, stopping at SIAP TINJAU. No "finished" claim and no upload
  until Skipper has watched the whole thing with sound and
  approved explicitly. Title/thumbnail are checked as locked
  (present, verified from the image, not the filename); thumbnail
  rules live in `03-raw-asset/rel-thumbnail`, assembly does not
  create them.
- [LOCKED, date unknown] Pre-upload QA on the exact file: duration
  vs shot plan, 1920x1080 24 fps (ep2+, vonis 1 2026-12-28),
  loudness gate above, no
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
  logged (see `support/manifest-and-ffmpeg.md`). Nothing is
  downloaded or installed by this skill; adopting a new dependency
  needs its own decision. Open-source synthesis and rejections:
  `support/open-source-synthesis.md`. Beegnyc editing taste enters
  only as [TEST] clusters (`support/beegnyc-test-creator.md`,
  review counterpart in review-qc); tutorial numbers are never gates.

- [LOCKED Skipper 2026-12-27 19:59, canonical environment
  §1O] Assembly catatan vonis 1-15: encode preset medium,
  subtitle detik tetap dari shot-plan (tidak dihitung
  ulang bobot teks), audio full di-generate ulang (vonis
  13, bukan mix satu-pass uji), frame tanpa bingkai
  pucat (mask coverage luar panel 0). Angka di §1O.


## Sonnet 1-9 (2026-12-28)

subtitle burn-in kartu berbingkai berbayang dari format: `border_px` + `border_color` + `shadow_color` + `shadow_px` (opsional; `border_px` > 0 menulis layer `PlaqueBingkai` di bawah `Plaque`, assembly_qc menghitung teks satu kali). Ukuran font: typography-rules "Sonnet 1-9"; geometri: environment §1O vonis 11.

## Kartu subtitle satu kesatuan (2026-12-28) — canonical home

- Satu cue = satu kartu, termasuk dua baris: satu plakat rata, sudut
  bulat, satu bingkai, satu bayangan. BorderStyle 3 libass menggambar
  satu kotak per baris (berundak): builder VIOLATION bila cue dua
  baris tanpa `subtitles.card`, `assembly_qc` `check_ass` FAIL.
- `subtitles.card` di format: font_file, font_px, height_px (satu
  baris), line_gap_px, radius_px, pad_total_px, bottom_px,
  outline_px, shadow_offset_px. Angka ep2+ (vonis
  Skipper 2026-12-28 13:27 "subtitle bagian bawah lebih besar
  sedikit"): 28 px, 56, radius 12, lebar teks+60, dasar y1029,
  jarak baris 6, ASS Fontsize 41 (`model_30s.SONNET_SUBTITLE_KARTU`);
  `assembly_qc` `check_ass` FAIL bila Fontsize lain pada jalur
  `render_frame_peta.py`. Gate FINAL `manifest_check.py` juga
  menuntut Alegreya Fontsize 41 (nilai lama `font_size` 24 adalah
  satuan ASS ~16 px em, bertabrakan dengan kartu 24 px = 35;
  diganti vonis ini).
- [TERTUNDA vonis Skipper] Bentuk plakat dua baris. T8 garis ganda
  radius 8 (typography) sudah superseded untuk permukaan subtitle
  oleh model Opus generatif [LOCKED 2026-12-26] (bingkai bertakik,
  ukuran tetap); vonis 11 mengizinkan plakat 30s garis tunggal untuk
  SATU baris. Kartu dua baris bergaya 30s mengikuti perintah 13:26
  "satu kartu utuh rata seperti 30s", bukan kunci yang sudah ada.

Model prolog terkunci 2026-12-28 15:13 WIB ("Kunci ini. Perbaiki reponya juga jika ada", sha 18b48f32): kartu subtitle 28 px satu kesatuan di assembly 07 terkunci. Canonical: environment-rules.

## Render uji = lembar kontak [LOCKED user 2026-12-31]

- Uji bawaan adalah lembar kontak per blok, bukan video
  (`creator/scripts/lembar_uji.py`, dipakai `render_blok.py` mode
  uji). Video hanya bila diminta (`--video`) atau `--mode final`.
- Frame dipilih menurut shot, bukan jarak waktu: tiap gambar, peta,
  kartu, atau grafik baru, dan tiap perubahan di dalam beat (wash
  menyala, nama atau kutipan muncul, kamera berhenti) punya frame
  sesudah perubahannya, plus frame akhir. Shot pendek tidak dilewati.
- Digambar kode yang sama pada 1920x1080, dikecilkan saat dijajarkan.
  Tiap beat memuat kode, detik, teks VO, dan tanda mesin (BEKU, WASH
  DIBUANG, LABEL HILANG, TIDAK DIGAMBAR).
