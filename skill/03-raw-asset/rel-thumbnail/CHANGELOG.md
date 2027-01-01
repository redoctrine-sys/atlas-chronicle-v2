# Changelog — rel-thumbnail

## [1.4.2] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: rapikan temuan check_ownership (satu rumah per aturan, folder result/). Isi aturan tidak berubah.
- Why: permintaan user.

## [1.4.1] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: script multiply `creator/scripts/gabung_cover.py` (tanpa `--timpa` tidak menimpa); cover terkunci tidak dibuat ulang.
- Why: aturan mewajibkan script, belum ada di repo; disetujui pemilik 2027-01-01.
- Tests: review-qc/tests/test_gabung_cover.py.

## [1.4.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: aturan thumbnail tidak membuka blok + tolakan gate 04.
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

## [1.3.1] - 2026-12-28

- Who: Kowalski lane REL, cacat Skipper bukti prolog mulai langsung world. Tanpa commit/push.
- What: rel-thumbnail-rules mencatat jalur render prolog kini ada: gabungan terkunci fase pertama urutan prolog (plan 04 rel_prolog.thumbnail_ref -> adapter plan_ke_beat -> segmen bersih render_frame_peta, burn-in 07), dengan batas jujur render ulang gabungan dari layer tetap BELUM TERBUKTI (bukan script komposit).
- Why: permukaan thumbnail terkunci sebelumnya tidak punya jalur render produksi yang tercatat; bukti prolog melewatkannya.

## [1.3.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai thumbnail saja, script komposit belum ada dicatat NOT MEASURED, fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:51 WIB
  ("Hapus aja deh ini texture frames").
- What: T2a plain parchment and T2b wash map are canonical here now; copies already hash-identical.
- Why: textures-frames overlapped rel-thumbnail/rel-timeline/
  environment; locked material keeps one canonical home,
  11 schematic [UNSELECTED] candidates deleted with the folder.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 10:58-10:59 WIB
  ("yang ini kok cuma 1 folder? padahal ada font, background
  dan wash map?" / "iya, nanti kelompokkan, lalu tambah 1
  folder yaitu gabungan").
- What: audit found result/ held only cover/; the locked layers
  lived in textures-frames (background T2a, wash T2b) and
  typography (font), with identical copies in rel-timeline.
  result/ is now grouped specific: background/, wash/, font/
  hold working copies of the locked layers (identical sha256,
  manifest points at the canonical originals), gabungan/ holds
  the multiplied composite cover (moved from cover/, renamed
  ...-gabungan-cover-terkunci.png). Rules/README/SKILL/checklist
  updated to point at the grouped layers.
- Why: font, background, wash map and their composite each have
  a named home inside rel-thumbnail, like rel-timeline.

## [1.0.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 09:34 WIB
  ("Untuk script atau code. Masukkan ke folder creator.
  Sedangkan untuk hasil jpg atau image masukkan ke result").
- What: folder rule recorded in README; audited — all code in
  `creator/scripts/`, all jpg/image results in `result/`,
  nothing had to move.
- Why: one kind of material, one home.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 08:06 WIB
  ("Jadi kamu buat folder lagi. Namanya rel thumbnail").
- What: new skill folder `03-raw-asset/rel-thumbnail/` with
  creator/, result/, review-qc/; Rel Thumbnail rules moved here
  from thumbnail §3 (one rule, one home; locked Baghdad cover moved to result/cover/; the old
  thumbnail folder and its pointer were deleted later the
  same day on Skipper's order.
- Why: Rel Thumbnail is its own surface with locked layers and
  composition, separate from the floral-border thumbnail system
  and from the Rel Fullscreen transition rail.
