# Changelog — motion



## [1.48.16] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: test_mask_panel menyebut episode; test_beat_data memasang `akan_diganti` di aset ujinya sendiri.
- Why: data wilayah episode 3 membuat episode tidak lagi tunggal; penguncian 2027-01-01 mengganti nama tanda `akan_diganti` di manifest data-sheets.
- Cara: kedua tes dijalankan ulang, lolos.

## [1.48.15] - 2027-01-01

- Who: Claude Sonnet 5.6; disetujui user 2027-01-01.
- What: wash negara yang disebut di akhir baris VO menyala lebih awal (plan_ke_beat.majukan_wash) supaya terlihat penuh 2 detik; urutan bergantian tetap.
- Why: pada shot plan episode 1, banyak wash tampil penuh di bawah 2 detik, sebagian tidak sempat penuh.
- Cara: tes di test_pratinjau_dan_cepat.py. Wash kini bisa muncul sebelum namanya diucapkan.

## [1.48.14] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: nama samudra memudar saat label alam menulis nama yang sama; pratinjau hanya memperingatkan dobel bila keduanya tergambar di frame yang sama. Peringatan "kamera diam" menghitung `hanyut_sampai_detik`.
- Why: "Atlantic Ocean" dan "Indian Ocean" bisa tertulis dua kali; kamera yang masih hanyut dilaporkan diam 5,7 detik.
- Cara: tes di test_pratinjau_dan_cepat.py. Pratinjau penuh 191 beat belum diulang (rekaman VO tidak ada di PC ini).

## [1.48.13] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: adapter menolak beat yang `mask[]`-nya terisi tetapi ada negara di `deklarasi_warna.wash` yang tidak masuk. `mask[]` kosong tetap jalan (S9), sekarang diperingatkan dengan nama negara, dan render_blok menampilkannya.
- Why: wash yang direncanakan hilang tanpa pesan.
- Cara: ditemukan saat memeriksa laporan wash prolog yang tidak digambar. Prolog itu dirender skrip di luar repo, jadi perubahan ini baru berlaku bila prolog lewat render_blok.
- Periksa: `python skill/05-video-creator/motion/tests/test_plan_ke_beat.py`.

## [1.48.12] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: render_blok menolak dua shot-manifest blok sama bertanggal sama (seri 0.x lawan 1.x); pilih dengan --plan.
- Why: audit E16.

## [1.48.11] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: audit B15: LABEL HILANG membuat lembar uji keluar 1; cek pratinjau beat peta tetap jalan di jalur lembar.

## [1.48.10] - 2027-01-01

- Who: Claude Sonnet 5.6; disetujui user 2027-01-01.
- What: deklarasi data mencatat kutipan.
- Why: keputusan 10 dan 13.

## [1.48.9] - 2027-01-01

- Who: Claude Sonnet 5.6; persetujuan Skipper 2027-01-01.
- What: camera-rules/checklist: gerak dideklarasikan sebagai zoom km (`dari_km`/`ke_km`) + jenis gerak; adapter_04_05 meneruskan `kutipan` ke state kutipan.
- Why: selaras `frame_km` wajib numerik dan state_check.

## [1.48.8] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: deklarasi render mencatat efek_tergambar (detik frame pertama + kata pemicu plan) dan verifikasi kutipan bila dinyatakan; piksel tidak berubah.
- Why: persetujuan Skipper 2027-01-01 (berkas gate FINAL dari pipeline).

## [1.48.7] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: kunci_blok.py mewajibkan penanda _BLOK (FINAL blok).
- Why: persetujuan Skipper 2027-01-01 (review R01, R06).

## [1.48.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: perbaikan dokumen: kapan pratinjau jalan, batas --serentak, perintah constraint_check.
- Why: deep review.

## [1.48.5] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: catatan render tambahan untuk QC (piksel tidak berubah).
- Why: audit kode kelompok C dan rancangan QC.

## [1.48.4] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: kunci_blok.py mengirim blok terkunci ke 09-block-result; metadata piksel per frame dicatat di deklarasi render.
- Why: audit kode kelompok C dan rancangan QC.

## [1.48.3] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [1.48.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 (audit kode, kelompok D).
- What: movement dan war_anim memakai nama baru modul (micro_dot -> troop, symbols -> banner_troop; dulu blok pasukan war/micro tidak bisa digambar); kamera_world tidak crash karena api_world warisan.
- Why: skrip gagal di clone bersih.

## [1.48.1] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: render_blok --mode final menolak pelanggaran model blok.
- Why: audit kode 2026-12-31.

## [1.48.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Kepadatan label minimum 12; aturan wajah ikut 30 Des; checklist label ramp, blok menghadap sasaran, base palet v4.
- Why: aturan basi atau saling bertentangan.

## [1.47.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perender menolak kartu di peta yang tidak ditandai `tanpa_halo` di MANIFEST 03.
- Why: kartu berhalo berulang kali terpakai.
- Tests: tests/test_kartu_tanpa_halo.py.

## [1.46.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perender menyalakan sungai pada beat `sungai_lebar`.

## [1.45.1] - 2026-12-31

- Mask wash perkiraan: isinya penuh, hanya pinggirnya lembut (wilayah kecil tidak pudar).

## [1.45.0] - 2026-12-31

- Who: Claude Sonnet 5.6; review klip 2026-12-31.
- What: area wash perkiraan bertepi lunak tanpa garis; nama tidak digambar bila terpotong tepi frame; chip pembuka mengikuti tahun beat.
- Why: "Karakorum" terpotong di tepi (blok 3 2:12).
- Juga: render uji bawaan = lembar kontak per shot (`lembar_uji.py`, `render_blok.py --video` untuk video); aturan di motion-rules (keputusan user).
- Tests: tests/test_label_tepi.py, tests/test_lembar_uji.py.

## 2026-12-30 wash telat

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "cari yang lain, biar tidak terjadi", lalu "1".
- What: pratinjau memeriksa lama wash terlihat dan nama yang telat tampil. Plan blok 6: kamera beat ber-wash (dan B6-12) berhenti di detik 2,9.
- Why: wash blok 6 cuma terlihat penuh 0 sampai 1,1 detik; pratinjau lama hanya mengecek wash pernah menyala.

## 2026-12-30 efek_beat: tidak dipindahkan utuh

- Renderer sah hanya menggambar wash (lewat areas[]). highlight dan label-stagger belum; efek_beat.py dipensiunkan setelah keduanya ada. Sumber: Skipper "lakukan semuanya sesuai rekomendasimu".

## [1.45.0] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "perbaiki repo dan aturan ini".
- What: aturan render (constraint-rules "Render: serentak, pratinjau, ukur"); `pratinjau.py` baru; `render_blok.py` mempratinjau beat peta sebelum render penuh (`--pratinjau`, `--tanpa-pratinjau`); info frame menambah `label_teks`.
- Why: render blok 6 makan 30-45 menit dan cacat (label hilang, wash tidak ada, sisi buram) baru ketahuan sesudahnya.

## [1.44.0] - 2026-12-29

- Who: Claude (sesi cloud, blok 4), Skipper 2026-12-29: 17:07 WIB "terlalu banyak hening di openingnya"; 17:13 WIB "ini gak lebih baik menggunakannya pada map world zoomed?"; 17:25 WIB "oke boleh, kunci" (baris 1 sampai 3 blok 4); 17:52 WIB "Kunci banner"; masuk main atas 18:48 WIB "Setuju semua".
- What: jejak banner `laju: rata` (paling cepat 260 px/detik), `henti`, `lengkung`, `busur_balik`; wash `lanjutan` diteruskan dari beat sebelumnya; still `bidik` dan `persen` [UJI]; chip tanggal di war/micro kini tergambar, kecuali di prolog yang terkunci; simbol muncul di kata pemicunya. Tanpa kolom baru, jejak, wash, dan still sama seperti sebelumnya.
- Why: kebutuhan blok 4 baris 12 sampai 15; chip dulu hilang tanpa pesan.
- Tests: motion/tests/test_plan_ke_beat.py (chip, prolog tetap), motion/tests/test_jejak_banner.py (bawaan tidak berubah, laju, wash lanjutan).

