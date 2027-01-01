# Changelog — video-qa

## [1.26.10] - 2027-01-01

- Who: Claude Sonnet 5.6; disetujui user 2027-01-01.
- What: bingkai putih sudut tidak dituntut untuk episode 2 dan seterusnya.
- Why: keputusan user.

## [1.26.9] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: audit_shotplan_qc: semua temuan gate_aturan dihitung LOCKED (ERROR, bukan WARN).
- Why: sisa audit yang baru sebagian beres.

## [1.26.8] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: audit B1 (gate piksel beat non-peta TIDAK BERLAKU), B9 (checklist TIDAK BERLAKU dibuktikan dari plan), B14 (preflight menyebut deklarasi yang tidak diperiksa), B20 (flag sesudah 1264 TIDAK DIUKUR).

## [1.26.7] - 2027-01-01

- Who: Claude Sonnet 5.6; disetujui user 2027-01-01.
- What: room tone tidak wajib; larangan hening digital total tetap.
- Why: selaras dengan aturan audio.

## [1.26.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: SKILL: placeholder --expect-duration-s ditulis sebagai angka detik dari shot plan.
- Why: deep review

## [1.26.5] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: rentang flag dari profil episode; angka tertulis diganti hasil ukur dari render.
- Why: audit kode kelompok C dan rancangan QC.

## [1.26.4] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: preflight --plan memakai metadata render; jalur kamera diukur dari render; warna pihak dari profil episode.
- Why: audit kode kelompok C dan rancangan QC.

## [1.26.3] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [1.26.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 (audit kode, kelompok D).
- What: preflight menambahkan rumah paket mapstyle; buat_contact_sheet_rel memakai Alegreya dari repo.
- Why: skrip gagal di clone bersih.

## [1.26.1] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: Empat gate terkunci dan wash_warna tidak lagi turun jadi WARN; compare_frames tanpa frame acuan = FAIL; label Baghdad hanya wajib di episode 2.
- Why: audit kode 2026-12-31.

## [1.26.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Render uji 1920x1080 lembar kontak; Robinson ditolak; butir pra-tampil = BUTIR_WAJIB.
- Why: aturan basi atau saling bertentangan.

## [1.25.4] - 2026-12-30

- Who: Claude Sonnet 5.6, 2026-12-30: uji video-qa harus jalan di Windows.
- What: contact_sheet.py meng-escape titik dua huruf drive pada path font drawtext; run_fixtures.py memakai DejaVuSans bila ada, kalau tidak Arial bawaan sistem (label fixture saja), dan mengukur puncak RSS S8 lewat WinAPI di Windows (batas 250000 KB tetap); video_qc.py membatasi thread decoder ffmpeg cek margin ke 4 supaya puncak RSS tidak naik mengikuti jumlah core (28 core: 251524 KB, lewat batas).
- Why: font hanya dicari di /usr/share/fonts, modul `resource` tidak ada di Windows, dan lembar kontak gagal untuk path `C:/...`.
- Tests: tests/run_fixtures.py.

## [1.25.3] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 14:46 WIB: "Revisi dikit untuk positiining dari data sheet. Jangan menyentuh bagian gulunagn. Dan fontnya terlalu besar. Minta juga deskripsi sehingga bagian deskripsi tidak terlalu kosong".
- What: registri abr
- Why: revisi Skipper
- Tests: test_scroll_deskripsi.py (8 border), test_beat_data, test_angka_tampilan 33 angka

## [1.25.2] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: registri abk-abq
- Why: review klip
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka

## [1.25.1] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus creator/scripts/accept_region_v17.py, creator/scripts/ukur_ms_frame_efek.py, creator/scripts/qa_sea_as_land.py, creator/scripts/bukti_perf_layers.py, creator/scripts/bukti_efek_blok21.py, creator/scripts/fallback_baghdad_1258.py, creator/scripts/build_asset_tree.py, creator/scripts/audit_routes.py, tests/test_gate_ep2.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [1.25.0] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: gate 08 membaca layar_beku_detik; registri cacat abc-abj
- Why: cacat klip blok 5 tidak boleh berulang
- Tests: run_fixtures PASS

## [1.24.2] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Menerima pembuka blok tanpa peta dunia bila beat berikutnya bukan peta (rel_blok.urutan_sah).
- Why: Ikut rel-timeline.
- Tests: test_sisa_aset, test_pembuka_blok_layar_penuh, test_preflight_plan PASS

