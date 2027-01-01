# Changelog — story-and-shots


## [2.41.10] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: templat kontrak beat netral `creator/support/kontrak-beat-templat.json`; `buat_blok.py` menerima `acuan_kontrak.manifest` berawalan `skill/`; contoh Baghdad tetap bawaan.
- Why: audit C2.

## [2.41.9] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: rapikan temuan check_ownership (satu rumah per aturan, folder result/). Isi aturan tidak berubah.
- Why: permintaan user.

## [2.41.8] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: buat_blok: napas dari profil (napas_dtk, Baghdad 1,8 dtk), nama diri utuh di subtitle, tahun di luar 1200-1399, kata pemicu hilang = KURANG, kartu data tanpa sumber = KURANG (selain episode 2). aturan_episode: profil ganda = error, tanpa profil = WARN. shotplan_check: layer banner masih pointer LFS = HELD di render.
- Why: sisa audit yang baru sebagian beres.

## [2.41.7] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: audit B13 (pengecualian transisi buatan builder diukur), B20 (ref flag sesudah 1264 dilaporkan TIDAK DIUKUR), F3 (beats[].tag_vo diperiksa, WARN), A1 (tulis fakta peta terkunci).

## [2.41.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: tambalan rencana ep2 menunjuk catatan kartu al-Tusi di `09-block-result/uji/`.
- Why: berkas dipindah 2027-01-01.

## [2.41.5] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: perbaikan dokumen: frame_km FAIL, peran data tergambar, pengecualian label_alam, zoom-kontinu antar peta, varian kartu, perintah buat_blok/waktu subtitle/cek model.
- Why: deep review.

## [2.41.4] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: data episode pindah dari buat_blok ke profil; --kerja/--titipan/--profil lewat env.
- Why: audit kode kelompok C dan rancangan QC.

## [2.41.3] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: profil episode untuk buat_blok; data episode 2 tidak berlaku ke episode lain; nama diri tidak dipotong.
- Why: audit kode kelompok C dan rancangan QC.

## [2.41.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [2.41.1] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: buat_blok: rekaman VO basi ditolak di mode klip (dulu diganti desis); kota baru ditulis belum-dicek.
- Why: audit kode 2026-12-31.

## [2.41.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Aturan wajah ikut 30 Des; kepadatan min 12; frame_km FAIL; butir model blok di G-SHOT; kontak di kontinu FAIL; rail tidak tampil di still layar penuh.
- Why: aturan basi atau saling bertentangan.

## [2.40.0] - 2026-12-31

- Who: Claude Sonnet 5.6; diminta user 2026-12-31.
- What: alat: semua sungai yang disebut dinamai; sambungan kamera antar pusat; banner kain berjejak dari rencana (B1-03, B13-08, B16-07); lapis jalan 1260+ tanpa Raqqa. Pemeriksa: pengecualian dicetak, jejak di pasukan dihitung.
- Why: tiga celah model blok; jalan lewat kota reruntuhan ditolak gate.
- Tests: 23 blok lolos gate; review-qc.

## [2.39.0] - 2026-12-31

- Who: Claude Sonnet 5.6; diminta user 2026-12-31.
- What: pembuat shot manifest (creator/scripts/buat_blok.py, ubin.py) masuk repo dengan folder sebagai argumen; tambalan per baris jadi data (result/rencana); kota padat + lapis lokal, jalan dan sorot, sungai menyala/padam, kartu di peta, gambar gulungan dari rencana, samudra, sambungan kamera.
- Why: alat hanya ada di folder sementara satu PC dan menghilangkan fitur blok 5.
- Tests: blok 5: gate 1 siap, cek_model_blok 0 pelanggaran, lembar kontak 0 gagal. Blok lain belum dibangun ulang. Adegan perang blok 4 masih khusus episode 2.

## [2.38.0] - 2026-12-31

- Who: Claude Sonnet 5.6; diminta user 2026-12-31.
- What: model-blok.md dan pemeriksa cek_model_blok.py (+uji).
- Why: fitur blok 5 (kota padat, jalan, sorot, sungai menyala, banner, transisi, kartu) hilang di blok baru tanpa ada yang menahan.

## [2.37.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: gate negara_vo menerima pihak yang dirujuk kata ganti (`pemicu_rujukan`).
- Why: wash "they/their army" ditolak.

## [2.36.0] - 2026-12-31

- Who: Claude Sonnet 5.6; keputusan user 2026-12-31.
- What: gate membandingkan wash rencana dengan yang terpasang (FAIL bila hilang tanpa alasan, PERINGATAN berhitung di atas laporan bila beralasan); mask perkiraan wajib cocok dengan deklarasinya; chip tahun wajib di dalam TAHUN baris naskah.
- Why: wash hilang diam-diam dan chip 1251 muncul di baris 1258.
- Tests: review-qc/tests/test_wash_dan_tahun.py.

## 2026-12-30 still berulang dan orientasi antarwilayah

- Who: Claude Sonnet 5.6, Skipper 2026-12-30.
- What: gate `still_berulang` (FAIL) + uji; enam aturan visual [TEST]; plan blok 6 tanpa still ulang.

## [2.35.0] - 2026-12-29

- Who: Claude (sesi cloud, blok 4), Skipper 2026-12-29: 17:07 WIB "terlalu banyak hening di openingnya"; 17:13 WIB "ini gak lebih baik menggunakannya pada map world zoomed?"; 17:25 WIB "oke boleh, kunci" (baris 1 sampai 3 blok 4); 17:52 WIB "Kunci banner"; masuk main atas 18:48 WIB "Setuju semua".
- What: WARN `alasan_tanpa_banner` untuk narasi pasukan bergerak jauh; suara baris yang dibagi beberapa beat (`vo_potongan`) dibanding jumlah durasinya; usul pembuka tanpa hening panjang [UJI].
- Why: satu aturan dengan adapter; blok 4 memakai satu baris untuk beberapa gambar.
- Tests: tes lengkap repo.

## [2.34.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 17:34 WIB: "oh iya di trebuchet dll bisa gak dipakai? di raw asset ada"; 17:35 WIB "Boleh", atas aturan trebuchet boleh muncul di pengepungan yang sumbernya mencatat alat itu [LOCKED]. Rupa dan geraknya: 17:50 WIB "boleh, kunci" [LOCKED].
- What: gate 04 memeriksa sumber mesin-kepung terhadap kepung.kota dan tahun beat.
- Why: satu aturan dengan adapter dan renderer.
- Tests: kepung/review-qc/tests/test_kepung_pakai.py (sumber, waktu, letak, gambar; lulus dan gagal), test_kepung_renderer, test_gerak_peta.

## [2.33.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:17 WIB: "Aku ingin pada map micro dan map war diperdalam animasi codenya. Tapi yang tidak rentan eror" dan 16:18 WIB "Boleh lakukan dan tambahkan"; 17:10 WIB "terlalu cepat pergerakannya, dan juga arah sudut miring block pasukan aneh. tidak searah menghadap target (castle) atau pasukan)"; ukuran: 17:25 WIB "oke boleh, kunci" [LOCKED]. Arah, kecepatan: 17:34 WIB "video uji mu keduanya oke" [LOCKED].
- What: gate 04 memeriksa `langkah` dan `gerak_peta`; gerak dihitung sebagai pengisi jeda. Batas troop terhadap kastil dihitung dari ukuran tampil baru. Bentuk isian di manifest-contract.
- Why: isi plan yang salah ditolak sebelum render.
- Tests: motion/tests/test_gerak_peta.py 22 kelompok (lulus dan gagal per gerakan); prolog versi 2 P-04 sama per piksel sebelum dan sesudah.

## [2.32.2] - 2026-12-29