## [1.43.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 17:34 WIB: "oh iya di trebuchet dll bisa gak dipakai? di raw asset ada"; 17:35 WIB "Boleh", atas aturan trebuchet boleh muncul di pengepungan yang sumbernya mencatat alat itu [LOCKED]. Rupa dan geraknya: 17:50 WIB "boleh, kunci" [LOCKED].
- What: Adapter dan renderer menggambar mesin-kepung di beat bergerak; ponton, tanggul, ikon, dan banner tetap ditolak di sana.
- Why: kepung-rules "Mesin kepung di beat bergerak".
- Tests: kepung/review-qc/tests/test_kepung_pakai.py (sumber, waktu, letak, gambar; lulus dan gagal), test_kepung_renderer, test_gerak_peta.

## [1.42.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:17 WIB: "Aku ingin pada map micro dan map war diperdalam animasi codenya. Tapi yang tidak rentan eror" dan 16:18 WIB "Boleh lakukan dan tambahkan"; 17:10 WIB "terlalu cepat pergerakannya, dan juga arah sudut miring block pasukan aneh. tidak searah menghadap target (castle) atau pasukan)"; ukuran: 17:25 WIB "oke boleh, kunci" [LOCKED]. Arah, kecepatan: 17:34 WIB "video uji mu keduanya oke" [LOCKED].
- What: Adapter dan renderer war/micro menggambar enam gerakan per frame, langsung dari detiknya. Beat tanpa kolom baru lewat jalur lama, dengan ukuran blok baru kecuali prolog.
- Why: troop-rules "Gerak peta".
- Tests: motion/tests/test_gerak_peta.py 22 kelompok (lulus dan gagal per gerakan); prolog versi 2 P-04 sama per piksel sebelum dan sesudah.

## [1.41.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: `catatan-render.json` mencatat commit sebelum render dimulai (dulu sesudahnya) dan folder tempat perintah dijalankan.
- Why: Repo berubah selama render 15 menit, jadi commit yang tercatat bukan yang dipakai.
- Tests: test_catatan_kerja. Blok 5 dirender ulang dari repo: 12 dari 13 segmen sama persis per frame dengan klip UJI 16:05 WIB; B5-06 beda karena segmen klip itu dibuat sebelum waktu nyala sungainya dibetulkan 0,11 detik.

## [1.41.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: Adapter menahan aset tanpa `catatan_kerja` lengkap di mode uji dan menolaknya di final; `render_blok.py` menulis `<kerja>/catatan-render.json` (siapa lewat `--oleh`, perintah, commit, mesin, naskah, sha256 plan dan tiap segmen).
- Why: Render dan asetnya harus bisa ditelusuri siapa pun yang mengerjakan.
- Tests: test_catatan_kerja lulus; fixture enam tes adapter dilengkapi catatannya, gate tidak dilonggarkan.

## [1.40.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 15:30 WIB: "Aku ganti kartu tokoh pakai 2 ini". Geraknya [UJI], belum dikunci.
- What: Adapter meneruskan kotak_kartu dan label_ai kartu, menolak nama, deskripsi, atau wajah yang tertutup subtitle; sungai_padam mengembalikan sungai ke warna peta dalam 1 detik.
- Why: Kartu kiriman Skipper dan baris 10 tabel narasi.
- Tests: test_kartu_tokoh, test_review_klip_blok5 hijau.

## [1.39.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 11:55 WIB: "full kartu tokoh, dan kartu tokoh di map. Ini akan 2 model berbeda. Kamu fokus membuat transisi dan shot plannya sehingga mulus". [UJI], belum dikunci.
- What: Renderer peta zoom menempel kartu di peta sesudah kamera diam; kartu layar penuh pindah ke samping sebelum nama, jadi nama tidak di belakang subtitle. Tanpa field baru, hasil lama tidak berubah.
- Why: Skipper mengganti desain kartunya sendiri; yang dibuat di sini hanya geraknya. Commit ini berdiri sendiri supaya mudah dilepas.
- Tests: test_kartu_tokoh, test_beat_data, test_review_klip_blok5, test_review_klip_prolog hijau.

## [1.38.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 14:46 WIB: "Revisi dikit untuk positiining dari data sheet. Jangan menyentuh bagian gulunagn. Dan fontnya terlalu besar. Minta juga deskripsi sehingga bagian deskripsi tidak terlalu kosong".
- What: adapter membawa kartu.deskripsi
- Why: bingkai scroll kosong
- Tests: test_scroll_deskripsi.py (8 border), test_beat_data, test_angka_tampilan 33 angka

## [1.38.0] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: blok bergerak per frame, bingkai_px, pelat AI diam, area padam tidak melubangi penggantinya
- Why: review klip prolog
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka

## [1.37.1] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus creator/scripts/block_engine.py, tests/test_movement.py, tests/test_rigging.py, tests/test_selera_gerak.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [1.37.0] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: layar beku diukur dari frame jadi dan ditolak di final; still, scroll, lembar bergerak 4%; sungai_sorot; banner pihak yang jatuh ikut padam; pemicu dihitung sejak suara mulai; render_blok mengisi waktu kata
- Why: lima catatan review klip blok 5 dan temuan subtitle
- Tests: test_review_klip_blok5 7/7, test_prolog_versi_2, test_plan_ke_beat PASS

## [1.36.0] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 12:29 WIB ("boleh betulkan, kamu review juga kalau ada yang lain perlu dan bisa ditambahkan") dan 12:31 WIB ("Tambahkan ketiganya").
- What: wash padam tepat di kata VO (kata_pemicu_hilang, batas 2-5 detik tetap); satu baris VO boleh dibagi dua beat; kota sejak zoom menengah (tampil_sejak_span); blok mengepung; syarat 23 label tidak lagi mengenai war/micro; war/micro dinyatakan 'cut', sebelumnya 'still' sehingga selalu ditolak renderer.
- Why: prolog versi 1 terkunci tidak dihapus; versi 2 = data peta benar + tiga tambahan berizin
- Tests: test_prolog_versi_2 4/4; gate 04 atas plan versi 2: 0 FAIL, sisanya HELD aset UJI

## [1.35.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: pembuka empat fase tanpa world tidak gagal; kota tujuan jauh (Delhi, Dali) tetap di layar saat zoom; kota tak dikenal ditolak di --cek
- Why: Uji clone kosong dan dua blok lain (17 Konstantinopel, 2 Dali), 2026-12-29.
- Tests: test_kamera_panel, test_pembuka_blok_layar_penuh, run_e2e_fixture PASS; frame prolog identik dengan 06519ae

## [1.35.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: label_alam.py (nama alam per level zoom), sungai dan jalur yang disebut menyala, garis disibak di bawah nama; test_penanda_uji ikut urutan pembuka baru
- Why: Skipper 12:04-12:10 WIB: peta terasa kosong, nama alam tidak terbaca di tiap zoom, dan kota tidak dicek faktanya.
- Tests: test_penanda_uji, test_plan_ke_beat, test_rel_prolog PASS

## [1.34.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Menerima pembuka blok tanpa peta dunia bila beat berikutnya bukan peta (rel_blok.urutan_sah).
- Why: Ikut rel-timeline.
- Tests: test_sisa_aset, test_pembuka_blok_layar_penuh, test_preflight_plan PASS

## [1.34.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Blok pasukan dan legend digambar di beat war/micro.
- Why: R-11.
- Tests: test_sisa_aset (tes_troop_dan_legend), fixture 04, troop, environment PASS

