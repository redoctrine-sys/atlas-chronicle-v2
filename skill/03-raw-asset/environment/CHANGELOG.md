# Changelog — environment

## [6.48.12] - 2027-01-01

- Who: Claude Sonnet 5.6; diminta user 2027-01-01.
- What: data fakta peta mendapat `peran_juga`; Jerusalem, Seville, dan Venice tetap sah dengan peran lamanya.
- Why: peran "penting" untuk episode 1 membuat 31 label shot plan episode 2 ditolak.
- Cara: ditemukan dari test_plan_ke_beat yang gagal.

## [6.48.11] - 2027-01-01

- Who: Claude Sonnet 5.6; diperintah user 2027-01-01.
- What: hapus skrip sekali pakai yang tidak dipanggil kode mana pun.
- Why: user: "Hapus aja gapapa kalau tidak dipakai".

## [6.48.10] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: `api_world.py` bisa diimpor tanpa `data-shot/prolog.json` dan mesin lama; gagal baru saat dipakai, dengan nama berkas dan asalnya. Tes `test_api_world_impor.py`.
- Why: audit D2.

## [6.48.9] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: `creator/scripts/peta_wilayah.py` (panel + mask banyak wilayah dari data episode, memakai skrip resmi yang ada), data episode 2 di `creator/support/peta/`, tes sintetis; status TEST.
- Why: pemilik meminta alat contoh episode 2 dijadikan alat resmi.

## [6.48.8] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: render_panel_dem: nama berkas sementara tile unik.
- Why: sisa audit yang baru sebagian beres.

## [6.48.7] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: Audit E8 (seed laut tertutup dan anchor panel DEM pindah ke support/wilayah, opsi --episode), E9 (cek_asal_aset deterministik; cease-fire bukan api), D5 (folder sementara sistem; peringatan font), D6 (render_peta_dunia_1258 berhenti dengan nama mesin yang tidak ada).

## [6.48.6] - 2027-01-01

- Who: Claude Sonnet 5.6.
- What: F02 guard --timpa di base_map_palet_v4.py + catatan provenance; F13 README; F15/F16 checklist; F18 nama file kota.
- Why: deep review.

## [6.48.5] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: penguasa dan aturan wilayah khusus dibaca dari berkas data episode.
- Why: audit kode kelompok C dan rancangan QC.

## [6.48.4] - 2027-01-01

- Who: Claude Sonnet 5.6 (dan sub-agen).
- What: data wilayah perkiraan per episode dibaca dari berkas.
- Why: audit kode kelompok C dan rancangan QC.

## [6.48.3] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: perbaikan bug audit kode kelompok E di skill ini.
- Why: audit penuh menemukan jalur yang crash, lolos diam, atau memakai data basi.

## [6.48.2] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 (audit kode, kelompok D).
- What: river_route membaca ZIP Natural Earth hasil fetch bila GeoJSON tidak ada; test_sungai_zip.
- Why: skrip gagal di clone bersih.

## [6.48.1] - 2026-12-31

- Who: Claude Opus 5.6; permintaan user 2026-12-31 (audit kode, kelompok A dan B).
- What: 21 kota tanpa sumber terperiksa ditandai belum-dicek (final menahannya).
- Why: audit kode 2026-12-31.

## [6.48.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31 ("Perbaiki semua"
  atas review penuh aturan).
- What: Kepadatan label minimum 12 (dulu 23); pengecualian tint 0,42 area perkiraan; jumlah kota 116; tier-render-plan ditandai basi. Tambah daftar_peta.py + daftar-peta-ep2 (pusat, lebar, tile per panel) dan izin tetap unduh tile untuk isi daftar (user 2026-12-31 "Boleh tambahkan").
- Why: aturan basi atau saling bertentangan.

## [6.47.1] - 2026-12-31

- Who: Claude Sonnet 5.6; diminta user 2026-12-31.
- What: sha256 dan ukuran fakta-peta di MANIFEST disamakan dengan berkasnya.
- Why: berkas diubah di 6.46.0-6.47.0 tanpa memperbarui catatannya; uji gagal.
- Tests: run_fixtures environment.

## [6.47.0] - 2026-12-31

- Who: Claude Sonnet 5.6; diminta user 2026-12-31.
- What: data jalan `baghdad1260` (tanpa ruas Raqqa) dan lapisnya.
- Why: Raqqa reruntuhan sejak 1260.
- Tests: cek laut fakta_peta jalan.

## [6.46.0] - 2026-12-31

- Who: Claude Sonnet 5.6; permintaan user 2026-12-31.
- What: sungai besar dunia masuk fakta peta ("besar": true) dan tampil di zoom lebar (`data_blok.sungai_lebar`); wash mengikuti kata ganti bila pihaknya jelas dari kalimat sebelumnya; penaklukan Dali 1253 di `kekuasaan`; kartu di peta dihitung sebagai gerak.
- Why: sungai hilang di zoom lebar; wash sering tidak muncul.
- Tests: seluruh review-qc.

## [6.45.2] - 2026-12-31

- Wilayah perkiraan diperbaiki menurut riset bersumber (titik TIDAK dipindah
  atau dibuang, DIPERDEBATKAN tetap perkiraan, batas tahun per titik).
- "raja Armenia" memicu "cilicia" (Hetum), bukan "armenia" (Armenia Raya).
- Riset kedua: Kandahar dan Teluk Korea dibuang, Baghdad barat pindah ke
  Anbar (Efrat), Elbrus ke Mestia; Girdkuh timur/Semnan sampai 1256.

## [6.45.1] - 2026-12-31

- Wash perkiraan dipertegas (tint 0,42, `tint_perkiraan`), permintaan user.
- Titik jangkar dicek ke Wikipedia: koordinat Kashgar, Almaliq, Qa'in, Birjand, Vyatka, Rajmahal, Kremenets diperbaiki; batas utara Goryeo ke Tokwon (Ssangseong 1258); Nizari ditambah kelompok Girdkuh.

## [6.45.0] - 2026-12-31

- Who: Claude Sonnet 5.6; keputusan user 2026-12-31 (mengubah aturan terkunci).
- What: nama penguasa membuka wash pihaknya sendiri per tahun (`tier_render.PENGUASA`); wilayah tak pasti di-wash dengan area perkiraan (`wilayah_perkiraan.py`, titik jangkar ditaruh agen dan BELUM diverifikasi ke sumber); peta Cliopatria untuk Norwegia, Nicaea, Kilikia, Antiokhia, Lituania.
- Why: wash hanya terpasang 19 dari 149 yang direncanakan.
- Tests: review-qc/tests/test_wash_perkiraan.py.

## [6.46.0] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30: "perbaiki repo dan aturan ini" (ukur lalu percepat).
- What: `upscale_wilayah_maks` dihitung sebagai array; `renderer_opsi_c` mencampur lapisan hanya di kotak yang berisi. Hasil gambar sama (sidik 120 frame blok 6 identik; hitungan upscale diuji sama dengan versi lama). Waktu per frame turun 12-27% sesudah perubahan campur lapisan.
- Why: dua bagian terlambat menurut profil.

## [6.45.0] - 2026-12-30

- Who: Claude Sonnet 5.6, Skipper 2026-12-30 (wash blok 6: "kerjakan").
- What: id pihak baru `hre` (VO "Germany"), `sicily`, `morocco` di NEGARA_ALIAS; PETA_NAMA Cliopatria untuk hre, sicily, venice, genoa, morocco.
- Why: blok 6 menyebut wilayah-wilayah ini tetapi tidak bisa diberi wash.

## [6.44.1] - 2026-12-29

- Who: Claude (sesi cloud), mengikuti Skipper 2026-12-29 17:31 WIB, "boleh" (target musik 18-22 LU diganti gaya A2).
- What: Rujukan angka musik di catatan audio satu-pass menunjuk ke 06 audio-rules.
- Why: Angka lamanya sudah diganti.
- Tests: teks saja.

## [6.44.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:17 WIB: "Aku ingin pada map micro dan map war diperdalam animasi codenya. Tapi yang tidak rentan eror" dan 16:18 WIB "Boleh lakukan dan tambahkan"; 17:10 WIB "terlalu cepat pergerakannya, dan juga arah sudut miring block pasukan aneh. tidak searah menghadap target (castle) atau pasukan)". [UJI], belum dikunci.
- What: MANIFEST: base micro 20 km punya `denah` (tembok, lima gerbang, dan sungai, diukur dari gambarnya); base war 350 km punya `panel_px`.
- Why: letak gerbang tidak ditebak; base war 1920x1088 bukan 16:9 dan dulu baru gagal saat render.
- Tests: motion/tests/test_gerak_peta.py 22 kelompok (lulus dan gagal per gerakan); prolog versi 2 P-04 sama per piksel sebelum dan sesudah.

## [6.43.0] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 16:11 WIB: "Jadi walaupun muse yang mengerjakan. Harusnya tetap bisa di record"; 16:20 WIB: "Selalu record dan update repo sehingga nanti agent lain seperti muse bisa recreafe video dengan kualitas yang sama untuk episode lainnya juga".
- What: Catatan kerja untuk semua aset 20261229 di MANIFEST; `buat_mask_panel.py` menulis catatannya sendiri, menolak `--masuk-manifest` tanpa siapa/diminta/diperiksa, dan bisa menggabung wilayah lewat `--gabung`; mask abbasid span72 yang belum terdaftar didaftarkan; `ndimage_np.py` menggantikan scipy bila tidak terpasang.
- Why: Aset harus bisa dibuat ulang dari catatannya; mesin tanpa scipy tidak bisa menjalankan tes dan skrip panel.
- Tests: sha256 sama sesudah dibuat ulang: 14 mask, 3 jalan, 3 panel; test_ndimage_np, test_render_panel_dem, test_renderer_opsi_c lulus tanpa scipy. Bandingan terhadap scipy tidak terukur di mesin ini.

## [6.42.1] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 15:30 WIB: "Aku ganti kartu tokoh pakai 2 ini". Geraknya [UJI], belum dikunci.
- What: model_30s: sungai_padam dihitung sebagai gerak di ukuran layar beku.
- Why: Beat dengan sungai yang padam tidak diam.
- Tests: test_review_klip_blok5 hijau.

## [6.42.0] - 2026-12-29

- Who: Claude (sesi cloud), dari review klip per frame oleh koordinator 2026-12-29 13:56 WIB; dasarnya aturan Skipper 11:44 WIB "Itu wajib" (tulisan AI) dan 12:31 WIB "Tambahkan ketiganya" (pengepungan).
- What: dua base generatif ditandai gambar_ai; fakta_peta mengizinkan wilayah berpindah di tengah beat
- Why: sesudah Baghdad menyerah penggantinya tidak tampil
- Tests: test_review_klip_prolog.py 6 kelompok, test_angka_tampilan 30 angka