## [1.24.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Aturan label AI dan tes blok asing memakai panel regional berbbox.
- Why: Skipper 2026-12-29 11:44 WIB ("Itu wajib").
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [1.24.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Loudness dibaca dari laporan 07 (07 pemilik QC teknis); hasil checklist wajib menunjuk alat ukur + sha; test_pixel_qc mengikuti aturan furniture sekarang.
- Why: R-44 (Skipper 2026-12-29 10:51 WIB), R-41, R-40.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [1.23.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Label AI dicek di kartu kredit dan deskripsi, bukan di frame.
- Why: Keputusan Skipper 2026-12-29 10:37 WIB.
- Tests: teks aturan saja

## [1.22.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: gate_beat_gabungan: beat plan yang tidak diberikan lewat --beat = TIDAK DIUKUR; butir checklist pembuka blok memakai urutan baru.
- Why: Rekap R-41; arahan pembuka blok 2026-12-29.
- Tests: test_gate_beat_gabungan (kasus baru gagal di kode lama), test_checklist_pra_tampil PASS.

## [1.21.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: Docstring gate_aturan: rentang flag dari header/data episode; test_blok_asing_overfit ditambah kasus wilayah lain.
- Why: Rekap R-25, R-43, R-50, R-34.
- Tests: test_blok_asing_overfit PASS.

## [1.21.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: gate_aturan mengenal urutan_blok lima fase; registri-cacat abb diperbarui.
- Why: Koreksi Skipper 2026-12-29 09:53 WIB persis: "jangan still framenya diperbesar, tapi zoom berhentimu ketika screeen menjadi full, atau transisikan ketika udah full diatas dan bawah dari still timeline yang berbentuk kotak cropped lalu menjadi landscape still asli".
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py: ukuran dan letak kartu relatif ke collage tetap di semua tile; akhir zoom = awal membuka piksel sama; tengah tidak bergeser; akhir = still landscape; tepi collage tidak hitam. test_sisa_aset, test_penanda_uji, test_preflight_plan PASS.

## [1.20.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: gate_aturan mengenal urutan_blok empat fase dan menolak urutan lama; registri-cacat aba, abb.
- Why: Keputusan Skipper 2026-12-29 09:34 WIB persis: "ketika ke still card, aku ingin sampai fullscreen, jadi awalan block tetap gambar still".
- Tests: motion/tests/test_pembuka_blok_layar_penuh.py (akhir zoom = still tahan piksel sama; rasio tidak gepeng di semua tile); test_sisa_aset, test_review_opus, test_penanda_uji, test_preflight_plan PASS.

## [1.19.19] - 2026-12-29

- Who: Claude Sonnet, perintah Skipper 2026-12-29 03:31 WIB: "Terapkan perbaikan tanpa vonis, review Sonnet sekali, lalu push". Tanpa commit/push oleh lane ini.
- What: preflight --plan + qc_frame, checklist menolak PASS tanpa asal, TIDAK DIUKUR di gate_beat_gabungan, gate_aturan pembuka blok bukan prolog, registri aai-aau.
- Why: review Opus repo keseluruhan 2026-12-29 (`644a94a`).
- Tests: test_preflight_plan, test_checklist_pra_tampil, test_gate_beat_gabungan, test_blok_asing_overfit.

## [1.19.18] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 persis: "Aku mau tidur habis ini. Nanti jika ada masukan opus. Kamu terapkan. Dan minta review sekali hasilnya ke sonnet lalu push". Masukan Opus analisa shotplan-vs-rawasset 2026-12-28; hanya rekomendasi tanpa vonis mata yang diterapkan, sisanya tertunda tercatat.
- What: registri aah gate-jujur; checklist butir 46 gate-jujur-kemampuan-renderer (gabungan butir 42 contact, 43 flag, 44 troop, 45 sisa-aset).
- Why: bukti tidak diklaim selesai dengan efek tak tergambar.
- Tests: test_checklist_pra_tampil PASS 46 butir.

## [1.19.16] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 2026-12-28 20:27 WIB persis: "Untuknsisa asset. Aku minta sonnet terapkan saja sesuai rekomendasinya. Pastikan ukuran dari asset yang berupa icon seperti ship itu proporsional terhadsp frame. Dan juga aturan rel timeleine sebagai pembuka block dengan model transisi sama dengan ketika prolog." Tanpa commit/push.
- What: registri cacat aad + checklist pra-tampil butir 42; tes checklist 42 butir.
- Why: preventif.
- Tests: test_checklist_pra_tampil.

## [1.19.17] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: gate_aturan flag_izin; registri aae/aaf; checklist butir 43-44.
- Why: preventif vonis 20:23.

## [1.19.16+2] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag". Tanpa commit/push.
- What: registri cacat aad + checklist pra-tampil butir 42.
- Why: preventif tanda contact salah/absen dan X merah.

## [1.19.15] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:26 WIB persis: "Aturan pakainya terapkan ke renderer". Tanpa commit/push.
- What: registri cacat baris aac kepung-renderer + checklist pra-tampil butir 41 kepung-aturan-pakai-renderer; tes checklist 41 butir.
- Why: preventif simbol kepung tampil tanpa aksi VO/zoom salah/aset salah jenis atau hilang diam-diam tidak terulang.

## [1.19.14] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:09 WIB persis: "Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?". Tanpa push.
- What: registri aab + checklist butir 40 footage-data-saja; tes checklist 40 butir.
- Why: preventif README basi dan footage tayang langsung tidak terulang.

## [1.19.13] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:42 WIB persis: "Perbaiki" (lane C kategori 6 flag). Tanpa push.
- What: gate flag_anakronistik gate_aturan (daftar tolak flag_periode.py sama gate 04); registri yy + checklist butir 38 flag-anakronistik-periode; tes checklist 38 butir + test_gate flag anakronistik.
- Why: preventif flag modern/nama shield lama/path lama/alpha salah ukur.



- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: registri yy + checklist pra-tampil butir 39 perbaiki-review-raw1-5-lane-a; tes checklist 38 butir.
- Why: preventif cacat review Sonnet raw1-5 lane A tidak terulang diam-diam.
## [1.19.11] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:33 WIB persis: "Iya boleh gitu. Lalu juga kartu tokoh selalu generate baru ketika tokoh berbeda namun konsisten di sepanhan video dengan kartu yang sama. Acuan qcnya adalah style dama dengan yang kita kunci. Begituoun dengan family tree". Tanpa push.
- What: registri xx + checklist butir 37 kartu-family-generate-konsisten; tes checklist 37 butir.
- Why: preventif kartu/tree drift, dipakai ulang, style menyimpang acuan terkunci.

## [1.19.10] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment". Tanpa push.
- What: registri ww + checklist butir 36 legend-environment; tes checklist 36 butir.
- Why: legend salah rumah / font Alegreya basi dicegah gate, bukan catatan saja.

## [1.19.9] - 2026-12-28

- Who: Kowalski, Skipper 18:21 WIB persis: "Apakah aturan udah tercatat". Tanpa push.
- What: registri vv + checklist butir 35 data-jalan-kota-per-wilayah; tes blok asing negatif road Baghdad.
- Why: preventif data wilayah lain tertukar Baghdad.
## [1.19.8] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:13 WIB persis: "Oke buat aturan. Jima nanti ada perlu data sheet. Bisa recrete baru dengan folder yang baru juga". Tanpa push.
- What: registri tt + checklist butir 33 data-sheet-folder-baru.
- Why: folder baru data sheet dicegah muncul tanpa vonis/catatan,
  dan kebutuhan baru tidak dipaksa tiga kelompok lama.

## [1.19.7] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 17:26 WIB persis: "Betulkan". Tanpa push.
- What: registri ss + checklist butir 32 inventaris-bahan-sumber-coa.
- Why: cacat inventaris tidak jujur dicegah gate, bukan catatan saja.

## [1.19.6] - 2026-12-28

- Who: Kowalski, vonis kunci Skipper 2026-12-28 17:15 WIB persis: "Oke kunci dan push" atas contoh banner-nama country label +20% klip sha256 95874f5ae76af3ef9668ab309fddb925540454478304ee740ee8fa9bd744699f.
- What: registri rr + checklist butir 31 banner-nama-country-label TERKUNCI; ukuran plakat +20% dari ukuran 50% (prolog 336/270/336px) terkunci.
- Why: propagasi kunci ke skill/shot-plan/renderer/gate/QC + recheck 3x; set banner kain 87 file tetap UJI belum terkunci asetnya.

## [1.19.5] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 16:52-17:06 WIB: banner-nama dipakai sebagai country label world map zoom, plakat 50% lebih kecil lalu dibesarkan 20%, raw asset banner di-link ke positioning nama negara sebelumnya mengganti font teks polos. Tanpa push, contoh +20% UJI menunggu vonis mata.
- What: registri cacat baris rr + checklist pra-tampil butir 31 banner-nama-country-label.
- Why: country label terbaca sebagai plakat + CoA di positioning label negara yang sama; wilayah/laut tetap teks polos; lebar prolog 336/270/336px di data label lingkup L.

## [1.19.4] - 2026-12-28

- Who: Kowalski, Vonis Skipper 2026-12-28 16:44 WIB persis: "Aturannya juga. Penggunaan banner type harus udah checklist dengan COA nya dan pastikan unit dengan bannernya konsisten sepanjang episode. Dan harus berbeda antara unit 1 dan lainnya. Jkka ada 2 unit dari negara atau vassal yang sama pastikan colour benderanya sama namun logonya beda"; lalu "Push dong dan beri catatan" 16:44 WIB.
- What: registri qq + checklist butir banner-coa-konsistensi (30 butir).
- Why: banner type terchecklist CoA, konsisten per unit sepanjang episode, berbeda antar-unit, negara/vassal sama warna sama logo beda; set 87 file tetap UJI belum terkunci asetnya.

## [1.19.3] - 2026-12-28

- Who: Kowalski, Vonis kunci Skipper 2026-12-28 16:42 WIB persis: "Nice kunci" atas klip contoh banner kain jejak dotted dua jenis UJI sha256 608daf7138f9d0347a8589a13f6a1d075c15cbaac65444b345a7b34476bded66 (6,0 dtk 1920x1080@24; (a) Hamadan->Baghdad kota utama, (b) Hamadan->Khuzistan wilayah naskah). Tanpa push.
- What: registri pp kunci 16:42; checklist butir jejak-banner-dotted (29 butir).
- Why: propagasi kunci ke skill/shot-plan/renderer/QC + recheck 3x; jangan klaim set banner 87 file terkunci.

## [1.19.2] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:17 WIB persis: "Oke terapkan" (preventif Sonnet tidak terlalu spesifik + pendapat Kowalski). Tanpa commit/push.
- What: registri kolom Lingkup U/P/L + baris nn/oo, kartu catatan-per-blok, checklist hasil skrip terikat sha status PASS/FAIL/TIDAK DIUKUR/WARISAN, tes blok asing.
- Why: uji blok asing membuktikan overfit (13 FAIL gate meminta Baghdad, nol cacat sungguhan); kualitas sama tanpa mengikat blok lain; profil/ belum dibangun, tile tidak diunduh, konflik wash/tekstur/subtitle tidak diputuskan diam-diam.
- Tests: test_blok_asing_overfit, test_checklist_pra_tampil, test_sorot_kota, test_cacat_visual, test_model_30s + render bukti ulang (laporan paket).

## [1.19.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:13 WIB persis: "Kunci ini. Perbaiki reponya juga jika ada". Tanpa commit/push, paket siap push menunggu perintah Skipper.
- What: registri mm, checklist label-wilayah/sorot-kota kunci 15:13, gate 08 koordinat terkunci.
- Why: kunci model prolog bukti sha 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd (checklist 28/28, gate 08 nol); propagasi + recheck 3x acuan terkunci.
- Tests: gate/tes terkait + recheck tertulis di laporan paket; aset UJI/TEST tidak ikut terkunci.

## [1.19.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 13:27 WIB persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit". Tanpa commit/push.
- What: checklist 28 butir (sorot-kota, subtitle-ukuran), gate_beat_gabungan memeriksa highlighter, registri cacat kk/ll.
- Why: vonis mata Skipper atas bukti 4956d023.
- Tests: tes terkait dan gate; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.18.0] - 2026-12-28

- Who: Claude Sonnet, perintah Skipper 13:26 "Minta sonnet perbaiki sekalian". Tanpa commit/push.
- What: gate_beat_gabungan.py; checklist 26 butir (+gate08-beat-lengkap); registri gg-jj.
- Why: checklist pra-tampil FAIL 4 butir dan gate 08 6 temuan pada bukti c5a837b3.
- Tests: tes negatif cacat + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.17.0] - 2026-12-28

