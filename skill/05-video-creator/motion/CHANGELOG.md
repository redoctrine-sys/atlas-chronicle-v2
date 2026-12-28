# Changelog — motion

## [1.13.6] - 2026-12-28

- Who: Kowalski lane B, lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: grammar_temporal_30s FPS impor FPS_KANONIK model_30s, timing_wash hilang sejak wash penuh (fade mulai penuh+hilang_setelah, bukan penuh+0,5 hold+hilang), subtitle tidak dibakar default hanya mode_uji; render_frame_peta validasi fps 24/jalur/subtitle/status di pintu render + --mode-uji + deklarasi fps/jalur_renderer/subtitle_terbakar/wash timing/mask TEST/banner UJI; camera-rules lima vonis. Tes grammar + banner render.
- Why: jalur sah ep2+ dan pemilik burn-in subtitle kini terkunci, bukan tertunda.

## [1.13.5] - 2026-12-28

- Who: Kowalski, temuan Skipper 2026-12-28 06:36 WIB pin/label/jalan kegeser pada klip bukti UJI. Tanpa commit/push/hapus/render full; lima vonis tertunda.
- What: cek_georeferensi_beat + xy_dari_lonlat Mercator + _warp_jalan bbox per frame di grammar_temporal_30s; jalan tanpa bbox FAIL, pin/label ber-lonlat kegeser >12/24px FAIL; aturan QC camera-rules. Tes pin linear lama FAIL, Mercator lolos, node jalan mendarat di kota.
- Why: jalan tactical ditempel statis full-frame di atas panel bbox lain (+80px timur settle akhir), pin/label proyeksi lat linear (10-17px utara).

## [1.13.4] - 2026-12-28

- Who: Kowalski, perintah Skipper 2026-12-28 06:23 WIB "Unduh font chip dari LFS, render ulang buktinya". Tanpa commit/push/hapus/render full; lima vonis tertunda tidak dikunci.
- What: font chip AlegreyaSans-Bold kini ada di repo (objek LFS history, sha256 = oid a3055a18…, OFL 1.1 menyertai); komentar BELUM ADA di grammar_temporal_30s diperbarui, perilaku gagal-jelas bila font hilang tetap. Klip bukti UJI dirender ulang lengkap chip+subtitle.
- Why: bukti paket tanpa-vonis sebelumnya parsial tanpa chip/subtitle.
## [1.13.3] - 2026-12-28

- Who: Kowalski lane C (teks/contoh), paket tanpa-vonis review Opus; Skipper 05:49 WIB "Boleh, lanjutkan proses repo itu".
- What: camera-rules P2: klausul label masuk sesudah zoom berhenti dihapus (superseded ramp §1O), chip tahun selesai 20:03 lihat §1O.
- Why: teks/contoh basi mengajarkan hal yang sudah digantikan; lima vonis tertunda tidak dikunci.

## [1.13.2] - 2026-12-28

- Who: Kowalski lane B (renderer), paket tanpa-vonis review Opus repo keseluruhan disetujui Skipper 2026-12-28 05:37 WIB. Lima vonis tertunda tidak dikunci (FPS/jalur sah/pemilik subtitle/titik hitung wash/status mask+banner tetap).
- What: P1-1 ramp label persis §1O (sungai/laut/geo 52->37 fade-out 17,5->13,5; set tactical 18,5->14; bersama alpha maks; morph posisi/rotasi/diameter pin span 19->13,5; jalan region fade-out + tactical) + renderer FAIL label tergambar <23 pada frame settle frame_km<8000. P1-2 konstanta chip AlegreyaSans-Bold 38 outline (138,106,59) shadow 4/5 + subtitle Alegreya 24 y981 h48 r10 lebar+52; font chip BELUM ADA di repo (pointer LFS history saja) sehingga chip gagal jelas, tanpa fallback diam-diam. P1-4 jalan lewat jalan_rgba layer sungai-jalan, satu komposit wash/non-wash. P1-5 blend 7/8 sesudah settle awal + sebelum settle akhir. Teks jalur sekuens dibetulkan (--beat ... beat berisi sekuens).
- Why: renderer menyimpang dari §1O/§1N (label hilang di zoom dekat, jalan di layer troop, blend di dalam settle mencampur gambar sama, chip/subtitle salah font).
- Tests: test_grammar_temporal_30s PASS (label settle 24/24, beda piksel blend 8,31/13,49, gate miskin + font chip FAIL jelas), test_render_frame_banner PASS, CLI sekuens label miskin/chip exit 1 tanpa mp4.

## [1.13.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Sisa fire KEY/CAM/CON: fire-pulse superseded keyframe-rules, content alternates camera-rules tanpa fire, enum legend_symbols constraint tanpa fire/shield + fixture fire-legend-rejected; wash-reveal §1M reveal/giliran/hilang + dunia tint.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.
## [2026-12-27] Grammar temporal 30s diterapkan (Skipper 20:10)