## [1.33.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Pelat AI generated ikut pojok kartu selama pembuka; renderer menolak tulisan yang terpotong; preflight menyebutnya.
- Why: Skipper 2026-12-29 11:44 WIB ("Itu wajib").
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [1.32.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Beat data digambar jadi video; render_blok.py (preflight per blok, render serentak, lanjut sesudah gagal); cek Sonnet 1-9 selalu jalan di adapter.
- Why: R-04, R-42, R-45.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [1.31.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Syarat sekuens yang tidak butuh menggambar frame (kepadatan label, georeferensi, kamera, timing, Sonnet 1-9) jadi satu fungsi `cek_sebelum_render` yang dipanggil renderer dan adapter; bbox jalan wajib cocok dengan aset.
- Why: Empat beat peta lolos gate 04 dan adapter lalu baru ditolak renderer.
- Tests: test_plan_ke_beat, test_peta_diam_zoom_pelan, test_mask_panel lulus.

## [1.30.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Peta diam satu panel dirender (gerak=tahan); beat war/micro jadi segmen .mp4 dengan zoom pelan (render_beat_peta_mp4, zoom.skala_akhir 1,0-1,10, bawaan 1,04 UJI). label-ai berstatus lewat-kredit. Path aset dari manifest relatif kini mutlak, jadi beat.json bisa dirender dari folder mana pun.
- Why: Keputusan Skipper 2026-12-29 10:37 WIB (R-18, R-02, label AI). Jebakan path ketahuan saat merender dengan --asset-manifest relatif.
- Tests: motion/tests/test_peta_diam_zoom_pelan.py, test_plan_ke_beat.py

## [1.29.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: _RelBlok: semua kartu yang terlihat di pembuka blok digambar dari still aslinya (rel_blok.tetangga dari adapter) beserta garis tepi dan leader line; kotak tahun digambar di semua fase (rentang tahun episode dari data episode, atau tahun_layar beat). plan_ke_beat: _kartu_tetangga mencari still-card tiap kartu collage di manifest 03; kurang atau belum dikunci = HELD, final menolak.
- Why: Render uji dengan aset asli: kartu tetangga buram (piksel collage diperbesar sekitar 7 kali) dan kotak tahun hilang selama pembuka, padahal prolog menampilkannya.
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py (tetangga tajam di semua blok, kotak tahun di semua fase), test_sisa_aset.py (final menolak tetangga tanpa still).

## [1.28.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: _RelBlok: zoom kamera saja sampai kartu penuh atas-bawah, lalu frame_buka membuka potongan ke still landscape; leader line digambar tajam; tepi collage diteruskan. Penanda still card bergaris, kartu collage dipotong dari gambar itu. Beat war/micro --out selain .png FAIL jelas (R-02). plan_ke_beat menolak label negara tanpa plakat dari dataset (R-24) dan melaporkan transisi yang tidak digambar (R-22); kemampuan_renderer memuat TRANSISI dan typography/cue SFX (R-49).
- Why: Koreksi Skipper 2026-12-29 09:53 WIB persis: "jangan still framenya diperbesar, tapi zoom berhentimu ketika screeen menjadi full, atau transisikan ketika udah full diatas dan bawah dari still timeline yang berbentuk kotak cropped lalu menjadi landscape still asli". Rekap R-02, R-22, R-24, R-49.
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py: ukuran dan letak kartu relatif ke collage tetap di semua tile; akhir zoom = awal membuka piksel sama; tengah tidak bergeser; akhir = still landscape; tepi collage tidak hitam. test_sisa_aset, test_penanda_uji, test_preflight_plan PASS. test_kemampuan_renderer PASS.

## [1.27.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: _RelBlok: match-zoom sampai still card layar penuh, still yang sama ditahan, lalu potong langsung ke world. _still_penuh dipakai bersama beat still. Penanda STILL-CARD 2048x1152.
- Why: Keputusan Skipper 2026-12-29 09:34 WIB persis: "ketika ke still card, aku ingin sampai fullscreen, jadi awalan block tetap gambar still".
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py (akhir zoom = still tahan piksel sama; rasio tidak gepeng di semua tile); test_sisa_aset, test_review_opus, test_penanda_uji, test_preflight_plan PASS.

## [1.26.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: grammar_temporal_30s: sisi nama kota dipilih sekali untuk seluruh jalur pan (rencana_sisi_pan) dan banner jadi rintangan lunak bagi nama kota. Zoom dengan span berbeda (termasuk prolog) tidak memakai jalur baru.
- Why: Render percobaan blok 17: nama kota melompat sisi di tengah pan dan menutup banner.
- Tests: tests/test_nama_pan_banner.py 2 tes FAIL di kode lama, PASS di kode baru; B17-01 (zoom) piksel identik lama/baru.

## [1.25.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: buat_penanda_uji.py: aset yang belum ada diganti kotak bertulisan jenis + ID (peta dasar = kertas dengan garis lintang/bujur). Adapter mencatatnya sebagai `penanda` di asal_aset dan mode final selalu menolaknya, walau statusnya diubah jadi LOCKED.
- Why: perintah Skipper 2026-12-29 09:06 WIB: "Jkka butuh still atau image dll. Kamu bisa pakai frame (kebutuhan) misal frame (still) , frame kotak (banner) misalnya".
- Tests: motion/tests/test_penanda_uji.py.

## [1.24.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: render_frame_peta.py: --shot-plan, --gshot-bukti, --vo-manifest, --asset-manifest. Bukti G-SHOT dicek lagi, beat dihitung ulang dari plan + manifest aset dan harus sama persis dengan beat.json; baru sesudah itu deklarasi memuat bukti_final. Tanpa opsi itu render tetap jalan, statusnya selalu UJI.
- Why: beat.json tulisan tangan yang mengaku aset "locked" keluar sebagai segmen LOCKED dan lolos cek FINAL (R-10); mask TEST di wash hilang dari status segmen.
- Tests: motion/tests/test_beat_tangan_final.py (gagal di kode lama, lulus di kode baru).

## [1.23.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: R-14: mask ditempel menurut koordinatnya. Adapter membawa mask_geo (proyeksi+bbox) dari manifest 03, renderer sekuens dan still me-warp mask ke panel; mask Robinson/tanpa bbox, mask yang terpotong di tengah panel, dan bbox plan yang beda dari bbox aset ditolak. Beat still membawa base_bbox.
- Why: mask Robinson satu dunia hanya diregangkan ke ukuran panel Mercator: wash meleset sekitar 285 px dari Baghdad di span 24 dan tidak ada gate yang menangkap.
- Tests: test_mask_panel.py (5 wilayah, letak wash diukur dari piksel): semua gagal di kode lama. Model prolog terkunci tidak diubah; prolog perlu mask Mercator baru, jadi letak wash-nya akan berubah dan perlu mata Skipper.

## [1.22.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: R-17 kamera: komposit panel diurutkan span kasar ke halus (bobot_panel) untuk zoom-in, zoom-out, dan pan; posisi_panel mengikuti kemajuan kamera saat span sama; kamera berlabuh ke pusat panel akhir walau anchor tidak di tengah; anchor per panel yang beda disatukan (panel_satu_anchor); cek_jalur_kamera kini FAIL bila ada bagian frame di luar semua panel (lubang_frame).
- Why: zoom-out memakai panel terhalus sebagai dasar dan pan hanya menggambar panel pertama: 11-30% frame hitam, sementara QC tepi PASS karena hanya mengukur gradien. Zoom-in prolog dengan bbox panel asli: beda maksimum 2 dari 255 (pergeseran sub-piksel), dicek dengan panel sintetis; belum dibandingkan dengan aset asli.
- Tests: test_kamera_panel.py (Baghdad, Konstantinopel, Dali, Reykjavik, Delhi; piksel dibandingkan dengan geografi yang benar): 9 dari 10 kasus gagal di kode lama. Fixture test_grammar_temporal_30s: bbox panel world dibetulkan jadi benar-benar 360 derajat.

## [1.21.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: ffmpeg_pipa.py: satu helper penulis frame ke ffmpeg (stderr ke file sementara, -loglevel error -nostats), dengan batas macet 300 detik per frame (env ATLAS_FFMPEG_BATAS_DETIK; waktu membuat frame tidak dihitung). Dipakai segmen sekuens, Rel/still, bukti banner, blok_renderer, rel_fullscreen_engine, efek_assembly. ffmpeg yang mati atau macet melaporkan sebab aslinya, bukan BrokenPipe atau diam selamanya.
- Why: render pembuka blok macet di PC Windows (temuan uji 2026-12-29): stderr=PIPE baru dibaca sesudah semua frame ditulis; pipa 4 KB (Windows) penuh di sekitar frame 68. Di Linux pipa 64 KB, jadi render video panjang juga bisa macet. Pencegahan diminta Skipper 08:55 WIB: "Preventif ini bisa diantisipasi di code?". Byte MP4 tidak berubah (dicek 6 frame, sha sama).
- Tests: test_ffmpeg_pipa.py: ffmpeg tiruan 1 MB stderr macet di kode lama dan PASS di sini; ffmpeg diam dihentikan; frame lambat tidak dihentikan; Popen stdin=PIPE di luar helper FAIL (dikecualikan dua engine riwayat ber-stderr DEVNULL).

## [1.21.1] - 2026-12-29

- Who: Claude Sonnet, perintah Skipper 2026-12-29 03:31 WIB: "Terapkan perbaikan tanpa vonis, review Sonnet sekali, lalu push". Tanpa commit/push oleh lane ini.
- What: --kode di renderer, jalan.sebelumnya tergambar, tabel still/furniture/wash, deklarasi membawa asal_aset+mode_uji.
- Why: review Opus repo keseluruhan 2026-12-29 (`644a94a`).
- Tests: test_review_opus_20261229, test_sisa_aset.

## [1.21.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 persis: "Aku mau tidur habis ini. Nanti jika ada masukan opus. Kamu terapkan. Dan minta review sekali hasilnya ke sonnet lalu push". Masukan Opus analisa shotplan-vs-rawasset 2026-12-28; hanya rekomendasi tanpa vonis mata yang diterapkan, sisanya tertunda tercatat.
- What: kemampuan_renderer.py tabel satu sumber gate+adapter; adapter melaporkan EFEK-/POPUP-TAK-TERGAMBAR ke not_measured; gabungan ikon sisa-aset + contact/flag panah (contact paling atas troop-banner, guard flag/contact di rel-blok/still/rel-prolog).
- Why: adapter dan gate tidak bisa berbeda diam-diam soal yang tergambar.
- Tests: test_kemampuan_renderer + test_sisa_aset PASS; test_kontak_renderer PASS di worktree panah (sparse di sini).

## [1.20.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: adapter ikon[]/rel_blok/still; renderer menggambar ikon (still + sekuens), render_rel_blok_mp4, render_still_mp4; ikon_gambar.py.
- Why: aset terkunci belum punya jalur pakai yang ditegakkan; mencegah tampil salah ukuran/zoom atau hilang diam-diam.
- Tests: skill/05-video-creator/motion/tests/test_sisa_aset.py (positif + negatif).

## [1.20.1] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: adapter/renderer/grammar memakai flag_izin; block_engine memeriksa ukuran troop vs kastil.
- Why: penegakan fail-closed vonis 20:23.

## [1.20.0+2] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag". Tanpa commit/push.
- What: adapter kontak_tanda[] + renderer menggambar pedang silang (sha256, pusat xy, anti-tindih label, fail-closed); sekuens/rel ber-kontak ditolak; X merah movement/rigging/war_anim/block_engine gagal jelas; test_kontak_renderer.
- Why: tanda contact sebelumnya tidak digambar jalur sah.

## [1.19.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:26 WIB persis: "Aturan pakainya terapkan ke renderer". Tanpa commit/push.
- What: adapter plan_ke_beat simbol kepung -> beat still kepung[]{jenis,aset,aset_ref,xy dari lonlat panel,tinggi,kata_pemicu,vo,zoom_jenis} + asal_aset, aset ter-resolve manifest, beat kontinu ber-kepung ditolak jelas (tidak hilang diam-diam), ford ditolak belum ada aset; renderer render_beat_peta menggambar kepung[] layer troop-banner §1N gabung kanvas banner di atas pin di bawah label, validasi kepung_pakai penuh fail-closed sebelum gambar (kontinu/rel/sekuens, VO tanpa aksi, aset salah jenis, ford, alpha sudut kotor), deklarasi kepung[] apa adanya; tes test_kepung_renderer adapter+renderer sintetis.
- Why: simbol kepung terkunci 2026-12-26 sebelumnya tidak digambar renderer sah dan hilang diam-diam di adapter.

## [1.18.9] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:22 WIB persis: "Pernaiki lagi". Tanpa push.
- What: jalur still render_frame_peta.py menjalankan validasi PARTIES coa_id/sumber_coa (checklist CoA wajib, Mamluk berlabel coa FAIL) dan anti-tabrakan warna kain atas layer terbuka (kain/CoA bertabrakan FAIL), sama dengan sekuens/gate 04/adapter; tes negatif still Mamluk/tanpa-checklist/kain-merah di test_render_frame_banner.
- Why: catatan tersisa review ulang Sonnet — renderer still hanya cek CoA centered/margin, banner bertabrakan atau sumber salah bisa lolos frame still.

## [1.18.8] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:42 WIB persis: "Perbaiki" (lane C kategori 6 flag). Tanpa push.
- What: fixture asset-manifest plan_ke_beat id/path shield ikut nama baru 20261226-baghdad-shield-<party>-flag-coa-alpha.png.
- Why: nama lama icons-tokens kategori terhapus dibetulkan lane C flag.



- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: B4/C1 adapter plan_ke_beat + renderer grammar _sprite_banner_nama + jejak_banner.validasi_banner_unit mencocokkan coa_id/sumber_coa PARTIES; tes negatif banner-nama + jejak Mamluk.
- Why: renderer memilih shield dari party tetapi coa_id/sumber hanya dicek tidak kosong/kategori.
## [1.18.6] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:26 WIB persis: "Betulkan". Tanpa push.
- What: adapter plan_ke_beat + renderer grammar/jejak_banner menolak banner tanpa sumber_coa coa|flag; tes negatif.
- Why: renderer tidak menerima beat yang bahan sumber CoA/flag-nya tidak dinyatakan.

## [1.18.5] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:19 WIB persis: "Denah castle, jangkar dan bintang emas ini kan emang udah dihapus. City pin ini bukannta sudah dipakai ya?"; 17:20 WIB persis: "Oke hapus. Hapus juga raw asset fire pin ini". Tanpa push, paket siap push menunggu perintah Skipper.
- What: fixture asset-manifest plan_ke_beat entri pin jadi id file pin asli LOCKED cermin manifest city-pin; test_plan_ke_beat assert aset_ref pin bukan dummy.
- Why: adapter/renderer membuktikan pin contoh prolog menunjuk aset asli terkunci.
- Tests: fixture city-pin/pin-api + test_plan_ke_beat + recheck 3x di laporan paket.

## [1.18.4] - 2026-12-28

- Who: Kowalski, vonis kunci Skipper 2026-12-28 17:15 WIB persis: "Oke kunci dan push" atas contoh banner-nama country label +20% klip sha256 95874f5ae76af3ef9668ab309fddb925540454478304ee740ee8fa9bd744699f.
- What: renderer _sprite_banner_nama + adapter plan_ke_beat TERKUNCI; ukuran plakat +20% dari ukuran 50% (prolog 336/270/336px) terkunci.
- Why: propagasi kunci ke skill/shot-plan/renderer/gate/QC + recheck 3x; set banner kain 87 file tetap UJI belum terkunci asetnya.

## [1.18.3] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 16:52-17:06 WIB: banner-nama dipakai sebagai country label world map zoom, plakat 50% lebih kecil lalu dibesarkan 20%, raw asset banner di-link ke positioning nama negara sebelumnya mengganti font teks polos. Tanpa push, contoh +20% UJI menunggu vonis mata.
- What: grammar_temporal_30s _sprite_banner_nama via banner_name.compose di positioning label negara; plan_ke_beat meneruskan banner_nama + asal aset; tes test_banner_nama_country_label.
- Why: country label terbaca sebagai plakat + CoA di positioning label negara yang sama; wilayah/laut tetap teks polos; lebar prolog 336/270/336px di data label lingkup L.

## [1.18.2] - 2026-12-28

- Who: Kowalski, Vonis Skipper 2026-12-28 16:44 WIB persis: "Aturannya juga. Penggunaan banner type harus udah checklist dengan COA nya dan pastikan unit dengan bannernya konsisten sepanjang episode. Dan harus berbeda antara unit 1 dan lainnya. Jkka ada 2 unit dari negara atau vassal yang sama pastikan colour benderanya sama namun logonya beda"; lalu "Push dong dan beri catatan" 16:44 WIB.
- What: jejak_banner.validasi_banner_unit + tes negatif lima kasus.
- Why: banner type terchecklist CoA, konsisten per unit sepanjang episode, berbeda antar-unit, negara/vassal sama warna sama logo beda; set 87 file tetap UJI belum terkunci asetnya.

## [1.18.1] - 2026-12-28

- Who: Kowalski, Vonis kunci Skipper 2026-12-28 16:42 WIB persis: "Nice kunci" atas klip contoh banner kain jejak dotted dua jenis UJI sha256 608daf7138f9d0347a8589a13f6a1d075c15cbaac65444b345a7b34476bded66 (6,0 dtk 1920x1080@24; (a) Hamadan->Baghdad kota utama, (b) Hamadan->Khuzistan wilayah naskah). Tanpa push.
- What: jejak_banner konstanta 9/31/0,12 angka model terkunci (sebelumnya checker [TEST] 11/44/0,18 di kode, contoh tampil 9/31/0,12); tes mengunci konstanta.
- Why: propagasi kunci ke skill/shot-plan/renderer/QC + recheck 3x; jangan klaim set banner 87 file terkunci.

## [1.18.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 16:32 WIB banner kain + jejak dotted. Desain UJI, tanpa push/render full.
- What: creator/scripts/jejak_banner.py (validasi asal/tujuan, dotted draw-on, ujung=banner) + tests/test_jejak_banner.py PASS. Angka titik [TEST checker].


## [1.17.2] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:17 WIB persis: "Oke terapkan" (preventif Sonnet tidak terlalu spesifik + pendapat Kowalski). Tanpa commit/push.
- What: renderer/adapter subjek+label wajib+prioritas dari data_blok; nama kota blok keluar dari logika renderer.
- Why: uji blok asing membuktikan overfit (13 FAIL gate meminta Baghdad, nol cacat sungguhan); kualitas sama tanpa mengikat blok lain; profil/ belum dibangun, tile tidak diunduh, konflik wash/tekstur/subtitle tidak diputuskan diam-diam.
- Tests: test_blok_asing_overfit, test_checklist_pra_tampil, test_sorot_kota, test_cacat_visual, test_model_30s + render bukti ulang (laporan paket).

## [1.17.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:13 WIB persis: "Kunci ini. Perbaiki reponya juga jika ada". Tanpa commit/push, paket siap push menunggu perintah Skipper.
- What: fixture koordinat/sisi label terkunci; renderer/adapter gate koordinat; tepi lunak tercatat.
- Why: kunci model prolog bukti sha 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd (checklist 28/28, gate 08 nol); propagasi + recheck 3x acuan terkunci.
- Tests: gate/tes terkait + recheck tertulis di laporan paket; aset UJI/TEST tidak ikut terkunci.

## [1.17.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 13:27 WIB persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit". Tanpa commit/push.
- What: renderer menggambar highlighter satu sprite dengan nama + gate per frame + deklarasi label_sorot; cadangan kotak subtitle diperbesar; test_sorot_kota.
- Why: vonis mata Skipper atas bukti 4956d023.
- Tests: tes terkait dan gate; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.16.0] - 2026-12-28

- Who: Claude Sonnet, perintah Skipper 13:26 "Minta sonnet perbaiki sekalian". Tanpa commit/push.
- What: Renderer: gate upscale wilayah, label wajib didahulukan dalam cap 24 dan gagal bila hilang; adapter membawa inventaris_aset/sfx.
- Why: checklist pra-tampil FAIL 4 butir dan gate 08 6 temuan pada bukti c5a837b3.
- Tests: tes negatif cacat + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.15.0] - 2026-12-28

