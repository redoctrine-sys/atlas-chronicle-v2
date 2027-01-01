# Video-QA rules — Atlas Chronicle

Single canonical home for video-qa rules. On conflict the newer rule
wins [LOCKED Skipper 2026-12-25]; superseded items live in
`support/superseded.md`, one line each. [TEST] and [PROPOSAL] never
override [LOCKED]. [TEST]/[PROPOSAL] items are WARN and never hold
a gate — including items labelled "integration gate", whose
gate-holding status is pending Skipper's verdict. An item FAILs
only under a [LOCKED] rule or as evidence integrity. No score
without a rubric Skipper has locked;
findings are FAIL / WARN / INFO per layer, each timestamped and
pointable in the timeline, never folded into a quality number.

Research basis (2026-12-25): `riset-qc-videoqa-20261225.md`,
`riset-qc-continuity-20261225.md` and
`riset-qc-opensource-beegnyc-20261225.md` in `~/workspace/your_files/`
(v1 `video-qa` v1.1.9 read in full; the custom-skills copy was
identical, one source). Open-source synthesis is [TEST] throughout
and lives on the review side
(`../review-qc/support/open-source-synthesis.md`); beegnyc
creator clusters are [TEST] (`support/beegnyc-test-creator.md`);
nothing was installed.

Visual rules are pointed to, never copied: map furniture, wash, zoom
grammar, furniture geometry, subtitle plaque form and still style
live in their owner stages (`04-shot-plan`, `05-video-creator`,
`07-assembly`) and the episode's locked format file. Label/font/kota gate `label_font` [Skipper 2026-12-27 17:19
"Aturan kota kota kecil, aturan jenis label yang digunakan,
font di video ini kok tidak ditaati?"]: beat peta zoom
dekat (<3000 km) atau ber-label wajib `deklarasi_label`
[{kelas,teks,font,ukuran_px}] per environment §1H —
negara/kota-penting/geografi/laut Cormorant SC, kota
cerita/tambahan + sungai Italianno, ukuran px dynamic
§1H, kota ref daftar kota terkunci atau koordinat+peran, sungai
"Nama R.", label bentuk chip/kotak sans FAIL. Wash biru
laut juga FAIL gate wash_warna [LOCKED 17:18]. Model wash
area aktif opsi C [LOCKED Skipper 2026-12-27 18:24,
canonical home environment §1M]: border tebal tinta warna
area + tint 0,20, garis temu dua area satu border bersama
tinta gelap netral bukan dua tinta berdampingan, label di
atas wash; motif D fill digantikan, deklarasi model/tint/
border/garis_temu salah FAIL gate wash_warna.
Layer peta [LOCKED Skipper 2026-12-27 17:23, canonical home
environment §1N]: beat peta wajib `deklarasi_layer` urutan
kanonik base-map -> base-wash -> wash-area-aktif opsi C ->
sungai-jalan -> pin-kota -> troop-banner -> label ->
furniture -> chip-tahun -> subtitle; hilang/duplikat/asing/
tertukar FAIL gate `layer_peta` di `gate_aturan.py` (satu
definisi environment `creator/scripts/layer_peta.py`).
Wash-pigment
consequence gated here: wash adalah highlight wilayah, pigmen
wash jangan mendekati land/sea palet v4 — beat ber-wash/mask
wajib deklarasi_warna.wash=[{negara,rgb,model,tint,border,garis_temu,reveal,giliran,hilang_setelah_detik}] (reveal sesudah-kamera-settle, giliran bergantian-sesuai-vo, hilang_setelah_detik 2-5; level dunia tint saja tanpa border (border/garis_temu tanpa-border-tint-saja)), kosong/bukan
rgb/ΔE CIE76 < 35 FAIL `gate_aturan.py` gate `wash_warna`
(canonical home environment §1M [LOCKED Skipper 2026-12-27
15:55 WIB], satu definisi wash_warna.py bersama gate 04;
label power/city/river boleh tampil saat zoom, label bukan
highlight). The long v1
copies of pilot/furniture gates are not revived here; this skill
names the violated item and gives the verdict. Episode-1 rules
(layout v6.5, right rail, 720p) never judge an episode-2+ frame, and
episode-2+ rules never re-judge the published episode 1.

## Empat gate beat prolog cacat [LOCKED Skipper 2026-12-27 16:31 WIB]

