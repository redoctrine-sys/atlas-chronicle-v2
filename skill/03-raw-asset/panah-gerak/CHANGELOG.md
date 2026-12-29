# Changelog — panah-gerak

## [1.3.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:17 WIB: "Aku ingin pada map micro dan map war diperdalam animasi codenya. Tapi yang tidak rentan eror" dan 16:18 WIB "Boleh lakukan dan tambahkan". "rode out": 17:34 WIB "video uji mu keduanya oke" [LOCKED].
- What: aturan panah yang mengikuti langkah pasukan; "rode out" jadi kata serang; usulan "closed on" (HELD). Gradasi dan bentuk terkunci tidak berubah.
- Why: jalur panah dan jalur pasukan sekarang satu.
- Tests: motion/tests/test_gerak_peta.py 22 kelompok (lulus dan gagal per gerakan); prolog versi 2 P-04 sama per piksel sebelum dan sesudah.

## [1.2.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: panah_pakai.py + aturan jalur produksi + lebar_frac [TEST].
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

## [1.1.1] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag". Tanpa commit/push.
- What: panah_gerak.py _tanda_kontak gagal jelas, X merah tidak digambar lagi; alpha panah tidak berubah.
- Why: X merah SUPERSEDED tidak boleh hidup lagi.

## [1.1.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai + trigger VO per tipe, tembakan bukan rute, maks 2 [TEST], mars netral belum ada, fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: panah-gerak became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/panah-gerak-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
