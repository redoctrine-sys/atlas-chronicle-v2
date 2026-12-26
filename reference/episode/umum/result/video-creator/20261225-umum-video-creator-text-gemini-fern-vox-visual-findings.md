# Gemini analysis — Fern and Vox visual style, deepened

- Source: Gemini via Antigravity CLI (agy 1.6.4, model gemini-helium-high), consulted 2026-12-25 20:59 WIB on Skipper order; input was our measured Fern/Vox/Atlas numbers
- Licence: own consultation output, study proposal only
- Episode: umum
- Mode: text
- Target skill: video-creator
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25

## Measurements

- Our measured input: Fern bright 0.0%, luminance 124.8, edge 0.0805, Laplacian 1735, OCR 0 words sample frame, flow 4.24/0.45, 19-39.3 cuts/min; Vox bright 62.3%, luminance 175.25, edge 0.0114, Laplacian 17, OCR 0 words sample frame, flow 3.84/0.32, 21-29 cuts/min, max hold 20.563 s; Atlas bright 54.0%, luminance 184.1, edge 0.0920, Laplacian 1855, OCR 20, flow 0.49/0.67, median shot 9.37 s.
- single-source consultation text; Gemini added no new measurement; its text labels [Terukur] vs [Pendapat].

## Findings

- [TEST pending Skipper] Fern visual: desaturated mid-tone grey, zero bright share, high texture near Atlas (edge 0.0805 vs 0.0920) rendered matte at low luminance; feels investigative because dark field, physical texture, and phash jumps sync to VO onset. Evidence: 0:10 and 1:00 frames, palette #7d796e/#a3a6aa, luminance 124.8
- [TEST pending Skipper] Vox visual: bright triadic contrast dark teal/near-white/mint, flat graphic edge 0.0114 Laplacian 17, clean negative space; stepped annotation inside long hold moves eye without cutting. Evidence: 1:00 frame, bright 62.3%, max shot 20.563 s
- [TEST pending Skipper] OCR 0 in Fern/Vox sample frames is sampling, not absence of typography: single frame in fast rotation / stepped reveal gap, diegetic or transitioning text. Evidence: 1:00 frames OCR 0 vs numbered title cards and document highlight in shot sequence
- [TEST pending Skipper] Borrow for Atlas: Vox stepped reveal inside Atlas long hold, dark-cool accent anchor (prussian/teal-slate, not mint), Fern local de-emphasis and edge vignette instead of global darkening, grain integration on every digital element, micro-change locked to VO onset, zero black frame. Evidence: 0:00-3:00 measured ranges above
- [TEST pending Skipper] Do not borrow: Fern luminance drop to 124.8, Fern/Vox cut rate on Atlas texture, Vox mint/sterile white flat surface, numbered web-style cards. Evidence: 1:00 frames, edge 0.011 Vox vs 0.092 Atlas

## Gemini answer verbatim

> **Keterangan label:** **`[Terukur]`** merujuk langsung ke data 180 detik pertama Anda (frame sampel 60 dtk kecuali disebut). **`[Pendapat]`** adalah interpretasi visual, persepsi, atau rekomendasi desain. Tidak ada angka ukur baru yang ditambahkan di luar data Anda (angka selisih/rasio pun dihindari agar sumber data tetap murni).

---

## 1. Bedah Gaya Visual: Fern (*The Kids Who Hacked The CIA*)

### 1) Warna/Palette dan Luminansi
- **`[Terukur]`** Frame 0:10 didominasi abu hangat-netral `#7d796e` (21,6%) dan `#938c8b` (18,1%), luminansi rata-rata 124,77/255, `bright share` 0,0%. Frame 60 dtk: colorgram dominan `#a3a6aa` (41,7%), luminansi 124,8.
- **`[Pendapat]`** Fern memilih **mid-tone terdesaturasi yang rata dan dingin-netral** (tidak ada bidang putih terang yang "meledak"). Karena `bright share` nol, mata tidak pernah mengalami silau; saat sebuah aksen atau sorotan masuk (mis. pada *highlight dokumen*), kontrasnya terasa tajam meski secara keseluruhan frame tetap redup. Bandingkan dengan Atlas yang terang (`#f0d8aa` 35,7%, `#c19471` 34,3%, luminansi 184,1, `bright` 54,0%).

