# Changelog — script-forge

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).



## [4.7.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: naskah LOCKED dengan baris [UNVERIFIED] sekarang FAIL, bukan READ.
- Why: audit F4.

## [4.7.4] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: penutup banding mau-dapat jadi tidak wajib.
- Why: bentrok dengan aturan terkunci soal penutup seragam (TEST tidak mengalahkan LOCKED).

## [4.7.3] - 2027-01-01

- Who: Claude Sonnet 5.6; disetujui user 2027-01-01.
- What: bagian rasa tanya dan alasan pindah [TEST]; pendalaman di luar perang; lima butir bahasa dan orientasi dari panduan lama masuk lagi ke aturan naskah.
- Why: hilang saat aturan ditulis ulang; menjaga penonton tidak bingung.

## [4.7.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: Bukti analisa naskah empat kanal disimpan di reference; calon aturan dari panduan lama dicatat (belum berlaku).
- Why: pelajaran resep tidak bisa dilacak buktinya.

## [4.7.1] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Golden examples: batas baris 1-3 kalimat maks 40 kata.
- Why: aturan basi atau saling bertentangan.

## [4.7.0] - 2026-12-31

- Who: Claude Sonnet 5.6, perintah Skipper 2026-12-31 ("Perbaiki sekalian").
- What: satu baris VO kini 1–3 kalimat dan maksimal 40 kata (dulu 1–2 kalimat tanpa batas kata). Naskah Baghdad v3.0.0 diralat di 12 baris.
- Why: hitungan kalimat tidak membatasi panjang tarikan napas; baris membingungkan diperbaiki.
- Tests: `script_stage.py check` FAIL 0; fixture script-forge.

## [4.6.1] - 2026-12-30

- Who: Claude Sonnet 5.6, perintah kerja malam Skipper 2026-12-30.
- What: naskah terkunci Baghdad v3.0.0 (ditulis ulang penuh) dan catatan faktanya masuk result. v2.12.0 tetap disimpan.
- Why: Skipper meminta naskah dibuat ulang lalu dikunci; baris yang ragu diputuskan agen dan dicatat.
- Tests: `script_stage.py check` FAIL 0; seluruh tes repo.

## [4.6.0] - 2026-12-30

- Who: Claude Sonnet 5.6 dan Opus 5.6, Skipper 2026-12-30: "Boleh. Lakukan".
- What: [TEST] cara kerja naskah baru: jalan cerita per blok dengan alasan pindah (perintah `outline`), satu blok contoh dulu, suara kasar boleh sebelum kunci, `READY TO LOCK` dengan [UNVERIFIED] = FAIL, daftar nama sesuai zaman, batas tokoh per blok, rencana gambar. Ditambah "Resep menulis satu blok" dan satu contoh rantai utuh dari episode 1. Blok 6 episode 2 v3 yang disetujui ("Ini bagus") jadi contoh blok utuh; kartu fakta wajib disimpan di repo.
- Why: di episode 2 masalah urutan dan perpindahan baru ketahuan sesudah naskah dikunci, direkam, dan dirender.
- Tests: `tests/run_fixtures.py` ditambah 5 kasus.

## [4.5.0] - 2026-12-30

- Who: Claude Opus 5.6, Skipper 2026-12-30: "Ini strukturnya" (berkas koreksi Konstantinopel 2026-12-13).
- What: bagian [TEST] "Struktur bahasa Skipper" di script-rules menggantikan tafsiran agen; lima contoh sebelum/sesudah di golden-examples.
- Why: "struktur bahasaku" di adendum 4.4.0 masih menunggu contoh dari Skipper.
- Tests: `tests/run_fixtures.py`. Naskah terkunci tidak diubah.

## [4.4.1] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "Aku udah setuju dengan naskah".
- What: naskah terkunci Baghdad v2.12.0 masuk result (87 baris diubah, 13 baris baru). v2.11.0 tetap disimpan.
- Why: urutan waktu per blok, struktur kalimat, nama sesuai zaman, rekap babak.
- Tests: `script_stage.py check` FAIL 0; 9 baris masih [UNVERIFIED].

## [4.4.0] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "boleh ubah baris, nanti catat sebagai adendum aturan di script forge", "Bukan kata sambung. Urutan", "Minta script forge juga diupdate", "Padahal jerman belum ada saat itu".
- What: adendum [TEST] (urutan waktu per blok, struktur kalimat, variasi jembatan, pengingat tokoh, rekap babak, nama tempat sesuai zaman). `check` menambah READ: waktu mundur tanpa penanda, "Meanwhile" melebihi sepertiga blok, "Remember" lebih dari 2, nama negara modern. Naskah terkunci tidak diubah.
- Why: blok 6 mundur diam-diam dari 1258 ke 1254 sehingga urutan sebab-akibat terdengar terbalik.
- Tests: `tests/run_fixtures.py` ditambah 5 kasus.

## [4.3.1] - 2026-12-29

- Who: Claude (sesi cloud), vonis Skipper 2026-12-29 16:09 WIB ("Oke setuju") dan 16:15 WIB ("Gas").
- What: Naskah terkunci Baghdad v2.11.0 masuk result. v2.10.0 tetap disimpan dan tidak diubah.
- Why: 118 baris dipoles supaya nama tidak diulang; lima di antaranya diluruskan sesudah sumbernya dibuka. Prolog dan Blok 5 sama persis dengan v2.10, jadi manifest suara dan shot plan yang mengikat sha256 v2.10 tetap cocok teksnya; ikat ulang ke v2.11 saat berkas itu berikutnya diubah.
- Tests: perbandingan per baris (118 beda, semuanya disetujui), `script_stage.py check` FAIL 0.