## [6.41.2] - 2026-12-29

- Who: Claude (sesi cloud), Skipper 2026-12-29 13:14 WIB: "Apakah repoku sudah cukup rapi strukturnta juga?"; rencana merapikannya disampaikan 13:16 WIB.
- What: daftar isi di depan environment-rules; enam bagian yang sudah diganti pindah utuh ke support/superseded.md dengan tabel letak lama dan gantinya; rujukan §1E, §1F, §1K diperbarui
- Why: aturan berlaku dan riwayat tercampur, agent lain bisa memakai yang lama
- Tests: tidak ada baris hilang (dibandingkan baris demi baris); run_fixtures environment PASS

## [6.41.1] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 13:34 WIB: "Boleh hapus" (mesin lama yang terbukti tidak dipakai dan 14 tesnya, di branch perbaikan).
- What: Hapus creator/scripts/build_region16.py, creator/scripts/build_tactical16.py, creator/scripts/build_war16.py, creator/scripts/region_v17.py, creator/scripts/tactical_v17.py, creator/scripts/war_v18.py
- Why: tidak diimpor atau dipanggil jalur render, gate, maupun tes yang lulus, dan tidak bisa berjalan di repo ini; riwayat: git show 105712d:<path>; daftar lengkap di 00-tools/ENGINE-MAP.md
- Tests: tes penuh: semua yang tadinya lulus tetap lulus

## [6.41.0] - 2026-12-29

- Who: Claude (sesi cloud), review klip blok 5 yang diminta Skipper 2026-12-29 13:10 WIB ("Kamu review sendiri videomu?") dan 13:12 WIB (repo supaya agent lain bisa menghasilkan hasil yang mirip), dijelaskan sejelas-jelasnya di repo (13:13 WIB).
- What: kekuasaan kota menurut tanggal (tanggal_cerita), mask gabungan, lima mask Mongol sesudah jatuhnya Baghdad, batas layar beku
- Why: wash Mongol sesudah Februari 1258 tidak memuat Irak; layar diam total tidak terdeteksi
- Tests: test_fakta_peta, run_fixtures PASS

## [6.40.0] - 2026-12-29

- Who: Claude (sesi cloud), izin Skipper 2026-12-29 12:29 WIB ("boleh betulkan, kamu review juga kalau ada yang lain perlu dan bisa ditambahkan") dan 12:31 WIB ("Tambahkan ketiganya").
- What: MODEL_PROLOG_VERSI_2; data fakta + Kairo, Mekkah, Laut Arab; layer jalan zoom menengah; panel span 72 dan mask Abbasid Mercator 24-72 (semua UJI); aturan 'Prolog versi 2'.
- Why: prolog versi 1 terkunci tidak dihapus; versi 2 = data peta benar + tiga tambahan berizin
- Tests: test_prolog_versi_2 4/4; gate 04 atas plan versi 2: 0 FAIL, sisanya HELD aset UJI; test_fakta_peta

## [6.39.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: kota Dali dan Chengdu di data fakta (87 kota); cek_peran_kota satu fungsi untuk adapter dan layer label
- Why: Uji clone kosong dan dua blok lain (17 Konstantinopel, 2 Dali), 2026-12-29. Kota tak dikenal baru ketahuan saat render.
- Tests: test_fakta_peta PASS

## [6.39.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: data fakta peta (85 kota bersumber, sungai, alam, ruas jalan), fakta_peta.py, dua layer jalan Baghdad baru, aturan butir 6-9
- Why: Skipper 12:04-12:10 WIB: peta terasa kosong, nama alam tidak terbaca di tiap zoom, dan kota tidak dicek faktanya.
- Tests: test_fakta_peta PASS

## [6.38.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: Aturan cek fakta peta (kota, sungai, jalan) dan label alam di tiap level zoom, beserta contoh kesalahannya.
- Why: Skipper 2026-12-29 12:06-12:10 WIB: buat aturan supaya kesalahan fakta kota tidak terulang, catat di repo juga.
- Tests: teks aturan; gate menyusul

## [6.37.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: legend_pakai.py: legend sementara war/micro dari dua lapis terkunci; panduan panel wilayah baru di MANIFEST-DATA-LUAR.md.
- Why: R-11, R-30.
- Tests: test_sisa_aset (tes_troop_dan_legend), fixture 04, troop, environment PASS

## [6.36.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: NEGARA_ALIAS enam pihak baru; data_blok.jalan_tidak_ada untuk wilayah yang belum punya data jalan.
- Why: R-31 dan R-34, disetujui Skipper 2026-12-29 10:51 WIB.
- Tests: fixture dan tes terkait PASS (rincian di LOG-KERJA)

## [6.35.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 10:37 WIB ("Ini udah nice" atas empat saran blok 5) dan 10:40 WIB (langkah ditanam ke repo tanpa overfit).
- What: `buat_mask_panel.py --plan/--masuk-manifest` membuat semua mask Mercator yang diminta satu shot plan; lubang poligon di bawah 24/1920 lebar frame diisi dan dicatat; garis border tidak lagi digambar di tepi layar saat wilayah terpotong frame; bbox kedua aset jalan dicatat di MANIFEST dan `cek_bbox_plan(wajib=True)` menolak jalan tanpa bbox; `world_furniture_wajib` menurut lebar panel; toleransi pembulatan durasi zoom; lima mask Mercator Mongol 1258 (UJI).
- Why: Render blok 5 dengan aset asli menunjukkan simpul jalan meleset 36 px dari pin kota, bingkai merah di tepi layar, dan bercak di dalam wash.
- Tests: review-qc/tests/test_letak_dan_tepi.py 6/6, motion/tests/test_mask_panel.py lulus.

## [6.34.1] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: cek_data_wilayah menolak daftar kota wilayah lain mana pun yang ada di repo, bukan hanya nama baghdad.
- Why: Rekap R-25, R-43, R-50, R-34.
- Tests: 08 test_blok_asing_overfit PASS dengan kasus baru.

## [6.34.0] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: mask_geo.py (satu rumah cek+warp georeferensi mask) dan buat_mask_panel.py (mask Mercator per panel dari poligon sumber, tahun/pihak lain lewat Cliopatria); 24 mask Robinson di MANIFEST ditandai proyeksi robinson. Tidak ada PNG baru.
- Why: R-14: data poligonnya ada, pembuat mask Mercator yang belum ada.
- Tests: motion/tests/test_mask_panel.py.

## [6.33.4] - 2026-12-29

- Who: Claude (sesi cloud), perintah Skipper 2026-12-29 08:46 WIB: "aku ingin kamu perbaiki repo atlas chronicle v2. tapi tanpa menggunakan code." Tanpa render, tanpa push oleh sesi ini.
- What: warp_cakupan.taper_sumbu dipisah dari coverage_taper_dalam (hasil sama); cek_kontinuitas_zoom mengabaikan derau pembulatan saat anchor atau span diam.
- Why: zoom berpusat tetap di luar Baghdad dan pan ditolak palsu 'kecepatan lompat 100%' dari selisih 1e-13 px.
- Tests: motion/tests/test_kamera_panel.py.

## [6.33.3] - 2026-12-28

- Who: Sonnet, vonis Skipper 2026-12-28 20:23 WIB persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map". Tanpa commit/push.
- What: war_v18 memeriksa ukuran blok troop vs kastil sebelum menggambar.
- Why: aturan troop-rules.

## [6.33.2] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:52 WIB persis: "Selidik dan perbaiki dong". Tanpa push.
- What: selisih 6 mask (latin/mongol/teutonic) diselidiki: rasterisasi ImageDraw.polygon Pillow 13.0.0 (venv tools) beda 1 px kanvas 2x dari Pillow 10.2.0 (python sistem, pembuat mask repo); koordinat/globe/RNG identik. `buat_mask_wilayah.py` memin numpy 1.26.4 + Pillow 10.2.0 (VERSI_REPRODUCE), menolak exit 2 bila versi beda kecuali `--izinkan-versi-beda`, mencatat versi di metadata; jalan ulang versi pin dari dataset fetch = 24/24 PNG identik oid LFS repo. MANIFEST-DATA-LUAR dibetulkan.
- Why: mask reproduce byte-identik hanya dengan versi library pembuatnya; beda versi tidak boleh diam-diam menghasilkan mask beda.

## [6.33.1] - 2026-12-28

- Who: Kowalski, izin Skipper 2026-12-28 19:45 WIB persis: "Aku izinkan". Tanpa push.
- What: fetch sungguhan HOME kosong + uji panel/mask; sha hasil fetch + bukti di MANIFEST-DATA-LUAR root. Kode tidak berubah.
- Why: script fetch terbukti jalan terhadap sumber asli, bukan hanya tes dummy.

## [6.33.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 19:41 WIB persis: "Lah? Perbaiki dong". Tanpa push.
- What: `model_30s.cek_satu_proyeksi_zoom` menolak panel robinson1920 apa pun; `creator/scripts/fetch_data_luar.py` + `review-qc/tests/test_fetch_data_luar.py` sesuai MANIFEST-DATA-LUAR (nol unduhan tanpa `--izinkan-unduh`).
- Why: satu proyeksi Mercator terkunci; data luar harus bisa diambil ulang dari clone dengan provenance.

## [6.32.1] - 2026-12-28

- Who: Kowalski lane A, review Sonnet raw asset 1-5 (main 2f541d0), vonis Skipper 2026-12-28 18:42 WIB "Perbaiki". Tanpa push.
- What: P1/E1 ukuran pin sheet 53/25/18 + 50/22/17 ditandai superseded di rules §1E/§1H/hierarki, checklist butir 20, superseded.md, script sheet provenance; satu ukuran aktif model_30s.SONNET_PIN_TINGGI 58/30/28/22 (subjek_world 14).
- Why: dua ukuran pin aktif sekaligus membingungkan renderer/gate/agent berikutnya.
## [6.32.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment". Tanpa push.
- What: legend plakat kosong + isi pindah typography/result/plaque/ -> result/furniture/20261226-umum-environment-furniture-legend-{plakat-kosong,isi}-alpha.png, contact sheet plakat-legend-inset -> result/contact-sheet/; MANIFEST 54 -> 57 (old_name tercatat); rules §1A canonical aset+aturan tampil+font Cormorant SC + Italianno, Alegreya 19/18 + 272 px superseded ukuran px [TEST]; gate FAIL nama legend lama/luar furniture|contact-sheet + tes negatif; README/SKILL maps+furniture.
- Why: legend furniture peta satu rumah kompas + aturan tampil §1A, tidak terpisah di typography.

## [6.31.1] - 2026-12-28