### 2) Tipografi dan Label
- **`[Terukur]`** OCR pada frame sampel 60 dtk mencatat **0 kata**, sementara *shot sequence* menyertakan **highlight dokumen** dan **diagram**.
- **`[Pendapat]`** OCR 0 kata **bukan bukti Fern minim teks**. Kemungkinannya ada empat:
  1. Sampel tunggal jatuh di *shot* non-teks (rekonstruksi 3D, eksterior, arsip, atau *crowd*) di tengah rotasi tipe *shot* yang sangat cepat (median 0,84–1,60 dtk).
  2. Teks hadir sebagai **lapisan diegetik/arsip** (dokumen miring, perspektif 3D, kontras rendah, tertutup *highlight* atau blur gerak 4,24 px) sehingga gagal terbaca mesin OCR.
  3. Label atau judul hanya muncul sebentar dalam jendela *cut* singkat, lalu digantikan visual murni.
  4. Berbeda dengan Atlas (OCR 20 kata subtitle), Fern tidak menaruh subtitle panjang permanen di atas frame sampel, sehingga fungsi informasi terbagi antara VO dan munculan teks selektif.

### 3) Komposisi dan Ruang Negatif
- **`[Terukur]`** Rotasi tipe *shot* terjadi hampir di tiap potongan (rekonstruksi 3D, highlight dokumen, eksterior lokasi, arsip/news, diagram, crowd), dengan `phash pair distance` tinggi (17,5) dan `frame-diff` mean 15,21 tapi median hanya 4,69.
- **`[Pendapat]`** Ruang negatif Fern **dibentuk oleh nilai nada (value), bukan oleh bidang kosong datar**. Latar abu yang konsisten menyatukan subjek yang berbeda-beda; jurang antara mean dan median `frame-diff` menandakan mayoritas frame antar-momen cukup tenang/terkontrol, diselingi lonjakan pergantian adegan besar (`phash` 17,5) yang membuat tiap komposisi terasa sebagai *tableau* atau bukti baru.

### 4) Tekstur/Edge dan Material Permukaan
- **`[Terukur]`** Frame 60 dtk memiliki `edge density` Canny 0,0805 dan `Laplacian variance` 1735.
- **`[Pendapat]`** Ini sangat dekat dengan karakter Atlas (`edge` 0,0920, `Laplacian` 1855). Artinya Fern **bukan gaya vektor licin**—permukaannya kaya detail frekuensi tinggi (grain, arsitektur, sudut objek 3D, lipatan/serat dokumen, artefak arsip). Bedanya, tekstur Fern dirender pada luminansi rendah-menengah (124,8) sehingga detail tinggi itu terasa *matte*, sinematik, dan berat; sementara di Atlas tekstur tinggi hidup di atas bidang terang (184,1) yang jauh lebih terbuka dan "tercetak".

### 5) Gerak Kamera dan Gerak Elemen
- **`[Terukur]`** `Optical flow` mean 4,24 px, koherensi arah 0,45. 119 shot (t10) / 58 shot (t20), median 0,84–1,60 dtk, 19–39,3 cut/menit. `Gradual runs` median 1,1 dtk, terdapat `black frames` termasuk *fade-in* 0,0–1,6 dtk. Cut mengikuti onset VO median 0,5 dtk (41/82 dalam 0,5 dtk).
- **`[Pendapat]`** Jarak besar antara shot t10 dan t20 memperlihatkan banyak perubahan visual *halus/lokal* di dalam frame selain *hard cut* penuh. Koherensi arah 0,45 (lebih rendah dari Atlas 0,67) menandakan gerak di layar **tidak seragam seperti satu pan peta linear**—ada parallax, perubahan sudut, atau beberapa elemen bergerak dengan kecepatan berbeda. Perbandingan paling mencolok dengan Atlas (`flow` 0,49 px): kamera Fern aktif *mendorong* mata, sedangkan kamera Atlas lebih menyerupai *pembacaan lambat*.