- Who: Claude (sesi cloud), catatan dari Muse (Kowalski, atlas-titipan 3b4e402), Skipper 2026-12-29 16:20 WIB: "Selalu record dan update repo".
- What: Catatan sembilan gambar blok 5 diperbarui dari log Muse: alat tercatat untuk delapan gambar, prompt utuh, seed, dan gambar acuan memang tidak tersimpan.
- Why: Alasan "tidak diserahkan" sudah tidak benar: lognya sudah dicari.
- Tests: asset_manifest.py --cek-catatan 0 ditolak.

## [2.32.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:45 WIB: "Boleh", atas pertanyaan kata "won" dan "attacked" memunculkan pedang silang.
- What: Kontrak tanda contact menyebut won/attacked; aturannya di panah-contact-rules.
- Why: Daftar kata terkunci bertambah.
- Tests: run_fixtures.

## [2.32.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: Shot plan blok 4 v1.0.0 (24 beat, tabel narasi 34 baris dikunci Skipper 16:17 WIB "Kunci", detik masih perkiraan, gambar dan suara belum ada); plan blok 5 v1.6.0 terikat naskah v2.11 dan vo-manifest v1.2.0, `celah_aset.calon[]` mencatat sembilan gambar jadi yang belum masuk repo.
- Why: Tabel yang sudah dikunci dan gambar yang sudah dibuat harus terbaca di repo.
- Tests: shotplan_check: blok 5 sheet 0 FAIL/9 HELD, render 0 FAIL/45 HELD; blok 4 sheet 0 FAIL/11 HELD, render 0 FAIL/34 HELD.

## [2.31.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:09 WIB: "Oke setuju" (tabel narasi blok 5 dikunci).
- What: Tabel narasi blok 5 (28 baris) [LOCKED] tercatat di plan blok05 v1.6.0 sebagai kunci_narasi; field-nya dijelaskan di manifest-contract. Gambar dan gerak kartu tokoh tetap UJI.
- Why: Yang ingin dikunci Skipper: kalimat mana tampil sebagai apa dan berapa lama; agen lain harus bisa membacanya dari plan.
- Tests: Kalimat dan detik 28 baris dicocokkan dengan 13 beat; shotplan_check sama seperti sebelumnya.

## [2.31.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 15:30 WIB: "Aku ganti kartu tokoh pakai 2 ini". Geraknya [UJI], belum dikunci.
- What: Plan blok05 v1.6.0 [UJI]: B5-02 kartu mendatar Doquz Khatun, B5-10 kartu tegak al-Tusi, B5-11 ruang dalam observatorium, B5-12 still penutup menggantikan kartu al-Tusi yang berulang, nyala Tigris padam di B5-04. Gambarnya UJI, belum di repo. Kontrak: kartu.transisi.bentuk mendatar, deskripsi_detik, sungai_padam.
- Why: Desain kartu diganti Skipper; gambar B5-11 dan B5-12 tidak cocok dengan kalimatnya; legenda sungai hitam dibantah narasinya.
- Tests: shotplan_check v1.6.0: tanpa FAIL; HELD hanya gambar yang menunggu vonis.

## [2.30.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 11:55 WIB: "full kartu tokoh, dan kartu tokoh di map. Ini akan 2 model berbeda. Kamu fokus membuat transisi dan shot plannya sehingga mulus". [UJI], belum dikunci.
- What: Plan blok05 v1.5.0 [UJI]: B5-02 dan B5-12 kartu layar penuh bertransisi, B5-10 al-Tusi di peta; al-Tusi dikenalkan di B3-02 (blok 3), jadi kedua kemunculan di blok 5 ditandai pengulangan. Kontrak menjelaskan cara menghitung nama_detik dan melarang kepala tokoh terpotong.
- Why: Nama tokoh tertutup subtitle sekitar 2 detik di kartu lama, dan al-Tusi tercatat dikenalkan dua kali.
- Tests: shotplan_check v1.4.0 dan v1.5.0 sama, tambah satu HELD aset kartu al-Tusi di peta. Blok 5 utuh dirender dan diperiksa tiap detik.

## [2.30.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 11:55 WIB: "full kartu tokoh, dan kartu tokoh di map. Ini akan 2 model berbeda. Kamu fokus membuat transisi dan shot plannya sehingga mulus". [UJI], belum dikunci.
- What: Field kartu.transisi dan kartu_peta di kontrak; shotplan_check menolak waktu yang tidak cukup, kota hilang, dan kartu_ref kosong tanpa celah_aset.
- Why: Skipper mengganti desain kartunya sendiri; yang dibuat di sini hanya geraknya. Commit ini berdiri sendiri supaya mudah dilepas.
- Tests: test_kartu_tokoh hijau.

## [2.29.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 14:46 WIB: "Revisi dikit untuk positiining dari data sheet. Jangan menyentuh bagian gulunagn. Dan fontnya terlalu besar. Minta juga deskripsi sehingga bagian deskripsi tidak terlalu kosong".
- What: kontrak kartu.deskripsi; deskripsi B5-08 di plan blok 5
- Why: bingkai scroll kosong
- Tests: test_scroll_deskripsi.py (8 border), test_beat_data, test_angka_tampilan 33 angka

## [2.29.0] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: kontrak: posisi.dari_lonlat, masuk, panel.bingkai_px; plan prolog versi 2 diperbarui
- Why: review klip prolog
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka

## [2.28.2] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 13:14 WIB: "Apakah repoku sudah cukup rapi strukturnta juga?"; rencana merapikannya disampaikan 13:16 WIB.
- What: daftar isi di depan shot-rules; tiga potongan riwayat pindah ke support/superseded.md
- Why: aturan berlaku mudah dicari
- Tests: run_fixtures PASS

## [2.28.1] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus creator/scripts/gabung_config.py, creator/scripts/siapkan_prolog.py, review-qc/tests/test_audit_shotplan_qc.py, review-qc/tests/test_gabung_config.py, review-qc/tests/test_siapkan_prolog.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [2.28.0] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: tabel Narasi ke tampilan [TEST]; gate layar beku, detik fase pembuka, waktu subtitle; isi_field_shotplan --waktu-subtitle; plan blok05 v1.4.0
- Why: agent lain harus bisa memilih tampilan dan waktunya tanpa menebak
- Tests: run_fixtures 3/3 + 243/243 PASS

## [2.27.0] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 12:29 WIB ("boleh betulkan, kamu review juga kalau ada yang lain perlu dan bisa ditambahkan") dan 12:31 WIB ("Tambahkan ketiganya").
- What: shot plan prolog versi 2 (UJI, P01-P04); prolog versi 2 tunduk penuh pada cek fakta peta, contoh versi 1 HELD di render; blok mengepung dicek; syarat 23 label tidak mengenai war/micro.
- Why: prolog versi 1 terkunci tidak dihapus; versi 2 = data peta benar + tiga tambahan berizin
- Tests: test_prolog_versi_2 4/4; gate 04 atas plan versi 2: 0 FAIL, sisanya HELD aset UJI

## [2.26.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: gate check_fakta_peta, plan blok05 v1.2.0 (v1.1.0 SUPERSEDED), aturan planner peta
- Why: Skipper 12:04-12:10 WIB: peta terasa kosong, nama alam tidak terbaca di tiap zoom, dan kota tidak dicek faktanya.
- Tests: run_fixtures 3/3, probes 243/243 PASS

## [2.25.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Menerima pembuka blok tanpa peta dunia bila beat berikutnya bukan peta (rel_blok.urutan_sah).
- Why: Ikut rel-timeline.
- Tests: test_sisa_aset, test_pembuka_blok_layar_penuh, test_preflight_plan PASS

## [2.25.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Data blok pasukan dan legend yang kosong diberi peringatan bernama; blok dihitung informasi baru saat pihaknya pertama muncul.
- Why: R-11.
- Tests: test_sisa_aset (tes_troop_dan_legend), fixture 04, troop, environment PASS