- Who: Kowalski, Skipper 18:21 WIB persis: "Aturan jalan dan faftat kota ketika area lain juga akan berubah juga kan?" / "Apakah aturan udah tercatat". Tanpa push.
- What: aturan jalan+daftar kota per wilayah tercatat environment-rules; cek_data_wilayah di model_30s.cek_sonnet_1_9, data_blok wajib wilayah+sumber_jalan+sumber_daftar_kota.
- Why: beat wilayah lain tidak diam-diam memakai data Baghdad; aturan tampil tetap.
## [6.31.0] - 2026-12-28

- Who: Kowalski, vonis Skipper 18:17 WIB persis: "Oke hapus yang basi" (kategori 5 environment). Tanpa commit/push.
- What: wash reference kuat era region/tactical 2 file + border sobekan furniture [TEST] + generator furniture.py dihapus result/MANIFEST; road-region/tactical -> road-zoom-luas/dekat, kota-koordinat-region-tactical -> kota-koordinat-zoom-kontinu (referensi kode/rules/manifest ikut); judul font sheet usulan/belum dikunci dibetulkan + sheet generate ulang; gate environment_check FAIL nama basi + tes negatif; registri uu + checklist butir 34.
- Why: sisa migrasi v1 bertentangan wash opsi C §1M dan zoom kontinu; aset terkunci sah world palet v4/war/micro/kompas + mask TEST tetap, border sobekan plat buku A scene terkunci tidak disentuh.
- Tests: run_fixtures environment (5 nama basi FAIL), gate inventory, recheck 3x di laporan paket.

## [6.30.2] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:17 WIB persis: "Oke terapkan" (preventif Sonnet tidak terlalu spesifik + pendapat Kowalski). Tanpa commit/push.
- What: nama/daftar/koordinat/chip prolog pindah dari engine model_30s ke data_blok beat; aturan canonical preventif U/P/L.
- Why: uji blok asing membuktikan overfit (13 FAIL gate meminta Baghdad, nol cacat sungguhan); kualitas sama tanpa mengikat blok lain; profil/ belum dibangun, tile tidak diunduh, konflik wash/tekstur/subtitle tidak diputuskan diam-diam.
- Tests: test_blok_asing_overfit, test_checklist_pra_tampil, test_sorot_kota, test_cacat_visual, test_model_30s + render bukti ulang (laporan paket).

## [6.30.1] - 2026-12-28

- Who: Kowalski, vonis Skipper 15:13 WIB persis: "Kunci ini. Perbaiki reponya juga jika ada". Tanpa commit/push, paket siap push menunggu perintah Skipper.
- What: koordinat label wilayah terkunci + MODEL_PROLOG_TERKUNCI + gate cek_label_wilayah_koordinat; aturan canonical kunci model prolog.
- Why: kunci model prolog bukti sha 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd (checklist 28/28, gate 08 nol); propagasi + recheck 3x acuan terkunci.
- Tests: gate/tes terkait + recheck tertulis di laporan paket; aset UJI/TEST tidak ikut terkunci.

## [6.30.0] - 2026-12-28

- Who: Claude Sonnet, vonis Skipper 13:27 WIB persis: "Lalu aku merasa border kota besar lebih baik diberi highlighter seperti tahun itu. Lalu subtitle bagian bawah lebih besar sedikit". Tanpa commit/push.
- What: model_30s: SOROT_KOTA, kota_disorot, cek_sorot_kota, subtitle 28 px/ASS 41/h56, cek_format_subtitle; aturan canonical.
- Why: vonis mata Skipper atas bukti 4956d023.
- Tests: tes terkait dan gate; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [6.29.0] - 2026-12-28

- Who: Claude Sonnet, perintah Skipper 13:26 "Minta sonnet perbaiki sekalian". Tanpa commit/push.
- What: Panel DEM span120 UJI dirender ulang berpusat 18,30.45; cek upscale per wilayah; label wilayah wajib tergambar.
- Why: checklist pra-tampil FAIL 4 butir dan gate 08 6 temuan pada bukti c5a837b3.
- Tests: tes negatif cacat + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [6.28.0] - 2026-12-28

- Who: Claude Sonnet, tugas perbaikan cacat visual prolog. Tanpa commit/push.
- What: Cacat visual prolog: aturan canonical, komposit panel bertaper, tata/hierarki pin 30s, gate lapisan sungai/jalan/tata; contoh plan v3 tier pin.
- Why: review ulang bukti 3a49451c vs klip 30s.
- Tests: test_cacat_visual_20261228 + tes terkait; hasil di asal-aset bukti UJI. Belum lolos mata Skipper.

## [6.27.8] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:31 "Perbaiki mengikuti daftar Sonnet urut nomor 1". Push ditahan, tanpa commit/push.
- What: model_30s cek_sonnet_1_9 satu rumah: pasangan label-pin, sungai_ref panel, gelombang regional/lokal, label wilayah, wash opsi C border r6, pin hierarki, subtitle/chip, world furniture/atribusi; renderer sungai_rgba + label sekunder pudar. Konflik wash bertahan 30s vs vonis 4 dan tekstur Robinson vs DEM Mercator dicatat, kunci lama tidak dilanggar diam.
- Why: Sonnet membuktikan bukti paket 1 masih beda klip 30s pada nama-pin, sungai, gelombang, label wilayah, wash, artefak, pin, subtitle/chip, world furniture.
- Tests: lihat asal-aset bukti UJI Sonnet 1-9 (gate/tes/render/contact sheet per waktu).

## [6.27.7] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 11:08 "transisi munculnya kota kota... font nama kotanya... seperti ini juga" + izin lanjut worktree 11:11. Push ditahan, tanpa commit/push.
- What: kurva visual furniture 30s (penting alpha1 sejak world, negara/cerita/jalan 32->25, tambahan 30->24), label kota default samping pin, pin penting kecil di world, halo kota 1px, gate timing deklarasi lama FAIL dua arah, checklist 13 butir transisi-kota-30s, registri cacat q.
- Why: ramp lama salah terhadap visual klip 30s; hanya Baghdad sejak world, kota lain masuk akhir zoom.
- Tests: test_grammar_temporal_30s PASS; bukti klip/contact sheet crop kota/checklist 13 butir di asal-aset UJI.

## [6.27.6] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 10:37 "Samakan P-R ke Mercator dulu sebelum push". Push ditahan, tanpa commit/push.
- What: model_30s cek_rel_satu_proyeksi: P-R tile+world DEM Mercator sama panel awal zoom, seam Robinson FAIL.
- Why: seam proyeksi batas P-R->P-02 hilang; satu sumber DEM Mercator dari tile Rel sampai Baghdad, yang berubah hanya labeling kurva 30s.
- Tests: test_rel_prolog + run_fixtures 04-P seam negatif; bukti klip/contact sheet/checklist 12 butir di asal-aset UJI.

## [6.27.5] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 09:56 "Unduh tile DEM world, Mercator pakai DEM murni". Push ditahan, tanpa commit/push.
- What: panel world DEM Terrarium murni Mercator (160 tile z4 diunduh izin Skipper 09:56, atribusi Terrarium meta+MANIFEST), render_panel_dem clamp rentang tile + --kompat-world-mercator, render_world_mercator reproyeksi superseded menolak jalan; model_30s world Mercator sah vonis Gapapa.
- Why: satu sumber DEM satu proyeksi leg world->Baghdad, yang berubah hanya labeling persis 30s, tanpa glip-glip.
- Tests: test_render_panel_dem clamp+kompat PASS; gate04 0 FAIL HELD; adapter held17 ditolak0; render P-02 PASS; assembly qc PASS; gate08 jalur/tepi/kontinuitas/timing/satu-proyeksi/flicker nol temuan; checklist 12/12.

## [6.27.4] - 2026-12-28

- Who: Kowalski, koreksi Skipper 2026-12-28 09:25 label/font belakangan + glip-glip + world DEM Mercator "Gapapa" + "yang berbeda harusnya di labelingnya". Push ditahan, tanpa commit/push.
- What: model_30s cek_timing_furniture dua arah (durasi 3,0 dtk 30s + alpha e=0,5/0,75/0,9), cek_satu_proyeksi_zoom, cek_flicker_spike; panel world Mercator UJI + render_world_mercator.py (vonis Gapapa; tile DEM z4 BELUM ADA cache, reproyeksi base terkunci).
- Why: satu sumber/satu proyeksi leg zoom, yang berubah hanya labeling persis 30s.
- Tests: test_grammar_temporal_30s (negatif dua arah + satu-proyeksi + flicker).

## [6.27.3] - 2026-12-28

- Who: Kowalski, cacat Skipper 2026-12-28 08:59 WIB zoom tidak smooth + line kota muncul sebelum zoom selesai; model 30s acuan. Push paket 1 ditahan, tanpa commit/push.
- What: model_30s pemetaan span log-utuh + RAMP_FURNITURE_30S satu rumah + cek_kontinuitas_zoom (lompatan kecepatan maks 15% checker) + cek_timing_furniture (alpha e=0,75).
- Why: pemetaan langkah-sama membuat kecepatan zoom jatuh 40% di batas span120 dan furniture penuh sebelum settle.
- Tests: tes negatif pemetaan lama FAIL, log-utuh PASS (test_grammar_temporal_30s).


## [6.27.2] - 2026-12-28

- Who: Kowalski, vonis Skipper 2026-12-28 08:36 WIB "Tajamkan tengah zoom dulu sebelum push" + 08:39 "Catatan cacat seperti ini tolong dipreventif agar tidak cacat lagi". Push paket 1 ditahan, tanpa commit/push/unduhan tile.
- What: panel perantara DEM palet v4 span120 (lebar 3840, pusat digeser barat 5,33.31), span64 (2560, pusat 35.36,33.31), span40 (2560) status UJI + sungai alpha + meta, dirender render_panel_dem.py dari tile cache gabungan lokal (nol unduhan; 1 tile z7 terpotong dibangun ulang dari tile anak z8 cache, dicatat meta catatan_cache) dan terdaftar MANIFEST. model_30s: cek_rasio_upscale_zoom (rasio langkah panel maks 3,2, upscale efektif maks 3,0 — angka checker) + SPAN_WORLD_ROBINSON_MIN=180 (panel perantara Mercator span<180 sah, world tetap Robinson).
- Why: zoom 360->24 langsung = warp membesar 15x, tengah zoom blur (Laplacian tengah frame 10s bukti lama 42,5). Tangga 360->120->64->40->24 maks langkah 3,0.
- Tests: test_grammar_temporal_30s (tangga lama FAIL, perantara PASS), test_plan_ke_beat PASS.
## [6.27.1] - 2026-12-28