- Who: Claude Sonnet, tugas perbaikan cacat visual prolog. Tanpa commit/push.
- What: Registri cacat y-ff; checklist tambah lapisan-sungai, jalan-pin-sejajar, tata-nama-pin.
- Why: review ulang bukti 3a49451c vs klip 30s.
- Tests: test_cacat_visual_20261228 + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [1.16.13] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:31 "Perbaiki mengikuti daftar Sonnet urut nomor 1". Push ditahan, tanpa commit/push.
- What: gate_aturan sonnet_1_9 LOCKED audit, checklist pra-tampil 22 butir FAIL-anywhere, registri cacat r-x untuk beda Sonnet 1-9.
- Why: Sonnet membuktikan bukti paket 1 masih beda klip 30s pada nama-pin, sungai, gelombang, label wilayah, wash, artefak, pin, subtitle/chip, world furniture.
- Tests: lihat asal-aset bukti UJI Sonnet 1-9 (gate/tes/render/contact sheet per waktu).

## [1.16.12] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:08 "transisi munculnya kota kota... font nama kotanya... seperti ini juga" + izin lanjut worktree 11:11. Push ditahan, tanpa commit/push.
- What: kurva visual furniture 30s (penting alpha1 sejak world, negara/cerita/jalan 32->25, tambahan 30->24), label kota default samping pin, pin penting kecil di world, halo kota 1px, gate timing deklarasi lama FAIL dua arah, checklist 13 butir transisi-kota-30s, registri cacat q.
- Why: ramp lama salah terhadap visual klip 30s; hanya Baghdad sejak world, kota lain masuk akhir zoom.
- Tests: test_grammar_temporal_30s PASS; bukti klip/contact sheet crop kota/checklist 13 butir di asal-aset UJI.