## [2.24.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Gambar AI tanpa tulisan AI generated dan aset akan_diganti: HELD di uji, FAIL di final; kartu.model.
- Why: Skipper 2026-12-29 11:44 WIB ("Itu wajib").
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [2.23.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Isi beat data dicek; cek Sonnet 1-9 jalan tanpa tanda (HELD); --plan-lain untuk janji antarblok (WARN); lambang pihak UJI menahan render.
- Why: R-04, R-42, R-48, R-31.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [2.22.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Shot plan blok 5 v1.1.0 (lima fase pembuka, durasi menurut rekaman, peta pertama datang dari world, label regional di semua peta sekawasan, mask Mercator UJI); gate memakai `world_furniture_wajib` yang sama dengan adapter dan mewajibkan bbox aset jalan.
- Why: Plan v1.0.0 lolos sebagian gate tetapi tidak bisa dirender.
- Tests: run_fixtures 3/3 dan 240/240.

## [2.21.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Gate: peta diam satu panel tidak lagi HELD; suara lebih panjang dari beat FAIL (render) atau WARN (sheet); pembuka blok tanpa baris JN WARN; still tidak lagi diminta label-ai. Aturan: JN di atas pembuka, batas 1,4 detik dihapus.
- Why: Keputusan Skipper 2026-12-29 10:37 WIB. Suara blok 5 terbukti lebih panjang dari durasi plan dan gate tidak melihatnya.
- Tests: review-qc/tests/test_suara_pembuka.py, run_fixtures.py 240/240

## [2.20.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: README dan shot-rules: contoh v3.0.0 disebut contoh bentuk, belum bisa dirender.
- Why: Rekap R-07.
- Tests: Dokumen saja.

## [2.20.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: Urutan pembuka blok lima fase. Gate: label negara dari dataset_geometri_ref wajib plakat (R-24); WARN TRANSISI-TAK-TERGAMBAR (R-22), PASUKAN-MULAI-TAK-DIBACA dan pasukan ber-mulai tidak menutup jeda (R-42), janji.bayar/tanam yang tidak ada di plan (R-48), identitas episode kosong (R-32). Tes dan fixture yang salah jalur dibetulkan (R-13).
- Why: Koreksi Skipper 2026-12-29 09:53 WIB persis: "jangan still framenya diperbesar, tapi zoom berhentimu ketika screeen menjadi full, atau transisikan ketika udah full diatas dan bawah dari still timeline yang berbentuk kotak cropped lalu menjadi landscape still asli". Rekap R-13, R-22, R-24, R-32, R-42, R-48.
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py: ukuran dan letak kartu relatif ke collage tetap di semua tile; akhir zoom = awal membuka piksel sama; tengah tidak bergeser; akhir = still landscape; tepi collage tidak hitam. test_sisa_aset, test_penanda_uji, test_preflight_plan PASS. test_kemampuan_renderer: tiap temuan punya kasus gagal.

## [2.19.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: Urutan pembuka blok empat fase di shot-rules, manifest-contract, fixture-good; gate lewat rel_blok menolak urutan tiga fase.
- Why: Keputusan Skipper 2026-12-29 09:34 WIB persis: "ketika ke still card, aku ingin sampai fullscreen, jadi awalan block tetap gambar still".
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py (akhir zoom = still tahan piksel sama; rasio tidak gepeng di semua tile); test_sisa_aset, test_review_opus, test_penanda_uji, test_preflight_plan PASS.

## [2.18.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: mask_ref/mask_panel_ref: proyeksi+bbox entri manifest dicek; bbox panel dan jalan dibandingkan dengan bbox aset.
- Why: R-14/R-19: mask salah proyeksi dan bbox contoh yang beda dari aset lolos gate.
- Tests: motion/tests/test_mask_panel.py tes_adapter_dan_gate04.

## [2.18.1] - 2026-12-29

- Who: Claude Sonnet, perintah Skipper 2026-12-29 03:31 WIB: "Terapkan perbaikan tanpa vonis, review Sonnet sekali, lalu push". Tanpa commit/push oleh lane ini.
- What: cek episode pembuka blok, kejujuran pacing/still/furniture/wash, bukti G-SHOT mengikat modul+input, payoff vs janji (WARN), contoh v4 dibetulkan, teks bertentangan ditandai SUPERSEDED.
- Why: review Opus repo keseluruhan 2026-12-29 (`644a94a`).
- Tests: run_fixtures, test_review_opus_20261229.

## [2.18.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 persis: "Aku mau tidur habis ini. Nanti jika ada masukan opus. Kamu terapkan. Dan minta review sekali hasilnya ke sonnet lalu push". Masukan Opus analisa shotplan-vs-rawasset 2026-12-28; hanya rekomendasi tanpa vonis mata yang diterapkan, sisanya tertunda tercatat.
- What: gate jujur EFEK-/POPUP-/PERAN-TAK-TERGAMBAR tidak mengisi jeda; hook/janji/aksi_cerita/payoff [TEST] WARN; jangkar_mata sembilan wilayah + kosong WARN; PEMICU-AMBIGU; contoh prolog v2.9 UJI v4.0.0 + contoh hook benar/salah.
- Why: PASS gate bukan bukti gambar ada (Opus 2026-12-28).
- Tests: motion/tests/test_kemampuan_renderer.py PASS (uji terkecil 10 dtk highlight).

## [2.17.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: gate 04 pembuka blok Rel Timeline + ikon kapal/shield/panah/blok; shot-rules + manifest-contract; fixture-good ber-pembuka blok.
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: review-qc run_fixtures (banding baseline) + skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

## [2.16.16] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: gate 04: daftar izin flag, flag mentah, ukuran/skala troop yang dideklarasikan; fixture-good troop B1-02 200x200 (2,60x) menjadi 47x103; penunjuk shot-rules.
- Why: penegakan fail-closed vonis 20:23.

## [2.16.15] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag". Tanpa commit/push.
- What: gate 04 memakai contact_pakai (menggantikan tiga cek contact lama); simbol contact wajib berposisi; kontinu FAIL; shot-rules + manifest-contract; probe 04-H/04-I.
- Why: gate lama hanya WARN di kontinu dan tidak memeriksa posisi/kata/pihak/aset.

## [2.16.14] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:26 WIB persis: "Aturan pakainya terapkan ke renderer". Tanpa commit/push.
- What: gate 04 shotplan_check memakai kepung_pakai untuk simbol ponton/tanggul/mesin-kepung (war/micro, kata_pemicu semantik aksi VO, lonlat sah, tinggi>0, aset_ref file terkunci persis jenisnya); ford skematik tercatat belum ada, klaim aset terkunci FAIL; manifest-contract + shot-rules propagasi; probe 04-I kepung/ford di run_fixtures.
- Why: kata generik dikepung/crossed dan simbol kepung kontinu sebelumnya lolos gate.

## [2.16.13] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:09 WIB persis: "Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?". Tanpa push.
- What: gate 04 inventaris footage-finder dipakai FAIL (data saja); shot-rules + manifest-contract; probe 04-J negatif.
- Why: footage tidak diterapkan langsung ke video; still terpilih lewat inventaris still dipakai+ref.

## [2.16.12] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:42 WIB persis: "Perbaiki" (lane C kategori 6 flag). Tanpa push.
- What: gate flag anakronistik beat periode 1251-1264 di shotplan_check (daftar tolak 49 tag flag_periode.py, USA/AUS/CAN/MEX dst FAIL); shot-rules + manifest-contract; contoh prolog v3 ref shield nama baru; probe 04-J negatif 4 tag + Mamluk lolos.
- Why: flag negara modern tidak lolos beat Baghdad diam-diam.



- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: B4/C1 gate 04 mencocokkan banner_nama coa_id+sumber_coa dan banner kain sumber_coa dengan PARTIES shield_flag_coa; shot-rules propagasi; fixture negatif Mamluk sumber coa + coa_id party lain.
- Why: Mamluk flag EU4 berlabel coa dan coa_id party lain sebelumnya lolos gate.
## [2.16.10] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:33 WIB persis: "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree". Tanpa push.
- What: shot-rules + manifest-contract kartu tokoh perkenalan
  pertama/generate baru per tokoh/konsisten sepanjang video,
  family tree silsilah menentukan keputusan/generate baru per
  silsilah/konsisten, acuan QC style terkunci §9/§10, field
  tokoh_id/kartu_ref/pemakaian dan silsilah_id/tree_ref/alasan_pakai.
- Why: beat data tokoh/relasi tidak drift/tidak memakai ulang.

## [2.16.9] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment". Tanpa push.
- What: inventaris beat ber-legend wajib environment dipakai+ref aset legend, bukan typography (shotplan_check + shot-rules + manifest-contract); tes 04-J legend vs environment tidak-dipakai FAIL.
- Why: inventaris jujur mengikuti rumah aset legend yang baru.

## [2.16.8] - 2026-12-28

- Who: Kowalski, Skipper 18:21 WIB persis: "Apakah aturan udah tercatat". Tanpa push.
- What: shot-rules + manifest-contract data_blok wilayah/sumber_jalan/sumber_daftar_kota; manifest prolog v3 wilayah baghdad.
- Why: gate 04 FAIL beat wilayah lain memakai data Baghdad.
## [2.16.7] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:13 WIB persis: "Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga". Tanpa push.
- What: beat data mereferensi data sheet folder kelompok baru
  (03 data-sheets, vonis Skipper + catatan CATALOG/rules/gate)
  di inventaris data-sheets dipakai+ref; nilai keluarga_data
  baru masuk manifest-contract paket yang sama, tidak dikarang
  diam-diam di plan.
- Why: folder baru data sheet sah dipakai shot-plan tanpa
  memaksa tiga kelompok lama.

## [2.16.6] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:26 WIB persis: "Betulkan". Tanpa push.
- What: sumber_coa coa|flag wajib banner_nama+banner kain; gate 04 FAIL kategori bahan sumber tidak-dipakai/sumber hilang/shield coa+flag tidak-dipakai; manifest prolog P-02/P-03 coa+flag dipakai ref sumber; tes negatif 04-J.
- Why: inventaris CoA belum jujur, turunan tampil tapi kategori sumber dinyatakan tidak-dipakai.

## [2.16.5] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:19 WIB persis: "Denah castle, jangkar dan bintang emas ini kan emang udah dihapus. City pin ini bukannta sudah dipakai ya?"; 17:20 WIB persis: "Oke hapus. Hapus juga raw asset fire pin ini". Tanpa push, paket siap push menunggu perintah Skipper.
- What: manifest contoh prolog v3 pin aset_ref fixture/city-pin-*-dummy diganti file pin asli terkunci besar/sedang/kecil result/ city-pin.
- Why: contoh shot-plan ter-link raw asset terkunci, pola sama banner-nama; dummy hanya cermin fixture tes.
- Tests: fixture city-pin/pin-api + test_plan_ke_beat + recheck 3x di laporan paket.

## [2.16.4] - 2026-12-28

- Who: Kowalski, vonis kunci Skipper 2026-12-28 17:15 WIB persis: "Oke kunci dan push" atas contoh banner-nama country label +20% klip sha256 95874f5ae76af3ef9668ab309fddb925540454478304ee740ee8fa9bd744699f.
- What: shot-rules + gate 04 banner_nama TERKUNCI; ukuran plakat +20% dari ukuran 50% (prolog 336/270/336px) terkunci.
- Why: propagasi kunci ke skill/shot-plan/renderer/gate/QC + recheck 3x; set banner kain 87 file tetap UJI belum terkunci asetnya.

## [2.16.3] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 16:52-17:06 WIB: banner-nama dipakai sebagai country label world map zoom, plakat 50% lebih kecil lalu dibesarkan 20%, raw asset banner di-link ke positioning nama negara sebelumnya mengganti font teks polos. Tanpa push, contoh +20% UJI menunggu vonis mata.
- What: shot-rules seksi banner-nama country label; gate 04 shotplan_check FAIL non-negara/CoA hilang/negara zoom-in tanpa banner_nama; manifest prolog v3 tiga label negara ber-banner_nama, furniture banner-nama, inventaris dipakai, kredit_game keduanya.
- Why: country label terbaca sebagai plakat + CoA di positioning label negara yang sama; wilayah/laut tetap teks polos; lebar prolog 336/270/336px di data label lingkup L.

## [2.16.2] - 2026-12-28

- Who: Kowalski, Vonis Skipper 2026-12-28 16:44 WIB persis: "Aturannya juga. Penggunaan banner type harus udah checklist dengan COA nya dan pastikan unit dengan bannernya konsisten sepanjang episode. Dan harus berbeda antara unit 1 dan lainnya. Jkka ada 2 unit dari negara atau vassal yang sama pastikan colour benderanya sama namun logonya beda"; lalu "Push dong dan beri catatan" 16:44 WIB.
- What: skema unit_id/negara/coa_id/checklist_coa + gate 04 lintas-beat FAIL ganti banner/identik/warna beda/logo sama/tanpa checklist.
- Why: banner type terchecklist CoA, konsisten per unit sepanjang episode, berbeda antar-unit, negara/vassal sama warna sama logo beda; set 87 file tetap UJI belum terkunci asetnya.

## [2.16.1] - 2026-12-28

- Who: Kowalski, Vonis kunci Skipper 2026-12-28 16:42 WIB persis: "Nice kunci" atas klip contoh banner kain jejak dotted dua jenis UJI sha256 608daf7138f9d0347a8589a13f6a1d075c15cbaac65444b345a7b34476bded66 (6,0 dtk 1920x1080@24; (a) Hamadan->Baghdad kota utama, (b) Hamadan->Khuzistan wilayah naskah). Tanpa push.
- What: skema pasukan[].jejak terkunci; gate jenis kota-utama/wilayah-naskah tetap.
- Why: propagasi kunci ke skill/shot-plan/renderer/QC + recheck 3x; jangan klaim set banner 87 file terkunci.

## [2.16.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 16:32 WIB banner kain + jejak dotted. Desain UJI, tanpa push.
- What: manifest-contract `pasukan[].jejak{dari,ke}` kota-utama/wilayah-naskah; gate shotplan_check FAIL jenis asing/wilayah tak disebut VO/lonlat hilang/jejak di war-micro.


## [2.15.12] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:17 WIB persis: "Oke terapkan" (preventif Sonnet tidak terlalu spesifik + pendapat Kowalski). Tanpa commit/push.
- What: manifest prolog v3 data_blok lingkup L; gate 04 membaca data_blok.
- Why: uji blok asing membuktikan overfit (13 FAIL gate meminta Baghdad, nol cacat sungguhan); kualitas sama tanpa mengikat blok lain; profil/ belum dibangun, tile tidak diunduh, konflik wash/tekstur/subtitle tidak diputuskan diam-diam.
- Tests: test_blok_asing_overfit, test_checklist_pra_tampil, test_sorot_kota, test_cacat_visual, test_model_30s + render bukti ulang (laporan paket).

## [2.15.11] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:13 WIB persis: "Kunci ini. Perbaiki reponya juga jika ada". Tanpa commit/push, paket siap push menunggu perintah Skipper.
- What: manifest prolog v3 koordinat/sisi label terkunci masuk data produksi; gate 04 via cek_sonnet_1_9.
- Why: kunci model prolog bukti sha 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd (checklist 28/28, gate 08 nol); propagasi + recheck 3x acuan terkunci.
- Tests: gate/tes terkait + recheck tertulis di laporan paket; aset UJI/TEST tidak ikut terkunci.

## [2.15.10] - 2026-12-28

- Who: Claude Sonnet, tugas perbaikan cacat visual prolog. Tanpa commit/push.
- What: Contoh manifest prolog v3: tier/tinggi pin mengikuti peran 30s.
- Why: review ulang bukti 3a49451c vs klip 30s.
- Tests: test_cacat_visual_20261228 + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [2.15.9] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:31 "Perbaiki mengikuti daftar Sonnet urut nomor 1". Push ditahan, tanpa commit/push.
- What: shotplan_check gate Sonnet 1-9 untuk beat cek_sonnet_1_9; contoh prolog v3 labels/pin berpasangan gelombang+sisi, panel sungai_ref, world_furniture, chip 10 Feb 1258.
- Why: Sonnet membuktikan bukti paket 1 masih beda klip 30s pada nama-pin, sungai, gelombang, label wilayah, wash, artefak, pin, subtitle/chip, world furniture.
- Tests: lihat asal-aset bukti UJI Sonnet 1-9 (gate/tes/render/contact sheet per waktu).

## [2.15.8] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:08 "transisi munculnya kota kota... font nama kotanya... seperti ini juga" + izin lanjut worktree 11:11. Push ditahan, tanpa commit/push.
- What: kurva visual furniture 30s (penting alpha1 sejak world, negara/cerita/jalan 32->25, tambahan 30->24), label kota default samping pin, pin penting kecil di world, halo kota 1px, gate timing deklarasi lama FAIL dua arah, checklist 13 butir transisi-kota-30s, registri cacat q.
- Why: ramp lama salah terhadap visual klip 30s; hanya Baghdad sejak world, kota lain masuk akhir zoom.
- Tests: test_grammar_temporal_30s PASS; bukti klip/contact sheet crop kota/checklist 13 butir di asal-aset UJI.

## [2.15.7] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 10:37 "Samakan P-R ke Mercator dulu sebelum push". Push ditahan, tanpa commit/push.
- What: shotplan_check gate seam P-R lintas beat + contoh prolog v3 P-R Mercator collage v1.6.0.
- Why: seam proyeksi batas P-R->P-02 hilang; satu sumber DEM Mercator dari tile Rel sampai Baghdad, yang berubah hanya labeling kurva 30s.
- Tests: test_rel_prolog + run_fixtures 04-P seam negatif; bukti klip/contact sheet/checklist 12 butir di asal-aset UJI.

## [2.15.6] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 09:56 "Unduh tile DEM world, Mercator pakai DEM murni". Push ditahan, tanpa commit/push.
- What: shotplan_check tidak lagi mewajibkan world Robinson; world Mercator DEM sah vonis Skipper Gapapa, anchor salah proyeksi tetap FAIL jalur kamera.
- Why: satu sumber DEM satu proyeksi leg world->Baghdad, yang berubah hanya labeling persis 30s, tanpa glip-glip.
- Tests: test_render_panel_dem clamp+kompat PASS; gate04 0 FAIL HELD; adapter held17 ditolak0; render P-02 PASS; assembly qc PASS; gate08 jalur/tepi/kontinuitas/timing/satu-proyeksi/flicker nol temuan; checklist 12/12.

## [2.15.5] - 2026-12-28

- Who: Kowalski, koreksi Skipper 2026-12-28 09:25 label/font belakangan + glip-glip + world DEM Mercator "Gapapa" + "yang berbeda harusnya di labelingnya". Push ditahan, tanpa commit/push.
- What: shotplan_check gate satu-proyeksi + timing dua arah; contoh prolog v3 P-02 panel world Mercator resep palet-v4.
- Why: plan beda proyeksi/zoom belakangan ditolak sebelum render.
- Tests: test_grammar_temporal_30s (negatif dua arah + satu-proyeksi + flicker).

## [2.15.4] - 2026-12-28

- Who: Kowalski, cacat Skipper 2026-12-28 08:59 WIB zoom tidak smooth + line kota muncul sebelum zoom selesai; model 30s acuan. Push paket 1 ditahan, tanpa commit/push.
- What: shotplan_check menolak deklarasi pemetaan_span langkah-sama (kontinuitas + timing furniture model_30s).
- Why: plan lama lolos padahal zoom patah di batas panel.
- Tests: gate 04 bukti prolog + fixture.


## [2.15.3] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 08:36 WIB "Tajamkan tengah zoom dulu sebelum push". Push ditahan.
- What: shotplan_check gate rasio upscale tangga panel (cek_rasio_upscale_zoom model_30s, lebar_px plan opsional) + ambang Robinson world span>=180 (panel perantara Mercator sah); contoh prolog v3 P-02 panel perantara span120/64/40 + mask_panel_ref sejajar 5 panel.
- Why: plan zoom 360->24 langsung lolos gate lama padahal tengah zoom blur warp 15x.
- Tests: gate 04 bukti prolog 0 FAIL (HELD UJI apa adanya).
## [2.15.2] - 2026-12-28

- Who: Kowalski, cacat Skipper zoom ke Madagaskar 2026-12-28; push paket 1 ditahan, tanpa commit/push/render full.
- What: shotplan_check mewajibkan panel.proyeksi eksplisit dan menolak span>60 non-robinson1920; contoh prolog v3 + fixture-good diberi proyeksi (world robinson1920, DEM mercator); seleksi base komposit fixture opsi-B dibuat deterministik (asersi gagal lama: pilihan bergantung urutan set). Aturan shot-rules.
- Why: panel world Robinson diperlakukan Mercator -> anchor Baghdad di Madagaskar.
- Tests: run_fixtures gate 04 PASS fixtures 3/3 probes 210/210 (termasuk opsi-B yang sebelumnya gagal).
## [2.15.1] - 2026-12-28

- Who: Kowalski lane REL, cacat Skipper bukti prolog mulai langsung world (urutan terkunci hilang). Tanpa commit/push/render full; grammar_temporal_30s/warp_cakupan/gate_aturan tidak disentuh.
- What: Skema urutan prolog terkunci di manifest-contract + gate shotplan_check check_rel_prolog (beat prolog pertama/peran rel wajib urutan_prolog persis rel-thumbnail -> rel-timeline -> match-zoom-tile-prolog -> world-non-wash + rel_prolog lengkap tile world-map/rect collage/fase urut jumlah = durasi beat + aset_ref ketiga ref + inventaris rel-thumbnail/rel-timeline/environment ref persis; hilang/tertukar FAIL). Contoh plan v3 beat P-R diperbarui skema persis (gabungan thumbnail LOCKED, collage timeline v1.5.0 status test HELD, world palet v4 LOCKED, fase 1.5+1.5+3.2+0.8=7.0). Probe fixture 04-P. Batas: rel antarblok tanpa deklarasi prolog tidak dipaksa urutan prolog di gate (adapter menolaknya, jalurnya assembly 07).
- Why: urutan Rel Thumbnail -> Rel Timeline tile world map -> match-zoom -> world non-wash sebelumnya hanya aturan tertulis; bukti bisa mulai langsung world tanpa FAIL.

## [2.15.0] - 2026-12-28

- Who: Kowalski Lane B, paket 1 engine komponen B (rencana 2026-12-28); lima vonis terkunci Skipper 07:03 WIB jadi dasar. Tanpa commit/push/render full.
- What: Kontrak plan ditambah geometri renderer sekuens di manifest-contract (panel[] base_ref/bbox/span_deg/frame_km/anchor_lonlat, zoom.mulai_detik+durasi_detik, labels/pin/jalan ber-lonlat atau dataset_geometri_ref, mask_ref+tahun+kata_pemicu_wash, pasukan[].posisi, chip_tengah) dan shotplan_check memvalidasinya (check_geometri_renderer; kosong FAIL render/WARN sheet, kelas wilayah/xy mentah/span bukan dari bbox FAIL, label <23 frame_km<8000 FAIL render, beat tahan HELD keputusan Skipper terbuka, mask TEST/banner UJI/panel uji HELD apa adanya, mode_uji aset TEST HELD berlabel bukan PASS). Contoh prolog v3.0.0 memakai fixture dummy panel/mask (panel DEM Lane A BELUM ADA, mode_uji, HELD FINAL), v2 bentuk lama.
- Why: plan 04 tidak punya panel/span/anchor/label bergeometri/mask_ref/timing zoom sehingga adapter 04->05 tidak bisa menghasilkan beat JSON renderer tanpa mengarang; field baru wajib divalidasi checker supaya adapter bukan gate bayangan.

## [2.14.4] - 2026-12-28

- Who: Kowalski lane A, paket lima vonis; Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu".
- What: Lima vonis terkunci dipropagasi ke manifest-contract + shot-rules + checklist item 29 dan ditegakkan shotplan_check (probe 04-O): (1) fps ep2+ 24 via impor model_30s.FPS_KANONIK; (2) jalur_renderer ep2+ render_frame_peta.py, engine v1/block_engine riwayat/ep1 saja (teks bukti G-SHOT/SKILL diperbarui); (3) subtitle_dibakar_di 07-assembly, segmen 05 subtitle_terbakar false kecuali mode_uji true; (4) wash penuh_detik/hilang_mulai_detik, hilang sejak wash penuh + 2 detik tampil minimum checker; (5) status_kunci mask TEST + banner UJI belum dikunci, klaim terkunci FAIL. Header episode ditambah (tanpa episode = ep2+, kontrak ini kontrak ep2+). Contoh prolog v2 + fixture-good berfield lima vonis, contoh lolos --stage sheet.
- Why: lima vonis yang sebelumnya tertunda/netral kini terkunci Skipper; plan tidak boleh lagi menyatakan fps/jalur/burn-in/wash/status kunci yang bertentangan.

## [2.14.3] - 2026-12-28

- Who: Kowalski lane C (teks/contoh), paket tanpa-vonis review Opus; Skipper 05:49 WIB "Boleh, lanjutkan proses repo itu".
- What: Contoh plan prolog v2.0.0 kontinu+lengkap (lolos shotplan_check stage sheet; stage render HELD panel polos BELUM ADA, jujur di catatan), v1 SUPERSEDED tanpa dihapus; shot-rules banner pasukan[].banner layer1_ref/layer2_ref + subtitle_kartu + tahun null/parchment; checklist item 28.
- Why: teks/contoh basi mengajarkan hal yang sudah digantikan; lima vonis tertunda tidak dikunci.

## [2.14.2] - 2026-12-28

- Who: Kowalski lane A (Gate+Skema), paket tanpa-vonis review Opus disetujui Skipper 2026-12-28 05:37 WIB.
- What: Skema kanonik 04-08 tertulis di manifest-contract (P0-5/P0-7): gate model 30s hanya zoom kontinu (kontinu tanpa deklarasi lengkap FAIL di 04, war/micro tanpa deklarasi lolos), environment_overlay kanonik (environment_persen deprecated WARN), banner pasukan[].banner.layer1_ref/layer2_ref kanonik (banner[] atas deprecated WARN; set banner UJI belum dikunci), subtitle_kartu[] detik tetap satu pada satu waktu. shotplan_check memanggil cek bersama model_30s.py yang sama dengan gate 08; ambang merah satu konstanta bersama. Fixture-good beat kontinu berdeklarasi 30s + kartu subtitle; probe 04-N.
- Why: plan bisa lolos 04 lalu gagal 08 karena tiga skema berbeda; satu aturan satu rumah kanonik. Lima vonis tertunda (FPS, jalur renderer, pemilik burn-in subtitle, titik hitung wash, status kunci mask+banner) tidak diputuskan.
## [2.14.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Deklarasi wash shot-rules/manifest-contract/checklist item 25 bentuk lengkap reveal/giliran/hilang_setelah_detik + dunia tint saja; tahun tetap parchment/null.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.

## [2026-12-27] Audit keputusan sesi (Skipper 20:00)

- Deklarasi banner dua layer + pin terkunci di shot-rules; marker handoff span 125 basi diganti pin sejak world vonis 14.



## [2026-12-27] Catatan vonis 1-15 + bug mask (Skipper 19:59)

- Shot-rules penunjuk canonical §1O/§1M + deklarasi mask_coverage_luar_panel:0/bingkai_pucat:false.

## [2026-12-27] Analisa deep model 30s (Skipper 19:48)

- Shot-rules menunjuk deklarasi deep §1O per beat; pertanyaan terbuka 8-15 menunggu vonis.

## [2026-12-27] Timing subtitle detik tetap ala 30s (Skipper 19:45)

- Pertanyaan 6 environment §1O selesai: "Ikuti 30s" —
  shot-plan menulis detik tetap ganti kartu subtitle per
  beat, deklarasi subtitle_timing:"detik-tetap"; bobot
  panjang teks ala prolog full ditolak gate model_30s.
## [2026-12-27] Transisi label ala 30s (Skipper 19:46)

- Label/pin/jalan ramp alpha linear span derajat per kelas
  (environment §1O), dinyatakan di deklarasi_model_30s;
  plan tidak menulis pop/fade waktu tetap.
## [2.15.0+2] - 2026-12-27

- Area wash flash vonis Skipper 19:45 (environment
  §1M/§1O): area disebut VO bergantian, hilang beberapa
  detik setelahnya; deklarasi wash wajib giliran +
  hilang_setelah_detik, dicek shotplan_check dari
  wash_warna.py bersama gate 08.

## [2026-12-27] Base flash wajib DEM (Skipper 19:43)

- Pertanyaan 4 environment §1O selesai: "DEM dong" —
  deklarasi base_sumber wajib "dem" tiap lokasi flash,
  NE+SR grade v4 ditolak walau terlabel UJI; tile DEM
  belum ada dinyatakan BELUM ADA, bukan fallback.

## [2.14.0] - 2026-12-27

- Wash model vonis Skipper 19:41 "Opsi C" (environment
  §1M/§1O): deklarasi wash wajib reveal sesudah kamera
  settle, dicek shotplan_check dari wash_warna.py bersama
  gate 08; pertanyaan terbuka tinggal wash colour dll.

## [2.13.0] - 2026-12-27

- Model acuan prolog 30s manual (environment §1O): deklarasi
  beat model_acuan+deklarasi_model_30s, momen reveal/SFX/
  subtitle/ken-burns ditulis plan; pertanyaan terbuka §1O
  menunggu Skipper.

## [2.12.0] - 2026-12-27

- Wash opsi C [LOCKED Skipper 18:24, canonical home
  environment §1M]: shot-rules + checklist item 25/27 menunjuk
  opsi C; deklarasi wash model/tint/border/garis_temu dicek
  shotplan_check dari wash_warna.py bersama gate 08.

## [2.11.0] - 2026-12-27

- Mask gate shotplan_check selaras §1D/§1N + gate 08: wash sah
  untuk negara disebut VO ATAU area event terdeklarasi
  (event_negara/area_event, wajib kanonik alias table; event
  karangan FAIL). Sebelumnya wash area event Abbasid prolog
  (VO tidak menyebut Abbasid) FAIL di 04 padahal PASS di 08.
  Probe 04-L2 (event PASS, tanpa VO/event FAIL, karangan FAIL);
  fixtures 181/181 PASS.

## [2.10.0] - 2026-12-27

- Urutan layer peta §1N [LOCKED Skipper 17:23]: shot-rules +
  checklist item 27 menunjuk environment §1N; beat peta wajib
  deklarasi_layer kanonik, shotplan_check FAIL urutan salah/
  hilang render (probe 04-M).

## [2.9.0] - 2026-12-27

- Who: Kowalski, atas vonis Skipper 2026-12-27 16:24 WIB ("Oke. Push").
- What: aturan transisi match-zoom tile prolog Rel Timeline -> world map + script/contact sheet di rel-timeline.
- Why: zoom dari tile prolog harus natural satu kamera, bukan cut/dissolve.

## [2.8.0] - 2026-12-27

- Who: Kowalski, atas aturan Skipper 2026-12-27 15:55 WIB
  (label power/city/river boleh tampil, highlight di wash,
  wash jangan mendekati land/sea). Audit mandiri; Opus kuota
  habis sampai 18:50 WIB — utang review Opus dicatat.
- What: shot-rules label + mask + prolog wash, manifest-contract
  deklarasi_warna.wash, review-checklist item 16/25 menunjuk
  environment §1M [LOCKED]: beat peta ber-wash/mask wajib
  deklarasi_warna.wash=[{negara,rgb}] per negara mask;
  kosong/bukan rgb/ΔE CIE76 pigmen < 35 terhadap ramp
  darat/sea/inti sungai v4 FAIL shotplan_check (satu definisi
  wash_warna.py bersama gate 08; ambang operasionalisasi
  checker). Aturan label lama dilonggarkan khusus
  power/city/river; label tambahan lain tetap aturan lama.
  WARN label-wilayah tanpa mask dicabut (label bukan
  highlight). Fixture 04-L baru: Abbasid 45,105,185 PASS,
  dekat sea/land/inti sungai FAIL, tanpa deklarasi/kosong/
  bukan rgb/negara mask tanpa entri FAIL, label
  power/city/river tanpa wash PASS; fixture-good + contoh
  manifest prolog diberi deklarasi wash Abbasid.
- Why: shot plan tidak bisa lagi merencanakan wash yang
  menyatu land/sea atau menyembunyikan label power/city/river.

## [2.7.0] - 2026-12-27

- Who: Kowalski, atas kunci palet v4 + preventif Skipper
  2026-12-27 15:03 WIB ("Tulis pada dokumen yang berkaitan
  sehingga tidak miss. Contoh shot plan dokumen.").
- What: shot-rules + review-checklist item 25: resep base hanya
  palet v4 (rumah kanonik environment §1L); map beat yang
  mendeklarasikan `resep_base` wajib `palet-v4`, resep lama
  opsi-b/plain-tier/sea biru 172,199,217 FAIL gate
  shotplan_check (fixture break-one-thing 04-G: tiga resep lama
  FAIL bernama, palet-v4 lolos cek resep; fixture MANIFEST nyata
  kini sheet palet v4). Denylist nama map terhapus dipertahankan
  di shotplan_check/isi_field_shotplan; aset_ref contoh
  diperbarui ke frame palet v4.
- Why: shot plan tidak bisa lagi merencanakan base resep lama.

## [2.6.0] - 2026-12-27

- Who: Kowalski, atas perintah Skipper 2026-12-27 14:19 WIB
  ("Lakukan"). Tidak ada file dihapus, JPG plain-tier tidak
  disentuh.
- What: inventaris raw asset keseluruhan per beat [LOCKED]:
  aturan di creator/shot-rules.md (rumah kanonik), kontrak
  `inventaris_aset` di manifest-contract, G-SHOT item 26 di
  review-checklist. Checker shotplan_check.py membaca kategori
  dari folder nyata skill/03-raw-asset (SKILL.md dirs, 18 saat
  ini) saat jalan — folder baru otomatis wajib, kategori
  karangan/basi FAIL; tiap beat dipakai+ref spesifik atau
  tidak-dipakai+alasan, kosong/tanpa alasan FAIL sheet+render;
  kontradiksi isi beat FAIL; furniture road wajib layer
  road/jalan disebut di ref environment (§1G), label wajib
  layer penamaan (§1H); pin-api dipakai FAIL; bukti G-SHOT
  mengikat daftar kategori. Fixture-good diberi inventaris
  lengkap, probe 04-J break-one-thing ditambah (146/146); review Opus P1 diperbaiki: sublayer kota/label/jalan terstruktur di beat kontinu, folder tanpa SKILL.md FAIL bernama, contoh prolog base regional A komposit HELD jujur (plain tier BELUM ADA).
  Contoh prolog nyata berlabel CONTOH di
  result/shot-manifest/20261227-...-prolog-contoh-inventaris-
  v1.0.0.json (Rel Thumbnail/Timeline tile world map -> world
  non-wash -> zoom menengah -> dekat, kota/label/jalan
  dipakai); shot plan prolog G-SHOT nyata belum ada di repo.
- Why: beat zoom prolog kemarin cuma base+wash, daftar
  kota/penamaan/jalan hilang diam-diam karena shot plan tidak
  mengecek raw asset keseluruhan.

## [2.5.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: G-SHOT menolak api tanpa syarat (review Opus 2026-12-27 P0-2): furniture pin-api, simbol api, efek api-berdenyut FAIL walau ada city-pin; ketiganya keluar dari kosakata shotplan_check.py dan creator/support/manifest-contract.md (efek_beat.JENIS kini 16). Fixture negatif ketiganya di run_fixtures.py (132/132 probe lolos); contoh api di test_audit diganti pin.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [2.4.0] - 2026-12-27

- Who: Kowalski (lane aturan+checker), atas aturan prolog
  Skipper 2026-12-27 (vonis blok bukti malam jelek, arah
  prolog dulu frame diam untuk divonis). Tidak ada file
  dihapus.
- What: seksi "Prolog: urutan, wash, api" baru di
  creator/shot-rules.md (rumah kanonik): Rel Thumbnail →
  Rel Timeline → world map non-wash → zoom dynamic
  (region/tactical basi, zoom kontinu terkunci 2026-12-25);
  wash hanya area event lewat transisi wash/non-wash, area
  tanpa event tidak di-wash dulu; environment ≤5%
  screen/map; tahun pop-up merah bukan fill hitam; subtitle
  box light/subtle bukan hitam (subtitle tetap wajib); api
  dihapus semua termasuk Baghdad, menggantikan kunci
  pin-api 2026-12-26 (folder pin-api ditandai superseded,
  tidak dihapus). Baris fill "fire/still/zoom" diperbaiki
  jadi still/zoom; support/superseded.md +1 baris pin-api.
- Why: prolog sederhana yang dibayangkan Skipper harus jadi
  aturan tertulis satu rumah sebelum frame prolog berikutnya
  dibuat/divonis, dan api yang membingungkan tidak boleh
  kembali lewat kunci lama.

## [2.3.0] - 2026-12-26

- Who: Kowalski (lane D2), Opus gate review 612bd25 + lane A
  raw-asset kapan-pakai review, Skipper loop order 2026-12-26
  23:05-23:06 WIB (no file deleted, changelog per change).
- What: planner-assertion holes closed — negara_vo[] without
  alias evidence in the beat VO FAILs (was WARN), mask[] missing
  HELDs at render (was silent), jenis_base polos needs
  asset-manifest evidence (beat claim alone FAILs), opsi-B
  composite panels are known composite bases (plain tier BELUM
  ADA). Furniture matched to beat content both ways
  (pasukan[]/kontak vs pasukan/shield/contact), banner cloth
  (kontinu acting unit, needs pasukan[]) vs banner-nama (name
  plaque, needs name text, never beside same party's banner
  cloth) vs leader shield (war/micro + pasukan[]) triggers,
  furniture [] FAILs, singleton duplicate/conflicting sifat
  FAILs. Still/data lag < -0.5s FAILs. River/sea/lake/mountain
  berlabel anchors need label furniture. aset_ref wrong type
  FAILs readably without masking other findings. efek jenis
  synced with efek_beat.JENIS (17 engine kinds, probe-asserted).
  Lane A fields: pasukan[].wujud/varian/banner{}, simbol[],
  identitas_pihak[], kredit_game (CoA art without it FAILs),
  rute_aset, kartu{} (+ scroll border rotation FAIL), mode_still,
  label-pasukan/geografi/road/kapal/judul-act/kartu-quote/
  label-ai vocab, shield-kota HELD pending Skipper, contact on
  kontinu WARN [TEST pending Skipper]. Kartu tokoh A/B + family
  tree five-layer vocabulary. Hash-bound G-SHOT bukti:
  --tulis-bukti (render PASS only) / --cek-bukti, called by
  block_engine full render ep2+ and preflight --final/pair.
  Paradox-credit two-credit leak closed in
  03-raw-asset/asset_manifest.py (token alone is not evidence).
  Fixtures reversed where they ratified holes (banner+pasukan[]
  kontinu PASSes; Mamluks declared without VO evidence FAILs).
  Fixtures 3/3, probes 131/131 (04-H 35 + 04-I 18 new). Opus
  review-perbaikan round applied same night: preflight bukti
  path fixed, bukti bound to block + checker deps, ep2_frame/
  pixel_qc §1A (scene 1.5.0), leader-shield/kapal/lag/border/
  plain-cloth severity corrected, alias adjectives, cross-check
  WARNs negara/mask vs wash/label/pasukan.
- Why: Opus verdict was fit as contract, not yet as pre-render
  gate — each P0 could be passed by one planner-filled field and
  no render step called the gate. FAIL only enforces [LOCKED]
  rules; new lane-A field absence WARNs, Skipper decisions HELD.
  Minor: gate severity + contract fields on locked rules.

## [2.2.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Opus pre-render
  gate review 2026-12-26 18:19 WIB, Skipper approved the fix
  21:48 WIB.
- What: mask gate wired (negara_vo[]/mask[], alias table in
  environment tier_render, mask outside VO FAILs); jenis_base
  komposit/polos gate (composite HELD sheet / FAIL render, plain
  tiers BELUM ADA); furniture tightened (undeclared HELD render,
  unknown/scale-bar FAIL, inset/legend sifat wajib, permanent
  FAIL, kompas war/micro FAIL, contact/banner-nama/city-pin/
  pin-api vocabulary); gerak=tahan dari==ke; anchor real name +
  label/inset evidence; ST-37 missing lag HELD render + lag-row
  unification (0.8s still passes without efek-row WARN); unknown
  efek / untimed troops/pop-up no longer fill the empty gap;
  wrong-typed input readable FAIL, no traceback; real-manifest
  fixture path fixed (result/, composite HELD probe now runs);
  filler creator/scripts/isi_field_shotplan.py + one proof block
  result/shot-manifest/20261226-...-blok-bukti-pengisi-v1.0.0.json
  (repo-documented Baghdad fixture beats, NOT a real production
  block; sheet HELD on composite base + recorded asset gaps).
  Fixtures 3/3, probes 78/78 (04-G regression), filler test 11/11.
- Why: locked §1A/§1B/§1D/ST-37 rules could still be violated
  without a FAIL (Opus: fit as contract, not yet as pre-render
  gate). Minor: new contract fields + gate severity on already
  locked rules; no new taste rule locked.

## [2.1.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan contract), applying the
  Opus bedah shot-plan/raw-asset report A1-A6
  (20261226-opus-bedah-shot-plan-raw-asset.md) at HEAD ca057ed.
  Not committed/pushed by this lane.
- What: efek[] internal-beat contract (mulai/target/redup[]/
  keadaan_akhir, mode derived from jenis, never typed); longest
  empty gap measured from efek mulai (head/interior/tail) replacing
  effect-count empty-map check; jangkar_lokasi{nama,jenis,cara_baca}
  FAIL when missing/empty/invalid on map beats (environment §1B
  locked); gerak=tahan needs no zoom.kata_pemicu; furniture[]
  declared per map beat and checked against environment §1A
  (banner war/micro or with troops FAILs; undeclared WARNs NOT
  MEASURED); fungsi_kalimat visual-choice table + keluarga_data
  (five data families, alasan_visual on deviation); one sync
  tolerance table per kind (cut +0.3..+0.8s [TEST] WARN, efek entry
  -0.5..+0.6s/content <=1s [TEST] WARN, still/data lag >1s FAIL
  [LOCKED ST-37], 05 onset pointed to). G-SHOT items 22-24 added,
  4/5/17 revised. Fixtures: 3/3 + probes 43/43 (04-F = 18 new).
- Why: the rules had absorbed the four-style lessons but the data
  contract had no fields for zoom anchor, furniture state, or
  internal-beat content, so the gate could not check them (Opus
  A1-A6). Severity follows the underlying rule: [LOCKED]
  §1A/§1B/ST-37 violations FAIL; [TEST] contract fields/figures
  WARN and never hold the gate until Skipper locks them. Minor
  bump: new contract fields/rules added; a manifest without a
  named zoom anchor was already non-compliant with locked §1B.

## [2.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:41 WIB (shot-plan folder still mixed; a skill folder holds
  only creator/, review-qc/, result/).
- What: the 9 migrated v1 classification catalogs
  (beat-shot-grammar, visual-choice, vo-trigger-timing,
  zoom-levels, rel-transitions, contact-sheet-review,
  shot-manifest, motion-thesis-effects, raw-asset-dependency)
  and their CLASSIFICATION.md index moved into result/ by kind;
  tests/ moved to review-qc/tests/; stray .gitkeep removed.
  Skill folder now holds only creator/, result/, review-qc/
  (plus SKILL/VERSION/CHANGELOG/README). References updated
  (SKILL.md, README.md, fixture runner path, motion adapter
  fixture paths); ownership checker now FAILs any other folder
  in 04-shot-plan. Fixtures: shot-plan 3/3 + probes 25/25,
  ownership 17/17.
- Why: same canonical layout Skipper ordered for raw-asset
  23:32 WIB — migrated material is a result, not a fourth room.
  Major bump: paths changed.

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 9 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): beat_map.py, gabung_config.py, konversi_data_shot_ep2.py, siapkan_prolog.py, test_audit_shotplan_qc.py, test_beat_map.py, test_gabung_config.py, test_konversi_data_shot_ep2.py, test_siapkan_prolog.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.2.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  21:28 WIB, applying the Opus + Gemini four-style review
  (map-based / Fern / Vox / Atlas classic, measured deconstructions
  in `reference/episode/umum/`).
- What: [TEST] scene cuts slow, internal visual beats ordered one action per VO trigger word, simultaneous-action exception for contact, empty-map duration reported separately from shot duration, Fern/Vox cut rates rejected for Atlas texture.
- Why: Skipper ordered both reviewers' suggestions applied, in
  Gemini's priority order (data-sheets, shot-plan, motion stepped,
  ink trail last), all as [TEST] with Gemini's modifications; no
  locked rule changed, no score, no new gate. Minor bump: new test
  rules added.