- Who: Claude Sonnet, tugas perbaikan cacat visual prolog. Tanpa commit/push.
- What: Renderer: alpha sungai dipertahankan, komposit_panel, bbox_kamera, tata_furniture, jalan.sebelumnya/bertahan di adapter, hanya_frame, tes cacat visual.
- Why: review ulang bukti 3a49451c vs klip 30s.
- Tests: test_cacat_visual_20261228 + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.14.10] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:31 "Perbaiki mengikuti daftar Sonnet urut nomor 1". Push ditahan, tanpa commit/push.
- What: adapter mewiring sungai_ref/world_furniture/gelombang/sisi/nama pin; grammar pin hanya bersama label alpha sama, nama samping pin, sungai warp kamera, world furniture, pengisi panel berikut feather 28px anti artefak.
- Why: Sonnet membuktikan bukti paket 1 masih beda klip 30s pada nama-pin, sungai, gelombang, label wilayah, wash, artefak, pin, subtitle/chip, world furniture.
- Tests: lihat asal-aset bukti UJI Sonnet 1-9 (gate/tes/render/contact sheet per waktu).

## [1.14.9] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:08 "transisi munculnya kota kota... font nama kotanya... seperti ini juga" + izin lanjut worktree 11:11. Push ditahan, tanpa commit/push.
- What: kurva visual furniture 30s (penting alpha1 sejak world, negara/cerita/jalan 32->25, tambahan 30->24), label kota default samping pin, pin penting kecil di world, halo kota 1px, gate timing deklarasi lama FAIL dua arah, checklist 13 butir transisi-kota-30s, registri cacat q.
- Why: ramp lama salah terhadap visual klip 30s; hanya Baghdad sejak world, kota lain masuk akhir zoom.
- Tests: test_grammar_temporal_30s PASS; bukti klip/contact sheet crop kota/checklist 13 butir di asal-aset UJI.