## [1.16.11] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 10:37 "Samakan P-R ke Mercator dulu sebelum push". Push ditahan, tanpa commit/push.
- What: gate_aturan seam P-R Mercator + registri cacat p.
- Why: seam proyeksi batas P-R->P-02 hilang; satu sumber DEM Mercator dari tile Rel sampai Baghdad, yang berubah hanya labeling kurva 30s.
- Tests: test_rel_prolog + run_fixtures 04-P seam negatif; bukti klip/contact sheet/checklist 12 butir di asal-aset UJI.

## [1.16.10] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 09:56 "Unduh tile DEM world, Mercator pakai DEM murni". Push ditahan, tanpa commit/push.
- What: gate_aturan tidak lagi mewajibkan world Robinson; registri/checklist DEM murni, checklist 12/12.
- Why: satu sumber DEM satu proyeksi leg world->Baghdad, yang berubah hanya labeling persis 30s, tanpa glip-glip.
- Tests: test_render_panel_dem clamp+kompat PASS; gate04 0 FAIL HELD; adapter held17 ditolak0; render P-02 PASS; assembly qc PASS; gate08 jalur/tepi/kontinuitas/timing/satu-proyeksi/flicker nol temuan; checklist 12/12.

## [1.16.9] - 2026-12-28

- Who: Kowalski, koreksi Skipper 2026-12-28 09:25 label/font belakangan + glip-glip + world DEM Mercator "Gapapa" + "yang berbeda harusnya di labelingnya". Push ditahan, tanpa commit/push.
- What: gate satu_proyeksi_zoom + timing_furniture dua arah; registri cacat n (overcorrection belakangan) + o (glip-glip); checklist pra-tampil 12 butir (+satu-sumber-flicker).
- Why: preventif label/font belakangan dan peta glip-glip tidak terulang; yang berubah hanya labeling.
- Tests: test_grammar_temporal_30s (negatif dua arah + satu-proyeksi + flicker).