### 6) Kenapa Terasa Begitu secara Persepsi
- **`[Pendapat]`** Fern terasa **investigatif, berat, dan mendesak** karena tiga pengali sekaligus:
  1. Luminansi mid-dark (124,8; `bright` 0,0%) memaksa fokus ke titik terang tunggal layaknya ruang arsip atau ruang sidang redup.
  2. Detail permukaan tinggi (`Laplacian` 1735) memberi bobot *fisik*—terasa seperti benda nyata, bukan infografis abstrak.
  3. Lompatan visual tinggi (`phash` 17,5) yang sinkron rapat ke onset VO (median 0,5 dtk) menciptakan sensasi "bukti demi bukti diletakkan di meja" tanpa memberi waktu bagi mata untuk bosan. Keberadaan *black frames* dan *fade-in* 0,0–1,6 dtk menambah kesan bab yang sinematik.

### 7) Yang Bisa Diambil & Jangan Diambil oleh Atlas Klasik
- **Ambil:** **`[Pendapat]`**
  - **Hierarki perhatian lewat *highlight* terisolasi**, bukan menggelapkan seluruh frame: biarkan `#f0d8aa` tetap terang, tapi redupkan **kontras** elemen latar (peta sekunder/label non-aktif) ke arah `#c19471` atau abu hangat kertas tua saat fokus pindah ke satu titik atau satu kutipan.
  - **Materialitas tinggi di elemen data:** blok pasukan *code* dan plakat *data sheet* sebaiknya terasa memiliki "tinta dan tekanan cetak" (selaras dengan tekstur `edge` 0,0920 Atlas), bukan kotak UI mengilap.
  - **Sinkronisasi aksen visual dengan onset VO:** meski Atlas tidak perlu ikut `median shot` 0,84–1,60 dtk, pergantian *focus state* (sorot wilayah, buka plakat, geser penanda Rel timeline) sebaiknya jatuh dekat onset kalimat kunci seperti disiplin 0,5 dtk Fern.
  - **Vignette sangat halus di perimeter luar saja:** tempatkan penggelapan lembut di tepi luar *border sobekan plat buku* agar menyatu dengan nuansa arsip tua tanpa menurunkan `bright share` parchment inti.
- **Jangan diambil:** **`[Pendapat]`**
  - **Jangan turunkan luminansi inti parchment** ke wilayah Fern (124,8) dan **jangan habisi `bright share`**—identitas cetak klasik Atlas akan berubah jadi ruang forensik kelam dan kehilangan daya tarik peta terang `#f0d8aa`.
  - **Jangan tiru frekuensi `cut` penuh** 19–39,3 cut/menit atau `phash` 17,5 pada peta utama; terlalu sering melompat menghilangkan orientasi spasial yang justru jadi alasan orang menonton kanal sejarah peta.
  - **Jangan meniru absennya subtitle** jika Alegreya adalah jangkar baca; cukup jaga subtitle tetap tenang di zona bawah.