## [1.14.8] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 10:37 "Samakan P-R ke Mercator dulu sebelum push". Push ditahan, tanpa commit/push.
- What: adapter+renderer rel gate seam P-R Mercator, deklarasi world_proyeksi/tile_world_ref.
- Why: seam proyeksi batas P-R->P-02 hilang; satu sumber DEM Mercator dari tile Rel sampai Baghdad, yang berubah hanya labeling kurva 30s.
- Tests: test_rel_prolog + run_fixtures 04-P seam negatif; bukti klip/contact sheet/checklist 12 butir di asal-aset UJI.

## [1.14.7] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 09:56 "Unduh tile DEM world, Mercator pakai DEM murni". Push ditahan, tanpa commit/push.
- What: bukti P-02 render ulang panel world DEM murni satu proyeksi, label/font kurva 30s, gate satu-proyeksi/flicker/timing PASS.
- Why: satu sumber DEM satu proyeksi leg world->Baghdad, yang berubah hanya labeling persis 30s, tanpa glip-glip.
- Tests: test_render_panel_dem clamp+kompat PASS; gate04 0 FAIL HELD; adapter held17 ditolak0; render P-02 PASS; assembly qc PASS; gate08 jalur/tepi/kontinuitas/timing/satu-proyeksi/flicker nol temuan; checklist 12/12.