- Who: Kowalski lane BLEND, cacat Skipper frame 4s bukti prolog (kotak inset panel span24 kanan atas). Tanpa commit/push/render full; file lane rel/gate08 tidak disentuh.
- What: warp_cakupan blend_langkah kini feathered default (blur alpha coverage + warna tepi panel diperpanjang normalized convolution, tanpa halo hitam/bingkai kanvas; coverage mentah warp_panel tetap tepat 0 di luar panel) + blend_langkah_terukur mengembalikan metrik tepi_panel + qc_tepi_panel/cek_tepi_panel/maks_gradien_coverage (FAIL bila gradien coverage efektif > ambang). Konstanta terpusat model_30s: BLEND_AWAL_ZOOM_FRAME=7, BLEND_AKHIR_ZOOM_FRAME=8, FEATHER_TEPI_PANEL_PX_1920=24, AMBANG_GRADIEN_COVERAGE_TEPI_PANEL=0,08 (feather+ambang angka checker, bukan angka Skipper). Aturan §1O: panel berikut dilarang inset sepanjang zoom, blend hanya jendela 7/8 ujung dan/atau 8 frame sebelum batas langkah panel internal, di luar jendela base panel kini saja, tepi_panel di deklarasi untuk gate 08.
- Why: coverage alpha tepi keras (gradien 1,0; efektif 0,5 pada frac 0,5) membentuk kotak inset panel berikut di tengah zoom. Sesudah: gradien efektif 0,0078 pada contoh 1920x1080 frac 0,5 (PASS).
- Tests: test_warp_cakupan PASS (feathered 960x540 gradien 0,0137 PASS tanpa halo, coverage keras sintetis 1,0 FAIL QC); test_grammar_temporal_30s PASS (tengah zoom tanpa inset, jendela batas feathered PASS).

## [6.27.0] - 2026-12-28

- Who: Kowalski Lane A paket 1 engine (rencana 2026-12-28 Komponen A). Tanpa commit/push/render full/unduhan tile.
- What: `render_panel_dem.py` + `palet_v4_grade.py` (grade §1L diekstrak persis, script sheet lama tidak disentuh) + `buat_sheet_bukti_panel_dem.py` + tes `test_render_panel_dem.py` (fixture tile sintetis, Kaspia tertutup, gate 04 polos ber-manifest, georeferensi); konstanta panel terpusat `model_30s.py` (lebar 2560 UJI, aspek 16:9, frame_km span×93, densitas tile 1,5×); §1D plain tier superseded-untuk-base + header `plain_tier.py`; panel Baghdad span 24° (z8) + 12° (z9) status UJI + sungai alpha terpisah + meta `panel-dem/1` masuk `result/base-map/` dan MANIFEST kind `base-map-panel-dem` jenis_base polos status uji; sheet bukti berlabel UJI + daftar asal aset di your_files.
- Why: panel DEM palet v4 per lokasi BELUM ADA sehingga gate 04 menolak semua zoom kontinu di render; jalur ini membukanya dengan bukti UJI, bukan klaim kunci. Vonis mata panel + lebar panel keputusan tertunda Skipper.

## [6.26.5] - 2026-12-28

- Who: Kowalski lane B, lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu". Tanpa commit/push/hapus/render full.
- What: FPS_KANONIK=24 satu rumah model_30s + cek bersama cek_lima_vonis (fps/jalur render_frame_peta.py/subtitle 07-assembly segmen 05 bersih kecuali mode_uji/wash hilang sejak penuh/mask TEST+banner UJI klaim terkunci FAIL) untuk gate 04+08; wash_warna hilang_setelah dihitung sejak penuh_detik + validasi penuh/hilang_mulai; renderer_opsi_c subtitle hanya mode_uji, deklarasi timing wash, provenance status; §1O/§1M + CATALOG mask TEST keputusan terkunci. Tes model_30s + renderer opsi C.
- Why: lima vonis sebelumnya tertunda/netral; satu definisi supaya gate dan renderer tidak beda.

## [6.26.4] - 2026-12-28

- Who: Kowalski, temuan Skipper 2026-12-28 06:36 WIB tint wash tidak penuh + pin/label/jalan kegeser pada klip bukti UJI. Tanpa commit/push/hapus/render full; lima vonis tertunda.
- What: cek_cakupan_tint_mask di renderer_opsi_c (lubang interior >0,2% FAIL, dipanggil cek_piksel_opsi_c) + aturan QC §1M mask turunan selisih panel dilarang; bukti render ulang memakai mask poligon Cliopatria Abbasid TEST. Tes mask berlubang/utuh.
- Why: mask turunan P04 berlubang 1,87% interior sehingga tint 0,20 tidak penuh di dalam border.

## [6.26.3] - 2026-12-28

- Who: Kowalski lane C (teks/contoh), paket tanpa-vonis review Opus; Skipper 05:49 WIB "Boleh, lanjutkan proses repo itu".
- What: P1-7 teks perintah sekuens dibetulkan (--beat beat.json --out segmen.mp4, beat berisi sekuens); §1O judul PERTANYAAN TERBUKA menjadi SELESAI + gate model-30s hanya zoom kontinu di 04+08 + field environment_overlay (alias deprecated dicatat); CATALOG judul Riwayat v1, bukan status aset.
- Why: teks/contoh basi mengajarkan hal yang sudah digantikan; lima vonis tertunda tidak dikunci.

## [6.26.2] - 2026-12-28

- Who: Kowalski lane A (Gate+Skema) + lane B (renderer), paket tanpa-vonis review Opus disetujui Skipper 2026-12-28 05:37 WIB.
- What: model_30s.py jadi modul cek bersama gate 04+08 (P0-5/P0-7): cek_model_30s_beat hanya zoom kontinu (war/micro bebas deklarasi 30s), cek_kartu_subtitle satu pada satu waktu, persen_environment_overlay, cek_banner_dua_layer, ambang merah satu konstanta (P2 GA 50 lawan SC 60 disatukan; angka checker). Docstring "pertanyaan terbuka 8-15" diganti SELESAI (vonis 19:53-20:03 sudah tercatat). Tes war/micro/kontinu + kartu/overlay/banner/merah.
- What (lane B): P1-4 renderer_opsi_c parameter jalan_rgba di layer sungai-jalan §1N #4 (di atas wash, di bawah pin), areas=[] non-wash jalur komposit sama; cek_piksel_opsi_c mengecualikan piksel jalan dari ukur tint/border.
- Why: satu definisi deklarasi, gate 04 dan 08 tidak lagi beda skema/ambang; jalan sebelumnya troop_rgba melanggar §1N. Status kunci mask+banner tidak diputuskan (UJI/TEST tertunda).
## [6.26.1] - 2026-12-27

- Who: Kowalski, audit mendalam konflik repo 2026-12-27 (konflik jelas, vonis Skipper sudah ada; renderer lane paralel tidak disentuh).
- What: E13 palet per pihak superseded §1M warna wash bebas (19:43) di environment-rules §3 + CATALOG; checklist item 22 deklarasi wash lengkap reveal/giliran/hilang + dunia tint saja.
- Why: salinan ringkasan/checklist/gate tertinggal dari aturan kanonik §1M/§1O; satu aturan satu rumah.

## [2026-12-27] Audit keputusan sesi (Skipper 20:00)

- Environment overlay <=5% penunjuk canonical 04/08 masuk environment-rules; celah propagasi keputusan ditutup (city-pin/typography/shot-plan/renderer/QC).


## [2026-12-27] C3c dihapus, chip code merah blip putih (Skipper 20:03)

- Vonis 12: "C3c ini ga pernah aku kunci. Hapus aja itu. Ganti yang code merah blip putih tadi dari 30s itu." C3c dihapus aset/katalog/model/gate; chip tahun code 30s (AlegreyaSans-Bold 38 x96 y84 h60 r6, blip fill 179,38,30 teks 255,243,214 0,6 dtk tahun berganti, biasa parchment tinta) satu-satunya model §1O + gate model_30s field chip_* + negatif PASS.


## [2026-12-27] Catatan vonis 1-15 + bug mask tanpa bingkai (Skipper 19:59)

- Bug mask: coverage luar panel wajib 0, kanvas warp tidak berwarna, tanpa bingkai pucat; gate model_30s field baru + negatif test.
- Catatan vonis 1-15 satu rumah kanonik §1O/§1M; penunjuk di 04/05/06/07/08. Vonis 12 tetap belum divonis. Duplikat pertanyaan 5 dibersihkan.
## [2026-12-27] Bug mask warp tanpa bingkai (Skipper 19:59)
- Vonis "Oh. Tanpa bingkai": coverage luar panel warp wajib tepat 0; kanvas warp transparan RGBA, coverage dari alpha panel (warp_cakupan.py + gate piksel cek_coverage_luar_nol toleransi nol).
- Bug 30s: mask putih di-warp ke kanvas pucat (238,226,198) -> coverage luar ~0,89-0,93 -> bingkai pucat tengah zoom. Menurunkan coverage dari kecerahan kanvas dilarang.
- Gate model_30s: mask_coverage_luar_panel=0 + bingkai_pucat=false + warp_kanvas transparan; negatif test PASS. Aturan §1O.

## [2026-12-27] Vonis pertanyaan 12-15 model 30s (Skipper 19:58)

- 12 chip code: belum divonis; tercatat rancu vs typography terkunci (Alegreya ep2+/Opus Cormorant SC+Italianno/C3c), rekomendasi pakai terkunci.
- 13 audio satu-pass hanya uji, generate ulang saat full; angka BGM/SFX uji tidak dikunci.
- 14 marker pin city-pin terkunci sejak world, titik code dilarang (handoff span 125 gugur).
- 15 NE+SR grade v4 sah khusus leg zoom world->menengah syarat palet/anchor/blend/mask; flash/panel tetap DEM.
- Gate model_30s.py field marker/audio/base_zoom_leg + negatif test PASS.

## [2026-12-27] Vonis pertanyaan 8-11 model 30s (Skipper 19:53)

- 8 "Ikuti 30s": warp panel DEM langkah grammar sah (base antar panel, furniture segar; warp label tetap dilarang).
- 9 "Compass pakai generatif": kompas aset generatif alpha, bukan code-drawn.
- 10 "Sesuaikan dengan 30s": graticule+grain+vignette grammar.
- 11 "Boleh": plakat subtitle satu baris ala 30s boleh, plakat terkunci 2 baris tetap boleh.
- Gate model_30s.py field baru + negatif test. Pertanyaan 12-15 belum divonis.

## [2026-12-27] Analisa deep model 30s (Skipper 19:48)

- Grammar terukur script klip 30s jadi aturan §1O: kamera cubic/log/anchor/proyeksi morph/settle 6+7, match-zoom 3,2 smoothstep, reveal 1,5+hold, chip pop 0,6, marker handoff span 125, sungai masuk e, tabrak label, pin ring, jalan dash/glow/lengkung, ken-burns 4%, SFX offset, font dinamis, set morph.
- Gate model_30s.py field deep wajib + negatif test. Pertanyaan terbuka 8-15 (konflik keputusan lama) dicatat §1O, tidak diputuskan.