- **Resep Visual Konkret (adaptasi Fern untuk Atlas):** **`[Pendapat]`**
  - **Warna aksen:** gunakan *muted slate/iron-grey* (nuansa dingin-redup terinspirasi `#7d796e`–`#a3a6aa`) khusus untuk status *non-aktif/konteks* dan *bistre/cokelat tinta tua* atau *terakota redup* untuk fokus utama—jangan pakai hitam pekat mentah.
  - **Plakat (*data sheet*):** latar parchment sedikit lebih gelap daripada bidang peta agar terpisah secara nada, bingkai garis tipis ganda bergaya ukiran plat, sudut tajam (bukan *rounded card* modern), *grain* kertas seragam dengan peta agar terasa menempel di halaman yang sama.
  - **Highlight dokumen/kutipan:** sapuan kuas tembus pandang hangat (nuansa oker/kuning madu tua atau terakota tipis) di bawah teks Alegreya/dokumen arsip, bukan kotak neon.
  - **Vignette & grain:** *vignette* tinta sepia sangat tipis hanya mengunci sudut terluar di belakang sobekan kertas; *grain* monokrom halus konsisten di atas still Delacroix, plakat, dan blok pasukan *code* supaya menyatu secara optik.

---

## 2. Bedah Gaya Visual: Vox (*wall of eyes US-Mexico border*)

### 1) Warna/Palette dan Luminansi
- **`[Terukur]`** Frame 1:00 membagi ruang ke tiga kutub tegas: dark teal `#1a3431` (28,4%), near-white `#fdfef8` (28,3%), dan mint `#d1fed6` (17,1%); luminansi rata-rata 175,25/255, `bright share` 62,3%. Colorgram dominan `#cafcd0` (29,4%).
- **`[Pendapat]`** Luminansi Vox **jauh lebih dekat ke Atlas** (184,1; `bright` 54,0%) dibanding Fern—keduanya adalah gaya **terang & terbaca**. Bedanya, Vox memakai **kontras triadik tajam** (gelap pekat `#1a3431` vs putih bersih `#fdfef8` vs aksen mint berpendar `#d1fed6`/`#cafcd0`), sedangkan Atlas bersifat analog-hangat (`#f0d8aa` dan `#c19471` berada di keluarga krem-okre yang berdekatan).

### 2) Tipografi dan Label
- **`[Terukur]`** OCR pada frame sampel 60 dtk juga mencatat **0 kata**, sementara *shot sequence* memuat **kartu judul bernomor** dan **anotasi stepped** tiap 0,7–1,5 dtk di dalam *graphic hold* (max shot 20,563 dtk).
- **`[Pendapat]`** Sama seperti Fern, **OCR 0 bukan berarti Vox miskin tipografi**—justru sebaliknya:
  1. Sampel 60 dtk kemungkinan jatuh pada *shot* tanpa huruf penuh (mis. aerial, b-roll, presenter, atau frame transisi grafis sebelum label *stepped* muncul).
  2. Teks grafis Vox biasanya masuk **bertahap** (muncul saat beat 0,7–1,5 dtk), sehingga satu *snapshot* tunggal rawan menangkap momen jeda kosong atau momen transisi buram (`frame-diff` median Vox tertinggi: 8,9).
  3. Di gaya Vox, teks berfungsi sebagai **penanda hierarki informasi** (judul bernomor, label poin), bukan subtitle naratif panjang seperti 20 kata Alegreya di Atlas.

### 3) Komposisi dan Ruang Negatif
- **`[Terukur]`** `Bright share` 62,3%, `edge density` sangat rendah (0,0114), `Laplacian` sangat rendah (17), dan `phash pair distance` lebih rendah dari Fern (10,8 vs 17,5).
- **`[Pendapat]`** Ruang negatif Vox adalah **ruang bersih aktif**—bidang luas tanpa gangguan tekstur (`#fdfef8` dan blok `#1a3431`/`#d1fed6`) yang sengaja dikosongkan supaya satu informasi baru langsung menonjol saat masuk. `phash` 10,8 menunjukkan konsistensi visual antar-*shot* lebih tinggi: banyak komposisi yang saling bertautan atau mempertahankan warna/struktur dasar yang sama saat elemen berubah.

