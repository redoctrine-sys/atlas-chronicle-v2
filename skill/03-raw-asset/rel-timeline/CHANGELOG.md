# Changelog — rel-timeline


## [1.14.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: Audit F2: aturan menunjuk data episode sebagai tempat pengelompokan arc.

## [1.14.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F07 versi collage per naskah; F08 perintah render lengkap.
- Why: deep review.

## [1.14.4] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: ref, alpha, dan zoom_ke_world menerima --data/--plan/--episode.
- Why: audit kode kelompok C dan rancangan QC.

## [1.14.3] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: data episode dipilih lewat --data/--plan/--episode.
- Why: audit kode kelompok C dan rancangan QC.

## [1.14.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 (audit kode, kelompok D).
- What: Font caption punya kandidat Windows.
- Why: skrip gagal di clone bersih.

## [1.14.1] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Label PROLOGUE/PART/EPILOGUE di checklist; naskah v3.0.0 memakai kolase v1.7.0.
- Why: aturan basi atau saling bertentangan.

## [1.14.0] - 2026-12-31

- Who: Claude Sonnet 5.6; keputusan user 2026-12-31 (termasuk ubah aturan terkunci).
- What: label layar PROLOGUE / PART n / EPILOGUE; kartu blok 7 (Tunis) dan 9 (Sri Lanka) dibuang dari data karena tidak ada di naskah v3.0.0; tahun sumber disamakan dengan v3.0.0; collage v1.7.0; v1.6.0 dipertahankan (`collage_lama`) untuk plan naskah lama.
- Why: "BLOK" adalah istilah produksi berbahasa Indonesia.

## 2026-12-30 still pembuka 2 detik, sisa JN di atas peta

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "Setuju".
- What: `still-layar-penuh` persis 2 detik; `world-non-wash` membawa sisa narasi (juga sebelum beat bukan peta) dan bergerak pelan ke skala 1.

## [1.13.0] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: kotak tahun mulai saat kartu membuka (detik_chip); detik baku tiap fase (FASE_DETIK) dan pemeriksanya
- Why: kotak tahun menutupi judul timeline
- Tests: test_pembuka_blok_layar_penuh PASS

## [1.12.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: PETA_PROLOG: isi kartu prolog di collage untuk pembuka tanpa peta dunia
- Why: Uji clone kosong dan dua blok lain (17 Konstantinopel, 2 Dali), 2026-12-29. Pembuka empat fase berhenti karena kartu prolog mencari peta dunia.
- Tests: test_pembuka_blok_layar_penuh PASS

## [1.12.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Peta dunia kosong di pembuka dilewati bila beat berikutnya bukan peta; rel-timeline 1,3 detik.
- Why: Skipper 2026-12-29 12:06 WIB: jeda hening antara rel timeline dan still pertama dikurangi 1 detik.
- Tests: test_sisa_aset, test_pembuka_blok_layar_penuh, test_preflight_plan PASS