## [2026-12-27] Kepadatan label kaya ala 30s (Skipper 19:45)

- Pertanyaan 3 §1O selesai: "Seperti 30s" — label kaya
  23-24 zoom menengah/dekat, bukan renggang 4-7 full;
  level dunia tetap renggang §1A.
- Gate model_30s.py: kepadatan_label wajib "kaya-30s" +
  jumlah_label 23-24 (frame_km<8000); negatif renggang/
  berlebih/hilang di test_model_30s.py.

## [2026-12-27] Timing subtitle detik tetap ala 30s (Skipper 19:45)

- Pertanyaan 6 §1O selesai: "Ikuti 30s" — ganti kartu
  subtitle pada detik tetap yang dinyatakan shot-plan per
  beat ala 30s manual, bukan bobot panjang teks ala prolog
  full; renderer/assembly tidak menghitung ulang.
- Gate model_30s.py: deklarasi wajib
  subtitle_timing:"detik-tetap"; bobot-teks/hilang FAIL,
  negatif di test_model_30s.py. Shot-rules 04 diperbarui.
## [2026-12-27] Transisi label ala 30s (Skipper 19:46)

- "Transisi label muncul dll juga 30s itu ciamik" — label/
  pin/jalan ramp alpha linear span derajat per kelas
  (region 52->37, tactical 18,5->14, kota penting 130->75,
  cerita 56->39, tambahan 35->27, alpha min 0,02), bukan
  pop/fade waktu tetap. Aturan §1O.
- Gate model_30s.py: deklarasi label_transisi + ramp per
  kelas + alpha_min + prioritas tabrakan wajib; negatif
  pop/fade-waktu di test_model_30s.py.
## [2026-12-27] Area wash flash bergantian sesuai VO (Skipper 19:45)

- Pertanyaan 7 §1O selesai: area yang disebutkan VO
  bergantian, hilang beberapa detik setelahnya; bukan
  semua menetap, bukan hanya event utama.
- Gate wash_warna.py: giliran bergantian-sesuai-vo +
  hilang_setelah_detik 2-5 wajib per entri (04+08,
  rentang checker); renderer deklarasi ikut; negatif
  menetap/terlalu lama/hilang FAIL di fixture gate 08.

## [2026-12-27] Base flash wajib DEM (Skipper 19:43)

- Pertanyaan 4 §1O selesai: "DEM dong" — base tiap lokasi
  flash wajib DEM Terrarium render dari sumber; NE 10m+
  SR_50M grade v4 ditolak walau terlabel UJI.
- Gate model_30s.py: base_sumber wajib "dem", nilai lain
  FAIL; negatif NE+SR di test_model_30s.py. Tile DEM belum
  ada = BELUM ADA, tanpa fallback.

## [2026-12-27] Blend ujung zoom grammar ala 30s (Skipper 19:43)

- Pertanyaan 5 §1O selesai: "Sesuai dengan yang 30s" —
  blend 7 frame awal zoom + 8 frame akhir zoom (24fps)
  adalah grammar model acuan, bukan cacat manual.
- Gate model_30s.py: deklarasi wajib blend_awal_zoom_
  frame:7 + blend_akhir_zoom_frame:8; 0/hilang/berbeda
  FAIL. Shot-rules 04 + camera-rules 05 diperbarui.

## [2026-12-27] Wash colour bebas, tetangga beda (Skipper 19:43)

- Pertanyaan 2 §1O selesai: warna wash per pihak bebas,
  tidak ada daftar pigmen wajib; bersebelahan tidak boleh
  sama/mirip. Tetap jauh land/sea, bukan biru laut.
- Gate wash_warna.py: ΔE antar pigmen wash satu beat >= 20
  (operasionalisasi checker); fixture Mosul diganti plum.

## [2026-12-27] Wash model vonis opsi C + reveal 30s (Skipper 19:41)

- Pertanyaan 1 §1O selesai: "Opsi C" — border+tint, dunia
  tint saja, reveal sesudah kamera settle; motif D kalah.
- Gate wash_warna.py: field reveal wajib per entri wash
  (04+08), renderer deklarasi ikut; negatif reveal salah/
  hilang FAIL di fixture gate 08.

## [2026-12-27] Model acuan prolog 30s manual §1O (Skipper 19:38)

- Model 30s manual jadi acuan shot-plan/renderer, full kurang.
- Aturan pin/jalan/furniture segar/tanpa warp-border/reveal
  sesudah settle/chip/SFX/encode medium + gate model_30s.py.
- Wash model/colour dll bertentangan: pertanyaan terbuka
  §1O, tidak diputuskan; gate wash tetap §1M opsi C.

## [2026-12-27] Wash dunia tint saja + link renderer (Skipper 18:41)

- Level dunia frame_km>=8000: tint 0,20 tanpa border/garis
  temu; border opsi C hanya zoom dekat. Gate 04+08 +
  gate piksel menurut frame_km, satu modul wash_warna.py.
- Link produksi: 05 motion render_frame_peta.py memanggil
  renderer_opsi_c, menulis frame + deklarasi/bukti_piksel.

## [2026-12-27] Renderer opsi C penuh (Skipper 18:34 "Tulis ulang dong")

- Renderer legacy ditulis ulang: creator/scripts/
  renderer_opsi_c.py render wash opsi C §1M penuh (border
  tebal tinta area + tint 0,20 + garis temu satu border
  bersama), layer §1N sungai/label di atas wash, palet v4,
  zoom kontinu frame_km; menolak api/scale bar/crossfade/
  resep lama/pigmen biru laut.
- Gate deklarasi terikat piksel: cek_piksel_opsi_c +
  gate 08 wash_piksel via bukti_piksel beat; fixture
  test_renderer_opsi_c.py positif + negatif motif D/dua
  tinta/label tertimpa PASS semua.

## [2026-12-27] Pembersihan aturan bertentangan (Skipper 18:28)

- Audit semua skill: motif D sudah hanya disebut digantikan,
  tetapi pendahulunya masih aktif — T5/§1F wash dosis +1/
  gradasi/peak/fill/celah, color/vfx/keyframe/classification/
  checklist menunjuk model lama, skema deklarasi wash basi
  {negara,rgb} + klaim Abbasid biru PASS, tier crossfade,
  CATALOG konflik zoom belum diputuskan, animasi alpha peak/
  fill, densitas lord/vassal, sungai di bawah wash di
  blok_renderer.
- Bersih: semua ditandai SUPERSEDED oleh §1M opsi C / zoom
  kontinu, satu rumah kanonik environment §1M+§1N; skema
  deklarasi lengkap model/tint/border/garis_temu; alpha wash
  tint rata 0,20; sungai di atas wash; script legacy diberi
  guard provenance. Biru Abbasid shield/troop tetap sah,
  bukan wash. Vassal/disputed opsi C belum diputuskan
  Skipper — tidak dikarang.
- Gate: field wash lama dosis/peak/fill/gradasi/celah/
  densitas/opacity FAIL wash_warna + fixture negatif.

## [6.25.0] - 2026-12-27