## [1.14.6] - 2026-12-28

- Who: Kowalski, koreksi Skipper 2026-12-28 09:25 label/font belakangan + glip-glip + world DEM Mercator "Gapapa" + "yang berbeda harusnya di labelingnya". Push ditahan, tanpa commit/push.
- What: blend kontinu smoothstep frac piramida satu sumber Mercator (bukan jendela 8 frame pop), target anchor geografis pusat kamera, gate satu-proyeksi + timing dua arah di renderer/adapter, resep panel diteruskan adapter.
- Why: tangga beda proyeksi + pop batas panel = glip-glip; zoom bukti 6,0 dtk = label/font belakangan dari 30s 3,0 dtk.
- Tests: test_grammar_temporal_30s (negatif dua arah + satu-proyeksi + flicker).

## [1.14.5] - 2026-12-28

- Who: Kowalski, cacat Skipper 2026-12-28 08:59 WIB zoom tidak smooth + line kota muncul sebelum zoom selesai; model 30s acuan. Push paket 1 ditahan, tanpa commit/push.
- What: grammar span log-utuh satu easing beat, posisi panel dari span frame, batas blend dari span panel, frame_km font/wash span x 93, skala pin 30s, gate kontinuitas/timing di renderer+adapter, info pemetaan_span+alpha_furniture.
- Why: jatah e sama besar per langkah panel = kecepatan zoom patah + road/label penuh sebelum settle; 30s log-linear utuh.
- Tests: test_grammar_temporal_30s + test_plan_ke_beat.


## [1.14.4] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 08:36 WIB "Tajamkan tengah zoom dulu sebelum push". Push ditahan, tanpa commit/push.
- What: renderer panel resolusi native (tidak resize turun ke frame sebelum warp; crop _warp_membesar di piksel native); gate cek_rasio_upscale_zoom model_30s di render_sekuens + adapter plan_ke_beat (lebar_px dari MANIFEST panel_px); target anchor layar lerp panel awal->akhir (target_anchor_layar) dan posisi label/pin relatif anchor per panel diskala span, supaya panel perantara berpusat geser tidak membuat anchor/furniture detour; ambang Robinson world span>=180. Contoh plan P-02 tangga panel 360->120->64->40->24.
- Why: tengah zoom blur warp 15x + detail panel dibuang resize turun; panel perantara dari sumber menajamkan tanpa sharpen/patch dan tanpa inset detail-awal (prototipe detail-awal terbukti patch/ghost, ditolak).
- Tests: test_grammar_temporal_30s + test_plan_ke_beat PASS (tangga lama FAIL gate upscale).
## [1.14.3] - 2026-12-28

- Who: Kowalski, cacat Skipper 2026-12-28 08:20 WIB zoom world->Baghdad ngezoom ke Madagaskar baru berganti ke Baghdad; push paket 1 ditahan, tanpa commit/push/render full.
- What: panel sekuens wajib `proyeksi` (world robinson1920, DEM mercator); grammar_temporal_30s xy_robinson1920 (tabel RX/RY base_map_palet_v4) + xy_dari_lonlat_panel + cek_jalur_kamera (span>60 non-Robinson FAIL, anchor_xy >12px dari proyeksi anchor_lonlat FAIL, anchor layar monoton mendekati anchor akhir FAIL bila menjauh); render_sekuens menolak jalur gagal + info anchor_layar per frame. plan_ke_beat menghitung anchor/label/pin/banner per proyeksi panel dan menolak panel span>60 non-Robinson. Aturan camera-rules.
- Why: anchor Baghdad panel world dihitung Mercator (1196.59,599.84) padahal gambar world Robinson; titik itu di Madagaskar, zoom berlabuh salah lalu lompat. Robinson benar (1173.89,348.32).
- Tests: test_grammar_temporal_30s PASS (anchor Madagaskar lama FAIL, panel world Mercator FAIL, Robinson PASS); test_plan_ke_beat PASS (P-02 panel0 robinson1920 anchor 1173.89,348.32).
## [1.14.2] - 2026-12-28

- Who: Kowalski lane REL, cacat Skipper bukti prolog mulai langsung world. Tanpa commit/push/render full; grammar_temporal_30s/warp_cakupan/gate_aturan tidak disentuh.
- What: plan_ke_beat memetakan peran rel + rel_prolog jadi beat {kode, urutan_prolog, rel_prolog{thumbnail,timeline,world,tile_prolog,tile_rect_collage,map_rect_collage,fase,subtitle,durasi_detik}} dengan resolusi manifest 03 (collage timeline status test = HELD mode uji, final ditolak; beat rel tanpa urutan_prolog persis ditolak FAIL, bukan unmapped). render_frame_peta menerima beat rel_prolog -> segmen mp4 1920x1080@24 bersih subtitle/label UJI (burn-in 07): thumbnail hold -> timeline hold -> match-zoom dua layer satu kamera log-linear ease in-out tile rect -> world non-wash hold; deklarasi urutan_prolog/fase/aset/subtitle_terbakar false/cue SFX momen zoom. Script lama rel_timeline_zoom_ke_world.py (hardcode clone bersih/your_files + bakar subtitle) tidak dipakai apa adanya, geometri kameranya saja dari rect beat. Tes test_rel_prolog + test_plan_ke_beat diperbarui.
- Why: jalur rel prolog putus di adapter (unmapped) dan renderer tidak punya segmen rel, sehingga bukti mulai langsung world.

## [1.14.1] - 2026-12-28

- Who: Kowalski lane BLEND, cacat Skipper frame 4s bukti prolog (kotak inset panel span24 kanan atas). Tanpa commit/push/render full; file lane rel/gate08 tidak disentuh.
- What: grammar_temporal_30s tidak lagi blend_langkah panel berikut sepanjang frac zoom; di luar jendela base = warp panel kini saja, settle akhir = panel terakhir utuh. Blend coverage panel berikut hanya jendela 8 frame setara sebelum batas langkah panel internal (>2 panel, faktor_blend_batas_panel) dengan coverage feathered; jendela 7 frame awal/8 frame akhir tetap full-frame ke panel tetangga utuh. Info per frame (masuk deklarasi info_perubahan render_frame_peta) memuat blend_panel_berikut_faktor + tepi_panel{maks_gradien_coverage,ambang_gradien_coverage,status,jendela,batas_panel} supaya gate 08 bisa menolak tepi keras. Konstanta BLEND_AWAL/AKHIR_ZOOM_FRAME diimpor dari model_30s (satu rumah). Aturan dipropagasi camera-rules.
- Why: blend sepanjang frac menampilkan panel berikut sebagai inset bertepi kotak keras di tengah zoom; model 30s hanya blend ujung 7/8 frame.
- Tests: test_grammar_temporal_30s PASS — frame tengah zoom frac~0,5 (2 panel) nol piksel inset panel berikut + tepi gradien 0 PASS, jendela batas panel (3 panel) gradien 0,0321 <= ambang 0,08 PASS, settle akhir panel terakhir utuh; test_warp_cakupan PASS (feathered 0,0137 PASS, coverage keras sintetis 1,0 FAIL QC).

## [1.14.0] - 2026-12-28