Skipper, soal prolog full cacat (kilasan P08–P17 wash elips
skematik belum zoom per lokasi, chip/subtitle P03–P04 dobel,
SFX belum dipasang, match-zoom belum menyatu timing VO):
"Perbaiki dong. Buat aturan qc juga tentang ini. Jangan
sampai lolos qc." Keempatnya FAIL (ERROR) terukur di
`creator/scripts/gate_aturan.py` `cek_beat_aturan` (dipakai
preflight + audit_shotplan_qc + pixel metadata), bukan WARN;
fixture FAIL/PASS tiap gate di
`../tests/test_gate_20261227.py`. Deklarasi beat yang dinilai
persis skema di bawah — deklarasi hilang/bukan bentuk itu
FAIL, bukan "tidak terukur lalu lolos".

- [LOCKED Skipper 2026-12-27 16:31] `wash_bentuk`: highlight
  lokasi wash wajib poligon polity dari Cliopatria; bentuk
  elips/skematik/lingkaran FAIL walau deklarasi lain lengkap
  (termasuk bila dinyatakan di field lepas `bentuk_wash`).
  Beat peta ber-wash/mask wajib
  `highlight_lokasi{jenis:"poligon-polity",
  bentuk_wash:"poligon", sumber:"Cliopatria …", polity}`;
  tanpa highlight itu, tanpa sumber Cliopatria, atau tanpa
  polity FAIL. Tanpa wash karena poligon tidak ada sah hanya
  `highlight_lokasi{jenis:"tanpa-wash-poligon-tidak-ada",
  alasan}` dengan alasan eksplisit; jenis itu pada beat yang
  tetap ber-wash FAIL, dan deklarasi poligon-polity dengan
  wash/mask kosong FAIL (deklarasi dan wash harus sama).
  Non-wash biasa tetap sah seperti sebelumnya
  (`negara_vo=[]` + `mask=[]`, label bukan highlight §1M).
- [LOCKED Skipper 2026-12-27 16:31] `furniture_tunggal`:
  chip tahun dan subtitle masing-masing tepat 1 **pada satu
  waktu** per beat (skema kanonik 04-08, rumah tertulis
  `04-shot-plan` manifest-contract). Beat ber-subtitle/
  tahun wajib deklarasi jumlah
  `furniture_tunggal{chip_tahun:1, subtitle:1}` (alias
  `chip_tahun_jumlah`/`subtitle_jumlah` diterima, di dalam
  objek itu atau field beat); tanpa deklarasi FAIL, jumlah
  ≠1 (dobel maupun nol) FAIL, dan entri subtitle/chip-tahun
  dobel di daftar `furniture[]` FAIL walau deklarasi
  menyatakan 1. Daftar kartu detik tetap
  `subtitle_kartu[]{teks,mulai_detik,selesai_detik}` boleh
  banyak asal intervalnya tidak tumpang tindih — kartu
  berganti di dalam beat sah, dua tampil bersamaan FAIL;
  daftar string >1 tanpa waktu FAIL. Pemilik burn-in
  subtitle = assembly 07 [LOCKED Skipper 2026-12-28 07:03
  vonis 3]; gate ini menilai jadwal tampilnya, pemilik +
  segmen 05 bersih dinilai gate `lima_vonis` di bawah.
- [LOCKED Skipper 2026-12-27 16:31] `sfx_terpasang`: tiap
  beat wajib `sfx{direncanakan:[{cue, detik, file}],
  terpasang:true}` atau `sfx_alasan_tanpa` eksplisit.
  Direncanakan kosong tanpa alasan FAIL; `terpasang` bukan
  `true` FAIL (rencana belum dipasang tidak lolos); cue
  tanpa nama cue, tanpa `detik` numerik ≥0, atau tanpa
  `file` FAIL.
- [LOCKED Skipper 2026-12-27 16:31] `transisi_timing_vo`:
  transisi zoom/match-zoom (di `transisi` maupun
  `transisi_masuk`) wajib
  `transisi{mulai_detik, selesai_detik, vo_mulai_detik,
  vo_selesai_detik}` numerik, `mulai < selesai`, jendela
  transisi tumpang tindih jendela VO beat, mulai dalam
  `[vo_mulai−0,5, vo_selesai]`, dan
  `selesai ≤ vo_selesai+0,5`; di luar itu FAIL. Cut bersih
  bebas timing.

## Gate rel prolog + tepi panel

Dua gate FAIL (ERROR) di `creator/scripts/gate_aturan.py`
`cek_beat_aturan`, fixture positif/negatif di
`../tests/test_gate_20261227.py`; kode keduanya terdaftar
LOCKED di `audit_shotplan_qc.py` KODE_LOCKED supaya audit
tidak menurunkannya jadi WARN.