## [1.11.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: still-card ditandai gambar_ai.
- Why: Skipper 2026-12-29 11:44 WIB ("Itu wajib").
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [1.11.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: rel_timeline_zoom_ke_world.py ditandai RIWAYAT dan berhenti sebelum jalan.
- Why: R-47: menunjuk collage v1.5.0 yang sudah dihapus.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [1.11.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: rel_blok: kartu_lain (geometri semua kartu selain blok itu) dan teks_tahun; aturan Pembuka blok menyebut kartu tetangga dan kotak tahun.
- Why: Sama dengan motion: satu definisi pembuka blok.
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py

## [1.10.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: Pembuka blok dicatat sebagai arahan semua blok selain prolog; buka 1 detik dan tahan 2 detik nilai awal; status UJI.
- Why: Skipper 2026-12-29 10:05 WIB persis: "oke. lanjutkan".
- Tests: Dokumen saja.

## [1.10.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: test_crop_ref mengikuti pemisahan kotak_crop.
- Why: Tes memuat fungsi crop saja.
- Tests: PASS 2322 crop.

## [1.10.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: rel_blok: fase buka-still-landscape; kamera_tile (kartu tidak melebar), rect_akhir_zoom (titik berhenti dari fokus kartu), jendela_buka menggantikan jendela_still.
- Why: Koreksi Skipper 2026-12-29 09:53 WIB persis: "jangan still framenya diperbesar, tapi zoom berhentimu ketika screeen menjadi full, atau transisikan ketika udah full diatas dan bawah dari still timeline yang berbentuk kotak cropped lalu menjadi landscape still asli".
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py: ukuran dan letak kartu relatif ke collage tetap di semua tile; akhir zoom = awal membuka piksel sama; tengah tidak bergeser; akhir = still landscape; tepi collage tidak hitam. test_sisa_aset, test_penanda_uji, test_preflight_plan PASS.

## [1.9.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: rel_blok: urutan_blok empat fase dengan still-layar-penuh; jendela_still (zoom tile -> layar penuh, crop melebar ke 16:9) menggantikan kotak_kamera; ref.kotak_crop dipisah dari crop (piksel crop sama). Aturan Pembuka blok diperbarui.
- Why: Keputusan Skipper 2026-12-29 09:34 WIB persis: "ketika ke still card, aku ingin sampai fullscreen, jadi awalan block tetap gambar still".
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py (akhir zoom = still tahan piksel sama; rasio tidak gepeng di semua tile); test_sisa_aset, test_review_opus, test_penanda_uji, test_preflight_plan PASS.

## [1.8.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: ref.crop: kotak crop dijepit ke tepi gambar sebelum Pillow resize.
- Why: pembuka blok gagal di tengah match-zoom untuk still-card ber-rasio tertentu (1024x1280 di blok 17/18): pembulatan float membuat kotak mulai di -1e-13 px. Ditemukan render percobaan UJI.
- Tests: review-qc/tests/test_crop_ref.py (gagal di kode lama, 2322 crop lulus di kode baru).

## [1.8.1] - 2026-12-29

- Who: Claude Sonnet, perintah Skipper 2026-12-29 03:31 WIB: "Terapkan perbaikan tanpa vonis, review Sonnet sekali, lalu push". Tanpa commit/push oleh lane ini.
- What: data collage/arc/kartu/tata per episode (creator/support/data-episode/, episode_data.py); identitas episode dicek; font repo; rect Baghdad tidak berubah.
- Why: review Opus repo keseluruhan 2026-12-29 (`644a94a`).
- Tests: motion test_review_opus_20261229, test_sisa_aset.

## [1.8.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: pembuka blok Rel Timeline: rel_blok.py, gate/adapter/renderer.
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

## [1.7.2] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 10:37 "Samakan P-R ke Mercator dulu sebelum push". Push ditahan, tanpa commit/push.
- What: collage v1.6.0 tile prolog world DEM Mercator murni UJI, v1.5.0 superseded dihapus dari result.
- Why: seam proyeksi batas P-R->P-02 hilang; satu sumber DEM Mercator dari tile Rel sampai Baghdad, yang berubah hanya labeling kurva 30s.
- Tests: test_rel_prolog + run_fixtures 04-P seam negatif; bukti klip/contact sheet/checklist 12 butir di asal-aset UJI.

## [1.7.1] - 2026-12-28

- Who: Kowalski lane REL, cacat Skipper bukti prolog mulai langsung world. Tanpa commit/push.
- What: rel-timeline-rules mencatat jalur produksi urutan prolog kini ada (plan 04 urutan_prolog/rel_prolog + gate 04 + adapter plan_ke_beat + segmen match-zoom bersih render_frame_peta) dan batasnya: script bukti rel_timeline_zoom_ke_world.py hardcode path + bakar subtitle jangan dipakai apa adanya; collage gabungan v1.5.0 status manifest test (model v7 LOCKED) HELD mode uji/final ditolak; rel antarblok assembly 07.
- Why: transisi match-zoom tile prolog sebelumnya hanya script bukti lepas; bukti prolog bisa mulai langsung world tanpa FAIL.

## [1.7.0] - 2026-12-27

- Who: Kowalski, atas vonis Skipper 2026-12-27 16:24 WIB ("Oke. Push").
- What: aturan transisi match-zoom tile prolog Rel Timeline -> world map + script/contact sheet di rel-timeline.
- Why: zoom dari tile prolog harus natural satu kamera, bukan cut/dissolve.

## [1.6.0] - 2026-12-27

- Who: Kowalski, atas kunci palet v4 Skipper 2026-12-27 15:03 WIB.
- What: tile PROLOG Rel Timeline memakai frame world palet v4
  terkunci (environment §1L, result/base-map/20261227-...-palet-v4-world.png),
  bukan world 3840 lama yang dihapus dari repo. Collage v1.5.0
  alpha+gabungan dirender ulang (sha256/size MANIFEST diperbarui,
  source/status tile diperbarui); model v7 LOCKED tidak berubah.
- Why: tile prolog tidak boleh menunjuk map lama yang dihapus.
- Bookkeeping: sha256/size 2 entri rel-background/*.md di
  MANIFEST yang basi pra-ada dibetulkan ke file nyata.

## [1.5.0] - 2026-12-27

- Who: Kowalski, atas arahan Skipper 2026-12-27 14:19 WIB
  ("prolog better di prolog ga pakai still tapi pakai world
  map. Sehingga ketika zoom itu natural"). Tidak ada file
  dihapus.
- What: tile PROLOG Rel Timeline = world map terkunci
  environment (20261225-...-world-map-base-3840.png, LOCKED
  2026-12-25 22:41, composite reference look bukan plain
  tier/bahan uji) utuh contain-fit di tile v7, latar blur dari
  peta yang sama; builder `rel_timeline_collage.py`
  --world-map (default path repo itu), render collage v1.5.0
  alpha+gabungan, sheet vonis di your_files. Still P02 tetap
  aset episode di still-card, hanya bukan tile prolog lagi.
  Model v7 utuh: 24 entri, lebar 124 px, celah 5 px, leader
  dot+ring (cek builder lolos). Mode zoom-in Rel Timeline
  penuh tidak dibangun (catatan 14:03 tetap catat saja).
- Why: urutan Rel Timeline -> world map -> zoom kontinu harus
  terasa satu zoom-in natural, bukan still lalu lompat peta.

## [1.4.1] - 2026-12-27

- Who: Kowalski, atas kata Skipper 2026-12-27 14:16 WIB
  ("Oh iya prolog still di timeline ga ada").
- What: still PROLOG asli P02 (jalan Baghdad runtuh) masuk
  result/still-card/*-prolog.png; collage script tidak lagi
  meminjam still Blok 5; render collage v1.4.1 alpha+gabungan.
  Model terkunci v7 tidak berubah (24 still, lebar 124, celah 5).
- Why: placeholder prolog bukan bagian kunci dan membingungkan;
  still prolog asli sudah ada di scene-still, tidak perlu generate.

## [1.4.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai transisi blok, T2 ditandai SUPERSEDED oleh collage v7 (konfirmasi Skipper [TEST pending]), still-card [TEST], fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:51 WIB
  ("Hapus aja deh ini texture frames").
- What: Locked Rel Fullscreen background T2 rule and its 7 Baghdad/example files moved here from textures-frames.
- Why: textures-frames overlapped rel-thumbnail/rel-timeline/
  environment; locked material keeps one canonical home,
  11 schematic [UNSELECTED] candidates deleted with the folder.

## [1.2.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 09:34 WIB
  ("Untuk script atau code. Masukkan ke folder creator.
  Sedangkan untuk hasil jpg atau image masukkan ke result").
- What: folder rule recorded in README; audited — all code in
  `creator/scripts/`, all jpg/image results in `result/`,
  nothing had to move.
- Why: one kind of material, one home.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 09:29 WIB
  ("Nice. Kunci. Cara membuat, aturan peletakan font, relnya,
  codenya dll").
- What: collage v7 locked as the Rel Timeline model
  [LOCKED 2026-12-26]. `creator/rel-timeline-rules.md` rewritten
  as the complete locked model: how to make it, locked layers
  (parchment + blurred-brush wash multiply + generative font
  multiply), title top left with 15 px negative space, one thin
  rail per arc shifted up 132 px (about 20% of the v4 top rail
  y), still collage 1 prologue + 22 blocks + 1 epilogue = 24 at
  uniform width 124 px with exactly 5 px negative space,
  borderless small descriptions, leader lines ending in round
  dots 10 px inside the rail-facing border, code
  `rel_timeline_collage.py` refusing to write on deviation,
  alpha PNG plus composite. Checklist rewritten to the locked
  model; SKILL.md and README updated. Baghdad v7 result copied
  to `result/collage/` (alpha + gabungan, v1.2.0) with MANIFEST
  entries.
- Why: Skipper locked the v7 render and asked for the making,
  font placement, rails and code to be written down.
- Superseded, removed from active rules (kept here as history):
  leader line ending mid-image with arrowhead (08:41), framed
  description tile (08:41), gapless tiles (08:41), 2-4 px gap
  and fixed height 150 px as tidy reference (08:57), title on
  the safe edge x 66 (09:21), "design verdict before building /
  render awaiting verdict" status of the collage revisions.
- Not locked with the model: PROLOG placeholder still (borrows
  Blok 5) and Blok 22 still (old Jerez image, Montaperti
  caption); Baghdad arc grouping is episode data.

## [1.1.1] - 2026-12-26 - collage revisions, superseded in part by 1.2.0 lock

- Who: Claude Opus, on Skipper's revision 2026-12-26 09:23 WIB.
- What: `creator/scripts/rel_timeline_collage.py`: leader lines
  end 10 px (`MASUK`) inside the rail-facing border of their still
  instead of mid-image; arrowheads replaced by round dots; title
  moved to 15 px (`SELA_JUDUL`) from the parchment safe edge, left
  and top (letters from x 66, y 120 to x 81, y 61), same size. New
  check measures dot distance and roundness on the drawn leader
  layer. Default output names end in `-v7`. Matching rule and
  review check.
- Why: Skipper wants the images uncovered, round line ends, and
  the title filling the top left corner.

- Who: Claude Opus, on Skipper's revision 2026-12-26 09:21 WIB.
- What: `creator/scripts/rel_timeline_collage.py`: title layer
  moved 157 px left, so its leftmost letter pixel sits on the
  parchment safe edge (`JUDUL_X`, x 66). Title size, height on the
  frame and content unchanged; alpha layer identical to v5. The
  script refuses to write if the letters are clipped or off that
  edge. Default output names end in `-v6`. Matching rule and
  review check.
- Why: Skipper wants the title to use the empty space in the top
  left corner. The proposed 5% downward shift was cancelled.

- Who: Claude Opus, on Skipper's revision 2026-12-26 09:15 WIB.
- What: `creator/scripts/rel_timeline_collage.py`: whole
  composition moved up 132 px through one constant (`GESER`), 20%
  of the v4 top rail y (662 to 530); all vertical positions derive
  from it. Blok 3 description moved from above its still to the
  lower left. Title clearance is now measured on the rendered layer
  against the title's letter pixels (27 px, minimum 20) instead of
  its bounding box. Default output names end in `-v5`; a first v5
  at 69 px (6% of canvas height) was overwritten. Matching rule and
  review check.
- Why: Skipper asked for the rail about 20% higher; the
  coordinator judged 69 px too far from that.

- Who: Claude Opus, on Skipper's revision 2026-12-26 09:07 WIB.
- What: `creator/scripts/rel_timeline_collage.py`: fixed reference
  changed from height (`TINGGI`, removed) to one 124 px width
  (`LEBAR`) for all 24 stills; gap `CELAH` 3 to 5 px. Stills sit on
  a 13-column grid, height follows a per-still ratio. Layout, year
  ticks and gap/width checks redone; year-divider stubs under 12 px
  dropped. Default output names end in `-v4`. Matching rule and
  review check.
- Why: Skipper set the gap at 5 px and width, not height, as the
  tidy reference.

- Who: Claude Opus, on Skipper's revision 2026-12-26 08:57 WIB.
- What: `creator/scripts/rel_timeline_collage.py`: constant 3 px
  gap (`CELAH`) between stills and one 150 px height (`TINGGI`)
  for all 24; only width varies. Positions derive from these
  constants and are checked before writing. Epilogue moved above
  Blok 24, Blok 19 moved below the rails, 1263 and 1264 ticks
  shifted; year dividers no longer enter the gaps. Default output
  names end in `-v3`. Matching rule and review check.
- Why: stills touched with no gap, and both dimensions varied, so
  the collage had no tidy reference.

- Who: Claude Opus, on Skipper's revisions 2026-12-26 08:48 and
  08:49 WIB.
- What: `creator/scripts/rel_timeline_collage.py`: borderless,
  smaller descriptions; stills now 1 prologue + 22 blocks + 1
  epilogue, checked against the script; PROLOG / BLOK n / EPILOG
  labels; new layout, `--tanpa` and `--naskah-lama` removed.
  Default output names end in `-v2`. Matching rule and review
  check.
- Why: framed descriptions were rejected, and the still count
  must follow the script, not the old 25-card set.

- Who: Claude Opus, on Skipper's revision 2026-12-26 08:41 WIB.
- What: new `creator/scripts/rel_timeline_collage.py`: gapless
  still and description tiles in skyline columns, arrows ending
  mid-still, vertical year dividers; matching rule and review
  check. `rel_timeline_per_arc.py` unchanged, used as data source.
- Why: Skipper chose a collage reference over separate cards.

- Who: Claude Opus, on Skipper's revision 2026-12-26 08:34 WIB.
- What: `creator/scripts/rel_timeline_per_arc.py` layout slightly
  tighter, stills upright or square, proportions after the old
  Baghdad rail; new ratio and open-top checks; matching rule and
  review check. Default output names now end in `-rapat`.
- Why: landscape stills made the frame too full.

## [1.1.0] - 2026-12-26

- Who: Claude Opus, on Skipper's revisions 2026-12-26 08:22 and
  08:23 WIB.
- What: `creator/scripts/rel_timeline_per_arc.py` (one thin rail
  per arc, small stills at irregular heights); matching rule and
  review checks. Existing locked rules unchanged.
- Why: the single axis with period bars was rejected; each arc
  needs its own rail, and the rail must not dominate.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 08:07 WIB
  ("Rel timeline").
- What: new skill folder `03-raw-asset/rel-timeline/` with
  creator/, result/, review-qc/, beside rel-thumbnail.
- Why: the v1 rail full of still cards gets its own home for
  the planned teardown/rebuild, separate from Rel Thumbnail.
