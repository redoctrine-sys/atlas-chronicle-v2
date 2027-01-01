# Changelog — shield


## [1.8.4] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: Audit D5: peringatan bila font label sheet tidak ada.

## [1.8.3] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: pihak baru cukup satu entri JSON; cek_pihak.py melaporkan yang belum lengkap.
- Why: audit kode kelompok C dan rancangan QC.

## [1.8.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Recurring defects: tanda kontak pedang silang.
- Why: aturan basi atau saling bertentangan.

## [1.9.0] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "lainnya kunci", sesudah lembar 7 lambang dikirim.
- What: lambang Venice, Genoa, Norway, Lithuania, Golden Horde, Ilkhanate, Ayyubid dikunci. Gambar dan nama berkas tidak berubah; PIHAK_UJI kosong.

## [1.8.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: Tujuh lambang UJI membawa `catatan_kerja`. Gambarnya tidak berubah.
- Why: Catatan wajib untuk aset baru.
- Tests: tujuh lambang dibuat ulang, sha256 sama.

## [1.8.0] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 12:29 WIB ("boleh betulkan, kamu review juga kalau ada yang lain perlu dan bisa ditambahkan") dan 12:31 WIB ("Tambahkan ketiganya").
- What: token perisai Ayyubid (UJI, belum dilihat Skipper).
- Why: Suriah 1258 dikuasai Ayyubiyah sampai 1260
- Tests: test_prolog_versi_2 4/4; gate 04 atas plan versi 2: 0 FAIL, sisanya HELD aset UJI

## [1.7.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Enam pihak baru di PARTIES (Venice, Genoa, Norway, Lithuania, Golden Horde, Ilkhanate) + token + MANIFEST, status UJI lewat PIHAK_UJI; opsi --hanya.
- Why: R-31, bentuk shield disetujui Skipper 2026-12-29 10:51 WIB.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [1.6.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: shield_pakai.py leader war/micro + tinggi_frac [TEST] + jalur render.
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: validasi_coa_party menolak sumber_coa "flag" untuk pihak di luar PARTIES. Token aset tidak diubah.
- Why: daftar izin flag.

## [1.5.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:42 WIB persis: "Perbaiki" (lane C kategori 6 flag). Tanpa push.
- What: 18 file rename icons-tokens -> 20261226-baghdad-shield-<party>-flag-coa-alpha.png (old_name MANIFEST); source MANIFEST ../coa/result|../flag/result + --alpha-dir result; generator shield_flag_coa nama/source dibetulkan; shield_check FAIL nama/path lama.
- Why: kategori icons-tokens terhapus 2026-12-26, path lama eu4/result/eu4 + ck3/result/ck3 menyesatkan.



- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: B4/C1 validasi_coa_party+sumber_coa_party+coa_id_sah di shield_flag_coa (satu rumah PARTIES); P2 anchor_icon+capital_icon mati dihapus shield_castle_banner.
- Why: coa_id cukup tidak kosong dan sumber_coa kategori apa pun lolos; jangkar/bintang emas sudah dihapus Skipper 17:19-17:20, fungsi mati jangan dihidupkan.
## [1.4.2] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:26 WIB persis: "Betulkan". Tanpa push.
- What: komentar path lama shield_flag_coa.py coa/result/ck3 + flag/result/eu4 dibetulkan coa/result/ + flag/result/.
- Why: file sekarang langsung di result/, komentar lama menyesatkan.

## [1.4.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Guard shield.py: render code ck3eu4 superseded ditolak tanpa menulis output, PARTIES verified-charge record tetap importable; guard fixture.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.


## [1.4.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai token komponen, bentrok shield-kota/plain-shield [TEST pending Skipper], teks deleted kontradiktif diperbaiki, checker banner, katalog v1 ditandai riwayat.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.3.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Skipper approved
  2026-12-26 21:48 WIB.
- What: city_pin_icon (besar gold ring/sedang/kecil) in
  shield_castle_banner.py; castle_icon name delegates to the pin,
  draws no castle. Licence gate: locked Paradox flag/CoA art
  passes only with both recorded credits (fan source + Paradox
  mention, asset_manifest conditional route); fixture 18/18 real
  manifest now passes, uncredited Paradox probes FAIL.
- Why: castle disc superseded; shield fixture failed 18/18
  "licence not in allowlist" despite the locked credit rule.

## [1.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: deleted 39 files from result/ + MANIFEST: 18 letter-emblem schematic shields and 18 code CK3/EU4 shields [SUPERSEDED 2026-12-26], plus 3 [UNSELECTED] shield JSON data files. Kept: the 18 locked flag/CoA alpha shields only. Deleted files remain in git history (49aa713).
- Why: folder cleaned to locked material only.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:46 WIB
  ("Oke. Kunci deh untuk furniture").
- What: Shield dynamic damped scale per zoom pointed to environment §1A [LOCKED Skipper 2026-12-26]; numeric bands stay [TEST].
- Why: one rule, one home — environment §1A is canonical,
  neighbouring folders point there instead of restating.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: shield became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/shield-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