- Who: Kowalski Lane B, paket 1 engine komponen B (rencana 2026-12-28); lima vonis terkunci Skipper 07:03 WIB jadi dasar. Tanpa commit/push/render full.
- What: plan_ke_beat.py baru (plan 04 geometri + kata_ts VO 02 + manifest aset 03 -> beat JSON sekuens kontinu/still war-micro render_frame_peta): xy_panel/anchor_xy Mercator dari lonlat+bbox, span dari bbox, subtitle gap-fill, chip tahun_layar+carry-forward dinyatakan+chip_tengah, areas mask_ref+deklarasi_warna, disebut_vo_detik kata_ts (+estimated dinyatakan), resolusi path manifest 03, asal_aset per beat. Menolak label <23, overlay >5%, base komposit/plain tier, aset superseded/tidak ada, bukti G-SHOT tidak cocok (exit 1), final tanpa bukti; mask TEST/banner UJI/panel uji HELD FINAL dan hanya jalan mode uji berlabel; beat tahan HELD (keputusan Skipper terbuka), banner sekuens NOT MEASURED dinyatakan (still rename layer*_ref). Tes test_plan_ke_beat + fixtures dummy (panel Lane A belum ada). Konstanta label kaya lokal TODO pindah model_30s (milik Lane A paket ini).
- Why: adapter_04_05 tidak menghasilkan beat JSON renderer; jalur plan->renderer putus di geometri yang tidak bisa dihitung dari plan lama.

## [1.13.6] - 2026-12-28

- Who: Kowalski lane B, lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: grammar_temporal_30s FPS impor FPS_KANONIK model_30s, timing_wash hilang sejak wash penuh (fade mulai penuh+hilang_setelah, bukan penuh+0,5 hold+hilang), subtitle tidak dibakar default hanya mode_uji; render_frame_peta validasi fps 24/jalur/subtitle/status di pintu render + --mode-uji + deklarasi fps/jalur_renderer/subtitle_terbakar/wash timing/mask TEST/banner UJI; camera-rules lima vonis. Tes grammar + banner render.
- Why: jalur sah ep2+ dan pemilik burn-in subtitle kini terkunci, bukan tertunda.

## [1.13.5] - 2026-12-28

- Who: Kowalski, temuan Skipper 2026-12-28 06:36 WIB pin/label/jalan kegeser pada klip bukti UJI. Tanpa commit/push/hapus/render full; lima vonis tertunda.
- What: cek_georeferensi_beat + xy_dari_lonlat Mercator + _warp_jalan bbox per frame di grammar_temporal_30s; jalan tanpa bbox FAIL, pin/label ber-lonlat kegeser >12/24px FAIL; aturan QC camera-rules. Tes pin linear lama FAIL, Mercator lolos, node jalan mendarat di kota.
- Why: jalan tactical ditempel statis full-frame di atas panel bbox lain (+80px timur settle akhir), pin/label proyeksi lat linear (10-17px utara).

## [1.13.4] - 2026-12-28

- Who: Kowalski, perintah Skipper 2026-12-28 06:23 WIB "Unduh font chip dari LFS, render ulang buktinya". Tanpa commit/push/hapus/render full; lima vonis tertunda tidak dikunci.
- What: font chip AlegreyaSans-Bold kini ada di repo (objek LFS history, sha256 = oid a3055a18…, OFL 1.1 menyertai); komentar BELUM ADA di grammar_temporal_30s diperbarui, perilaku gagal-jelas bila font hilang tetap. Klip bukti UJI dirender ulang lengkap chip+subtitle.
- Why: bukti paket tanpa-vonis sebelumnya parsial tanpa chip/subtitle.
## [1.13.3] - 2026-12-28

- Who: Kowalski lane C (teks/contoh), paket tanpa-vonis review Opus; Skipper 05:49 WIB "Boleh, lanjutkan proses repo itu".
- What: camera-rules P2: klausul label masuk sesudah zoom berhenti dihapus (superseded ramp §1O), chip tahun selesai 20:03 lihat §1O.
- Why: teks/contoh basi mengajarkan hal yang sudah digantikan; lima vonis tertunda tidak dikunci.

## [1.13.2] - 2026-12-28

- Who: Kowalski lane B (renderer), paket tanpa-vonis review Opus repo keseluruhan disetujui Skipper 2026-12-28 05:37 WIB. Lima vonis tertunda tidak dikunci (FPS/jalur sah/pemilik subtitle/titik hitung wash/status mask+banner tetap).
- What: P1-1 ramp label persis §1O (sungai/laut/geo 52->37 fade-out 17,5->13,5; set tactical 18,5->14; bersama alpha maks; morph posisi/rotasi/diameter pin span 19->13,5; jalan region fade-out + tactical) + renderer FAIL label tergambar <23 pada frame settle frame_km<8000. P1-2 konstanta chip AlegreyaSans-Bold 38 outline (138,106,59) shadow 4/5 + subtitle Alegreya 24 y981 h48 r10 lebar+52; font chip BELUM ADA di repo (pointer LFS history saja) sehingga chip gagal jelas, tanpa fallback diam-diam. P1-4 jalan lewat jalan_rgba layer sungai-jalan, satu komposit wash/non-wash. P1-5 blend 7/8 sesudah settle awal + sebelum settle akhir. Teks jalur sekuens dibetulkan (--beat ... beat berisi sekuens).
- Why: renderer menyimpang dari §1O/§1N (label hilang di zoom dekat, jalan di layer troop, blend di dalam settle mencampur gambar sama, chip/subtitle salah font).
- Tests: test_grammar_temporal_30s PASS (label settle 24/24, beda piksel blend 8,31/13,49, gate miskin + font chip FAIL jelas), test_render_frame_banner PASS, CLI sekuens label miskin/chip exit 1 tanpa mp4.

## [1.13.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Sisa fire KEY/CAM/CON: fire-pulse superseded keyframe-rules, content alternates camera-rules tanpa fire, enum legend_symbols constraint tanpa fire/shield + fixture fire-legend-rejected; wash-reveal §1M reveal/giliran/hilang + dunia tint.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.
## [2026-12-27] Grammar temporal 30s diterapkan (Skipper 20:10)

- creator/scripts/grammar_temporal_30s.py + render_frame_peta --sekuens: reveal wash sesudah settle, label ramp span, jalan+pin+kepadatan, settle kamera, chip/SFX menempel momen, wash area VO bergantian hilang. Test test_grammar_temporal_30s PASS.

## [2026-12-27] Audit keputusan sesi (Skipper 20:00)

- render_frame_peta memuat banner layer1+layer2 (CoA centered margin>=8) + pin city-pin dari result repo; test_render_frame_banner PASS. Camera-rules Q8/Q15 basi diperbarui.



## [2026-12-27] Catatan vonis 1-15 + bug mask renderer (Skipper 19:59)

- Camera-rules penunjuk canonical §1O/§1M; mask coverage luar panel 0, tanpa bingkai pucat.

## [2026-12-27] Analisa deep model 30s (Skipper 19:48)

- Camera grammar model 30s dicatat, canonical environment §1O.

## [2026-12-27] Jalur render frame peta (Skipper 18:41)

- creator/scripts/render_frame_peta.py: beat JSON shot-plan
  -> renderer_opsi_c (environment §1M/§1N) -> frame +
  .deklarasi.json; gate FAIL exit 1. Dunia tint saja.

## [1.13.0] - 2026-12-27

- Who: Kowalski, atas vonis Skipper 2026-12-27 16:24 WIB ("Oke. Push").
- What: aturan transisi match-zoom tile prolog Rel Timeline -> world map + script/contact sheet di rel-timeline.
- Why: zoom dari tile prolog harus natural satu kamera, bukan cut/dissolve.

## [1.12.0] - 2026-12-27