## [1.16.8] - 2026-12-28

- Who: Kowalski, cacat Skipper 2026-12-28 08:59 WIB zoom tidak smooth + line kota muncul sebelum zoom selesai; model 30s acuan. Push paket 1 ditahan, tanpa commit/push.
- What: gate_aturan kontinuitas_zoom + timing_furniture (pemetaan_span wajib log-utuh zoom >2 panel, panel sekuens adapter ikut dinilai); registri cacat l/m; checklist pra-tampil 11 butir.
- Why: preventif cacat smoothness/timing furniture tidak terulang.
- Tests: test_gate_20261227 + test_checklist_pra_tampil.


## [1.16.7] - 2026-12-28

- Who: Kowalski lane preventif cacat, perintah Skipper 2026-12-28 08:39 WIB "Catatan cacat seperti ini tolong dipreventif agar tidak cacat lagi"; tanpa commit/push/render full.
- What: registri cacat baru creator/support/registri-cacat.md (11 cacat yang Skipper tangkap: urutan Rel hilang, kotak inset panel berikut, anchor Madagaskar, tengah zoom blur/upscale panel kini, pin/road geser, tint wash berlubang, label di bawah wash, wash biru laut, plain tier tanpa izin, banner diklaim terpakai dari frame manual, C3c diklaim terkunci; penyebab akar + gate/cek pencegah terverifikasi grep + tes negatif persis + status otomatis/manual). Checklist pra-tampil wajib review-qc/scripts/checklist_pra_tampil.py atas asal-aset bukti: 9 butir kunci (claim-test-frame, asal-aset-frame, status-uji-terkunci, urutan-terkunci, anchor-proyeksi, rasio-upscale, georeferensi-pin-road, cakupan-tint, layer-label-wash) format "- [x] <butir>: <hasil PASS/FAIL/angka>", hilang/tanpa hasil/FAIL exit 1, --template mencetak templat. Propagasi video-qa-rules + review-checklist: bukti tidak boleh diklaim selesai/ditunjukkan sebelum checklist lulus dan hasil cek tertulis di asal-aset.
- Why: cacat yang sama tertangkap mata Skipper sesudah gate lolos; preventif wajib tercatat per cacat, dan gate yang belum ada (rasio upscale jalur renderer sah, klaim banner terpakai, klaim terkunci umum) ditulis BELUM ADA apa adanya, ditutup sementara checklist manual.
- Tests: tests/test_checklist_pra_tampil.py PASS (lengkap exit 0, hilang satu butir exit 1 menyebut butirnya untuk 9/9 kunci, tanpa hasil/belum centang FAIL, hasil FAIL ditolak, template memuat 9 butir dan template kosong belum lulus).
## [1.16.6] - 2026-12-28

- Who: Kowalski, cacat Skipper zoom ke Madagaskar 2026-12-28; push paket 1 ditahan, tanpa commit/push/render full.
- What: gate_aturan cek jalur_kamera atas panel terdeklarasi (proyeksi sah, span>60 robinson1920, anchor ada, anchor_xy <=12px proyeksi anchor, monoton mendekati anchor akhir). Aturan video-qa-rules.
- Why: gate lama tidak memeriksa proyeksi panel/jalur anchor; zoom salah labuh lolos.
- Tests: test_gate_20261227 PASS FAILURES none (anchor Madagaskar FAIL jalur_kamera, Robinson PASS).
## [1.16.5] - 2026-12-28

- Who: Kowalski Lane GATE08, paket 1 integrasi; tanpa commit/push.
- What: gate_aturan dua gate baru. `rel_prolog`: urutan rel prolog wajib persis ["rel-thumbnail","rel-timeline","match-zoom-tile-prolog","world-non-wash"]; beat/deklarasi prolog atau rel tanpa urutan_prolog, urutan salah/kurang/bertentangan, tile_prolog bukan world-map/tidak dinyatakan, bukti segmen prolog tanpa fase rel-thumbnail+rel-timeline+match-zoom = FAIL (frame bukti tanpa rel FAIL); field urutan_prolog + rel_prolog{fase,tile_prolog} dibaca toleran bentuk dari beat/deklarasi render bersarang; rel-fullscreen antarblok bukan urutan prolog. `tepi_panel`: deklarasi/info sekuens tepi_panel{maks_gradien_coverage,status} lane blend dinilai di mana pun dinyatakan — status bukan pass FAIL, coverage fraksi 0-1 di atas ambang checker bersama model_30s 0,08 FAIL (angka checker, bukan Skipper); beat zoom kontinu tanpa deklarasi = FAIL NOT MEASURED (temuan gate, bukan lolos diam-diam) karena tepi panel terlihat = FAIL perintah Skipper dan tanpa ukur tidak terbukti tidak terlihat. Kode rel_prolog/tepi_panel masuk KODE_LOCKED audit_shotplan_qc; aturan dipropagasi ke video-qa-rules + checklist + SKILL; fixture beat_sah berdeklarasi sah + 18 cek positif/negatif baru test_gate_20261227.
- Why: frame bukti prolog tanpa rel dan tepi panel terlihat lolos QC tanpa deklarasi terukur; gate tertutup gagal (fail-closed) menutup keduanya.
## [1.16.4] - 2026-12-28