### 4) Tekstur/Edge dan Material Permukaan
- **`[Terukur]`** Frame 60 dtk memiliki `edge density` 0,0114 dan `Laplacian variance` 17—jauh di bawah Atlas (0,0920 / 1855) maupun Fern (0,0805 / 1735).
- **`[Pendapat]`** Inilah pembeda paling ekstrem: di sampel itu, Vox adalah **bidang grafis super bersih/datar** tanpa kebisingan frekuensi tinggi. Karena tidak ada tekstur kertas atau serat yang bersaing dengan mata, perubahan bentuk atau warna sedikit saja langsung terbaca. Mengadopsi permukaan sehalus ini ke Atlas akan langsung menghancurkan karakter cetak antik peta dan still Delacroix.

### 5) Gerak Kamera dan Gerak Elemen
- **`[Terukur]`** `Optical flow` 3,84 px, koherensi arah terendah (0,32). `Frame-diff` mean 18,73 dan median 8,9 (tertinggi dari semua sampel), `gradual runs` median 1,2 dtk, **0 black frame**. 88 shot (t10) / 64 shot (t20), median 1,40–1,61 dtk, 21–29 cut/menit, tapi **`max shot` 20,563 dtk** dengan **anotasi stepped tiap 0,7–1,5 dtk**. VO onset ke cut median 0,7 dtk.
- **`[Pendapat]`** Inilah pelajaran paling penting bagi Atlas Chronicle: Vox membuktikan **tidak perlu memotong frame setiap detik agar layar terasa hidup**. Dalam satu *graphic hold* panjang (hingga 20,563 dtk), koherensi arah rendah (0,32) dan `frame-diff` median tinggi (8,9) menunjukkan *banyak elemen kecil bergerak/muncul bertahap* di dalam satu kanvas. Nol *black frame* menjaga rasa kesinambungan yang mulus dan editorial—berbeda dari *fade-in* gelap Fern.

### 6) Kenapa Terasa Begitu secara Persepsi
- **`[Pendapat]`** Vox terasa **jernih, cerdas, modern, dan edukatif-langsung** karena gabungan:
  1. Luminansi terang (`bright` 62,3%) dengan pemisahan nilai ekstrem (gelap `#1a3431` vs terang `#fdfef8`).
  2. Ketiadaan polusi tepi (`Laplacian` 17) sehingga otak langsung mengolah struktur logis/angka tanpa harus menyaring tekstur.
  3. Ritme **stepped reveal** (0,7–1,5 dtk) di dalam satu panggung statis/hold panjang membuat penonton merasa "dituntun langkah demi langkah", seperti guru menggambar diagram di papan tulis terang.

### 7) Yang Bisa Diambil & Jangan Diambil oleh Atlas Klasik
- **Ambil:** **`[Pendapat]`**
  - **Mekanisme *graphic hold* dengan anotasi *stepped*:** ini cocok secara alami dengan Atlas yang sudah punya `median shot` 9,37 dtk. Peta boleh ditahan lama, asalkan tiap 0,7–1,5 dtk ada *satu* penambahan informasi mikro (garis rute tergambar, satu blok pasukan *code* muncul, satu titik Rel timeline menyala, satu baris data sheet terungkap).
  - **Disiplin kontras tinggi untuk aksen penjelas:** seperti `#1a3431` memisahkan diri dari `#fdfef8`, Atlas butuh satu warna aksen **gelap-dingin** (mis. *deep prussian/teal-slate* redup) agar elemen analitis menonjol tegas di atas pasangan analog hangat `#f0d8aa`–`#c19471`.
  - **Zero black frame antar-segmen dekat:** transisi lembut tanpa jatuh ke layar hitam (selaras dengan `gradual runs` 1,2 dtk) menjaga nuansa halaman atlas yang terus terbuka.