- Wash area aktif opsi C [LOCKED Skipper 18:24 "Okedeh boleh
  pakai opsi c dengan aturan temu tadi"]: border tebal tinta
  warna area + tint tipis 0,20, garis temu dua area satu
  border bersama tinta gelap netral bukan dua tinta
  berdampingan, warna jauh land/sea bukan biru laut, label
  di atas wash. Motif D fill gradasi+parch digantikan (font
  tenggelam di fill). §1M rumah kanonik + §1N layer + §1F
  basis ditandai digantikan; wash_warna.py gate model/tint/
  border/garis_temu FAIL.

## [6.24.0] - 2026-12-27

- Sheet layer §1N diperbaiki sesudah protes Skipper (nama kota
  tertimpa wash): penyebab sheet lama contoh frame hasil recolor
  frame jadi — label baked tertimpa wash vermilion, lalu chip
  kotak ditempel meleset. Contoh baru dirender dari sumber:
  base palet v4 -> wash motif D vermilion (196,64,38) [UJI] ->
  sungai-jalan -> pin daftar 87 -> label power/city/river §1H
  Cormorant SC+Italianno sesudah wash tanpa chip kotak ->
  chip-tahun -> subtitle light; label terbaca penuh
  (result/layer/ sheet yang sama). Gate layer_peta fixture
  label di bawah wash FAIL (04-M + 08, terverifikasi ulang).

## [6.23.0] - 2026-12-27

- §1N urutan layer peta [LOCKED Skipper 17:23]: base-map ->
  base-wash -> wash-area-aktif motif D -> sungai-jalan ->
  pin-kota -> troop-banner -> label -> furniture ->
  chip-tahun -> subtitle, alasan tiap posisi; deklarasi_layer
  wajib beat peta, satu definisi layer_peta.py gate 04+08;
  sheet diagram result/layer/.

## [6.22.0] - 2026-12-27

- Motif wash D (tepi tinta gradasi + parch) arah terkunci
  Skipper 17:18; wash biru laut dilarang walau ΔE jauh
  (terbaca sea), contoh vermilion 196,64,38 [UJI]. §1M +
  wash_warna.py gate biru-dominan FAIL.

## [6.21.0] - 2026-12-27

- Who: Kowalski, atas aturan Skipper 2026-12-27 15:55 WIB
  "Label power, city, river boleh tampil. Kan highlightnya di
  wash itu. Aku ingin buat aturan wash yaitu jangan mendekati
  warna land dan sea". Audit mandiri; Opus kuota habis sampai
  18:50 WIB — utang review Opus dicatat, belum direview.
- What: §1M baru di environment-rules = rumah kanonik wash
  highlight vs land/sea [LOCKED]: wash politik highlight
  wilayah, pigmen jangan mendekati land/sea palet v4 §1L;
  ΔE CIE76 >= 35 terhadap tiap stop ramp darat/sea/inti sungai
  v4 (ambang 35 operasionalisasi checker bukan angka Skipper,
  pigmen deklarasi bukan blend fill 0,20; Abbasid 45,105,185
  ΔE min 70,5 PASS). Label power/city/river boleh tampil saat
  zoom per §1A/§1H, label bukan highlight; §1A/§1D/§1L/§3 +
  checklist item 16/22 diselaraskan (mask gate tetap wash
  hanya negara VO). Modul baru creator/scripts/wash_warna.py =
  satu definisi konstanta acuan + ambang + cek deklarasi,
  diimpor gate 04 shotplan_check dan 08 gate_aturan.
- Why: wash dekat land/sea menyatu dengan base dan gagal jadi
  highlight; label yang tampil tidak boleh dibaca highlight.

## [6.20.0] - 2026-12-27

- Who: Kowalski, atas vonis Skipper 2026-12-27 15:03 WIB "Oke
  nice. Kunci. Terus map yang lama hapus. Sebagai preventif juga.
  Tulis pada dokumen yang berkaitan sehingga tidak miss. Contoh
  shot plan dokumen." soal sheet palet v4 kurang-biru.
- What: §1L baru di environment-rules = rumah kanonik resep base
  map palet v4 TERKUNCI (sea hangat 204,195,169; inti sungai
  194,184,157; ramp darat 6 stop Opus; satu resep world+semua
  zoom kontinu, keluarga micro/war). §1E opsi B + §1K TEST
  ditandai SUPERSEDED (tidak dua aktif); §2 world + T6 sea
  menunjuk §1L. Script creator/scripts/base_map_palet_v4.py +
  sheet result/base-map/20261227-baghdad-environment-base-map-palet-v4-sheet.png
  (byte-identik sheet vonis, reproduksi script terverifikasi
  sha256 a5015f2d…) + frame world v4 1920x1080 + asal-aset JSON;
  MANIFEST status LOCKED, acuan-terkunci.json level world =
  frame v4. sea_region.py konstanta PALET_V4/SEA_PALET_V4,
  default sea_wash_cfg/layer palet v4, warna biru lama ditolak
  ValueError; plain_tier.py --sea hanya palet-v4 (default),
  opsi-b/acuan-terkunci ditolak argparse (grade penuh di
  base_map_palet_v4.py, plain tier resmi tetap BELUM ADA);
  tier_render proof1500 menolak jujur (basisnya dihapus).
- Deleted (map lama superseded resep v4, perintah Skipper):
  result/base-map/20261226-baghdad-environment-base-map-opsi-b-region.png,
  result/base-map/20261226-baghdad-environment-base-map-opsi-b-tactical.png,
  result/base-map/20261226-baghdad-environment-base-map-rapat-sheet.png,
  result/plain-tier/ (2 proof jpg + meta json + README),
  result/tier-proof/ (png+json 1500km),
  result/world-map/20261225-baghdad-environment-world-map-base-3840.png,
  result/world-map/20261225-baghdad-environment-world-map-base-dasar-3840.png.
  War/micro terkunci, rel, still, mask, road, kota tidak dihapus.
- Why: satu resep terkunci + map lama hilang dari repo supaya
  tidak ada lagi yang menunjuk/menghidupkan sea biru opsi B.

## [6.19.0] - 2026-12-27

- Who: Kowalski, atas pertanyaan Skipper 2026-12-27 14:24 WIB
  soal base wash. Tidak ada file dihapus, dua jpg plain-tier
  tidak disentuh, TIDAK dikunci sebelum vonis Skipper.
- What: §1K [TEST pending Skipper] di environment-rules:
  usulan sea/base wash world + semua zoom kontinu disamakan
  acuan world terkunci 2026-12-25 22:41 (regional A parchment
  tan/sepia DEM, sea cream SEA_WORLD_MICRO), bukan sea opsi B
  biru (172,199,217) opacity 0,525 di klip zoom; §1E panel
  opsi B tetap terkunci untuk panelnya. plain_tier.py --sea
  acuan-terkunci|opsi-b (default opsi-b sampai vonis), meta
  mencatat sea. Sheet frame world sebelum/sesudah berdampingan
  berlabel UJI di your_files untuk vonis Skipper.
- Why: warna laut tidak boleh lompat antar pita zoom dan tidak
  boleh menyimpang dari acuan terkunci tanpa vonis.

## [6.18.0] - 2026-12-27

- Who: Kowalski (lane perbaikan P0 review ulang Opus 20261227-opus-review-ulang-preventif-prolog), atas aturan Skipper 2026-12-27. Tidak ada file dihapus, dua jpg plain-tier modified tidak disentuh, tidak push.
- What: cek_asal_aset.py — setiap status terkunci wajib bukti yang bisa dicek: entri MANIFEST locked cocok nama+sha256 dinyatakan, atau acuan_terkunci {berkas, kutipan} terverifikasi (berkas ada, kutipan persis di dalamnya, berpenanda LOCKED/terkunci, kata bermakna nama aset muncul di kutipan); nama samaran tanpa bukti FAIL di base/wash/aset, plain tier terkunci tetap hanya bukti MANIFEST locked. Manifest sheet banyak frame `frames[]` divalidasi per frame. §1J diselaraskan (termasuk beda izin tampil sebagai uji vs vonis final). Fixture GOOD disesuaikan bukti MANIFEST nyata + fixture negatif nama samaran/acuan karangan/frames; 64/64 lolos. api_world.py: kewajiban 6 frame pin-api dicabut, gambar_api/pin keadaan api menolak ValueError, tinggal registri TEMPAT/posisi_ll. JSON asal-aset sheet prolog 5 frame dibuat di your_files dan lolos checker.
- Why: status terkunci tidak boleh sekadar pengakuan (P0-1 ulang) dan jalur api lama tidak boleh meminta/menggambar api (P0-2 ulang).

## [6.17.0] - 2026-12-27

- Who: Kowalski (lane perbaikan gate), review Opus 20261227-opus-review-preventif-prolog, atas aturan Skipper 2026-12-27. Tidak ada file dihapus, tidak push.
- What: Perbaikan gate review Opus 2026-12-27 P0-1/P1-4/P1-5/P1-6: cek_asal_aset.py status hanya persis terkunci/uji (selain itu FAIL), nama+sha256 dicocokkan ke result/MANIFEST.json lewat classify_status bila ada/dinyatakan, plain tier diklaim terkunci tanpa bukti MANIFEST locked FAIL; izin uji per aset afirmatif ya/tercatat (izin tingkat atas tidak menutupi), cek acuan afirmatif cocok/sesuai, perbedaan string wajib di caption, berkas frame wajib ada + frame_sha256 cocok bila dinyatakan; pola api dua arah (kota-terbakar/flame tertolak, 'tanpa api' lolos). §1J diselaraskan; checker dipanggil preflight 08-qc --asal-aset-manifest. Fixture negatif tiap celah + integrasi preflight di run_fixtures_asal_aset.py, semua lolos. Dua jpg plain-tier modified tidak disentuh, tidak ada file dihapus.
- Why: checker/gate tidak boleh meloloskan insiden plain-tier atau api yang sudah dihapus Skipper.

## [6.16.0] - 2026-12-27

- Who: Kowalski (lane aturan+checker), atas aturan preventif
  plain-tier + prolog Skipper 2026-12-27. Tidak ada file
  dihapus; dua jpg plain-tier modified tidak disentuh.
- What: §1J baru di creator/environment-rules.md (rumah
  kanonik daftar asal aset untuk frame/bukti ke Skipper:
  base/wash/aset + status terkunci/uji wajib tercatat; aset
  uji/[TEST] hanya dengan label uji terlihat + izin Skipper;
  cek lawan acuan terkunci warna base/wash/font sebelum
  ditunjukkan; perbedaan ditulis di caption termasuk
  "tidak ada"). Checker baru
  review-qc/scripts/cek_asal_aset.py memvalidasi manifest
  asal-aset JSON (gagal: field kosong, uji tanpa label/izin,
  api dipakai — api dihapus semua termasuk Baghdad, rumah
  aturan shot-plan shot-rules.md) + fixture
  review-qc/tests/run_fixtures_asal_aset.py (18/18 lolos).
- Why: frame plain-tier [TEST] sempat tampil tanpa asal-usul
  aset yang bisa diaudit Skipper; bukti harus bisa dicek
  lawan acuan terkunci sebelum divonis, bukan sesudah.

## [6.15.0] - 2026-12-26

- Who: Kowalski (lane G2), integrasi paket E atas otorisasi
  eksplisit Skipper 2026-12-26 23:05-23:06 WIB (loop
  review/perbaiki sampai produksi beberapa blok malam ini,
  tanpa hapus file, CHANGELOG untuk revert).
- What: cherry-pick lane E fdedf8f (plain_tier.py + proof
  plain-tier mesopotamia-region) di atas 1fd8bfa (paket C,
  environment 6.14.0 gabungan lane F+D); konflik CHANGELOG
  diresolve mempertahankan isi kedua pihak utuh — entri
  6.14.0 di bawah, entri lane E dipertahankan sebagai
  6.13.0 di bawahnya; proof JPG dikonversi ke pointer
  Git LFS sebelum push. Status plain tier tetap
  [TEST pending Skipper], bukan terkunci.
- Why: plain tier §1D sebelumnya BELUM ADA sehingga beat
  zoom kontinu tidak bisa dirender jujur; integrasi tidak
  boleh menimpa aturan lane F/D yang sudah masuk.

## [6.14.0] - 2026-12-26

- Integrasi lane G: lane F dan lane D sama-sama menaikkan
  6.12.1 ke 6.13.0; gabungan keduanya dicatat 6.14.0,
  isi kedua lane dipertahankan utuh di bawah.
- Who: Kowalski (lane F2) menerapkan review Opus sungguhan
  per kelompok + laporan lane A kapan-pakai, atas perintah
  Skipper 2026-12-26 23:05-23:06 WIB. Model terkunci tidak
  diubah; yang belum divonis tetap [TEST pending Skipper];
  tidak ada file dihapus.
- What: Kapan-pakai peta/road/kompas/inset/mask, istilah region/tactical = pita zoom, status 4 entri unclassified jadi test [TEST pending], README furniture kompas LOCKED, celah ford/banjir/mars dicatat.
- Review perbaikan Opus: temuan lanjutan diterapkan di paket yang sama.
- Why: status LOCKED/TEST/UNSELECTED dan aturan kapan-pakai
  harus konsisten antar SKILL/README/rules/MANIFEST/checker
  supaya perencana shot-plan tidak menebak dan aset
  superseded/NOT verified tidak lolos diam-diam.
- Who: Kowalski (lane D2), Opus gate review 612bd25 + lane A,
  Skipper loop order 2026-12-26 23:05 WIB (no deletion).
- What: tier_render alias table +ayyubid/france and
  byzantines/georgians plurals [TEST pending Skipper which
  parties outside the 18 are official]; ambiguous bare "song"/
  "latin"/"china" removed as VO evidence (canonical id still
  resolves). build_war16 no longer draws scale bar or compass on
  war; build_tactical16 no longer draws scale bar (environment
  §1A locked: compass world zoom only then fade, scale bar not
  used). Opsi-B panel MANIFEST entries carry jenis_base
  komposit (panel komposit, plain tier §1D BELUM ADA).
- Why: VO naming Ayyubids/France could never pass the mask gate,
  a song could pass as Song dynasty, and specimen builders still
  drew furniture §1A removed. Minor: alias rows + builder draws.

## [6.13.0] - 2026-12-26

- Who: Kowalski (lane E), Skipper order 2026-12-26 23:05 WIB
  ("jika ada engine yang bisa dibangun maka bangun... produksi
  beberapa blok"); no file deleted, incl. superseded.
- What: creator/scripts/plain_tier.py — plain base tier rendered
  from source at panel scale (DEM Terrarium cache + Cliopatria
  CC BY 4.0 + Natural Earth rivers public domain, paths recorded
  in meta.json, no download), layers separate plain/wash-alpha/
  rivers-alpha/labels.json (section 1D); result/plain-tier/ proof
  images 1280px + meta + README. Proven: mesopotamia-region 1258
  panel 2560x1472 rendered in ~64 s, wash/rivers composited proof
  checked visually.
- Why: plain tier was BELUM ADA, continuous-zoom beats could not
  render honestly. Status [TEST pending Skipper], NOT locked;
  tier_render.py unchanged (its render mode still refuses without
  env inputs — plain_tier.py is the builder that now exists).

## [6.12.1] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 22:16–22:17 WIB
  (mask wilayah: script + skill + aturan + "Ini lampirkan juga"
  / "Iya push").
- What: verified builder creator/scripts/buat_mask_wilayah.py
  already in repo and reproducible (rerun to a temp dir: 24
  masks, 12 BELUM ADA, proof sheet byte-identical to the sheet
  shown to Skipper); SKILL.md procedure/commands now point at
  the mask builder, §3 rules, result/mask/ and the proof sheet
  explicitly (masks stay in environment, no separate skill);
  §3 gains the attribution line, the no-invented-mask line, and
  the embedded proof sheet
  result/contact-sheet/20261226-baghdad-environment-contact-sheet-mask-wilayah.png
  with [TEST pending Skipper] caption; README folder list and
  MANIFEST +1 entry for the sheet.
- Why: script/skill/rules/attachment for the masks complete in
  one home. Status unchanged: [TEST pending Skipper] UNSELECTED,
  entered is not locked; mask PNGs untouched; BELUM ADA list
  unchanged (byzantium/georgia/nizari/novgorod both slices,
  abbasid/dali/goryeo/rum in 1264).

## [6.12.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 22:04 WIB (mask
  wilayah — masks for VO-named polities — enter the repo).
- What: result/mask/ with 24 soft-alpha PNGs 3840×2160 mode L
  Robinson (14 for 1258 slice, 10 for 1264) for the 18 locked
  Baghdad parties (tier_render.NEGARA_ALIAS ids) that have a
  Cliopatria polygon, plus source-polygon GeoJSON subset and
  metadata JSON (bbox/px nonzero/centroid/sha256, mapping,
  BELUM ADA list); builder creator/scripts/buat_mask_wilayah.py
  (Cliopatria CC BY 4.0 via CLIOPATRIA_GEOJSON, nominal "(...)"
  dropped, wash alpha/0,05 as mask v1, mamluk 1258 Syria cut,
  delhi = "Mamluk Dynasty"); MANIFEST +26; README folder list,
  CATALOG E6–E8 status, rules §3 + §1D pointer.
- Why: mask gate (§1D) had no mask files in repo. Honest limits:
  [TEST pending Skipper] UNSELECTED, entered is not locked;
  byzantium/georgia/nizari/novgorod have no Cliopatria polygon in
  either slice and abbasid/dali/goryeo/rum none in 1264 — no mask
  invented for them; snapshot polygons are not exact-year borders
  (dali 1258 and latin 1264 warnings in metadata); no Natural
  Earth land intersection (not a builder input).

## [6.11.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 22:03 WIB
  ("push semua keputusan terkait map furniture wash base
  texture terrain kota list dll") — audit of tonight's map
  decisions; already-pushed items verified, not duplicated
  (city list 4ab9ccb, compass/contact/scale-bar 84ca596,
  banner-name 5903308, furniture §1A/anchor §1B earlier).
- What: §1F map rapat bertekstur divonis bagus 21:38 (gain
  0,72, kontur 250/0,52, pantai 0,62, mott 0,26, scalerank
  ≤7; sigma 0,9/tex 2,1× superseded by §1E) + wash politik
  basis 9px/0,20/6px honest status + opacity order
  0,85→0,595 / 0,75→0,525 then B; §1G road region/tactical
  alpha layers result/road/; §1H font dynamic diterapkan
  21:52 + label classes + mountain/hill labels + lake-label
  class (example NOT yet rendered) + pin display sizes
  53/25/18, 50/22/17; §1I render-from-source flow. Sheets
  embedded in rules (map-rapat, font-style), scripts entered
  creator/scripts/, MANIFEST +4, checklist rows 18-21,
  superseded entries.
- Why: all tonight's map decisions in repo, one rule one
  home; plain tiers §1D still BELUM ADA, render sources
  outside repo stated honestly.

## [6.10.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdict 2026-12-26 22:01 WIB
  ("Opsi B kunci") over sheet
  20261226-environment-base-bersih.png.
- What: base-map opsi B rapat locked as canonical §1E (tint
  0,595 and sea-wash mean opacity 0,525 unchanged; sea
  variasi/pooling 0,07→0,02, floor/ceil 0,385/0,644→0,46/0,59;
  paper texture 2,1×→1,0×; relief sigma 0,9→1,8, gain 0,72);
  political wash unchanged (gradasi 9px, fill 0,20, celah 6px).
  Finished B panels entered result/base-map/ (region+tactical)
  and embedded in §1E; sheet script entered
  creator/scripts/buat_sheet_base_bersih.py; BASE_MAP_OPSI_B
  constant in sea_region.py (old SEA_WASH_EP2 default not yet
  replaced globally); T6 pointer, superseded entry, checklist
  row 17, MANIFEST entries.
- Why: Skipper verdicted B; one rule one home. Honest limits
  recorded in §1E: render inputs still in production workspace
  outside repo, plain base tiers §1D still BELUM ADA, font
  dynamic size not separately locked, no lake label in panel B.

## [6.9.0] - 2026-12-26

- Who: Kowalski (subagent lane shot-plan gate), Opus pre-render
  gate review, Skipper approved 2026-12-26 21:48 WIB.
- What: tier_render NEGARA_ALIAS (18 locked Baghdad parties) +
  alias-aware check_mask_gate, now called by the shot-plan gate;
  scale-bar removed from tier layer list; result/MANIFEST world
  PNG entries carry jenis_base: komposit; region_v17/tactical_v17/
  war_v18/build_war16 draw round city-pin besar gold ring instead
  of castle disc; §1D gate-wiring notes. Also corrected the 6.6.0
  wording below: 1,500 km measured 12.3x upscale, usability
  awaiting Skipper's eye (was "measured unusable").
- Why: mask-only-VO and plain-base rules had no gate; castle disc
  superseded 2026-12-26 still drew in four renderers.

## [6.8.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 20:52 WIB
  ("Masukkan aset dong. Lalu cek sourcenya lalu tambahkan").
- What: v1 locked city list + coordinates (87 entries,
  region/tactical, roles penting/cerita/tambahan) entered as
  result/kota/20261226-umum-environment-kota-koordinat-region-tactical.json
  with _source note; MANIFEST entry; rules pointer.
- Why: data was locked in v1 (2026-12-21) but absent from
  raw-asset. Source check: original coordinate source not
  recorded in v1; coordinates are rounded modern city lon/lat,
  spot-checked (London, Paris, Constantinople, Baghdad).

## [6.7.0] - 2026-12-26

- Who: Kowalski, on Skipper's verdicts 2026-12-26 19:57 WIB
  ("Scalenya gausah pakai", "Scale ga perlu"), 20:06-20:08 WIB
  (sketch compass reference, "Oke. Simpan dan kunci"), push
  approved 20:12 WIB.
- What: compass locked as the tall sketch compass rose
  (generative alpha 1240x1759, ornamental N/S, sepia-ochre)
  replacing the code-painterly compass proof at the same
  result/furniture/ name; §1A/§1C/T10/checklist/tier-plan
  updated, reference licence recorded NOT verified. Scale bar
  removed everywhere: [TEST] proof PNG deleted, rules/checklist
  say not used, furniture.py now draws border sobekan only so
  it cannot overwrite the locked compass.
- Why: Skipper verdicted the compass form and rejected the
  scale bar; superseded forms cleaned so they cannot revert.

## [6.6.0] - 2026-12-26

- Who: Kowalski, on Skipper's decision 2026-12-26 17:59 WIB
  (plain base, separate wash/label/compass layers, tiered
  DEM/vector zoom render, 1,500 km proof still, mask only for
  VO-named polities).
- What: rules §1D canonical (plain base; locked framed/dasar PNGs
  re-labelled composite reference, plain tiers BELUM ADA; tier
  render; mask VO-only gate) + §1/§2/§3/T5 notes; plan
  creator/support/tier-render-plan.md; script
  creator/scripts/tier_render.py (plan/proof1500/render-refuses-
  on-BELUM-ADA); proof still result/tier-proof/ 1,500 km Baghdad
  from locked base (156x87 native px, 12.3x upscale) [TEST
  pending Skipper eye]; checklist rows 14-16; manifest war/micro
  status given explicit [LOCKED] label (was unclassified/lagging)
  + LFS-pointer note, world composite note, tier-proof entries.
- Why: one rule one home; single-raster zoom measured at 1,500 km
  as 156x87 native px / 12.3x upscale, usability awaiting Skipper's
  eye verdict (not verdicted unusable); missing tier inputs
  recorded BELUM ADA, not invented.

## [6.5.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 17:47-17:51 WIB
  ("Yaudah. Terapkan saran mereka", "Kalau perlu generatif
  gapapa", font Cormorant+Italianno utama Alegreya opsi tambahan,
  "Lanjutkan keduanya juga"), applying the Opus+Gemini
  data-sheet/raw-asset review. Form [TEST pending Skipper]
  unless a lock is named.
- What: furniture alpha proof set result/furniture/
  (border sobekan, kompas, scale bar) via creator/scripts/
  furniture.py; rule note in environment-rules.md.
- Why: one rule one home; gaps closed with proof renders, missing
  sourced material recorded BELUM ADA instead of invented.

## [6.4.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:53 WIB
  ("Hapus", deleting the terrain folder).
- What: terrain rule moved here unchanged as canonical §1C —
  base map only, no added trees/mountains [LOCKED Skipper
  2026-12-26 12:49 WIB]; glyph terrain [REJECTED Skipper
  2026-12-26] recorded as history, pine-tree logo prohibited;
  compass/scale bar stay with furniture §1A, final form
  [TEST pending Skipper]. Checklist #13, superseded entry.
- Why: terrain overlapped environment (base map carries the
  terrain); one rule, one home.

## [6.3.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:51 WIB
  ("Hapus aja deh ini texture frames").
- What: Locked map surfaces T1/T3/T5/T6/T10 and the two T5 strong-wash references moved here unchanged from textures-frames.
- Why: textures-frames overlapped rel-thumbnail/rel-timeline/
  environment; locked material keeps one canonical home,
  11 schematic [UNSELECTED] candidates deleted with the folder.

## [6.2.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:48 WIB
  ("Buat aturan zoom. Ketika zoom pastikan ada kondisi yang
  bisa membuat penonton tahu ini dimana. Contoh. Seperti
  pegunungan, laut dll").
- What: Zoom location-anchor rule locked as canonical §1B:
  every zoom stop carries at least one readable geographic
  anchor (sea/river/mountains/lake/coastline/labelled city/
  labelled territory), labelled where shape alone does not
  name the place; a zoom never stops on an empty field with
  no marker; where no natural anchor exists in frame, a
  city/territory label or the conditional inset (§1A) is
  mandatory; anchor named in the shot plan. Checklist #12.
- Why: the viewer must always be able to tell where the
  zoom has landed; one rule, one home — environment §1B.

## [6.1.0] - 2026-12-26

- Who: Kowalski, on Skipper's order 2026-12-26 13:46 WIB
  ("Oke. Kunci deh untuk furniture").
- What: Furniture per zoom locked as canonical §1A (no permanent inset/legend under continuous zoom, conditional brief inset+legend after war/micro cut then fade; label counts; banner world–theatre vs troop war/micro never together/no morph; dynamic damped banner/shield/label scale, furniture fixed screen px, threshold fades; compass world only, scale bar close-theatre + war/micro). Numeric Gemini/Opus zoom bands stay [TEST] until the 1,500 km still.
- Why: one rule, one home — environment §1A is canonical,
  neighbouring folders point there instead of restating.

## [6.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:38 WIB ("Lakukan kanonikal ini di semua folder raw asset" —
  folder named for the asset type, no `calon xxx` folder).
- What: 1 file(s) regrouped by type: locked-reference JSON out of `result/` root into `result/reference/`.
  Status/episode stay in file names and `MANIFEST.json`
  (`old_name` records each previous path); file names unchanged.
- Why: one canonical folder grammar across all raw-asset
  skills — folder = type, never status, episode or candidacy.
  Ownership checker now FAILs `calon*`/`locked`/`test`/
  `*-terkunci`/`episode-*` folders and loose `result/` root files.

## [5.0.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:32 WIB ("Tata ulang isi folder bekas migrasi ... harusnya
  masuk ke result nih yang bekas migrasi").
- What: 6 migrated asset file(s) moved `assets/` -> `result/` (subfolders and file names unchanged, MANIFEST.json now in `result/`); `support/` -> `creator/support/`, `tests/` -> `review-qc/tests/`. This skill's folders are now only `creator/`, `result/`, `review-qc/`.
- Why: migrated material belongs in `result/`, not in a separate
  `assets/` folder; skill structure is creator/result/review-qc
  only. Major bump: asset paths changed (incompatible).

## [4.1.0] - 2026-12-25

- Who: Kowalski (subagent lane), on Skipper's order 2026-12-25
  23:21 WIB ("Oke coba pecah dulu" — split engine v1 per v2 stage).
- What: 18 engine v1 Python files moved into this skill
  (creator/scripts/, tests in tests/): api_world.py, base_zoom_1258.py, buat-mask-paket-a.py, build_region16.py, build_tactical16.py, build_war16.py, partition.py, region_parchment.py, region_v17.py, render_peta_dunia_1204_v4.py, render_peta_dunia_1258.py, river_route.py, sea_region.py, tactical_v17.py, terrain_layer.py, terrarium.py, war_v18.py, world_parchment.py. Byte-identical
  copies from the v1 working tree (sha256 verified); no behaviour
  changed. Full split map: skill/00-tools/ENGINE-MAP.md.
- Why: engine v1 was one block per episode; v2 is split per stage
  01-08, so each module now lives with the skill that owns its
  rules. Minor bump: new scripts added, no rule meaning changed.

Every version records the date, the version, who changed it, what
changed and why. `VERSION` always matches the top entry here.
Canonical versioning rules: repository root `README.md`
(`../../../README.md`).

## [4.0.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 23:15 WIB ("Ini
  rapikan. Jelek banget. Ga jelas"), with his clarification the same
  minute: environment contains maps only.
- What: `assets/` restructured to maps only — `world-map/` (locked
  base 3840 + dasar, renamed from `calon-world-base-regional/`),
  `war-map/` (generative 350 km), `micro-map/` (generative 20 km),
  plus `MANIFEST.json` (39 -> 4 entries) and the locked-reference
  manifest at assets root. Removed from environment: geographic
  source data, DEM/render code, palette/overlay/border-line
  candidates and overrides, and the superseded first candidate set.
  File names follow the repository naming rule; paths updated in
  environment-rules, the acuan manifest, and test fixtures.
- Why: one clear home per map; data/code/palette clutter made the
  folder unreadable. Major bump: paths and contents changed
  incompatibly.

## [3.0.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 23:14 WIB, confirmed
  ("Hapus lainnya"), after identifying the generative war/micro maps
  23:13 WIB ("Nah ini. Keduanya adalah war dan micro"); Skipper also
  said "trees" 23:14 WIB, recorded verbatim in the acuan manifest
  war/micro traits.
- What: deleted 51 other map files from `assets/`: all 43 old
  territory masks under `masks/` (incl. prolog masks and index/metadata
  json), 4 old war/micro locked references (blok4 micro garnisun,
  war350 grading fix, war-hyb base map, war-hybrid still), 2 candidate
  terrain images (calon terrain-war/micro), and 2 candidate contact
  sheets showing them. MANIFEST 90 -> 39 entries. Acuan manifest
  war/micro entries now point to the kept generative files; deleted
  references recorded in `ditarik`.
- Kept: locked world-base-regional (Skipper 2026-12-25 22:41 WIB),
  generative war 350 km + micro 20 km terrain, geographic source data
  (`data/` Cliopatria/Natural Earth), palette/overlay/border-line
  candidates, palette-overrides, code-dem.
- Why: only the locked world map and the generative war/micro maps
  remain as maps; other maps invite wrong-map use and overlap.
  Major bump: material removed incompatibly.

## [2.0.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 22:53 WIB, confirmed
  23:05 WIB ("Hapus map world map, regional dan tactical lama").
- What: deleted 21 old world/regional/tactical map files from
  `assets/`: all 11 files under `world-base/` (1204 plain v4 +
  ep2-1258 olive-era bases, grade/provenance json), the superseded
  `world-olive-fill-kuat` locked reference, DEM builders
  `build_region16.py` + `build_tactical16.py`, and 7 superseded
  candidate base/zoom images (`calon-20261225` base-world/zoom-area/
  zoom-local, `calon-revisi-gemini` base-polos/base-world/zoom-area/
  zoom-local). MANIFEST 111 -> 90 entries. Acuan manifest levels
  region/tactical removed; world/war/micro remain.
- Kept: locked world base regional A in `calon-world-base-regional/`
  (Skipper 2026-12-25 22:41 WIB; regional = same world map, zoom
  only), war/micro terrain + references + `build_war16.py`, masks,
  data, palette/overlay/border-line candidates awaiting verdict.
- Why: old world/regional/tactical maps superseded by the locked
  single world map with continuous zoom; keeping them invites
  wrong-base reverts. Major bump: material removed incompatibly.

## [1.4.0] - 2026-12-25

- Who: Kowalski, on Skipper's verdict 2026-12-25 22:41 WIB
  ("Oke. Sekarang kunci world map pakai itu").
- What: world base regional A (1.3.0 candidate) is now [LOCKED]:
  framed 3840 sha256 `d8bb5878…cbe7b1f`, borderless dasar sha256
  `d6a402f7…a40ce6`, render script locked with it. Acuan manifest
  world entry replaced (file + sha256 + traits, median measured
  236,210,164); old olive world reference moved to `ditarik`
  (superseded, history only). Rule recorded in
  `creator/environment-rules.md` §2: episode-2+ world base =
  regional A parchment textured DEM, and **regional view uses the
  same world map, different zoom only** — no separate regional
  base. Flat-Vox-surface / B parchment olive world look superseded
  as the ep2+ world surface (newer wins).
- Why: Skipper locked the textured regional base as the world map.
  Minor bump: new locked rule/material, no incompatible removal.

## [1.3.0] - 2026-12-25

- Who: Sonnet (Claude), on Skipper's order 2026-12-25 22:29 WIB.
- What: world base candidate [UNSELECTED calon] in
  `assets/calon-world-base-regional/` (framed + borderless 3840, render
  script). Region A parchment (`recolor_region_a`, tan/sepia) replaces World B
  olive on terrain only; land gain sepia instead of olive; relief local
  contrast and paper mottling on land and sea. Re-rendered through the 1258
  pipeline; geography, lines, labels, border plate and political wash kept
  (wash interior differs about 1/255 from the old world).
- Known, unchanged from the old world: the framed version's border plate
  covers most of the map-data credit; the borderless version shows it.
- Why: Skipper likes the old world but its base lacks texture. Minor bump:
  new candidate material.

## [1.2.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 22:15 WIB (Gemini review fixes).
- What: 10 revised candidate(s) [UNSELECTED calon] in
  `assets/calon-revisi-gemini/`: one 3840 world base + polos base rendered
  from real geography (Cliopatria 1258 polities, Natural Earth land/rivers,
  Terrarium DEM relief), zoom-area/local cropped from that same base,
  semi-transparent wash palette (Song/Delhi darkened, close pairs widened),
  border-line styles tested on wash with thicker dotted, transparent
  M1 focus-dim (outside feathered) + M2 ring with ink outline + proof on
  red/gold wash, contact sheet. War/micro terrain deferred until base verdict.
- Why: Gemini verdict on calon sheet: reject blob base/zoom/terrain, fix
  palette/border/overlays; nothing locked before Skipper verdict.
  Minor bump: new candidate material.

## [1.1.0] - 2026-12-25

- Who: Kowalski, on Skipper's order 2026-12-25 21:41 WIB.
- What: 9 generated candidate asset(s) [UNSELECTED calon] in
  `assets/calon-20261225/` (footage-finder: candidate list only, no
  external file) from Baghdad script v2.9 + map-classic style,
  manifest sha256/licence entries, contact sheet in `result/`.
- Why: Skipper asked for all raw-asset candidates generated before
  locking; schematic candidates only, nothing locked before his
  per-folder verdict. Minor bump: new candidate material.

## [1.0.3] - 2026-12-25

- Who: Kowalski (lane C), Opus full-repo review fix steps 6+7, on Skipper's order.
- What: Vox zoom rule deduped to pointer to 04-shot-plan home.
- Why: close false-green gates, one rule one home, stale text/pointers; taste decisions stay pending Skipper. Patch bump: gate honesty/pointers, no rule meaning changed.

## [1.0.2] - 2026-12-25

- Who: Kowalski (agent lane), on Skipper's order 2026-12-25 18:05 WIB.
- What: Renamed 75 migrated asset file(s) under `assets/` to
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
