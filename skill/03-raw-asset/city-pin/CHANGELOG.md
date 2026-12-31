# Changelog — city-pin (formerly castle)


## [1.6.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Jumlah kota: daftar terkunci (116), bukan 87.
- Why: aturan basi atau saling bertentangan.

## [1.6.1] - 2026-12-28

- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: P1 satu ukuran pin aktif SONNET_PIN_TINGGI 58/30/28/22, angka sheet superseded di rules.
- Why: pin home menyatakan ukuran aktif tunggal, bukan dua tangga.
## [1.6.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:19 WIB persis: "Denah castle, jangkar dan bintang emas ini kan emang udah dihapus. City pin ini bukannta sudah dipakai ya?"; 17:20 WIB persis: "Oke hapus. Hapus juga raw asset fire pin ini". Tanpa push, paket siap push menunggu perintah Skipper.
- What: aturan basi denah castle micro/jangkar pelabuhan/bintang emas ibu kota dihapus dari rules/README/SKILL/checklist, superseded tercatat; contact sheet berapi dihapus dari result/ + entri MANIFEST-nya; tes negatif frasa aturan lama + sheet tidak ada.
- Why: ketiganya sudah dihapus Skipper, sisa aturan basi menyesatkan agent berikutnya; penanda kota hanya pin bulat terkunci yang sudah dipakai prolog.
- Tests: fixture city-pin/pin-api + test_plan_ke_beat + recheck 3x di laporan paket.

## [1.5.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:13 WIB persis: "Kunci ini. Perbaiki reponya juga jika ada". Tanpa commit/push, paket siap push menunggu perintah Skipper.
- What: catatan kunci model prolog 15:13; Aleppo/Jerusalem sekunder apa adanya.
- Why: kunci model prolog bukti sha 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd (checklist 28/28, gate 08 nol); propagasi + recheck 3x acuan terkunci.
- Tests: gate/tes terkait + recheck tertulis di laporan paket; aset UJI/TEST tidak ikut terkunci.

## [1.5.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 13:27 WIB persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit". Tanpa commit/push.
- What: aturan highlighter nama kota besar (rujukan canonical environment); aset pin tidak berubah.
- Why: vonis mata Skipper atas bukti 4956d023.
- Tests: tes terkait dan gate; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.4.2] - 2026-12-28

- Who: Claude Sonnet, tugas perbaikan cacat visual prolog. Tanpa commit/push.
- What: Hierarki pin menunjuk rumah canonical environment.
- Why: review ulang bukti 3a49451c vs klip 30s.
- Tests: test_cacat_visual_20261228 + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.4.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:31 "Perbaiki mengikuti daftar Sonnet urut nomor 1". Push ditahan, tanpa commit/push.
- What: hierarki Sonnet 7 memakai tier terkunci: Baghdad besar 58px, penting sedang merah 30px, sekunder kecil cokelat 22px; target world merah-putih code tidak dikarang karena marker code dilarang.
- Why: Sonnet membuktikan bukti paket 1 masih beda klip 30s pada nama-pin, sungai, gelombang, label wilayah, wash, artefak, pin, subtitle/chip, world furniture.
- Tests: lihat asal-aset bukti UJI Sonnet 1-9 (gate/tes/render/contact sheet per waktu).


## [1.4.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: Aturan api lama dibersihkan (review Opus 2026-12-27 P1-10): creator/city-pin-rules.md, README.md, review-checklist.md — tidak ada api/flame di atas pin; api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27].
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.3.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai pin vs denah, kriteria tingkat [TEST], aturan satu titik dipindah dari pin-api, fixture manifest baru.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [1.2.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Skipper approved
  2026-12-26 21:48 WIB.
- What: code-drawn pin wired into the four legacy renderers
  (region_v17/tactical_v17/war_v18/build_war16) and shared symbol/
  label modules; rules record code locations. No asset change.
- Why: pin was locked in text/assets but castle disc still drew.

## [1.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: folder renamed castle/ -> city-pin/ on Skipper's order 2026-12-26 17:19 WIB ("ganti nama castle jadi city pin"); rules file castle-rules.md -> city-pin-rules.md. Deleted the 1 [UNSELECTED] old castle denah candidate. Added the round generative city pin alpha set (besar gold ring / sedang / kecil, 480x480) + proof contact sheet, [LOCKED Skipper 2026-12-26]: simple round pin hierarchy, not a castle shape; the locked pin-api fire (opacity 70%) sits over it for a burning city. Ownership checker, root/raw-asset READMEs updated; old name castle remains only in history/changelog.
- Why: the place mark is a round city pin, not a castle; folder name follows the asset.

## [1.0.0] - 2026-12-26

- Who: Kowalski, on Skipper's final order 2026-12-26 10:56
  WIB ("atau malah dihapus aja icon token, langsung
  spesifik, flag, troop dll"), replacing the grouping under
  icons-tokens ordered 10:55 WIB.
- What: castle became its own specific folder directly in
  `03-raw-asset/` when the icons-tokens container was
  deleted; creator/result/review-qc/SKILL/README/VERSION/
  CHANGELOG completed, code in `creator/scripts/`, images
  in `result/`, MANIFEST per folder. Locked rules for this
  asset kind carried over unchanged into
  `creator/castle-rules.md` (see there for lock dates and
  Skipper's words); no asset content changed by the move.
- Why: specific asset folders, no container, per Skipper.
- Status: as recorded in the rules file; candidate assets
  stay [UNSELECTED] unless a lock there says otherwise.