- `rel_prolog` [LOCKED Skipper 2026-12-27 prolog: Rel
  Thumbnail -> Rel Timeline -> world map non-wash, tile
  prolog = world map supaya match-zoom natural]: urutan rel
  prolog wajib persis `["rel-thumbnail", "rel-timeline",
  "match-zoom-tile-prolog", "world-non-wash"]`. Beat/
  deklarasi prolog (kode `P<angka>`, babak/bagian/segmen
  prolog, blok 0) atau rel (rel-thumbnail/rel-timeline/
  match-zoom; transisi rel-fullscreen antarblok bukan
  urutan prolog dan tidak memicu gate ini sendiri) tanpa
  `urutan_prolog`, urutan salah/kurang/bertentangan antar
  deklarasi, `tile_prolog` bukan `"world-map"` atau tidak
  dinyatakan, dan bukti segmen prolog yang deklarasinya
  tidak memuat fase `rel-thumbnail` + `rel-timeline` +
  `match-zoom` (berurutan) = FAIL — frame bukti tanpa rel
  FAIL, bukan bukti prolog yang sah. Field dibaca toleran
  bentuk dari beat maupun deklarasi render bersarang
  (`deklarasi_render`, `info_sekuens`, `bukti_segmen`, …):
  `urutan_prolog` daftar fase / daftar objek fase / string
  berpisah `>`/`,`/`;` (alias `match-zoom` =
  `match-zoom-tile-prolog`), `rel_prolog{fase, tile_prolog}`
  dengan `fase` daftar fase segmen atau fase berjalan
  tunggal dan `tile_prolog` string atau objek `{jenis}`.
  Deklarasi yang dinyatakan di mana pun tetap dinilai walau
  beatnya bukan prolog.
- `tepi_panel` [perintah Skipper: tepi panel terlihat =
  FAIL]: deklarasi/info sekuens
  `tepi_panel{maks_gradien_coverage, status}` disediakan
  lane blend dan dinilai di mana pun dinyatakan (beat,
  `info_sekuens`, `deklarasi_render`, …). `status` bukan
  `pass` FAIL; `maks_gradien_coverage` wajib angka fraksi
  0–1 (persen wajib dibagi 100 oleh lane blend) dan di atas
  ambang checker bersama model_30s **0,08** FAIL — 0,08 adalah **angka
  checker, bukan angka Skipper** (konstanta
  `TEPI_PANEL_MAKS_GRADIEN_COVERAGE` di `gate_aturan.py`;
  yang ditoleransi hanya sisa anti-alias/noise ukur,
  kalibrasi ulang dari data lane blend bila terbukti
  salah). Beat sekuens zoom kontinu (world/kontinu, bukan
  war/micro, bukan rel/still/data-sheet) tanpa deklarasi
  `tepi_panel` = FAIL NOT MEASURED sebagai temuan gate,
  bukan lolos diam-diam — alasannya: tepi terlihat adalah
  FAIL, dan tanpa ukur lane blend tepi panel tidak terbukti
  tidak terlihat.

## Identity and boundary with continuity-review

- [LOCKED 2026-12-21, Skipper verdict] One check, one owner.
  Video-qa judges the **rendered/assembled file**: periodic frame QC,
  loudness/true peak re-measurement, burned subtitles, joins between
  blocks (black/ghost frames), credits `--final` evidence, on-screen
  claim vs rendered VO, rendered sync. Pre-render frame-content
  plausibility (period, face/glyph, still style, wash per fact) is
  continuity-review; video-qa does not repeat it — it verifies the
  continuity verdict list is attached and the credit card with the AI
  label is readable at final size. A content defect first
  found here returns to continuity-review as a continuity finding,
  fixed in data/assets + skill, not re-judged as a new check here.