- **Jangan diambil:** **`[Pendapat]`**
  - **Jangan pakai mint/neon datar (`#d1fed6`/`#cafcd0`) atau putih digital steril (`#fdfef8`)**—itu akan langsung menabrak parchment hangat dan membuat still Delacroix terlihat tempelan.
  - **Jangan pangkas detail tekstur** Atlas (`Laplacian` 1855) menjadi bidang vektor datar (`Laplacian` 17).
  - **Jangan pakai *kartu judul bernomor* bergaya aplikasi web/flat UI**; terjemahkan logika penomorannya menjadi **indeks plat/figur buku** (mis. label Romawi/angka klasik pada border sobekan atau plakat).
- **Resep Visual Konkret (adaptasi Vox untuk Atlas):** **`[Pendapat]`**
  - **Warna aksen:** pinjam *hubungan suhunya*, bukan hex mint-nya—ganti pasangan `#1a3431` + `#d1fed6` menjadi *deep archival teal/biru Prusia kusam* (gelap untuk garis rute, kepala plakat, teks utama) dipasangkan dengan *sage/verdigris pucat* atau *krem gading terang* sebagai pengisi tipis, tanpa menyaingi dominasi `#f0d8aa`.
  - **Plakat (*data sheet*):** tampilkan isi plakat secara **bertahap (*stepped*)** mengikuti ritme Vox 0,7–1,5 dtk—rangka/judul dulu, lalu angka/label utama, lalu catatan pembanding—sehingga `edge density` peta tetap kaya namun *beban baca per momen* tetap seringan Vox.
  - **Highlight:** pakai *underline/bracket* tinta presisi dan blok warna ber-alpha tipis ala *marker* arsip pada elemen aktif, sambil membiarkan permukaan kertas tembus dari bawahnya (hindari blok warna *solid opaque* mentah).
  - **Vignette & grain:** jangan bersihkan *grain* di bawah elemen grafis; biarkan garis dan blok pasukan *code* ikut menyerap tekstur parchment (*multiply* atau tepi tinta halus) agar terintegrasi, bukan melayang seperti stiker Vox.

---

## 3. Tabel Perbandingan: Fern vs Vox vs Atlas Chronicle

Seluruh angka di bawah **`[Terukur]`** dari data Anda; baris sintesis karakter berlabel **`[Pendapat]`**.

| Aspek | Fern (*CIA*) | Vox (*US-Mexico*) | Atlas Chronicle (Saat Ini) |
|---|---|---|---|
| **Shot t10 / t20** | 119 / 58 | 88 / 64 | — (belum diukur terpisah di data) |
| **Median durasi shot** | 0,84–1,60 dtk | 1,40–1,61 dtk (max hold 20,563 dtk) | 9,37 dtk |
| **Frekuensi cut** | 19–39,3 cut/menit | 21–29 cut/menit | 4,98 cut/menit |
| **Luminansi rata-rata** | 124,77 (0:10) / 124,8 (60 dtk) | 175,25/255 | 184,1 |
| **Bright share** | 0,0% | 62,3% | 54,0% |
| **Palette dominan** | `#7d796e` (21,6%), `#938c8b` (18,1%), `#a3a6aa` (41,7%) | `#1a3431` (28,4%), `#fdfef8` (28,3%), `#d1fed6` (17,1%), `#cafcd0` (29,4%) | `#f0d8aa` (35,7%), `#c19471` (34,3%) |
| **Edge density (Canny)** | 0,0805 | 0,0114 | 0,0920 |
| **Laplacian variance** | 1735 | 17 | 1855 |
| **OCR frame sampel** | 0 kata | 0 kata | 20 kata (subtitle) |
| **Optical flow / Koherensi** | 4,24 px / 0,45 | 3,84 px / 0,32 | 0,49 / 0,67 |
| **phash pair distance** | 17,5 | 10,8 | — |
| **Transisi frame-diff (mean / median)** | 15,21 / 4,69 | 18,73 / 8,9 | — |
| **Gradual runs / Black frames** | Median 1,1 dtk / ada (incl. fade-in 0,0–1,6 dtk) | Median 1,2 dtk / 0 black frame | — |
| **VO onset ke cut** | Median 0,5 dtk (41/82 dalam 0,5 dtk) | Median 0,7 dtk | — |
| **Loudness** | -16,01 LUFS | -14,65 LUFS | -16,45 LUFS |
| **Sintesis persepsi `[Pendapat]`** | Investigatif, redup, bertekstur berat, lompatan bukti cepat | Jernih, terang, grafis bersih, penjelasan *stepped* di dalam *hold* | Hangat, klasik, sangat bertekstur, tapi gerak & perubahan mikro paling lambat |