## [1.1.0] - 2026-12-25

- Who: Kowalski (subagent lane pendalaman shot-plan), on Skipper's
  order 2026-12-25, from research report
  `riset-pendalaman-shot-plan-20261225.md` §4–§6.
- What: [TEST 2026-12-25] creator synthesis beegnyc trial + open
  source (agent-video-editor/iart-ai MIT, Mayer lab medians, ideas
  only from GPL sources): closed join-reason vocabulary + eye anchor,
  one map question, spoken-only place labels, continuous-zoom
  orientation chain + label reading floors (both formulas recorded,
  never averaged) + route-at-sentence-speed, graphic-never-empty lag,
  name-before-mechanism, pacing distribution reported (no score, no
  target), non-Rel transition grammar + deletion test, optional
  manifest fields + timed animatic, data-motion congruence. G-SHOT
  items 15–21 added WARN/manual only (15–18 in checker, 19–21 manual);
  §6 rejections recorded in `creator/support/superseded.md`.
- Why: deepen shot-plan auditability (join reasons, labels, pacing
  evidence) without touching any [LOCKED] rule, deciding any pending
  taste/furniture verdict, or adding a score. Minor bump: new [TEST]
  rules + gate items, no locked meaning changed.

## [1.0.2] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: [TEST] gate items WARN (effect kata_pemicu, teks_layar/efek.data codes, frame_km vs kanvas, alasan_zoom); troops deduped to 05 constraint pointer; Rel home statement; CLASSIFICATION stale banner to selection ledger.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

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