- [Skipper 2026-12-29 10:51 WIB "Setuju semua"]
  `07-assembly` (`assembly_qc.py`) owns and measures the assembled
  file's technical QC; video-qa reads that report and does not
  measure the same item twice. Loudness/true peak come from a valid
  RESULT PASS report for this exact file; they are measured in 08
  only when no such report exists. Three things hold, because a gate that passes a damaged file is worse
  than no gate. (1) A measured violation of a [LOCKED] rule
  FAILs in 08 whoever owns the check: resolution against the
  declared episode lock, the master loudness lock owned by
  07-assembly, majority/full black picture, whole-file digital
  silence (-inf LUFS), gross missing audio/video coverage,
  missing subtitles, and mismatch against the declared brief
  (fps/codec/duration expectations; the brief is the spec
  [LOCKED], measurement tolerances operational). A PASS report
  does not override a measured [LOCKED] violation — evidence
  contradiction FAILs. (2) Items only the 07 report holds and
  `video_qc.py` does not measure (pix_fmt/colour tags,
  per-segment A/V difference, 1-frame black at joins,
  designed-silence/quote exemptions, SRT vs manifest/locked
  script) are NOT MEASURED when the report is absent or RESULT
  INCOMPLETE — never PASS.
  (3) [TEST] findings WARN and never hold the gate. The report
  itself is evidence, not confession: exactly one
  `INFO sha256 ... bytes N` line naming this file, exactly one
  RESULT line last, item lines consistent with it — a
  handwritten two-line PASS or PASS-then-FAIL refuses. The file
  is also fully decoded: a truncated file whose faststart
  header still claims the full duration FAILs on decode.
- [LOCKED 2026-12-25] Render hold (owned by `07-assembly`, pointed
  to here): no full-episode render without a new Skipper order;
  evidence-pack and fixture work may proceed, and a green
  G-VIDEO-QA never lifts the hold.
- [LOCKED, date unknown] The brief is the spec: a clip is judged
  against its shot brief / shot plan, not against "a good clip". A
  plan line that conflicts with the owner stage's active rules is a
  stale-plan defect; the active rules win, and matching the stale
  line never passes the shot.

## Ship / fix / cut

- [TEST 2026-12-25, pending Skipper] Written verdict per clip/shot:
  **ship** /
  **fix** (one variable) / **cut**. There is no fourth option and no
  "probably fine in the edit". Log: clip id, verdict, defect, what
  changed — the log is the project's failure-mode list. Vocabulary is
  shared with continuity-review: ship = PASS, fix = FIX one variable,
  cut = FAIL-and-remove; WARN is reserved for [TEST]/trial items and
  is never mixed into FAIL.
- [TEST 2026-12-25, pending Skipper] Ship requires: the per-shot
  checklist
  passes (story job readable in the first 2 s, subject/wardrobe/
  signature marks match the registry, framing and camera per brief,
  light matches neighbours, no gibberish text or watermark, action
  completes inside the clip, no morph/warp/sliding, the last 2 s
  hold, audio on the beat), the claim sentence is proven by the
  frame, and both joins pass. Any recorded defect cancels ship.
- [LOCKED, date unknown] The tail is checked hardest: the last 2 s of
  every clip (AI clips decay at the tail).
- [TEST 2026-12-25, pending Skipper] Fix changes one
  slot/variable, named from
  the defect taxonomy (`identity_drift`, `part_loss`,
  `lineup_invention`, `count_drift`, `wardrobe_change`, `face_morph`,
  `text_gibberish`, `physics_break`, `screen_flip`, `light_break`,
  `audio_mismatch`, `tail_decay`), then regenerate once and re-verify
  from the top gate. Two "do not re-prompt" classes: gibberish text
  and physics break are model limits — route around them (remove the
  text / composite in post; simplify to one object, one action).
- [TEST 2026-12-25, pending Skipper] Two mapped fixes failing
  means replan the
  shot (simplify / shorten / image-to-video / cut), never a third
  prompt tweak. Cut is also the verdict when a join cannot be held:
  one of the two shots goes.
- Note-is-not-a-pass and the episode v1 G4/G5 discipline have one
  home in continuity-review (`../../continuity-review/creator/
  continuity-rules.md`); pointed to here, not restated. Assembly
  refuses to join a gate-failed segment and returns it for
  re-render; it never patches with an overlay, and neither does
  video-qa.

## Evidence discipline

- [LOCKED, date unknown] Cheap gates first: (1) ffprobe
  codec/resolution/duration; (2) contact sheet first frame vs last;
  (3) boundary frames ±1 s around each join; (4) full watch with
  sound, only for what passed 1–3.
- [LOCKED 2026-12-18] Contact sheet before render; episode frame QC
  is 1 frame / 6 s across the whole episode, 960x540 cells, two
  columns, delivered to Skipper as labelled files stating the
  verdict asked for. `creator/scripts/contact_sheet.py` builds
  three modes — episode (paginated, never one giant PNG), shot
  (first/tail/last per shot), join (boundary frames per join) —
  every panel with a burned label band from an explicit `--font`
  file (no silent system-font fallback). Six-second sampling hides
  defect duration: a duration claim is measured from the video or
  consecutive frames, never from the sheet. Evidence format:
  `support/evidence-pack.md`.