- Who: Kowalski (lane B rescan P0 13), atas vonis Skipper
  2026-12-27. Tidak commit/push.
- What: beat.py hapus wajib api/JUMLAH_API (api ditolak),
  crossfade/dissolve antar skala dilarang, region/tactical bukan
  kategori, visual peta wajib frame_km; kamera_world base lama
  tidak dicrop (base render-sumber wajib, upscale ditolak).
  Tes test_beat.py sintetis.
- Why: P0 rescan 13 mewajibkan 11 api dan mengesahkan crossfade.
## [1.11.0] - 2026-12-27

- Who: Kowalski, atas kunci palet v4 Skipper 2026-12-27 15:03 WIB.
- What: camera-rules zoom kontinu prolog: sea/base colour di
  semua pita zoom = resep palet v4 terkunci (environment §1L),
  satu resep world->dekat tanpa lompatan warna laut; sea biru
  opsi B superseded, map lama dihapus.
- Why: gerak zoom tidak menyeberangi resep sea lama.

## [1.10.0] - 2026-12-27

- Who: Kowalski, atas pilihan Skipper 2026-12-27 13:49 + 14:01 WIB, review Opus klip prolog. Tidak ada file dihapus; dua jpg plain-tier modified tidak disentuh.
- What: camera-rules Transitions — join prolog world->zoom menengah terkunci zoom kontinu render sumber (bukan dissolve/crop-zoom PNG ekspor), wash+sea sesudah zoom tidak diubah, layer kota/penamaan/jalan environment §1G/§1H ikut zoom memudar masuk per pita. [TEST] blend ujung hanya kamera diam + IoU mask darat kedua ujung + ukuran furniture renderer supersampled dibagi SS + contact sheet memuat frame tengah blend.
- Why: dissolve antar skala beda meninggalkan bayangan benua; Skipper menggantinya zoom kontinu dan menanyakan kota/penamaan/jalan yang belum tampil saat zoom.

## [1.9.0] - 2026-12-27

- Who: Kowalski (lane perbaikan P0 review ulang Opus 20261227-opus-review-ulang-preventif-prolog), atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: kamera_world.py jalur api ditolak: beat api_nyala/api.nyala atau status nyala/redup ValueError di frame_beat_world/inset_wilayah, titik() keadaan api menolak; kamera + keterangan wash tetap digambar tanpa api.
- Why: jalur kamera prolog lama masih menggambar api nyala/redup + labelnya padahal api dihapus semua [LOCKED Skipper 2026-12-27] (P0-2 ulang).

## [1.8.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: beat.py EFEK cermin efek_beat.JENIS tanpa api-berdenyut (api dihapus semua [LOCKED Skipper 2026-12-27], review Opus P1-10); contoh api di test_selera_gerak diganti pin-spring.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.7.0] - 2026-12-26

- Integrasi lane G: lane D dan lane C sama-sama 1.6.0;
  gabungan dicatat 1.7.0, isi kedua lane dipertahankan.
- Who: Kowalski (lane D2), Opus gate review 612bd25, Skipper
  loop order 2026-12-26 23:05 WIB (no file deleted).
- What: block_engine full render ep2+ requires --shot-manifest +
  --gshot-bukti and verifies the hash-bound G-SHOT PASS via
  shotplan_check --cek-bukti before rendering (sheet-frames/
  --gate probes, ep1 1204 legacy and --legacy-compat exempt).
  Event/city-pin ring drawn gold (city-pin besar ring emas
  locked 2026-12-26), not event colour; event colour stays on
  the label.
- Why: no render step called the shot-plan gate, so a PASS for
  another manifest (or no PASS) could render; ring colour
  contradicted the locked city-pin. Minor: render gate + ring.
- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: engine-executor/pin corrected: v2 copies are INVENTORY, v1 pin executor; block_engine v2 copy refuses direct run exit 2; zoom anchor §1B pointer + checklist row; fixture runner includes adapter_fixtures (pre-existing hidden failure fixed: stale unknown-effect probe, rects level from zoom jenis, sync INCOMPLETE) and prints engine tests NOT RUN; legend shield symbol removed.
- Why: engine v2 must not be claimed canonical without running proof; runner claimed more than it ran (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

## [1.5.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 13 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): beat.py, block_engine.py, kamera_world.py, movement.py, perf.py, rigging.py, selera_gerak.py, test_beat.py, test_movement.py, test_perf.py, test_rigging.py, test_selera_gerak.py, war_anim.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

## [1.4.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  21:28 WIB, applying the Opus + Gemini four-style review
  (map-based / Fern / Vox / Atlas classic, measured deconstructions
  in `reference/episode/umum/`).
- What: [TEST] stepped annotation limited to appearance/progression of simple shapes (line, circle, highlight); map, zoom, and troops stay continuous; Vox 1.2 s cadence is evidence, not a locked rhythm.
- Why: Skipper ordered both reviewers' suggestions applied, in
  Gemini's priority order (data-sheets, shot-plan, motion stepped,
  ink trail last), all as [TEST] with Gemini's modifications; no
  locked rule changed, no score, no new gate. Minor bump: new test
  rules added.

## [1.3.0] - 2026-12-25

- Who: Kowalski (subagent lane), applying the 2026-12-25
  video-creator deepening research report on Skipper's order.
- What: Deepening [TEST 2026-12-25] from the video-creator research report: Van Wijk continuous-zoom path + speed report + label-after-settle (camera), Manim grammar + counter mechanics (keyframe), route-at-sentence-speed (rigging), three-part licence record (constraint); camera rows 10–12, keyframe rows 10–11, constraint row 11; synthesis adopted/rejected recorded per discipline.
- Why: close the gaps the research found (unnamed zoom path, label
  anchor method, rendered-join audit, aligner weight licence,
  explanatory-motion grammar, small-screen readability) as [TEST]
  report-only rules. Locked rules unchanged and winning every
  conflict; no score, no new gate or threshold; beegnyc stays a
  trial proposal, not an Atlas rule. Minor bump: new test rules and
  checklist rows added, no locked meaning changed.

## 1.2.0 — 2026-12-25
- Who: Kowalski (subagent lane B), on Skipper's order 2026-12-25
  (repair steps 2+5 from the Opus whole-repo review).
- What: v1 engine pinned for calls from v2 — `engine-pin.json`
  (repo path `~/workspace/engine-lanjut-20261218`, commit
  `6268ab1383ecc1e0db089d45e752cdeb1da42995`, entrypoints),
  `engine_check.py` existence/version checker (HEAD == pin,
  entrypoints in worktree + pinned tree, `engines/` clean), call
  shape documented in `engine-executor.md`, fixtures added. The
  engine is not moved or copied into v2.
- Why: P0-4 step 5 — stage 05 had no engine and no pinned way to
  call the v1 executor.
## [1.1.1] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Vassal different-colour enforced in constraint_check (declared color, missing/equal FAIL); zoom + empty-map deduped to 04 pointers; dead pointers fixed.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## 1.1.0 — 2026-12-25
- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25 17:12 WIB.
- What: merged camera, keyframe-curve, rigging, constraint into the single function skill
  `motion`; rule files, checklists, gate scripts and fixtures moved
  unchanged, namespaced by former discipline.
- Why: video-creator had grown too fat (ten discipline skills plus
  four pointer folders); slimming by function keeps one rule, one
  home with four skills instead of fourteen folders. Minor bump:
  structure changed, rule meaning did not.

## History before the merge

### Former skill: camera

# Changelog — camera

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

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

### Former skill: keyframe-curve

# Changelog — keyframe-curve

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1+2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0+2] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.

### Former skill: rigging

# Changelog — rigging

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1+3] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0+3] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.

### Former skill: constraint

# Changelog — constraint

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.0.1+4] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.0.0 -> 1.0.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.0.0+4] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
