# Changelog — troop

## [1.7.0] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: blok bergerak (dari_lonlat, masuk), cincin wajib menutup, cek_subtitle
- Why: pasukan pengepung berdiri sejak awal dan tertutup subtitle
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka

## [1.6.1] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: test_ukuran_troop tidak lagi membaca block_engine.py dan war_v18.py yang dihapus; batas dan pemeriksanya tidak berubah
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [1.6.0] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 12:29 WIB ("boleh betulkan, kamu review juga kalau ada yang lain perlu dan bisa ditambahkan") dan 12:31 WIB ("Tambahkan ketiganya").
- What: blok mengepung: cek_kepung (cincin tertutup, bersumber), aturan 'Blok mengepung'; kalimat basi 'blok troop belum digambar' dibetulkan.
- Why: pengepungan Baghdad di P04
- Tests: test_prolog_versi_2 4/4; gate 04 atas plan versi 2: 0 FAIL, sisanya HELD aset UJI

## [1.5.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: gambar_blok: lima varian terkunci digambar di posisi plan dengan warna pihak; kurang_blok menyebut data yang kosong.
- Why: R-11.
- Tests: test_sisa_aset (tes_troop_dan_legend), fixture 04, troop, environment PASS

## [1.4.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: troop_pakai.py kata_pemicu blok; blok belum digambar dicatat jujur; ukuran tidak diubah.
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: aturan + gate ukuran troop vs kastil (war 2,0x, micro 0,8x), test_ukuran_troop. Ukuran terkunci tidak diubah.
- Why: vonis batas ukuran troop.

## [1.3.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai varian ikut VO, lambang leader dari shield + kredit ganda, vassal zoom jauh [TEST], fixture manifest baru.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: deleted 4 [UNSELECTED] files from result/ + MANIFEST: schematic maju/mundur/rout candidates and the old pasukan contact sheet. Kept: the 5 locked alpha troop tokens only. Deleted files remain in git history (49aa713).
- Why: folder cleaned to locked material only.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:46 WIB
  ("Oke. Kunci deh untuk furniture").
- What: Troop war/micro-only, never with banner/no morph, pointed to environment §1A [LOCKED Skipper 2026-12-26].
- Why: one rule, one home — environment §1A is canonical,
  neighbouring folders point there instead of restating.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: troop became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/troop-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
