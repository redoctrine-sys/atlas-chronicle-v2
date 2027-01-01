# Changelog — typography

## [4.11.5] - 2027-01-01

- Who: Claude Sonnet 5.6; diperintah user 2027-01-01.
- What: hapus skrip sekali pakai yang tidak dipanggil kode mana pun.
- Why: user: "Hapus aja gapapa kalau tidak dipakai".

## [4.11.4] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: Audit D5: folder sementara sistem; font yang tidak ada disebut namanya.

## [4.11.3] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F13 README menunjuk rumah aturan; F17 pengecualian chip tahun di checklist.
- Why: deep review.

## [4.11.2] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: Pemeriksa subtitle 28 px sesuai aturan (dulu 24).
- Why: audit kode 2026-12-31.

## [4.11.1] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: tabel satu rumah permukaan->font; ukuran subtitle_plakat.py ditandai superseded.
- Why: mencegah aturan font/subtitle basi dipakai.
- Tests: typography run_fixtures.

## [4.11.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment". Tanpa push.
- What: legend plakat+isi+contact sheet keluar ke environment; MANIFEST 26 -> 23; rules §1/§2/T-10 + CATALOG font legend Alegreya Bold 19/Medium 18 + lebar 272 px superseded -> Cormorant SC + Italianno terkunci 2026-12-26 ukuran px [TEST]; gate FAIL aset legend di typography + tes negatif; typography tetap rumah file font.
- Why: legend furniture peta, rumahnya environment bersama kompas.

## [4.10.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:13 WIB persis: "Kunci ini. Perbaiki reponya juga jika ada". Tanpa commit/push, paket siap push menunggu perintah Skipper.
- What: catatan kunci model prolog 15:13; subtitle 28 px terkunci.
- Why: kunci model prolog bukti sha 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd (checklist 28/28, gate 08 nol); propagasi + recheck 3x acuan terkunci.
- Tests: gate/tes terkait + recheck tertulis di laporan paket; aset UJI/TEST tidak ikut terkunci.

## [4.10.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 13:27 WIB persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit". Tanpa commit/push.
- What: subtitle burn-in ep2+ 24 -> 28 px (ASS 35 -> 41).
- Why: vonis mata Skipper atas bukti 4956d023.
- Tests: tes terkait dan gate; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [4.9.5] - 2026-12-28

- Who: Claude Sonnet, tugas perbaikan cacat visual prolog. Tanpa commit/push.
- What: Catatan konflik font subtitle dicabut; ekuivalen libass 24 px = 35.
- Why: review ulang bukti 3a49451c vs klip 30s.
- Tests: test_cacat_visual_20261228 + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [4.9.4] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:31 "Perbaiki mengikuti daftar Sonnet urut nomor 1". Push ditahan, tanpa commit/push.
- What: chip tanggal 10 Feb 1258 + kartu subtitle krem besar dicatat; font subtitle Alegreya 24 terkunci berkonflik visual kartu 30s, menunggu vonis mata Skipper.
- Why: Sonnet membuktikan bukti paket 1 masih beda klip 30s pada nama-pin, sungai, gelombang, label wilayah, wash, artefak, pin, subtitle/chip, world furniture.
- Tests: lihat asal-aset bukti UJI Sonnet 1-9 (gate/tes/render/contact sheet per waktu).

## [4.9.3] - 2026-12-28

- Who: Kowalski Lane C, paket lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: typography-rules/checklist: subtitle dibakar di 07-assembly (subtitle_dibakar_di), segmen 05 bersih kecuali mode_uji; font/plakat tetap.
- Why: lima vonis sebelumnya tertunda/netral kini terkunci; propagasi ke rules/gate/checklist wilayah lane C.
## [4.9.2] - 2026-12-28

- Who: Kowalski, perintah Skipper 2026-12-28 06:23 WIB "Unduh font chip dari LFS, render ulang buktinya". Tanpa commit/push/hapus; lima vonis tertunda tidak dikunci.
- What: AlegreyaSans-Bold dikembalikan dari objek LFS history (oid sha256 a3055a18…, 266.856 byte, sha256 file = oid, TrueType "Alegreya Sans Bold") ke result/font/alegreya-sans/ beserta LICENSE-Alegreya.txt OFL 1.1; catatan BELUM ADA di typography-rules diperbarui. Regular/Medium tidak dikembalikan.
- Why: chip tahun §1O gagal render karena font hanya pointer LFS di history.
## [4.9.1] - 2026-12-28

- Who: Kowalski Lane C, paket perbaikan tanpa-vonis review Opus repo keseluruhan, persetujuan Skipper 2026-12-28 05:49 WIB. Tanpa commit/push/hapus/unduh; lima vonis tertunda tidak dikunci.
- What: label sungai/laut menunjuk environment §1H (biru lama superseded); pengecualian AlegreyaSans-Bold khusus chip tahun §1O, file font BELUM ADA di repo dicatat jujur. CATALOG diberi judul riwayat v1, bukan status aset.
- Why: teks basi bertentangan aturan kanonik (review Opus P2/P1-2 teks).
## [4.9.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai permukaan/font: Cormorant SC+Italianno permukaan Opus, checker menerima font terkunci + fixture, OFL Alegreya lengkap wajib sebelum distribusi.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [4.8.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Skipper approved
  2026-12-26 21:48 WIB.
- What: draw_city_pin (besar gold ring/sedang/kecil) in
  label_hierarki.py replaces castle-disc drawing;
  draw_kastil_lingkaran_merah delegates to the pin.
- Why: castle disc superseded by round city pin [LOCKED
  2026-12-26]; renderers still drew it.

## [4.7.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:18 WIB
  ("Oke bersihkan. Yang belum masuk repo di push").
