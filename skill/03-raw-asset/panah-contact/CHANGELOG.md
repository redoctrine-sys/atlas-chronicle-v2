# Changelog — panah-contact

## [2.4.2] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F06 hapus 'troop blok di renderer' dari daftar belum dibangun.
- Why: deep review.

## [2.4.1] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: Berkas penunjuk LFS = FAIL, bukan lulus tanpa diukur.
- Why: audit kode 2026-12-31.

## [2.4.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:17 WIB: "Aku ingin pada map micro dan map war diperdalam animasi codenya. Tapi yang tidak rentan eror" dan 16:18 WIB "Boleh lakukan dan tambahkan". [UJI], belum dikunci.
- What: Pedang silang bisa satu beat dengan pasukan yang bergerak lewat `gerak_peta.bentrok`. Daftar kata dan bentuk tanda tidak berubah.
- Why: B4-09b ("won") dan B4-11b ("attacked") punya pasukan yang bergerak; dulu renderer menolaknya.
- Tests: motion/tests/test_gerak_peta.py, test_contact_pakai.

## [2.3.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:45 WIB: "Boleh", atas pertanyaan kata "won" dan "attacked" memunculkan pedang silang.
- What: Dua kata masuk daftar kata kontak terkunci: "won" dan "attacked", hanya untuk pertempuran yang terjadi; kalimat yang membatalkan, mengandaikan, atau memenangkan takhta dan semacamnya ditolak.
- Why: Kalimat perang B4-09 dan B4-11 memakainya.
- Tests: test_contact_pakai (6 sah, 6 ditolak); naskah v2.11 dicek utuh: hanya B4-09, B4-11, dan B23-05, ketiganya pertempuran.

## [2.2.0] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag". Tanpa commit/push.
- What: contact_pakai.py + tes; rules bagian Penerapan renderer; kontak kontinu/Rel menjadi FAIL (menunggu vonis mata, ukuran [TEST], armada laut menunggu vonis).
- Why: aset terkunci belum punya jalur render yang menegakkan aturan pakainya.

## [2.1.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai contact shot, kontak zoom kontinu [TEST], status integrasi engine X merah dicatat, checker kenal pointer LFS, fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [2.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdicts 2026-12-26 20:00 WIB
  ("Contact pakai yang A"), 20:08 WIB ("Oke. Simpan dan kunci"),
  push approved 20:12 WIB.
- What: contact mark locked as option A — crossed vermilion
  swords in a sepia ring, generative alpha 543x543, general not
  by-story; supersedes the red circled-X form. The two [TEST]
  circled-X PNGs and renderer panah_contact.py deleted
  (recoverable from git history); panah_contact_check.py added;
  proof contact sheet (contact + locked compass) in result/.
- Why: Skipper verdicted the regenerated options; one locked
  form, superseded form cleaned so it cannot revert.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:47-17:51 WIB
  ("Yaudah. Terapkan saran mereka", "Kalau perlu generatif
  gapapa", font Cormorant+Italianno utama Alegreya opsi tambahan,
  "Lanjutkan keduanya juga"), applying the Opus+Gemini
  data-sheet/raw-asset review. Form [TEST pending Skipper]
  unless a lock is named.
- What: alpha proof form via creator/scripts/
  panah_contact.py (panah-contact + x-lingkaran PNGs); locked
  mark rule unchanged, form [TEST].
- Why: one rule one home; gaps closed with proof renders, missing
  sourced material recorded BELUM ADA instead of invented.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: deleted the 1 [UNSELECTED] schematic contact candidate from result/ + MANIFEST. The locked red circled-X contact mark rule is unchanged (code-drawn, no image asset kept). Deleted file remains in git history (49aa713).
- Why: folder cleaned to locked material only.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: panah-contact became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/panah-contact-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
