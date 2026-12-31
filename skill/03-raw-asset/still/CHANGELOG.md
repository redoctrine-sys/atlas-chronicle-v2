# Changelog — still


## [4.11.3] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F05 status jalur render; F12 side profile; F13 README.
- Why: deep review.

## [4.11.2] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: Pemeriksa menerima label_ai{teks} sesuai aturan.
- Why: audit kode 2026-12-31.

## [4.11.1] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Profil samping boleh di checklist; still layar penuh sudah bergerak.
- Why: aturan basi atau saling bertentangan.

## [4.11.0] - 2026-12-31

- Who: Claude Sonnet 5.6; keputusan user 2026-12-31.
- What: `creator/scripts/still_prompt.py` menyusun permintaan gambar dari aturan dan menolak prompt tanpa kalimat wajib ST-04, daerah+tahun, daftar tanpa-teks ST-19, atau yang memaksa semua orang dari belakang. Profil samping tetap boleh (ST-13, tidak berubah).
- Why: perspektif still sering aneh karena prompt selalu "from behind".
- Tests: review-qc/tests/test_still_prompt.py.
- Juga: 25 kartu tokoh tanpa halo dipasang (`-tanpa-halo-UJI.png`) di samping yang lama; berkas lama disimpan, statusnya ditandai digantikan.

## 2026-12-30 satu still sekali per blok

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "still yang sama dan ber transisi berkali kali. Aku ga suka itu".
- What: aturan baru di §2 still-rules; gate menolak still berulang.

## [4.10.0] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30 "B".
- What: tokoh bernama boleh terlihat menyamping (frontal/tiga perempat tetap dilarang). Berkas: still-rules §2 ST-13, CATALOG ST-13, recurring-defects.
- Why: still B6-04 gagal: raja membelakangi, tidak berhadapan dengan pemberi mahkota.

## [4.9.0] - 2026-12-29

- Who: Claude (sesi cloud, blok 4), Skipper 2026-12-29: 17:07 WIB "terlalu banyak hening di openingnya"; 17:13 WIB "ini gak lebih baik menggunakannya pada map world zoomed?"; 17:25 WIB "oke boleh, kunci" (baris 1 sampai 3 blok 4); 17:52 WIB "Kunci banner"; masuk main atas 18:48 WIB "Setuju semua".
- What: `perbesar` menerima `pusat`, titik tujuan kamera; bawaan tengah, hasil lama tidak berubah [UJI].
- Why: kamera bisa mendekat ke sasaran yang disebut narator.
- Tests: tes lengkap repo.

## [4.8.0] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: gambar_ai mengenal 'Generated imagery'; pelat_layar: tulisan AI yang diam di layar; aturan berlaku untuk denah, peta war, kartu tokoh
- Why: denah Baghdad tampil tanpa tulisan AI
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka

## [4.7.0] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: pelat AI generated dipasang renderer (cap_label), perbesar() 4% linear; aturan ditulis
- Why: gambar pembuka tanpa tulisan AI; still diam total
- Tests: review-qc/tests/run_fixtures.py PASS

## [4.6.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: still_pakai.py: tulisan AI generated di dalam gambar diperiksa (ada, utuh di layar, tidak terlalu kecil); label_ai di MANIFEST.
- Why: Skipper 2026-12-29 11:44 WIB ("Itu wajib").
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [4.5.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 persis: "Aku mau tidur habis ini. Nanti jika ada masukan opus. Kamu terapkan. Dan minta review sekali hasilnya ke sonnet lalu push". Masukan Opus analisa shotplan-vs-rawasset 2026-12-28; hanya rekomendasi tanpa vonis mata yang diterapkan, sisanya tertunda tercatat.
- What: padanan-kode-still-v29.md: pemetaan isi kalimat, RAGU ditandai, file tidak diganti nama.
- Why: kode sama v1.1/v2.9 isinya beda; still lama tidak masuk hanya karena kode.
- Tests: dokumen saja.

## [4.5.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: still fullscreen dirender jalur sah (still_pakai.py); sisa mode dicatat BELUM ADA.
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

## [4.4.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Fixture slot materi-episode: 178 entri test/locked + materi/bukti episode tidak lagi UNSELECTED/HELD (classifier asset_manifest.py); still 204 = 177 test + 1 locked + 26 episode-material.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [4.4.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: Aturan api lama dibersihkan (review Opus 2026-12-27 P1-10): still-rules.md kapan-pakai tidak lagi mengarahkan kota terbakar ke pin-api; api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27].
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [4.3.0] - 2026-12-26

- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai still/pop-up, ST-31 tata letak Rel ikut collage v7, kredit ganda Paradox untuk lambang still, status 204 entri bukan pustaka terkunci.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.

## [4.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's decision 2026-12-26 12:49 WIB
  ("still, ini gausah kan nanti generate per eps beda. yang
  penting aturan dan qcnya udah ada?").
- What: recorded that stills are generated per episode and
  the still asset set is not locked as a reusable set; what
  carries over is the rule set (ST-01–ST-64) and the G-STILL
  QC gate. Stored episode stills stay as episode material.
  No asset locked, moved, or deleted by this entry.
- Why: each episode differs; rules + QC are the durable part.

## [4.1.0] - 2026-12-26

- Who: Kowalski (subagent lane), on Skipper's correction
  2026-12-26 07:12 WIB ("Dulu kan ada skill still kan yaitu terkait
  style dan aturan aturan tertentu").
- What: pulled the ex-`nano-banana-artwork` style/still rules
  (absorbed into v1 story-and-shots 2026-12-21: period check,
  generate still/artwork, panel image route) into
  `creator/still-rules.md` §6 as ST-57–ST-64 — only gaps not
  already in ST-01–ST-56: mandatory episode period profile,
  heraldry, period-end boundary, AI tells, crop/inpaint + QC
  ledger fields, dimensions/no-2:3/`RES` floor, no real-photo
  identity anchor, usage-log completeness. Checklist rows 4/7/8
  and recurring-defects point at the new rules; no rule body
  duplicated. Candidate still assets untouched, nothing locked.
- Why: still needs rules, not locked candidate assets; the style
  skill Skipper named had only partly reached v2 still. Minor
  bump: compatible rules added, nothing incompatible.

## [4.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 178 file(s) regrouped by type: `episode-1258/` dissolved into type folders `pop-up/`, `rel-still/`, `scene-still/` (was `still-v27/`), `manifest/`.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [3.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:35 WIB ("rename menjadi jenisnya. Ga ada folder calon xxx").
- What: 26 file(s) renamed out of `calon-20261225/`
  into type folder(s) `result/blok/`, `result/contact-sheet/`;
  `calon` also removed from file names (status stays in
  MANIFEST.json, `old_name` keeps the previous path).
- Why: folders are named by asset type, never `calon-xxx`.
  Major bump: asset paths changed (incompatible).

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: 205 migrated asset file(s) moved `assets/` -> `result/` (subfolders and file names unchanged, MANIFEST.json now in `result/`); `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/`. This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [1.1.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 21:41 WIB.
- What: 25 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.0.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 178 migrated asset file(s) under `assets/` to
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