- What: no file deleted. The 6 remaining entries previously labelled UNSELECTED (Alegreya VF T-01, Alegreya Italic VF T-02, AlegreyaSC-Bold T-03, Alegreya static T-04, Alegreya licence, acanthus divider T-18) are still referenced by active locked rules (typography-rules §1/§2: subtitle/legend/inset/act title/labels), so they are kept and their MANIFEST status corrected to [LOCKED — active §1/§2].
- Why: deleting them would break locked furniture/label rules; the UNSELECTED label was stale.

## [4.7.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:17 WIB
  ("Kunci ini").
- What: clean plaque/legend/inset form locked as-is — empty
  title plaque, empty legend plaque, inset filled with its
  map, no added typography/text on the surfaces. Proof sheet
  added to result/contact-sheet/ and MANIFEST.json; rule
  recorded in creator/typography-rules.md. Locked layers
  themselves unchanged from the 17:06 WIB Opus frame lock.
- Why: Skipper confirmed the clean surfaces for locking.

## [4.6.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:14 WIB
  ("Bersihkan dari typography").
- What: deleted the 9 [UNSELECTED calon] 2026-12-25 candidate
  images (label/legend/subtitle plaques, date chip, title card,
  act title, divider, contact sheet) and the superseded
  Alegreya Sans set (3 fonts + licence) from result/ and
  MANIFEST.json. Kept: locked Opus generative frame layers
  (plaque/legend/inset/label) + Cormorant SC + Italianno, and
  other locked material (Alegreya §1, acanthus divider,
  Rel Thumbnail font specimen).
- Why: typography folder cleaned to locked material only;
  deleted files remain in git history (a0413af).

## [4.5.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:10 WIB
  ("Pakai italiano dibanding pinyon").
- What: Italianno Regular (SIL OFL 1.1, Google Fonts GitHub,
  URL in MANIFEST.json) replaces Pinyon Script for small city
  labels; Pinyon Script font + OFL removed from result/font/.
  Rules/README/SKILL/manifest updated; comparison sheet
  your_files/20261226-font-italianno-vs-pinyon.png.
- Why: Skipper chose Italianno over Pinyon Script.

## [4.4.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:06 WIB
  ("Oke pakai itu. Masukkan ke aset typography").
- What: Opus generative frame layered typography model locked
  in creator/typography-rules.md; 8 alpha layers (empty title/
  legend/subtitle plaques, title text, city label, legend
  content, inset border-only, inset content) + proof composite
  + original frame in result/, maker scripts in creator/scripts/
  (rerun byte-identical). Cormorant SC (5 weights) + Pinyon
  Script bundled in result/font/ with full SIL OFL 1.1 texts,
  downloaded from Google Fonts GitHub (URLs in MANIFEST.json).
  T8 code-drawn plaque shape marked superseded for these
  surfaces, not deleted.
- Why: plaque/legend/inset/label surfaces use the original Opus
  generative frame as layers (empty plaque below, text above),
  with Cormorant SC + Pinyon Script replacing the generative
  lettering; inset geography in the frame is generator
  invention, not data.

## [4.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:51 WIB
  ("Hapus aja deh ini texture frames").
- What: Locked plaque surfaces T7/T8/T9 moved here unchanged from textures-frames.
- Why: textures-frames overlapped rel-thumbnail/rel-timeline/
  environment; locked material keeps one canonical home,
  11 schematic [UNSELECTED] candidates deleted with the folder.

## [4.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:46 WIB
  ("Oke. Kunci deh untuk furniture").
- What: Legend/inset/label behaviour per zoom pointed to environment §1A [LOCKED Skipper 2026-12-26]; type sizes stay here, numeric bands/multipliers stay [TEST].
- Why: one rule, one home — environment §1A is canonical,
  neighbouring folders point there instead of restating.

## [4.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 07:45 WIB
  ("Oke deh kunci font ini. Fontnya saja").
- What: Rel Thumbnail generative old-style gradient title font
  locked as style reference (font only) in
  creator/typography-rules.md; specimen crop in result/title/,
  MANIFEST entry added.
- Why: font layer of Rel Thumbnail is generative gradient
  old-style lettering (Skipper 2026-12-26); composition and
  placement remain open verdicts.

## [4.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 10 file(s) regrouped by type: loose divider grouped into `divider/`; `fonts/mapstyle/`+`fonts/peta/` regrouped by family into `font/alegreya/` and `font/alegreya-sans/`.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [3.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:35 WIB ("rename menjadi jenisnya. Ga ada folder calon xxx").
- What: 9 file(s) renamed out of `calon-20261225/`
  into type folder(s) `result/contact-sheet/`, `result/date-chip/`, `result/divider/`, `result/plaque/`, `result/title/`;
  `calon` also removed from file names (status stays in
  MANIFEST.json, `old_name` keeps the previous path).
- Why: folders are named by asset type, never `calon-xxx`.
  Major bump: asset paths changed (incompatible).

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: 20 migrated asset file(s) moved `assets/` -> `result/` (subfolders and file names unchanged, MANIFEST.json now in `result/`); `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/`. This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 2 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): label_hierarki.py, subtitle_plakat.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.1.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 21:41 WIB.
- What: 8 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.0.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 8 migrated asset file(s) under `assets/` to
  `YYYYMMDD-<episode>-<skill>-<type>-<short-name>`; manifest entries
  record `old_name`, sha256 unchanged, LFS objects not re-uploaded.
  Python module files, `LICENSE-*` and `MANIFEST.json` keep their
  standard names (renaming them would break imports/licence/index).
- Why: Migrated v1 assets still carried v1 names; Skipper ordered
  all assets renamed to the naming rule.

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
