# Changelog — scene


## [1.11.7] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: frame_beat menunjuk folder skrip nyata dan menolak jelas bila data world tidak ada; engine/landscape membaca sungai dari GeoJSON atau ZIP; tile ditulis atomik; impor engine tidak membuat folder.
- Why: audit D2, D3, E7, E30.

## [1.11.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: perbaikan dokumen: perintah layout_check, checklist warna mengikuti palet v4.
- Why: deep review.

## [1.11.5] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 (audit kode, kelompok D).
- What: Paket penghubung `mapstyle`: impor lama menemukan modul di rumah barunya (dulu ModuleNotFoundError di clone bersih); test_mapstyle.
- Why: skrip gagal di clone bersih.

## [1.11.4] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus creator/scripts/views.py, creator/scripts/sheet_beat.py, tests/test_api_inset.py, tests/test_frame_beat.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [1.11.3] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: penulisan frame ke ffmpeg lewat helper bersama motion/creator/scripts/ffmpeg_pipa.py.
- Why: satu tempat untuk pencegahan render macet; sebab gagal ffmpeg kini tampil (lihat motion 1.21.2).
- Tests: motion/tests/test_ffmpeg_pipa.py.

## [1.11.2] - 2026-12-28

- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: P2 anchor_icon+capital_icon mati dihapus kit.py (salinan shield_castle_banner).
- Why: jangkar/bintang emas bukan penanda kota lagi; fungsi mati jangan dihidupkan.
## [1.11.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Label colour fixed §1H/§1L tidak mengikuti wash + warna wash bebas §1M di color-rules/layout-checklist; definisi shield layout = CoA flag/coa terkunci 50x61 kredit ganda, bukan token polos.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.

## [1.11.0] - 2026-12-27

- Who: Kowalski (lane B rescan P0 12-14), atas vonis Skipper
  2026-12-27. Tidak commit/push.
- What: blok_renderer subtitle light + chip tahun merah hanya saat
  tahun berganti, zoom kontinu frame_km tanpa crop-zoom upscale,
  wash hanya mask subset negara_vo per-polity (monolitik ditolak),
  deklarasi gate tidak dikarang (rel_checklist/aset_manifest/
  resep_base palet-v4/frame_km dari config, sha berkas nyata);
  frame_beat region/tactical ditolak; ep2_frame kompas world saja
  fade + tahun satu pemilik tidak dobel, INSET_PARENT war=world;
  layout_check date-card world sah, kompas alpha wajib, dobel FAIL.
  Fixture tests/test_p0_lane_b.py.
- Why: P0 rescan 12-14 meloloskan subtitle hitam/crop-zoom/wash
  semua/gate karangan dan menolak date-card world.
## [1.10.0] - 2026-12-27

- Who: Kowalski, atas kunci palet v4 Skipper 2026-12-27 15:03 WIB.
- What: color-rules: base palette = palet v4 satu resep semua
  zoom (rumah kanonik environment §1L, angka tidak diulang);
  sea biru region/tactical, opsi B, sea D, §1K SUPERSEDED, map
  lamanya dihapus; median target tinggal war/micro.
- Why: dokumen warna tidak lagi menyatakan sea biru terkunci.

## [1.9.0] - 2026-12-27

- Who: Kowalski, review Opus 2026-12-27 P1-2 atas aturan
  inventaris Skipper 2026-12-27 14:19. Tidak ada file dihapus.
- What: blok_renderer gate_manifest meneruskan
  `inventaris_aset` dari config per beat (+ `inventaris_rel`
  untuk beat REL) ke manifest gate; tidak diisi otomatis
  alasan generik — config tanpa inventaris ditolak G-SHOT
  item 26 dengan jujur, perencana wajib mengisinya.
- Why: renderer tidak boleh jadi jalan pintas melewati gate
  inventaris, dan tidak boleh mengarang inventaris sendiri.

## [1.8.0] - 2026-12-27

- Who: Kowalski (lane perbaikan P0 review ulang Opus 20261227-opus-review-ulang-preventif-prolog), atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: frame_beat.py tidak memanggil gambar_api lagi (base world apa adanya), beat yang mendeklarasikan api_nyala/api.nyala ditolak AsetBeatBelumAda, jalur kamera/inset wilayah menerima status/api kosong, status api keluar dari sidik keadaan, denyut api-berdenyut dicabut dari ambil_bergerak. inset_anchor.py menggambar titik kota netral, keadaan nyala/redup ditolak ValueError. Tes scene disesuaikan (test_api_ditolak_jalur_kamera, tes_c_api_ditolak).
- Why: renderer jalur prolog lama masih menggambar api padahal api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27] (P0-2 ulang).

## [1.7.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: blok_renderer overlay pin-api ditolak ValueError di gate_manifest dan map_frame (review Opus 2026-12-27 P1-10); api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27].
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.6.0] - 2026-12-26