- [LOCKED, date unknown] Claim discipline: state what the evidence
  shows ("frames show the same jacket in shots 2–4"); "looks
  consistent" is not a claim; unchecked is "Unverified"; one piece of
  evidence never certifies the whole clip (a sheet is not audio
  sync). Motion needs a slowed clip, audio needs an ear, pacing needs
  an uninterrupted full watch. Timestamps come from the tool, offsets
  are reported measured, never rounded into a pass.
- [LOCKED 2026-12-21; fps LOCKED Skipper 2026-12-28 07:03
  vonis 1; test resolution LOCKED user 2026-12-31] Resolution:
  test renders are contact sheets drawn at 1920x1080, test video
  only on request at 1920x1080 (home assembly-rules); episode 1
  final stays 1280x720 as published; episode 2+ final is native
  1920x1080 at **24 fps** (`fps` wajib 24, konstanta tunggal
  `model_30s.FPS_KANONIK`), upscale forbidden. The technical script judges against
  the `--expect` the caller declares from the episode lock; it does
  not freeze episode geometry itself.

## Join continuity

- [TEST 2026-12-25, pending Skipper] Five continuities at every
  join, checked
  from boundary frames (last of A beside first of B, ±1 s), never
  from memory: (1) identity — face/wardrobe/product; (2) geography —
  exit right, enter left, a time/place jump carries an establishing
  cue; (3) light/grade/light direction; (4) screen direction —
  movement keeps its direction, a reversal needs motivation plus a
  neutral buffer; (5) sound — ambient sound continuous (room tone optional,
  user 2027-01-01), a hard audio cut
  over a soft visual (or the reverse) reads as damage. Fixes:
  regenerate the weak side with a Preserve slot naming exactly what
  must match; bridge with a cutaway/insert; or cut one shot. Black
  frames are never a bridge: no black frames at joins
  [LOCKED, 07-assembly pre-upload QA].
- [LOCKED, date unknown] Map joins additionally: facing direction
  equals movement direction through the clip; blocks/arrows/ships head
  to the narration's destination; the marker stays on location after
  the panel fades; marker colour equals legend colour; the legend is
  honest (no entry for an undrawn symbol). Rendered panel-rail-
  narration sync is judged here; the sync numbers and furniture
  geometry are pointed to in the owner stages, not copied.
- [LOCKED 2026-12-23] Rel transition grammar: home
  `04-shot-plan` shot-rules, executor `07-assembly`, pointed to
  here, never restated. Video-qa consequence only: the assembled
  transition is judged against that grammar and its five inputs;
  a hard cut or interlude card as the block transition is FAIL.

## Publish blockers and FINAL

- [LOCKED, date unknown] Four publish blockers — one present means
  not public: (1) a wrong fact, or VO contradicting on-screen
  text/visual; (2) visible/audible damage; (3) an important name
  spoken but not shown on screen (publish blocker here; whether it
  holds the pre-render G-CONT is [TEST pending Skipper] in
  continuity-review); (4) copyright violation or missing
  AI label. Everything else is a recorded warning. Monetisation audit
  per episode (violence lines scanned, non-graphic stills,
  documentary tone, AI label inside every AI image, in credits and description, Altered/synthetic label,
  Unlisted first) is pointed to in `07-assembly`; video-qa records
  that it was done and judges blockers 1–4 on the file.
- [TEST 2026-12-25, pending Skipper] FINAL requires G-AUDIO-B:
  assembly marks a render FINAL only with G-AUDIO-B = PASS (USABLE)
  recorded in the decision document (gate owned by
  `06-audio/bgm-sfx-creator`); otherwise the file is ANIMATIC.
  Video-qa checks that record before the word FINAL is used anywhere
  in the QA report or package, and copies no audio numbers. A clean
  picture QC never upgrades an ANIMATIC to FINAL.
- [LOCKED 2026-12-21] Upload Unlisted first, Altered/synthetic label
  ticked, whole Unlisted file watched with sound, public only on
  Skipper's explicit order. Retention is monitoring only, never a
  gate. Delivery mechanics are owned by `07-assembly`.

## Deferred item 15 (assembled-file half) and muted pass