---

## 4. Lima Resep Prioritas untuk Atlas Chronicle

Semua poin di bawah adalah rekomendasi **`[Pendapat]`** yang bertumpu pada kesenjangan **`[Terukur]`** di tabel atas:

1. **Ubah *graphic hold* Atlas dari "diam lama" menjadi *stepped reveal* ala Vox.**
   Atlas punya `median shot` 9,37 dtk dan `flow` 0,49 dengan koherensi tinggi 0,67—peta terasa terlalu seragam dan pasif. Pertahankan durasi *shot* peta agar orientasi terjaga, tetapi suntikkan **1 perubahan mikro setiap beat setara ritme Vox (0,7–1,5 dtk)**: munculkan satu blok pasukan *code*, geser sorotan di Rel timeline, atau buka satu baris *data sheet* plakat.
2. **Suntikkan jangkar aksen gelap-dingin untuk memutus dominasi analog hangat.**
   Saat ini Atlas didominasi `#f0d8aa` + `#c19471` yang satu keluarga warna. Pinjam *logika kontras* `#1a3431` Vox tanpa warna neon mint-nya: gunakan **tinta biru Prusia / *deep teal-slate* kusam** sebagai aksen primer untuk garis rute aktif, label fokus, dan bingkai plakat utama agar mata langsung tahu di mana melihat, tanpa menggelapkan parchment.
3. **Gunakan *de-emphasis* lokal dan vignette pinggir, bukan penggelapan global ala Fern.**
   Pertahankan luminansi terang Atlas (184,1) dan `bright` 54,0%. Ambil strategi fokus Fern dengan cara meredupkan *unsur yang sedang tidak dibicarakan* (garis perbatasan sekunder/teks lama) serta menempatkan *vignette* sepia sangat tipis hanya di tepi luar *border sobekan plat buku* agar pusat perhatian terkunci di tengah.
4. **Integrasikan semua elemen digital ke tekstur frekuensi tinggi Atlas (`Laplacian` 1855).**
   Karena Atlas setara teksturnya dengan Fern (1735) dan jauh berbeda dari bidang datar Vox (17), **setiap plakat, highlight, blok pasukan *code*, dan still Delacroix** harus mewarisi *grain* kertas halus dan efek tinta meresap (tidak boleh ada warna *flat opaque* mentah seperti `#fdfef8`/`#cafcd0`). Ini menjaga ilusi bahwa semua elemen dicetak di lembar buku yang sama.
5. **Kunci perubahan visual mikro ke onset VO dan hilangkan *cut* ke hitam.**
   Ikuti disiplin *VO-sync* Fern (median 0,5 dtk) untuk **waktu munculnya highlight/plakat/pergeseran fokus** (bukan memaksa *hard cut* 19–39,3 cut/menit), dan ikuti prinsip **0 black frame** Vox untuk menjaga alur lembar peta tetap terasa bersambung. Sementara subtitle Alegreya (20 kata di sampel) tetap terjaga keterbacaannya dengan membatasi kepadatan visual di lajur bawah saat *stepped annotation* muncul di area peta.

## Do not copy

Consultation opinion only, [TEST pending Skipper]; no rule enters Atlas until Skipper verdicts it.