- creator/scripts/grammar_temporal_30s.py + render_frame_peta --sekuens: reveal wash sesudah settle, label ramp span, jalan+pin+kepadatan, settle kamera, chip/SFX menempel momen, wash area VO bergantian hilang. Test test_grammar_temporal_30s PASS.

## [2026-12-27] Audit keputusan sesi (Skipper 20:00)

- render_frame_peta memuat banner layer1+layer2 (CoA centered margin>=8) + pin city-pin dari result repo; test_render_frame_banner PASS. Camera-rules Q8/Q15 basi diperbarui.



## [2026-12-27] Catatan vonis 1-15 + bug mask renderer (Skipper 19:59)

- Camera-rules penunjuk canonical §1O/§1M; mask coverage luar panel 0, tanpa bingkai pucat.

## [2026-12-27] Analisa deep model 30s (Skipper 19:48)

- Camera grammar model 30s dicatat, canonical environment §1O.

## [2026-12-27] Jalur render frame peta (Skipper 18:41)

- creator/scripts/render_frame_peta.py: beat JSON shot-plan
  -> renderer_opsi_c (environment §1M/§1N) -> frame +
  .deklarasi.json; gate FAIL exit 1. Dunia tint saja.

## [1.13.0] - 2026-12-27

- Who: Kowalski, atas vonis Skipper 2026-12-27 16:24 WIB ("Oke. Push").
- What: aturan transisi match-zoom tile prolog Rel Timeline -> world map + script/contact sheet di rel-timeline.
- Why: zoom dari tile prolog harus natural satu kamera, bukan cut/dissolve.

## [1.12.0] - 2026-12-27

- Who: Kowalski (lane B rescan P0 13), atas vonis Skipper
  2026-12-27. Tidak commit/push.
- What: beat.py hapus wajib api/JUMLAH_API (api ditolak),
  crossfade/dissolve antar skala dilarang, region/tactical bukan
  kategori, visual peta wajib frame_km; kamera_world base lama
  tidak dicrop (base render-sumber wajib, upscale ditolak).
  Tes test_beat.py sintetis.
- Why: P0 rescan 13 mewajibkan 11 api dan mengesahkan crossfade.
## [1.11.0] - 2026-12-27

- Who: Kowalski, atas kunci palet v4 Skipper 2026-12-27 15:03 WIB.
- What: camera-rules zoom kontinu prolog: sea/base colour di
  semua pita zoom = resep palet v4 terkunci (environment §1L),
  satu resep world->dekat tanpa lompatan warna laut; sea biru
  opsi B superseded, map lama dihapus.
- Why: gerak zoom tidak menyeberangi resep sea lama.

## [1.10.0] - 2026-12-27

- Who: Kowalski, atas pilihan Skipper 2026-12-27 13:49 + 14:01 WIB, review Opus klip prolog. Tidak ada file dihapus; dua jpg plain-tier modified tidak disentuh.
- What: camera-rules Transitions — join prolog world->zoom menengah terkunci zoom kontinu render sumber (bukan dissolve/crop-zoom PNG ekspor), wash+sea sesudah zoom tidak diubah, layer kota/penamaan/jalan environment §1G/§1H ikut zoom memudar masuk per pita. [TEST] blend ujung hanya kamera diam + IoU mask darat kedua ujung + ukuran furniture renderer supersampled dibagi SS + contact sheet memuat frame tengah blend.
- Why: dissolve antar skala beda meninggalkan bayangan benua; Skipper menggantinya zoom kontinu dan menanyakan kota/penamaan/jalan yang belum tampil saat zoom.

## [1.9.0] - 2026-12-27

- Who: Kowalski (lane perbaikan P0 review ulang Opus 20261227-opus-review-ulang-preventif-prolog), atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: kamera_world.py jalur api ditolak: beat api_nyala/api.nyala atau status nyala/redup ValueError di frame_beat_world/inset_wilayah, titik() keadaan api menolak; kamera + keterangan wash tetap digambar tanpa api.
- Why: jalur kamera prolog lama masih menggambar api nyala/redup + labelnya padahal api dihapus semua [LOCKED Skipper 2026-12-27] (P0-2 ulang).

## [1.8.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: beat.py EFEK cermin efek_beat.JENIS tanpa api-berdenyut (api dihapus semua [LOCKED Skipper 2026-12-27], review Opus P1-10); contoh api di test_selera_gerak diganti pin-spring.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.7.0] - 2026-12-26

- Integrasi lane G: lane D dan lane C sama-sama 1.6.0;
  gabungan dicatat 1.7.0, isi kedua lane dipertahankan.