- Who: Kowalski Lane C, paket lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: video-qa-rules/checklist/SKILL: lima vonis terkunci (fps 24, jalur render_frame_peta.py, burn-in 07-assembly segmen 05 bersih kecuali mode_uji, wash hilang sejak penuh, mask TEST/banner UJI belum dikunci); gate_aturan gate lima_vonis memanggil cek bersama model_30s.cek_lima_vonis, probe negatif tiap vonis di test_gate_20261227; contoh/fixture fps 24.
- Why: lima vonis sebelumnya tertunda/netral kini terkunci; propagasi ke rules/gate/checklist wilayah lane C.
## [1.16.3] - 2026-12-28

- Who: Kowalski lane C (teks/contoh), paket tanpa-vonis review Opus; Skipper 05:49 WIB "Boleh, lanjutkan proses repo itu".
- What: video-qa-rules skema kanonik 04-08 + furniture_tunggal satu subtitle pada satu waktu; checklist gate aturan diselaraskan.
- Why: teks/contoh basi mengajarkan hal yang sudah digantikan; lima vonis tertunda tidak dikunci.

## [1.16.2] - 2026-12-28

- Who: Kowalski lane A (Gate+Skema), paket tanpa-vonis review Opus disetujui Skipper 2026-12-28 05:37 WIB.
- What: gate_aturan membaca skema kanonik 04 (P0-5/P0-7): gate model 30s hanya zoom kontinu (war/micro tanpa deklarasi 30s lolos, kontinu tanpa deklarasi lengkap FAIL), environment dari environment_overlay terhitung checker (environment_persen deprecated cadangan, beda dari overlay FAIL), banner dari pasukan[].banner.layer1_ref/layer2_ref (banner[].layer1/layer2 deprecated; set banner UJI belum dikunci), subtitle_kartu[] detik tetap satu pada satu waktu (berganti boleh, tumpang tindih FAIL; pemilik burn-in tertunda, netral), deklarasi_warna.subtitle_fill bersarang dibaca, ambang merah satu konstanta bersama gate 04. Semua cek bersama model_30s.py, bukan salinan.
- Why: gate 08 menolak war/micro jujur dan plan sah 04; satu skema kanonik 04-08 di manifest-contract 04.
## [1.16.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: Gate chip tahun §1O: tahun tetap parchment PASS (termasuk deklarasi bersarang deklarasi_warna), merah tetap FAIL, berganti wajib blip merah, fill hitam FAIL; deklarasi wash rules/checklist/gate docstring bentuk lengkap reveal/giliran/hilang + dunia tint.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.

## [2026-12-27] Audit keputusan sesi (Skipper 20:00)

- Gate model_30s wajib beat peta (tanpa deklarasi FAIL) + gate banner_layer; fixture beat_sah deklarasi kanonik, FAILURES none.



## [2026-12-27] Catatan vonis 1-15 + bug mask QC (Skipper 19:59)

- Video-qa-rules penunjuk gate model_30s/wash_warna canonical §1O/§1M; deklarasi saja bukan PASS piksel temporal.

## [1.16.0] - 2026-12-27

- Wash opsi C [LOCKED Skipper 18:24, canonical home
  environment §1M]: gate wash_warna menolak motif D, tint
  bukan 0,20, border bukan tebal tinta warna area, dan dua
  area tanpa garis temu satu border bersama tinta gelap
  netral; fixture negatif baru test_gate_20261227.

## [1.15.0] - 2026-12-27

- Gate layer_peta §1N [LOCKED Skipper 17:23]: deklarasi_layer
  urutan kanonik base-map..subtitle wajib beat peta, hilang/
  duplikat/asing/tertukar FAIL gate_aturan (satu modul
  layer_peta.py); fixture FAIL/PASS.

## [1.14.0] - 2026-12-27

- Gate label_font §1H (font/ukuran/kelas label/kota 87,
  chip sans FAIL) atas audit prolog v2 Skipper 17:19;
  wash biru laut FAIL wash_warna [17:18 motif D].

## [1.13.0] - 2026-12-27

- Who: Kowalski (lane QC), atas perintah Skipper 2026-12-27
  16:31 WIB soal prolog full cacat: "Perbaiki dong. Buat
  aturan qc juga tentang ini. Jangan sampai lolos qc."
  Tidak push dari lane ini (push digabung koordinator).