- Integrasi lane G: lane C dan lane D sama-sama 1.5.0;
  gabungan dicatat 1.6.0, isi kedua lane dipertahankan
  (entri C lalu entri D di bawah).
- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: layout-rules furniture lock pointer (scale bar removed, compass world-only, date card war/micro); ep2_frame rejects region/tactical + scale-bar declaration, draws no compass/scale in war/micro, inset/legend only when declared in furniture[]; layout_check level-aware furniture FAILs + NOT MEASURED exit 3 without level; fixtures per prohibition.
- Why: locked furniture per zoom 2026-12-26 was contradicted by docs/code/checker (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

- Who: Kowalski (lane D2), Opus review perbaikan 2026-12-26
  (P0-3), Skipper loop order 23:05 WIB (no file deleted).
- What: ep2_frame.compose_ep2 no longer draws compass or scale
  bar on war/micro (environment §1A locked: compass world zoom
  only then fade, scale bar not used; draw_kompas_scale stays
  defined for legacy, compose never calls it). Inset+legend
  alpha mechanism shot["inset_legend_alpha"] 0..1 for the §1A
  conditional-brief-then-fade behaviour; alpha 0 draws nothing
  and rects stay None. pixel_qc (08-qc) aligned in the same
  package: kompas/scale_bar forbidden war/micro, inset/legend
  no longer mandatory every frame.
- Why: ep2 frames violated §1A and pixel QC mandated the
  violation. Minor: furniture draw + alpha mechanism.

## [1.5.0] - 2026-12-26

- Who: Kowalski (lane E), Skipper order 2026-12-26 23:05 WIB;
  no file deleted, incl. superseded.
- What: creator/scripts/blok_renderer.py — smallest honest block
  renderer: PIL 1920x1080/24fps to ffmpeg, plain-tier layer
  composite + locked assets (banner kontinu / troop war / contact
  A / kepung / city-pin / pin-api / road), Rel Thumbnail opening
  beat, VO per line (real wav only; missing VO = silence +
  declared BELUM ADA), burned subtitle + .srt, loudnorm
  -16 LUFS/TP -1.0, contact sheet. Gate: builds shot/VO/asset
  manifests and runs shotplan_check.py before rendering; FAIL
  refuses at any stage, HELD refuses without explicit
  --allow-held. Default --stage sheet because plain tier/stills
  are [TEST]/UNSELECTED pending Skipper (render stage honestly
  FAILs until locked). ATLAS_ASSETS resolves Git LFS pointer
  checkouts to a checkout with real bytes.
- Why: engine v2 split was inventory only, no render path called
  the shot-plan gate. Status [TEST pending Skipper], not locked.

## [1.4.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Skipper approved
  2026-12-26 21:48 WIB.
- What: kit.py city_pin_icon (besar gold ring/sedang/kecil);
  castle_icon delegates to the pin, draws no castle.
- Why: castle disc superseded by round city pin [LOCKED 2026-12-26].

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 13 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): engine.py, ep2_frame.py, frame_beat.py, frame_furniture.py, inset_anchor.py, inset_keymap.py, kit.py, landscape.py, landscape_sketch.py, sheet_beat.py, test_api_inset.py, test_frame_beat.py, views.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), applying the 2026-12-25
  video-creator deepening research report on Skipper's order.
- What: Deepening [TEST 2026-12-25] from the video-creator research report: polylabel label-anchor candidate + reading-time/plaque keep-out (layout), relief azimuth declaration (lighting), CVD simulation report (colour); layout rows 9–10 and colour row 9; synthesis adopted/rejected recorded per discipline.
- Why: close the gaps the research found (unnamed zoom path, label
  anchor method, rendered-join audit, aligner weight licence,
  explanatory-motion grammar, small-screen readability) as [TEST]
  report-only rules. Locked rules unchanged and winning every
  conflict; no score, no new gate or threshold; beegnyc stays a
  trial proposal, not an Atlas rule. Minor bump: new test rules and
  checklist rows added, no locked meaning changed.

## [1.1.1] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Wash numbers deduped to 03 textures pointer; zoom home pointer fixed to 04; dead pointers fixed (superseded per discipline, map-creator-pointer).
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## 1.1.0 — 2026-12-25
- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25 17:12 WIB.
- What: merged layout, lighting, color-pipeline into the single function skill
  `scene`; rule files, checklists, gate scripts and fixtures moved
  unchanged, namespaced by former discipline.
- Why: video-creator had grown too fat (ten discipline skills plus
  four pointer folders); slimming by function keeps one rule, one
  home with four skills instead of fourteen folders. Minor bump:
  structure changed, rule meaning did not.

## History before the merge

### Former skill: layout

# Changelog — layout

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.

### Former skill: lighting

# Changelog — lighting

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1+2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0+2] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.

### Former skill: color-pipeline

# Changelog — color-pipeline

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1+3] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0+3] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
