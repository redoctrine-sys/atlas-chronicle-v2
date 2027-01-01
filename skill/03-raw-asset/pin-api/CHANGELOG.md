# Changelog — pin-api

## [1.6.3] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: rapikan temuan check_ownership (satu rumah per aturan, folder result/). Isi aturan tidak berubah.
- Why: permintaan user.

## [1.6.2] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F11 SKILL/README: tombstone tanpa frame, MANIFEST, atau skrip.
- Why: deep review.

## [1.6.1] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus review-qc/tests/run_fixtures.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [1.6.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:19 WIB persis: "Denah castle, jangkar dan bintang emas ini kan emang udah dihapus. City pin ini bukannta sudah dipakai ya?"; 17:20 WIB persis: "Oke hapus. Hapus juga raw asset fire pin ini". Tanpa push, paket siap push menunggu perintah Skipper.
- What: raw asset fire pin 6 frame dihapus dari result/, MANIFEST.json ikut dihapus; README/rules/SKILL/checklist jadi tombstone superseded tanpa frame; tes negatif frame + MANIFEST tidak ada.
- Why: api nol termasuk Baghdad terkunci 2026-12-27; raw-nya dihapus atas vonis Skipper supaya tidak terpakai lagi.
- Tests: fixture city-pin/pin-api + test_plan_ke_beat + recheck 3x di laporan paket.

## [1.5.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: result/MANIFEST.json enam frame status [LOCKED] -> [SUPERSEDED Skipper 2026-12-27] (review Opus P1-10) supaya classify_status membacanya superseded, bukan sah; teks kunci lama dipertahankan sesudahnya untuk history. File tidak dihapus.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.4.0] - 2026-12-27

- Who: Kowalski (lane aturan+checker), atas aturan prolog
  Skipper 2026-12-27. Tidak ada file dihapus.
- What: folder ditandai [SUPERSEDED] di README.md dan
  creator/pin-api-rules.md — api dihapus semua termasuk
  Baghdad, menggantikan kunci api generatif 2026-12-26
  (1.1.0). Rumah kanonik aturan penghapusan:
  04-shot-plan/story-and-shots creator/shot-rules.md seksi
  Prolog. Frame result/ tetap disimpan untuk
  history/revert, bukan material produksi.
- Why: api membingungkan sebagai penanda kota terbakar/era;
  kunci lama tidak boleh menghidupkannya kembali diam-diam.

## [1.3.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai api kota terbakar, pin sedang/kecil [TEST], status integrasi engine api lama dicatat, fixture manifest baru.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: deleted the 1 [SUPERSEDED] schematic standalone fire-pin candidate from result/ + MANIFEST. Kept: the 6 locked generative stop-motion fire frames at 70% opacity only. Deleted file remains in git history (49aa713).
- Why: folder cleaned to locked material only.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 15:32 WIB
  ("kunci apinya").
- What: locked the generative stop-motion fire — 6 alpha
  PNG frames (480x480) at 70% opacity (alpha max 178,
  lowered 100% -> 85% -> 70% on Skipper's orders) in
  `result/20261226-umum-pin-api-api-generatif-stop-motion-alpha-opacity70-frame-1.png`
  .. `-frame-6.png`, recorded in `result/MANIFEST.json`.
  Rules in `creator/pin-api-rules.md`: fire sits over the
  important-city pin of a burning city, never a standalone
  pin; paper-cut tongues changing frame to frame, no glow;
  wide lower edge spreading like burning parchment.
  Checklist updated to fail other opacities, standalone
  fire pins, and the old schematic candidate.
- Why: Skipper judged the fire model by eye (generative
  stop-motion, alpha background, opacity lowered twice)
  and locked it; the schematic standalone fire pin is
  [SUPERSEDED], kept for history.
- Status: fire model [LOCKED Skipper 2026-12-26]; prolog
  fire accumulation stays [TEST pending Skipper].

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: pin-api became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/pin-api-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