- What: empat gate FAIL terukur baru di gate_aturan
  cek_beat_aturan [LOCKED Skipper 2026-12-27 16:31], aturan
  tertulis + skema beat di creator/video-qa-rules.md:
  wash_bentuk (highlight lokasi wash wajib
  highlight_lokasi{jenis:"poligon-polity",
  bentuk_wash:"poligon", sumber Cliopatria, polity};
  elips/skematik/lingkaran FAIL walau lengkap, termasuk
  field lepas bentuk_wash; tanpa wash karena poligon tidak
  ada sah hanya jenis:"tanpa-wash-poligon-tidak-ada"+alasan);
  furniture_tunggal (chip tahun + subtitle tepat 1 per beat,
  furniture_tunggal{chip_tahun:1,subtitle:1} alias
  *_jumlah, tanpa deklarasi/jumlah≠1/entri furniture dobel
  FAIL); sfx_terpasang (sfx{direncanakan:[{cue,detik,file}],
  terpasang:true} atau sfx_alasan_tanpa; kosong tanpa
  alasan/terpasang bukan true/cue tanpa detik/file FAIL);
  transisi_timing_vo (zoom/match-zoom wajib
  {mulai_detik,selesai_detik,vo_mulai_detik,
  vo_selesai_detik} numerik, mulai<selesai, tumpang tindih
  VO, mulai dalam [vo_mulai-0,5, vo_selesai],
  selesai<=vo_selesai+0,5; cut bebas). Fixture
  test_gate_20261227: beat lengkap lolos semua gate, tiap
  gate FAIL+PASS terbukti; run_fixtures beat audit sah
  dilengkapi deklarasi baru.
- Why: cacat prolog P03-P04/P08-P17 (wash elips, furniture
  dobel, SFX belum terpasang, match-zoom lepas timing VO)
  lolos QC karena belum ada gate-nya; kini tidak bisa lolos
  tanpa deklarasi terukur yang benar.

## [1.12.0] - 2026-12-27

- Who: Kowalski, atas aturan Skipper 2026-12-27 15:55 WIB
  (label power/city/river boleh tampil, highlight di wash,
  wash jangan mendekati land/sea). Audit mandiri; Opus kuota
  habis sampai 18:50 WIB — utang review Opus dicatat.
- What: gate_aturan gate baru wash_warna (preflight/audit/
  pixel metadata): beat peta ber-wash/mask wajib
  deklarasi_warna.wash=[{negara,rgb}] per negara wash;
  kosong/bukan rgb/ΔE CIE76 pigmen < 35 terhadap ramp
  darat/sea/inti sungai palet v4 FAIL (environment §1M
  [LOCKED], satu definisi wash_warna.py diimpor bersama gate
  04, salinan di luar repo gagal tertutup NOT MEASURED).
  video-qa-rules + review-checklist + docstring
  preflight/audit menunjuk §1M. Fixture test_gate_20261227:
  Abbasid PASS, dekat sea/land FAIL, tanpa deklarasi/kosong/
  bukan rgb FAIL, label power/city/river tanpa wash PASS.
- Why: pintu QC 08 tidak boleh meloloskan wash menyatu
  land/sea yang gate 04 tolak, dan sebaliknya.

## [1.11.0] - 2026-12-27

- Who: Kowalski (lane C rescan P0 17-21), atas aturan terkunci
  Skipper 2026-12-27. Tidak commit/push dari lane ini.
- What: gate_aturan.py baru dipakai preflight.cek_beat +
  audit_shotplan_qc + pixel_qc metadata: palet v4 §1L sea
  hangat (204,195,169) menolak sea biru (172,199,217)/opsi B;
  api/crossfade/dissolve ERROR bukan WARN; zoom kontinu
  frame_km bukan region->tactical; wash hanya negara VO/area
  event, non-wash sah; inventaris_aset per beat semua kategori
  raw-asset; tile prolog world map; environment <=5%; subtitle
  light; tahun merah saat berganti; landmark/jangkar lokasi;
  kompas world saja; inset/legend kondisional war/micro.
  preflight config parchment/regrading lama tidak dituntut
  lagi (deklarasi lama = ERROR superseded), sea config menerima
  field kontinu/world asal v4. pixel_qc default level kontinu,
  envelope land ramp v4, SEA_BIRU_SUPERSEDED piksel,
  SUBTITLE_HITAM + TAHUN_BUKAN_MERAH piksel, kompas/inset/
  legend terlarang di kontinu. visual_gate legend wash hanya
  bila wash VO/event digambar, legend kondisional war/micro.
  Fixture baru tests/test_gate_20261227.py (FAIL/PASS) dijalankan
  run_fixtures; test_pixel_qc/test_gate_ep2 lama tetap NOT RUN
  (butuh mapstyle/engine v1, bukan PASS).
- Why: gate lama menolak config palet v4 yang benar dan
  meloloskan api/crossfade/wash-semua sebagai WARN (rescan
  2026-12-27 P0 17-21).

## [1.10.0] - 2026-12-27

- Who: Kowalski, atas kunci palet v4 + preventif Skipper
  2026-12-27 15:03 WIB.
- What: preflight gate sea_region tidak lagi mewajibkan sea biru
  (172,199,217 opacity 0,75 + sea D): kini wajib model
  sea-palet-v4-hangat-terkunci-1L, warna/target sea
  [204,195,169] world+region, opacity_wash 0.98, border oval
  tetap tidak ada (environment §1L). Fixture test_gate_ep2
  config sah + cek sea layer diperbarui palet v4; kasus negatif
  sea biru lama tetap ERROR. Catatan jujur: harness
  test_gate_ep2 di layout clone ini gagal pra-ada (mencari
  preflight.py/mapstyle di tests/, warisan layout engine-block)
  sebelum sampai cek sea; unit sea_region diverifikasi manual.
- Why: gate QC tidak boleh memaksa resep yang sudah dicabut.

## [1.9.0] - 2026-12-27