## [4.3.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 15:52 WIB: "Boleh. Sekalian perbaikan untuk skill script forgenya".
- What: Aturan pasangan untuk "No ambiguity": nama tidak diulang bila pemiliknya sudah jelas di telinga ([TEST]; aturan LOCKED tidak diubah). Aturan [TEST] bahwa hedge tidak menutupi klaim yang belum dicek. `check` menambah READ: nama berulang dalam satu baris, nama sama di 4+ baris berurutan, tahun disebut dua kali dalam satu baris, hitungan lampiran tidak cocok dengan badan, naskah terkunci yang masih punya [UNVERIFIED]. Daftar nama diambil dari naskah itu sendiri. `appendix` juga mencetak hening dan blok. `names` tidak lagi menganggap "Mongols'" sebagai tokoh baru. Lint menandai "some accounts" dan "some sources". Ujian baca keras untuk nama di checklist §5.
- Why: Naskah Baghdad v2.10 lolos semua gate, padahal 121 dari 385 baris mengulang nama, lampirannya basi (386 baris dan 4 hening; badannya 385 dan 5), dan 5 dari 9 baris [UNVERIFIED] perlu diluruskan sesudah sumbernya dibuka.
- Tests: `tests/run_fixtures.py` ditambah 9 kasus, FAILURES 0. Semua temuan baru READ, tidak ada yang FAIL.

## [4.2.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Rumah script-forge = folder ini saja; buku janji per blok (baris tanam, baris bayar).
- Why: R-39, disetujui Skipper 2026-12-29 10:51 WIB. Empat kegagalan pembuka §5.5 salinan lokal v3.1.1 belum dipindah: berkasnya hanya di PC Skipper.
- Tests: teks saja

## [4.1.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Naskah terkunci Baghdad v2.10.0 masuk result, salinan byte persis.
- Why: Tahap 02, 04, dan 07 mengikat sha256 naskah; tanpa filenya rantai tidak bisa dijalankan dari repo.
- Tests: sha256 sama dengan berkas kuncian.

## [4.1.1] - 2026-12-26

- Who: Kowalski, applying Opus fix-review findings (lane B
  round 2), on Skipper's order 2026-12-26 23:05 WIB.
- What: last block without JN is READ (epilogue exception),
  not FAIL — no JN after the final punch; non-last blocks
  still FAIL. All trailing flags read (two-flag lines).
  `sync` beats: empty plan FAILs, a touched block must be
  covered whole. Quote gate: trailing text after the marker
  FAILs, duration must be the locked 7 s, page/section
  required. Family visits >3 READ. PASS card on an
  [UNVERIFIED]-marked line READ. UNVERIFIED status written in
  script-rules; violence word list marked PENDING Skipper;
  irony cell/MUST-FIX no longer press the loose-diagnosis
  rule. Fixtures 17 cases FAILURES 0; repo e2e 01/02 stages
  pass again (its later manifest-count failure is pre-existing
  and recorded open in ENGINE-MAP). Open: quote-at-heaviest-
  punch wording in 03/05, motive/late-figure lock provenance,
  >2-sentence FAIL impact on candidate v2.9 — Skipper.
- Why: round-1 gates false-failed the closing block and could
  false-pass sync/quote shapes. Patch bump. Revert: this commit.

## [4.1.0] - 2026-12-26

- Who: Kowalski, applying Opus review findings, on Skipper's
  order 2026-12-26 23:05 WIB (loop review Opus per skill, fix,
  review the fix). Raw review outside repo:
  `your_files/loop-malam-20261227/lane-b-opus-01-script-review.md`.
  Kowalski opinion recorded: the visual-twist permission stays
  scoped to episode 2 (not generalised as Opus suggested);
  widening needs Skipper's verdict.
- What: rules — arc strength loose diagnosis never gate/score/
  tier, three absolute prohibitions, series not bound to
  Mongol/Crusade thread; motive must be stated (gap recorded,
  never invented); quote at act boundary OR heaviest punch;
  new figure after ~60% is a warning; 30-word sentence aim
  [TEST] machine READ while >2 sentences/line (locked) is now
  machine FAIL. Checker — UNVERIFIED card status (marked line
  READ, unmarked FAIL), NON-FACT-with-number READ, optional
  Tier column READ, JN required per block, quote marker
  completeness (do-not-show FAILs), bracket marker inside VO
  FAILs, unreadable title year range FAILs instead of silently
  skipping the year check, [UNVERIFIED]/[CHECK-PRONUNCIATION]
  counts READ, late-figure READ in `names`, appendix Act
  column from `## BABAK`, `sync` reads stage-04 `beats[]`
  shape and no longer FAILs hidden subtitles (owned 05/07).
  Golden-example flashes labelled episode-2 candidate v2.9
  not locked; superseded entries recorded; README pointers
  fixed to `creator/script-rules.md`; new `tests/run_fixtures.py`
  (11 cases, FAILURES 0).
- Why: written rules contradicted Skipper's locks and the gate
  passed scripts violating locked rules (false green), while
  an honest UNVERIFIED card could not pass at all. Minor bump:
  gate behaviour changed. Revert: this commit.

## [4.0.2] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Stale pointer fixed: QC home is skill/08-qc in v2.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [4.0.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 4.0.0 -> 4.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [4.0.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