- Who: Kowalski (lane D2), Opus gate review 612bd25, Skipper
  loop order 2026-12-26 23:05 WIB (no file deleted).
- What: block_engine full render ep2+ requires --shot-manifest +
  --gshot-bukti and verifies the hash-bound G-SHOT PASS via
  shotplan_check --cek-bukti before rendering (sheet-frames/
  --gate probes, ep1 1204 legacy and --legacy-compat exempt).
  Event/city-pin ring drawn gold (city-pin besar ring emas
  locked 2026-12-26), not event colour; event colour stays on
  the label.
- Why: no render step called the shot-plan gate, so a PASS for
  another manifest (or no PASS) could render; ring colour
  contradicted the locked city-pin. Minor: render gate + ring.
- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: engine-executor/pin corrected: v2 copies are INVENTORY, v1 pin executor; block_engine v2 copy refuses direct run exit 2; zoom anchor §1B pointer + checklist row; fixture runner includes adapter_fixtures (pre-existing hidden failure fixed: stale unknown-effect probe, rects level from zoom jenis, sync INCOMPLETE) and prints engine tests NOT RUN; legend shield symbol removed.
- Why: engine v2 must not be claimed canonical without running proof; runner claimed more than it ran (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

## [1.5.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 13 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): beat.py, block_engine.py, kamera_world.py, movement.py, perf.py, rigging.py, selera_gerak.py, test_beat.py, test_movement.py, test_perf.py, test_rigging.py, test_selera_gerak.py, war_anim.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

## [1.4.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  21:28 WIB, applying the Opus + Gemini four-style review
  (map-based / Fern / Vox / Atlas classic, measured deconstructions
  in `reference/episode/umum/`).
- What: [TEST] stepped annotation limited to appearance/progression of simple shapes (line, circle, highlight); map, zoom, and troops stay continuous; Vox 1.2 s cadence is evidence, not a locked rhythm.
- Why: Skipper ordered both reviewers' suggestions applied, in
  Gemini's priority order (data-sheets, shot-plan, motion stepped,
  ink trail last), all as [TEST] with Gemini's modifications; no
  locked rule changed, no score, no new gate. Minor bump: new test
  rules added.

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), applying the 2026-12-25
  video-creator deepening research report on Skipper's order.
- What: Deepening [TEST 2026-12-25] from the video-creator research report: Van Wijk continuous-zoom path + speed report + label-after-settle (camera), Manim grammar + counter mechanics (keyframe), route-at-sentence-speed (rigging), three-part licence record (constraint); camera rows 10–12, keyframe rows 10–11, constraint row 11; synthesis adopted/rejected recorded per discipline.
- Why: close the gaps the research found (unnamed zoom path, label
  anchor method, rendered-join audit, aligner weight licence,
  explanatory-motion grammar, small-screen readability) as [TEST]
  report-only rules. Locked rules unchanged and winning every
  conflict; no score, no new gate or threshold; beegnyc stays a
  trial proposal, not an Atlas rule. Minor bump: new test rules and
  checklist rows added, no locked meaning changed.

## 1.2.0 — 2026-12-25
- Who: Kowalski (subagent lane B), on Skipper's order 2026-12-25
  (repair steps 2+5 from the Opus whole-repo review).
- What: v1 engine pinned for calls from v2 — `engine-pin.json`
  (repo path `~/workspace/engine-lanjut-20261218`, commit
  `6268ab1383ecc1e0db089d45e752cdeb1da42995`, entrypoints),
  `engine_check.py` existence/version checker (HEAD == pin,
  entrypoints in worktree + pinned tree, `engines/` clean), call
  shape documented in `engine-executor.md`, fixtures added. The
  engine is not moved or copied into v2.
- Why: P0-4 step 5 — stage 05 had no engine and no pinned way to
  call the v1 executor.
## [1.1.1] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Vassal different-colour enforced in constraint_check (declared color, missing/equal FAIL); zoom + empty-map deduped to 04 pointers; dead pointers fixed.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## 1.1.0 — 2026-12-25
- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25 17:12 WIB.
- What: merged camera, keyframe-curve, rigging, constraint into the single function skill
  `motion`; rule files, checklists, gate scripts and fixtures moved
  unchanged, namespaced by former discipline.
- Why: video-creator had grown too fat (ten discipline skills plus
  four pointer folders); slimming by function keeps one rule, one
  home with four skills instead of fourteen folders. Minor bump:
  structure changed, rule meaning did not.

## History before the merge

### Former skill: camera

# Changelog — camera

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

### Former skill: keyframe-curve

# Changelog — keyframe-curve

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

### Former skill: rigging

# Changelog — rigging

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

### Former skill: constraint

# Changelog — constraint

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