- Who: Kowalski (lane perbaikan P0 review ulang Opus 20261227-opus-review-ulang-preventif-prolog), atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: preflight.py aturan beat_api dibalik: world tanpa api adalah keadaan benar (bukan WARN), api menyala di beat/visual/inset mana pun tanpa pengecualian P01a/P12 = WARN beat_api terlarang; kewajiban label api (beat_api_label) dicabut. ukur_ms_frame_efek.py kasus api-berdenyut dicabut, kasus ukur = efek_beat.JENIS persis (16/16). Fixture test_gate_ep2 disesuaikan (beat sah tanpa api, beat rusak api menyala).
- Why: preflight lama mewajibkan api menyala, kebalikan aturan api dihapus semua [LOCKED Skipper 2026-12-27] (P0-2 ulang + P1 ukur).

## [1.8.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: preflight --asal-aset-manifest memanggil cek_asal_aset.py (environment §1J) sebagai gate asal_aset ERROR (review Opus 2026-12-27 P1-4); checker asal-aset bukan lagi yatim. Fixture integrasi di environment run_fixtures_asal_aset.py.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [1.7.0] - 2026-12-26

- Integrasi lane G: lane C dan lane D sama-sama 1.6.0;
  gabungan dicatat 1.7.0, isi kedua lane dipertahankan
  (entri C lalu entri D di bawah).
- Who: Kowalski (lane C2) + Opus review, Skipper order 2026-12-26 23:05-23:06 WIB (loop review-perbaiki).
- What: pixel_qc furniture lock: scale_bar forbidden, compass world-only, banner world-only, inset/legend conditional-declared, region/tactical LEVEL_SUPERSEDED; preflight accepts world-only/alias config forms (legacy colour locks kept); audit_shotplan_qc LOCKED vs TEST status, TEST WARN never holds, panel<480 WARN pending, tactical superseded ERROR; cek_qc_log pixel-only coverage --final NOT MEASURED + mapstyle-absent fallback; runner prints inventory tests NOT RUN + audit/cek probes.
- Why: correct frames FAILed and [TEST] held gates (Opus review lane C). Minor bump: gate behaviour tightened to locked rules, [TEST] stays [TEST pending Skipper].

- Who: Kowalski (lane D2), Opus gate review 612bd25, Skipper
  loop order 2026-12-26 23:05 WIB (no file deleted).
- What: preflight aligned with environment §1A — _shot_level
  honours declared zoom.jenis/frame_km and derives war at the
  locked 350 km frame (was 150 km, war-350 read as kontinu);
  camp_region now runs on kontinu (was dead on deleted region
  level); war/micro inset absence is no longer ERROR (inset+
  legend conditional brief after cut then fade §1A, permanent
  inset ERROR, undeclared sifat WARN). G-SHOT bukti:
  --gshot-manifest/--gshot-bukti pair verified via
  shotplan_check --cek-bukti, required on --final ep2+.
  Runtime NOT MEASURED in v2 clone: preflight still imports
  mapstyle.* which is absent here (known engine inventory gap);
  syntax-compiled only.
- Why: preflight contradicted the newer §1A lock and never
  called the shot-plan gate. Minor: gate alignment + bukti.

## [1.5.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Opus pre-render
  gate review, Skipper approved 2026-12-26 21:48 WIB.
- What: preflight aligned with current rules: shield model
  ...-ring-emas-city-pin (no-ring model rejected, event_ring emas
  stays), zoom_kontinu_terkunci war350/micro20 replaces
  lima_level region2000/tactical1000 demand (legacy config/level
  ERROR superseded), inset keymap war/micro, banner wording §1A.
  Test config/probes aligned. NOTE: test_gate_ep2.py was already
  unrunnable in this clone before this change (preflight path +
  mapstyle legacy deps absent); not claimed passing.
- Why: preflight demanded both no-ring and gold event ring, and
  deleted region/tactical categories.

## [1.4.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 18 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): accept_region_v17.py, audit_routes.py, audit_shotplan_qc.py, buat_contact_sheet_rel.py, build_asset_tree.py, bukti_efek_blok21.py, bukti_perf_layers.py, cek_qc_log.py, compare_frames.py, fallback_baghdad_1258.py, panel_gate.py, pixel_qc.py, preflight.py, qa_sea_as_land.py, test_gate_ep2.py, test_pixel_qc.py, ukur_ms_frame_efek.py, visual_gate.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [1.3.2] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Region/tactical retirement [LOCKED] in superseded; Rel + loudness deduped to pointers; [TEST] gate header aligned.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [1.3.1] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's approval 2026-12-25.
- What: Added `README.md`, `result/` (with `result/README.md`) and
  this `CHANGELOG.md`; bumped `VERSION` 1.3.0 -> 1.3.1
  (patch). No skill rule changed.
- Why: Repository-wide result/README/changelog structure approved
  by Skipper 2026-12-25, so every skill documents itself, stores its
  results under one naming rule, and records its own history.

## [1.3.0] - before 2026-12-25 (baseline)

- Who: not recorded here; this changelog starts 2026-12-25. See git
  history for earlier authorship.
- What: Version current when this changelog was introduced.
- Why: Baseline entry, so `VERSION` can be checked against this
  file from the start.