- [TEST 2026-12-25, pending Skipper] vo-production checklist item 15
  is DEFERRED to 08-qc. Its pre-render half (label wording =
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
  `../review-qc/support/open-source-synthesis.md`.
- [TEST 2026-12-25, pending Skipper] Every automatic detector carries
  a written exception whitelist, derived from the shot plan **before**
  final render (legitimate still/hold ranges, designed silence,
  legitimate fades, Rel Fullscreen). The detector reports
  everything, short black intervals included — nothing is silently
  dropped; whitelisted findings drop to INFO, the rest are WARN.
  Without a whitelist a detector may only WARN and the technical
  layer is NOT MEASURED — Atlas grammar deliberately contains
  stills, holds, designed silence and flat parchment that a naive
  detector reads as damage. **Whitelist limits [LOCKED]: a
  whitelist can never whitewash a majority/full black picture
  or whole-file digital silence** (music or other sound fills silence,
  digital silence is forbidden [LOCKED 2026-12-23]; no black
  frames at joins, 07-assembly). Majority black is cumulative:
  black intervals totalling >= 50% of the duration, single or
  split, FAIL here whatever the whitelist or a PASS report
  says — visible damage [LOCKED]; the 50% fraction is an
  operational threshold, not a Skipper number (the earlier
  95% full-file figure was likewise operational, now subsumed).
  Shorter black is WARN here [TEST trial threshold]; 1-frame
  black at joins is a 07-report-only item (NOT MEASURED
  without a PASS report). The digital-silence interval
  threshold **0.5 s at/below -80 dB** is agent-origin
  (`video_qc.py` 2026-12-25, commit `a5b576b`; 07
  `assembly_qc.py` had 1.0 s the same day — "newer wins"
  between agent constants is not a Skipper lock), so its
  status is [TEST pending Skipper]: an interval over it WARNs
  in 08 and never FAILs on the number alone, whitelisted or
  not. The prohibition stays [LOCKED] and FAILs in its
  unambiguous forms: -inf LUFS whole file, no audio stream,
  gross missing audio coverage. (07 `assembly_qc.py` WARNs at
  0.5 s, aligned 2026-12-26 lane C.)
- [TEST 2026-12-25, pending Skipper] Trial thresholds, to calibrate
  on one real episode before any status rise, WARN only in this
  layer: black interval over 0.5 s
  outside a registered fade, freeze over 3 s outside the
  whitelist, silence over 3 s outside registered designed silence
  (noise floor calibrated to the episode's bed, not a universal
  number). Every detected interval is printed with its length,
  including short black intervals under the WARN threshold.
  Loudness and true peak (read from the 07 report) are judged against the master lock
  owned by `07-assembly` assembly-rules (an Atlas skill lock
  [LOCKED], not a YouTube rule; numbers pointed to there, never
  restated here); a measured
  violation FAILs in 08 whoever owns technical QC — the numbers and
  the measurement belong to 07. The cream/white
  edge-margin measurement is executed by `video_qc.py` on the
  assembled file; its numbers' one home is continuity-review
  rules, pointed to, never restated. The executor applies those
  thresholds **per edge and per edge pair** (top, bottom, left,
  right, top+bottom, left+right) as well as combined, worst over
  sampled frames: a left+right-only margin WARNs even when the
  4-edge combined fraction stays under threshold. `video_qc.py`
  memory is bounded by streaming (file hash and margin frames one
  at a time, never the whole file or every sampled frame held);
  measured 2026-12-25: peak RSS 194 MB (interpreter + ffmpeg
  child) over 48 sampled 1080p margin frames, fixture bound
  250 MB, so a 20-minute episode costs O(one frame), not ~1.3 GB
  of held frames. A declared subtitle sidecar is validated cue block by cue
  block (exactly one well-formed timestamp per block,
  minutes/seconds < 60, end after start, in order, inside the
  file, non-empty text) even when a subtitle stream exists; a
  malformed cue beside a good one FAILs, never silently
  dropped; a bare `-->` proves nothing, and an empty
  (zero-duration) subtitle stream FAILs. `signalstats`-style figures are reported as
  per-block distributions against the episode median, never as an
  absolute broadcast gate.
- [TEST 2026-12-25, pending Skipper] One lever per fix pass; after a
  fix, re-run only the affected layer and record it in the decision
  log. The agent that rendered never verdicts L4 alone: L4 goes to
  Skipper's eye/ear with the contact sheet and findings list, not an
  impression. The per-episode QC report is saved as its own file
  (findings per layer + whitelist + rule version), not only stated in
  chat. Editing-taste numbers stay [TEST] clusters
  (`../review-qc/support/beegnyc-test-review.md`); they never hold
  the technical gate.

- [LOCKED Skipper 2026-12-27 19:59] QC catatan vonis 1-15
  model 30s + bug mask: canonical environment §1O/§1M,
  ditegakkan gate `model_30s` + `wash_warna` di
  gate_aturan.py dari satu definisi environment
  (model_30s.py/wash_warna.py), termasuk
  mask_coverage_luar_panel:0 + bingkai_pucat:false.
  Deklarasi menyimpang/hilang = FAIL; gate menegakkan
  deklarasi, piksel temporal (reveal/blend/ramp/coverage
  aktual per frame) belum gate piksel — jangan klaim PASS
  piksel dari deklarasi saja. Vonis 12 selesai 20:03:
  chip tahun code merah blip putih §1O, C3c dihapus;
  deklarasi chip_c3c:true / model lain FAIL model_30s.

- Gate `banner_layer` + model_30s, skema kanonik 04-08
  [audit keputusan Skipper 2026-12-27 20:00; skema
  disatukan review Opus P0-5/P0-7 2026-12-28, rumah
  tertulis `04-shot-plan` manifest-contract, satu definisi
  cek environment `model_30s.py` dipakai gate 04+08]:
  gate model 30s **hanya beat zoom kontinu** — beat
  kontinu tanpa `model_acuan:"prolog-30s-manual"` +
  deklarasi_model_30s lengkap FAIL di 04 dan 08; beat
  war/micro tanpa deklarasi 30s lolos gate ini. Banner
  kanonik `pasukan[].banner{layer1_ref,layer2_ref,
  coa_centered,margin_px>=8}`; banner tampil tanpa
  deklarasi dua layer FAIL (field atas `banner[].layer1`/
  `layer2` alias deprecated yang masih diterima di 08,
  isinya tetap dicek; set file banner `status_kunci:"UJI"`
  belum dikunci [LOCKED Skipper 2026-12-28 07:03 vonis 5],
  klaim terkunci FAIL gate `lima_vonis`). Environment ≤5% kanonik
  `environment_overlay{frame_px,bbox_terburuk[]}` dihitung
  checker; `environment_persen` angka jadi alias
  deprecated cadangan. Ambang merah chip satu konstanta
  bersama `model_30s.AMBANG_MERAH_*` gate 04+08.

## Lima vonis terkunci [LOCKED Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"]

Gate `lima_vonis` di `gate_aturan.py`, satu definisi cek
bersama `model_30s.cek_lima_vonis` environment (gate 04+08,
konstanta `FPS_KANONIK=24` di sana — jangan salin angka/
logikanya). Semua pelanggaran FAIL, bukan WARN. Field header
kontrak 04 yang diulang di beat/shot dinilai di sini; header
tanpa pengulangan beat dinilai gate 04/manifest 07.

1. `fps` episode 2+ wajib 24; fps lain (termasuk 30 lama)
   FAIL.
2. `jalur_renderer` episode 2+ wajib `"render_frame_peta.py"`;
   jalur engine v1/`block_engine` FAIL ep2+ (engine v1 hanya
   riwayat/episode 1).
3. `subtitle_dibakar_di` wajib `"07-assembly"` (burn-in
   subtitle pemilik assembly 07); segmen 05 wajib
   `subtitle_terbakar: false`, `true` hanya sah bersama
   `mode_uji: true` (pratinjau UJI), selain itu FAIL.
4. Wash hilang dihitung sejak wash penuh:
   `deklarasi_warna.wash[].penuh_detik` +
   `hilang_mulai_detik >= penuh_detik` + durasi tampil
   minimum existing (batas bawah `hilang_setelah_detik`
   2-5, operasionalisasi checker `wash_warna`); hilang
   sebelum itu FAIL.
5. Mask `status_kunci: "TEST"` + banner dua layer
   `status_kunci: "UJI"` — keduanya **belum dikunci**;
   klaim `"terkunci"`/`"locked"` untuk salah satunya FAIL.
   Struktur deklarasi banner/mask tetap wajib; yang belum
   dikunci asetnya, bukan strukturnya.

## Gate jalur kamera anchor (cacat Madagaskar, Skipper 2026-12-28)

- Gate 08 `jalur_kamera`: panel terdeklarasi wajib `proyeksi`
  `mercator` (Robinson superseded 2026-12-28, ditolak),
  anchor_lonlat wajib ada, anchor_xy dalam 12px proyeksi
  anchor_lonlat (angka pemeriksa), dan posisi layar anchor monoton
  mendekati anchor akhir sepanjang zoom.

## Registri cacat + checklist pra-tampil (preventif, Skipper 2026-12-28 08:39 WIB)

Perintah Skipper persis: "Catatan cacat seperti ini tolong
dipreventif agar tidak cacat lagi". Registri cacat yang pernah
Skipper tangkap (penyebab akar, gate/cek pencegah yang ada, tes
negatif kasus lama, status otomatis/manual, BELUM ADA ditulis apa
adanya) hidup di `support/registri-cacat.md`; cacat baru yang
Skipper tangkap wajib masuk registri itu beserta gate/cek
pencegahnya. Bukti (klip/frame/contact sheet) tidak boleh diklaim
selesai atau ditunjukkan ke Skipper sebelum checklist pra-tampil
lulus: semua butir wajib di `BUTIR_WAJIB` skripnya tertulis ber-hasil (PASS/FAIL/angka)
di file asal-aset bukti dan
`../review-qc/scripts/checklist_pra_tampil.py <asal-aset.md> --klip <klip.mp4>`
exit 0 (templat: `--template`). Hasil cek dilampirkan di
asal-aset, bukan hanya disebut di chat.

- [QC 2026-12-28] Gate kontinuitas_zoom + timing_furniture:
  zoom >2 panel wajib deklarasi pemetaan_span log-utuh;
  hilang/lama FAIL berangka (lompatan kecepatan zoom
  antar frame + alpha road/label pada e=0,75). Checklist
  pra-tampil kini 11 butir (+kontinuitas-zoom,
  +timing-furniture); registri cacat l/m.

## Transisi kota/font visual 30s (Skipper 2026-12-28 11:08)

Gate timing_furniture menilai kurva visual: hanya
kota-penting/Baghdad alpha 1 sejak world, kota lain/road/
negara/sungai masuk akhir zoom span 32->25, tambahan
30->24; deklarasi ramp lama (52->37/56->39/130->75) FAIL
dua arah. Checklist pra-tampil 13 butir
(+transisi-kota-30s: urutan kota, posisi label samping
pin, Baghdad sejak world); registri cacat q.

## Seam P-R Mercator (Skipper 2026-12-28 10:37)

Gate `rel_prolog` juga menjalankan `cek_rel_satu_proyeksi`: deklarasi rel wajib world DEM Mercator palet v4, tile = world yang sama; seam Robinson lama FAIL. Registri cacat butir p.


## Sonnet 1-9 (2026-12-28)

gate_aturan sonnet_1_9 LOCKED audit, checklist pra-tampil 22 butir FAIL-anywhere, registri cacat r-x untuk beda Sonnet 1-9.

## Preventif U/P/L (2026-12-28 15:17 WIB)

Vonis Skipper persis: "Oke terapkan". Registri cacat
berkolom Lingkup U/P/L (default aturan baru L; keterbacaan
naik U sesudah 2 blok beda isi); kartu catatan per blok di
`creator/support/catatan-per-blok.md`. Checklist pra-tampil:
hasil terukur ditulis skrip `--tulis-hasil` terikat
sha256-klip, status PASS/FAIL/TIDAK DIUKUR/WARISAN, PASS
wajib [skrip] (manual [manual]); TIDAK DIUKUR/WARISAN bukan
lulus. Gate 08 membaca data_blok beat, bukan daftar nama
prolog di engine. Uji blok asing wajib golongkan FAIL:
cacat sungguhan vs "gate meminta Baghdad".

## Flag anakronistik beat periode (Skipper 2026-12-28 18:42 WIB)

Vonis persis: "Perbaiki". Gate `flag_anakronistik` di
`gate_aturan.py`: beat periode 1251–1264 yang mereferensi
flag negara modern/formable pasca-periode (USA, AUS
Australia, CAN Kanada, MEX Meksiko + daftar tolak eksplisit
49 tag satu definisi `03-raw-asset/flag/creator/scripts/
flag_periode.py`) FAIL; gate ini gate episode Baghdad, beat
tanpa tahun tetap digate, tahun di luar rentang
membebaskan. Sama dengan gate 04 shotplan_check; canonical
flag-rules.md. Registri cacat yy, checklist pra-tampil
butir 38 flag-anakronistik-periode.

- [QC 2026-12-29, scope L] Jalur renderer sah ep2+: preflight mode
  `--plan --segmen-dir` (plan 04 + deklarasi render; `qc_frame` atas
  frame awal/tengah/akhir beat peta). Yang tidak bisa diukur = TIDAK
  DIUKUR (exit 3), bukan PASS. Mode `--assets` hanya engine v1.
