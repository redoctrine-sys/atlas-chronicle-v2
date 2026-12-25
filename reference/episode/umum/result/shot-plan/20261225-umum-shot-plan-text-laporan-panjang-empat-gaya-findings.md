# Laporan panjang empat gaya — map-based, Fern, Vox, Atlas klasik

- Source: Sintesis dari entri terukur 2026-12-25 (Ollie Bye, HistoryMarche, Epic History TV, Fern, Vox, aset Atlas klasik), konsultasi Gemini via Antigravity CLI 20:57 + 20:59 WIB, review Opus atas bongkaran dan empat butir integrasi, review Gemini atas vonis Opus 21:22 WIB
- Licence: Mixed: entri eksternal copyrighted study-only, tidak ada frame/teks/kode disalin; aset Atlas karya sendiri; Gemini/Opus keluaran konsultasi, usulan studi
- Episode: umum
- Mode: text
- Target skill: shot-plan
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25
- Detailed report: yes

Laporan ini ditulis mengikuti aturan laporan detail (reference-rules
§12, perintah Skipper 2026-12-25 21:27 WIB: laporan harus detail,
bukan ringkasan). Semua temuan berstatus [TEST pending Skipper];
tidak ada satu pun yang menjadi aturan sebelum vonis Skipper, dan
integrasi empat butir ke skill shot-plan/video-creator/raw-asset
kemudian dilakukan lane lain 21:28 WIB sebagai [TEST], vonis rasa
tetap menunggu Skipper.

## Question and sample

Pertanyaan sempitnya, dari kata Skipper sendiri 2026-12-25 20:43 WIB:
ia tertarik pada flow dan gaya Vox dan Fern, dan animasi peta Epic
History juga bagus — apa yang bisa diterapkan ke Atlas klasik?

Sampel yang benar-benar diukur, bukan reputasi kanal:

| Gaya | Sumber | Rentang diukur | Resolusi salinan studi |
|---|---|---|---|
| Map-based | Ollie Bye, "History of the World: Every Year" (996 dtk) | 0:00–3:00 | 640x360 |
| Map-based | HistoryMarche, "Siege of Vienna 1683" (2035 dtk) | 0:00–3:00 | 640x360/30fps |
| Map-based | Epic History TV, "Battle of Austerlitz 1805" (1007 dtk) | 0:00–3:00 | 640x360/25fps |
| Fern | Fern, "The Kids Who Hacked The CIA" (1384,93 dtk) | 0:00–3:00, plus pass lama video penuh 2026-12-02 | 854x364/25fps |
| Vox | Vox, "The wall of eyes trained on the US - Mexico border" (322 dtk) | 0:00–3:00 | 640x360 |
| Atlas klasik | Prolog Baghdad proof laneH2 (model divonis Skipper "Pakai model ini" 10:13 WIB) + still v27 + contact sheet prolog | penuh 156,63 dtk | 960x540; still 1920x1088; sheet 1920x2364 |

Aturan hitung dinyatakan sebelum mengukur: ffmpeg scdet threshold
10 sebagai hitungan utama, threshold 20 (dan 3/5 untuk Ollie Bye)
sebagai pembanding; frame image pada 1:00 (Epic 1:30 karena frame
1:00-nya hitam; Fern palette awal pada 0:10); optical flow Farneback
12 pasang frame berjarak 0,5 detik pada grayscale lebar 320 px;
frame-diff 5 fps grayscale 160x90 untuk transisi; loudness ffmpeg
loudnorm; palette Pillow lalu colorgram; edge density Canny +
Laplacian variance OpenCV; OCR tesseract 5.3.4; phash ImageHash.
Tool terpasang 20:48 WIB atas perintah Skipper: OpenCV 5.1.0.95
headless (Apache-2.0), colorgram.py 1.2.0 (MIT), ImageHash 5.0.3
(BSD-2), tesseract 5.3.4 (Apache-2.0), di venv persisten
~/workspace/tools/atlas-visual-venv.

Yang tidak dibaca/diukur dinyatakan apa adanya: caption Epic History
gagal diambil sehingga hubungan shot–VO-nya belum terukur; visual
tools (edge/flow/palette colorgram/OCR) hanya dijalankan pada satu
frame per gaya untuk Epic/Fern/Vox/Atlas, belum untuk Ollie Bye dan
HistoryMarche; durasi peta kosong Atlas dan gradual-run Atlas di
luar 2 run pendek belum ada di data; beban baca subtitle belum
dihitung sebagai angka. Rinciannya di Limitations.

Konsultan: Gemini ditanya dua kali (analisa empat gaya 20:57 WIB,
pendalaman visual Fern/Vox 20:59 WIB) dengan masukan angka ukur
kita; Opus mereview bongkaran + empat butir integrasi; Gemini lalu
mereview vonis Opus 21:22 WIB. Karena Gemini menerima angka yang
sama, kesepakatannya bukan bukti independen — ini diakui Gemini
sendiri dan ditegaskan Opus.

## Measurements

### Pacing dan shot (measure_video.py, scdet)

| Sumber | Shot t10 | Shot pembanding | Median shot | Cut/menit | Loudness | True peak |
|---|---|---|---|---|---|---|
| Ollie Bye | 1 | t5: 3 shot median 34,16 dtk; t3: 5 shot median 7,36 dtk maks 137,72 dtk | — (1 shot) | 0 (t10) | −20,62 LUFS | — |
| HistoryMarche | 1 | t20 identik: 1 shot, 0 cut; verifikasi dump skor: 5400 frame, skor scdet maks 1,54 pada 0,033 dtk, berikutnya 0,841 pada 175,0 dtk | — (1 shot) | 0 | −15,90 LUFS | +0,09 |
| Epic History | 2 (cut pada 143,76 dtk; durasi 143,76 + 36,24 dtk) | — | — | 0,33 | −18,25 LUFS | −1,18 |
| Fern | 119, mean 1,513 dtk, median 0,84 dtk, min 0,04, maks 16,32; cut pertama 3,88 / 6,20 / 7,84 / 10,68 dtk | t20: 58 shot median 1,60 dtk; pass video penuh 2026-12-02: 304 cut, median gap 2,52 dtk, 13,2 cut/menit, static terpanjang 44,04 dtk | 0,84–1,60 dtk (sampel), 2,52 dtk (penuh) | 39,32 (t10) – 19,0 (t20) | −16,01 LUFS | +0,65 |
| Vox | 88, mean 2,046 dtk, median 1,397 dtk, min 0,041, maks 20,563; cut awal 1,71 / 4,55 / 5,92 / 7,47 / 8,68 / 9,93 lalu hold 9,09 dtk ke 19,02 | t20: 64 shot median 1,606 dtk | 1,397–1,606 dtk | 29,0 (t10) – 21,0 (t20) | −14,65 LUFS | — |
| Atlas klasik | 14, mean 11,188 dtk, median 9,367 dtk, min 4,4, maks 24,8; cut pada 5,40 / 9,80 / 15,43 / 24,53 / 48,63 / 58,27 / 66,87 / 91,67 / 100,17 / 111,87 / 120,83 / 130,83 / 141,20 dtk | single-source: render sendiri, 18 baris VO diketahui; scdet menggabung stepped zoom dalam satu shot sehingga 14 shot < 18 unit VO memang diharapkan | 9,367 dtk | 4,98 | −16,45 LUFS | −1,07 (proof) |

Discrepancy: scdet menghitung stepped animation/annotation sebagai
cut pada Fern dan Vox, sehingga median t10 vs t20 berbeda sekitar
2x; median editorial sebenarnya berada di antara keduanya dan
rentangnya dilaporkan, tidak dirata-rata. Pada Ollie Bye threshold
tidak sepakat karena memang tidak ada editorial cut untuk dihitung:
peta bermorfosis kontinu dan hanya perubahan wilayah besar yang
menembus scdet; nol pada t10 adalah pengukurannya. Pada
HistoryMarche nol cut terverifikasi nyata lewat dump skor, bukan
kegagalan parse. Atlas single-source dengan alasan di tabel.

### Transisi dan hubungan shot–VO (frame-diff 5 fps)

| Sumber | Frame-diff mean/median | Gradual run | Black frame | Onset VO ke cut |
|---|---|---|---|---|
| Ollie Bye | 1,06 / 0,02 (terendah) | 1 run 0,2–7,4 dtk; hard-change hanya lompatan era 7,4–7,8 dan 41,8–42,6 dtk | — | tanpa VO, bed musik; beat = tahun |
| HistoryMarche | 4,69 / 1,76 | 17 run, median 3,8 dtk (travel/zoom kamera 2,4–5,6 dtk per perpindahan) | hard-change hanya fade-in 0,2–0,8 dtk | 72 onset caption dalam 180 dtk di atas 0 cut |
| Epic History | 7,41 / 4,32 | 29 run, median 1,4 dtk | 81 sampel hitam di seksi lineup tokoh | caption gagal diambil, belum terukur |
| Fern | 15,21 / 4,69 | 30 run, median 1,1 dtk; 192 sampel di atas hard-change 22 | 46 sampel termasuk fade-in pembuka 0,0–1,6 dtk | 82 onset, median jarak ke cut 0,5 dtk, 41/82 dalam 0,5 dtk |
| Vox | 18,73 / 8,9 (tertinggi) | 55 run, median 1,2 dtk; 258 sampel hard-change | 0 black frame, luminansi min 55,1 | 80 onset, median 0,7 dtk, 30/80 dalam 0,5 dtk; presenter menahan shot lebih lama |
| Atlas klasik | 2,99 / 0,01 | hanya 2 run, 0,6 dtk | — | 18 baris VO di atas 14 shot; cut jatuh di batas unit VO, zoom mendarat di kata tempat di dalam shot |

Urutan shot dari contact sheet: Fern rotasi tipe hampir tiap shot
(rekonstruksi 3D, highlight dokumen, eksterior lokasi, arsip/news,
diagram, crowd); Vox aerial → presenter ke kamera → wawancara
subjek → b-roll dinding/kendaraan → kartu judul bernomor → insert
night-vision; Epic lukisan pertempuran pan → lineup tokoh berlabel
di atas hitam, peta pertempuran baru mulai sesudah jendela sampel;
Marche satu peta wilayah berwarna dengan kartu potret dan label
muncul di atasnya, tanpa cutaway; Ollie satu peta dunia bermorfosis
tahun ke tahun tanpa presenter/still/data sheet; Atlas zoom peta
dunia → still → data sheet → kilasan peta barat ke timur → kembali
ke peta, tipe berotasi per unit VO.

### Visual style (measure_image.py + visual tools)

| Sumber | Palette dominan | Luminansi rata-rata | Bright share | Edge density | Laplacian | OCR kata | Flow / koherensi / phash |
|---|---|---|---|---|---|---|---|
| Epic History (1:30) | #a7a69f 47,7% colorgram; Pillow abu #afafa8 25,5%, slate #56586f 23,6%, steel blue #677e9c 15,7% | 140,6 | 5,5% (dark 2,0%) | 0,0924 | 3495 | 2 ("AUSTRIAN EMPIRE") | 1,38 / 0,32 / 2,5 |
| Fern (0:10 + 1:00) | abu #7d796e 21,6%, #938c8b 18,1% (0:10); #a3a6aa 41,7% (1:00) | 124,8 | 0,0% | 0,0805 | 1735 | 0 | 4,24 / 0,45 / 17,5 |
| Vox (1:00) | mint #cafcd0 29,4% colorgram; dark teal #1a3431 28,4%, near-white #fdfef8 28,3%, mint #d1fed6 17,1% Pillow | 175,3 | 62,3% | 0,0114 | 17 | 0 | 3,84 / 0,32 / 10,8 |
| Atlas klasik (frame 1:00 + sheet) | parchment #f0d8aa 35,7% + #c19471 34,3%; sheet krem #d6c8a6 21,8%, #ecd4a9 19,8%, #f2dcb1 11,4% vs ink brown #4b3c2a 21,7%; still olive-brown #655e37 19,8%, #343217 19,0%, #4a4725 17,4%, #574e27 17,0%, #797251 16,0% | 184,1 (frame), 162,88 (sheet) | 54,0% (sheet), dark 13,4% | 0,0920 | 1855 | 20 (plakat subtitle) | 0,49 / 0,67 / 2,0 |
| HistoryMarche (1:30) | slate #3d4a63 23,4%, olive #70785c 17,7%, brick #7b4b42 17,2%, red #be4e45 13,6% | 110,39 | 1,2% (dark 5,1%) | belum diukur visual-tools | belum diukur | belum diukur | belum diukur |
| Ollie Bye (1:30) | putih #ffffff 36,2%, ocean blue #7293b8 30,7%, near-black #181518 21,0% | 164,81 | 47,9% | belum diukur visual-tools | belum diukur | belum diukur | belum diukur |

single-source per tool visual; palette Pillow vs colorgram sepakat
keluarga dominan per frame (parchment krem Atlas, abu Fern), tidak
ada discrepancy yang perlu dirata-rata. Transkrip Fern terukur
measure_text.py: 3770 kata, 309 kalimat, mean 14,26 kata/kalimat,
median 13, question share 5,83%.

## Findings

Tafsir per temuan. Setiap butir: apa yang terjadi, di mana, seberapa
sering, keyakinan [measured]/[inferred]/[unknown], tetap-vs-bervariasi,
tiru-vs-abaikan, dan bukti. Semua [TEST pending Skipper].

### Map-based — peta sebagai panggung tunggal

- [TEST pending Skipper] [measured] Grammar map-based adalah kamera
  kontinu di atas satu peta, bukan editing: Marche 1 shot 180 dtk
  dengan 17 gradual run median 3,8 dtk, Epic 143,76 dtk sebelum cut
  pertama, Ollie 0 editorial cut pada t10. Tetap di ketiga kanal
  sampel; yang bervariasi hanya isi petanya. Tiru kontinuitasnya
  untuk zoom satu base dunia Atlas; abaikan single-shot tanpa henti
  sebagai pola penuh, karena Atlas memotong di batas unit VO.
  Evidence: 0:00-3:00 Marche single shot, max scdet score 1.54
- [TEST pending Skipper] [measured] Beat ditandai gerak kamera dan
  label, bukan sambungan: Marche 72 onset VO di atas 0 cut, kartu
  potret berlabel duduk di atas peta wilayah dalam shot yang sama.
  Ini pola yang sudah diikuti pop-up still Atlas di atas world map,
  dalam bentuk plakat klasik. Evidence: region 640x360 px frame at 1:30
- [TEST pending Skipper] [measured] Palette map-based teredam:
  Marche bright share 1,2% slate/olive/brick, Epic 5,5% abu/slate,
  Ollie pengecualian datar putih/biru/hitam 47,9% bright tanpa
  parchment dan tanpa furniture. Bidang parchment terang Atlas
  adalah pembeda, bukan tiruan. Evidence: region 640x360 px frame at 1:30
- [TEST pending Skipper] [unknown] Hubungan shot–VO Epic History
  belum terukur karena caption gagal diambil; jangan sandarkan
  vonis apa pun padanya. Urutan pembukanya terukur: lukisan
  pertempuran, lineup tokoh berlabel, baru peta — prolog Atlas
  membalik urutan ini, peta dulu. Evidence: 0:00-2:23 first shot
- [TEST pending Skipper] [measured] Loudness map-based melebar
  −20,62 (Ollie, bed musik tanpa narasi) sampai −15,90 (Marche,
  dekat kunci Atlas −16); Epic −18,25 di bawah kunci. Level narasi
  Marche berpindah langsung, level Ollie/Epic tidak. Evidence: 0:00-3:00 loudnorm measure

### Fern — berkas kasus gelap bertekstur

- [TEST pending Skipper] [measured] Cold open berjalan dengan shot
  stepped pendek sebelum hold panjang pertama: 16 shot dalam
  56,56 dtk pertama, lalu satu shot 16,32 dtk pada 0:56–1:12.
  Struktur janji cold open ini yang dipinjam, bukan cut rate-nya.
  Evidence: 0:03-0:56 cuts, long shot 0:56-1:12
- [TEST pending Skipper] [measured] Tempo editorial Fern median
  1,60–2,52 dtk per shot (t20 sampel dan pass video penuh), jauh
  lebih cepat dari median prolog Atlas 9,37 dtk; sambungan dominan
  hard cut/stepped move 3D, gradual run median 1,1 dtk di tengah
  192 sampel hard-change, bukan dissolve panjang. Evidence: 1:45-1:54 stepped sequence
- [TEST pending Skipper] [measured] Shot mengikuti beat VO rapat:
  41/82 onset caption dalam 0,5 dtk dari cut, median jarak 0,5 dtk.
  Disiplin sinkron onset ini bisa dipinjam untuk focus state Atlas
  (sorot wilayah, buka plakat, geser penanda Rel) tanpa meminjam
  frekuensi cut penuhnya. Evidence: 0:01-0:18 onset 1.52, 4.15, 6.55 s
- [TEST pending Skipper] [inferred] Visual Fern: abu mid-tone
  terdesaturasi, bright share 0,0%, luminansi 124,8, tetapi tekstur
  tinggi nyaris setara Atlas (edge 0,0805 vs 0,0920, Laplacian 1735
  vs 1855) dirender matte gelap. Gemini menafsir rasa investigatif
  datang dari bidang redup + tekstur fisik + lompatan phash 17,5
  yang sinkron onset VO. Tiru highlight terisolasi dan de-emphasis
  lokal; abaikan penurunan luminansi parchment dan grade gelap.
  Evidence: region 854x364 px frame at 0:10
- [TEST pending Skipper] [measured] Kalimat narasi Fern panjang,
  median 13 kata, mean 14,26, 309 kalimat; nada klinis berkas kasus
  adalah struktur yang dipinjam, bukan panjang kalimatnya, karena
  baris VO Atlas 1–2 kalimat. Evidence: line 1 of transcript measure, 309 sentences
- [TEST pending Skipper] [inferred] OCR 0 kata pada frame sampel
  Fern bukan bukti minim teks: sampel tunggal jatuh di shot non-teks
  di tengah rotasi median 0,84–1,60 dtk, atau teks diegetik miring/
  blur gagal terbaca. Shot sequence-nya sendiri memuat highlight
  dokumen dan diagram. Evidence: 1:00 frame OCR 0 vs document highlight in shot sequence

### Vox — whiteboard editorial terang flat

- [TEST pending Skipper] [measured] Anotasi stepped mendarat sekitar
  tiap 0,7–1,5 dtk di dalam grafik yang ditahan (cut 26,69–35,20
  dtk), gradual run median 1,2 dtk, 55 run; ritme label stepped
  inilah yang diubah Atlas menjadi plakat klasik. Evidence: 0:26-0:35
- [TEST pending Skipper] [measured] Satu hold grafik panjang maks
  20,563 dtk memikul argumen peta sementara label melangkah di
  atasnya; zoom/anotasi, bukan cutting, yang menggerakkan mata.
  Hold panjang Atlas (maks 24,8 dtk) sekeluarga dengan ini.
  Evidence: 0:09-0:19 hold
- [TEST pending Skipper] [measured] Visual Vox terang triadik dark
  teal/near-white/mint, bright 62,3%, flat graphic edge 0,0114
  Laplacian 17, ruang negatif bersih, 0 black frame. Gemini: Vox
  bisa cepat karena bidang datar dan ruang negatif membuat potongan
  cepat ringan dibaca. Tiru stepped reveal di dalam hold dan
  jangkar aksen gelap; abaikan mint, putih steril, permukaan flat,
  dan kartu bernomor gaya web. Evidence: region 640x360 px frame at 1:00
- [TEST pending Skipper] [measured] Hubungan shot–VO Vox lebih
  longgar dari Fern: median onset ke cut 0,7 dtk, 30/80 dalam
  0,5 dtk, presenter menahan shot. Urutan shotnya struktur daftar
  bernomor (aerial, presenter, subjek, b-roll, kartu judul) yang
  Atlas ganti rel/arc. Evidence: 0:08-0:22 onset 8.41, 13.37, 16.25 s
- [TEST pending Skipper] [measured] Loudness Vox −14,65 LUFS di atas
  kunci Atlas −16; tekniknya dipinjam, levelnya tidak. Evidence: 0:00-3:00 loudnorm measure

### Atlas klasik — meja arsip, parchment terang bertekstur

- [TEST pending Skipper] [measured] Tempo Atlas satu orde lebih
  lambat dari median editorial Fern/Vox (9,37 dtk vs 1,4–1,6 dtk)
  dan justru memotong jauh lebih sering dari map-based (4,98 vs
  0–0,33 cut/menit). Ruang napas adalah taste-nya; risikonya dwell
  peta kosong, dan median shot 9,37 dtk melewati peringatan peta
  kosong 6 dtk — tetapi durasi shot bukan durasi peta kosong, dan
  durasi peta kosong Atlas belum ada di data. Evidence: 0:24-0:48 longest shot 24.8 s
- [TEST pending Skipper] [measured] Cut Atlas jatuh di batas unit VO
  dan stepped zoom di dalam shot mengerjakan pekerjaan anotasi yang
  Vox kerjakan dengan langkah label; gradual/dissolve nyaris tidak
  ada (2 run 0,6 dtk). Rotasi tipe peta/still/data-sheet per unit
  VO, bukan per detik. Evidence: 0:48-1:06 two shots carrying zoom play
- [TEST pending Skipper] [measured] Gerak kamera Atlas paling lambat
  dan paling koheren arahnya (flow 0,49 px, koherensi 0,67) melawan
  Fern 4,24/0,45 dan Vox 3,84/0,32; frame-diff median 0,01 paling
  tenang sesudah Ollie. Gemini menafsir rasa lambat kemungkinan
  datang dari minimnya gerak elemen internal, bukan kurang cut.
  Evidence: 0:00-3:00 flow pairs over each clip
- [TEST pending Skipper] [measured] Taste klasik bergantian still
  lukisan olive gelap dengan panel peta/data parchment terang
  (bright 54,0% di sheet); ink brown #4b3c2a 21,7% adalah jangkar
  gelap yang Vox dapat dari teal dan Fern dari abu. Palette still
  tidak punya aksen jenuh di 6 warna teratas; aksen harus datang
  dari wash/blok code. Evidence: region 1920x2364 px contact sheet
- [TEST pending Skipper] [measured] Edge density Atlas 0,0920 sekitar
  8x Vox 0,0114 dan setara Epic 0,0924; frame kita bertekstur
  seperti map-based, bukan flat Vox. OCR membaca plakat subtitle
  Atlas 20 kata dan label peta Epic, jadi keterbacaan label bisa
  dicek angka OCR per frame. Evidence: 1:00 frames, Epic 1:30
- [TEST pending Skipper] [measured] Loudness Atlas −16,45 LUFS di
  dalam kunci −16 ±0,5, duduk bersama level narasi Fern −16,01 dan
  Marche −15,90; kunci dipertahankan. Evidence: 0:00-2:36 loudnorm measure

## Comparison

Perbandingan pada dimensi terukur yang sama. Angka map-based adalah
rentang tiga kanal; visual-tools map-based hanya Epic.

| Dimensi | Map-based | Fern | Vox | Atlas klasik |
|---|---|---|---|---|
| Cut/menit | 0–0,33 | 19,0–39,32 | 21,0–29,0 | 4,98 |
| Median shot | 1 shot / 143,76 dtk sebelum cut | 0,84–1,60 dtk | 1,397–1,606 dtk | 9,367 dtk |
| Transisi dominan | gerak kamera kontinu, gradual median 3,8 dtk Marche | hard cut + stepped 3D, gradual 1,1 dtk | hard cut + stepped graphic, gradual 1,2 dtk, 0 black frame | hard cut antar unit VO + zoom kontinu dalam shot, 2 gradual run 0,6 dtk |
| Frame-diff mean/median | Ollie 1,06/0,02; Marche 4,69/1,76; Epic 7,41/4,32 | 15,21/4,69 | 18,73/8,9 | 2,99/0,01 |
| Shot–VO | Marche 72 onset/0 cut; Ollie tanpa VO; Epic belum terukur | median onset–cut 0,5 dtk, 41/82 ≤0,5 dtk | median 0,7 dtk, 30/80 ≤0,5 dtk | cut di batas unit, zoom di kata tempat |
| Bright share | Marche 1,2%; Epic 5,5%; Ollie 47,9% | 0,0% | 62,3% | 54,0% sheet |
| Edge / Laplacian | Epic 0,0924 / 3495 | 0,0805 / 1735 | 0,0114 / 17 | 0,0920 / 1855 |
| Flow / koherensi / phash | Epic 1,38 / 0,32 / 2,5 | 4,24 / 0,45 / 17,5 | 3,84 / 0,32 / 10,8 | 0,49 / 0,67 / 2,0 |
| OCR frame sampel | Epic 2 kata label peta | 0 (sampling) | 0 (sampling) | 20 kata plakat subtitle |
| Loudness | −20,62 s.d. −15,90 LUFS | −16,01 LUFS | −14,65 LUFS | −16,45 LUFS |
| Rotasi tipe shot | tidak ada, satu peta | hampir tiap shot | per blok argumen | per unit VO |

Bacaan perbandingannya:

1. Atlas bukan versi lambat dari Vox/Fern dan bukan versi cepat dari
   map-based; ia duduk di tengah cut rate tetapi di ujung tekstur.
   Bright-nya sekeluarga Vox (54,0% vs 62,3%), edge-nya sekeluarga
   Fern/Epic (0,092 vs 0,081/0,0924), geraknya paling lambat dan
   paling satu arah. Kombinasi terang + bertekstur + subtitle wajib
   adalah beban baca khas Atlas yang tidak dimiliki gaya lain di
   sampel ini.
2. Mekanisme kelelahan: Opus menekankan edge Atlas 0,092 sekitar 8x
   Vox sehingga cut rate Fern/Vox berisiko melelahkan di tekstur
   kita. Gemini berbeda: Fern edge-nya 0,081 nyaris setara Atlas
   tetapi tetap memotong 19–39,3/menit, jadi faktornya kombinasi
   edge tinggi + bright tinggi (Atlas 54,0% vs Fern 0,0%) dan jenis
   tepi, bukan edge sendirian. Keduanya sepakat kesimpulannya:
   jangan impor cut rate Fern/Vox.
3. Yang terlewat dari bacaan awal, dicatat Gemini dan diakui di
   sini: Atlas memotong jauh lebih sering dari map-based; durasi
   shot tertukar dengan peta kosong padahal Marche membuktikan satu
   shot utuh tetap bergerak; sinyal flow/koherensi terabaikan;
   data visual map-based bolong; sampel Atlas prolog terkunci, bukan
   segmen biasa; beban subtitle belum dihitung.
4. Kesepakatan konsultan: Gemini (20:57) sepakat dengan rekomendasi
   kita — tempo dipertahankan, anotasi stepped Vox jadi plakat,
   cold open Fern, zoom kontinu Epic/Marche, −16 LUFS, jangan
   menggelap ke Fern — dan menambah mekanisme edge serta pemisahan
   scene cut pelan vs visual beat internal gesit, plus usulan urutan
   60 detik pertama Baghdad (4–5 scene cut, belasan visual beat).
   Opus menilai bongkaran layak sebagai hipotesis, belum layak jadi
   angka aturan; Gemini bukan bukti independen; sampel 180 dtk hanya
   hook. Gemini (21:22) menyetujui dua hal terakhir dan seluruh
   daftar tolak Opus, berbeda pada mekanisme kelelahan, urutan uji
   grain, penutup manusiawi (tidak perlu ditahan bersama cold open,
   tetap ranah script-forge), dan aksen prusia yang lebih ketat
   (jangan dibuka tanpa peran semantik yang tidak bersaing dengan
   warna faksi, termasuk biru Abbasid).

## Recommendation

Empat butir integrasi, semua [TEST pending Skipper], diintegrasikan
ke skill shot-plan/video-creator/raw-asset 21:28 WIB sesudah
laporan ini ditulis; statusnya tetap uji, bukan aturan. Opus: layak integrasi uji.
Gemini: keempatnya integrasi dengan modifikasi, tidak ada yang polos,
tidak ada yang ditolak. Urutan prioritas Gemini, yang juga pendapat
Kowalski: butir 4 dulu, lalu 1, 2, 3 terakhir — kanvas dibersihkan
sebelum beat dan anotasi dipasang di atasnya, supaya kegagalan uji
jelas penyebabnya.

1. **Butir 4 — raw-asset data-sheets dulu.** Kepadatan isi turun,
   ruang negatif naik, furnitur T3/P3/A3/C3c tetap. Modifikasi
   Gemini: pangkas hanya isi sekunder, konteks geografis minimum
   tetap, karena data belum memisahkan edge dari isi peta vs
   tekstur/furnitur. Risiko: peta gundul sementara furnitur tetap
   mendominasi. Uji terkecil: baseline vs versi isi sekunder
   dikurangi, VO + subtitle menyala, tonton ponsel dan layar besar;
   berhasil bila fokus utama langsung terbaca dan konteks dunia
   tetap terasa, gagal bila peta terasa kosong atau tetap penuh oleh
   furnitur. Cek diagnostik sekali jalan: matikan lapisan tekstur
   kertas sesaat untuk melihat sumber beban visualnya.
2. **Butir 1 — shot-plan.** Scene cut pelan, visual beat internal
   berurutan, satu aksi per kata pemicu VO. Modifikasi: yang baru
   hanya disiplin urutan beat (pemicu kata VO sudah ada), pengecualian
   aksi serentak agar kontak pertempuran utuh, metrik peta kosong
   dipisah dari durasi shot, dibatasi dulu di luar prolog terkunci.
   Risiko: micro-keyframing per kata terasa kaku seperti slide dan
   memperlambat shot-plan. Berhasil bila mata mengalir antar aksi
   tanpa menunggu kalimat habis dan kontak tetap utuh; gagal bila
   kaku atau perhatian terpecah dengan subtitle.
3. **Butir 2 — video-creator motion.** Anotasi stepped hanya garis,
   lingkaran, highlight; zoom tetap kontinu. Modifikasi: hanya
   kemunculan/progresi bentuk sederhana, jangan kunci ritme ke
   gradual-run Vox 1,2 dtk. Risiko: stepped di tekstur edge 0,092
   terbaca frame drop/bug render. Berhasil bila anotasi tegas
   sementara zoom mulus; gagal bila terbaca lag/patah-patah.
4. **Butir 3 — video-creator effects, terakhir.** Rupa ink trail,
   hanya pihak yang beraksi (prinsip beraksi saja sudah terkunci,
   yang baru hanya rupanya). Modifikasi: trail sementara/memudar,
   beda jelas dari batas peta dan simbol kontak. Risiko: kusut
   cokelat menutupi kontak, ink brown sudah 21,7% frame. Berhasil
   bila pihak bergerak dan arahnya terbaca sekali lirik; gagal bila
   jejak menumpuk atau menyembunyikan kontak.

Uji terkecil menyeluruh (Gemini, disetujui Kowalski): dua klip —
satu segmen prolog, satu non-prolog pergerakan pasukan + kontak
pertempuran — VO dan subtitle wajib menyala, satu perubahan per
varian melawan baseline, ditonton di ponsel dan layar besar, tanda
berhasil/gagal kasat mata tanpa skor karangan.

Sudah ada, jangan ditulis ulang sebagai temuan baru: zoom kontinu
satu base, Rel Fullscreen, kontak terlihat, highlight/de-emphasis,
pemicu kata VO, −16 LUFS, pasukan beraksi saja. Ditunda: cold open
(berhadapan prolog terkunci pola tahun-penanda-area sweep, ranah
script-forge), aksen prusia (peran semantik dulu), grain A/B
(sesudah butir 4, supaya dua perubahan tidak saling mengaburkan).
Penutup akibat manusiawi tidak perlu ditahan bersama cold open
menurut Gemini, tetap usulan script-forge [TEST]. Usulan urutan
60 detik pertama Baghdad dari Gemini dicatat sebagai desain [TEST],
bukan data ukur, dan vignette tepinya masuk daftar tolak Opus untuk
peta — perlu vonis mata Skipper sebelum dipakai di mana pun.

## Limitations

- Sampel 180 detik pertama adalah hook, bukan ritme episode penuh.
  Satu video per gaya (map-based tiga kanal satu video masing-masing)
  adalah single-reference per gaya; pola lintas gaya di laporan ini
  kandidat [TEST], bukan aturan. Pengecualian: Fern punya pass lama
  video penuh 2026-12-02 (median gap 2,52 dtk) yang menunjukkan
  tempo sampel hook lebih cepat dari tempo episode penuhnya.
- scdet menghitung stepped animation/annotation sebagai cut;
  median Fern/Vox adalah rentang t10–t20, bukan satu angka pasti.
  Sebaliknya scdet menggabung stepped zoom Atlas dalam satu shot.
- Visual tools hanya satu frame per gaya (1:00, Epic 1:30) dan belum
  dijalankan untuk Ollie Bye/HistoryMarche; palette/edge/OCR satu
  frame tidak mewakili seluruh video. OCR 0 Fern/Vox adalah artefak
  sampling, bukan ketiadaan tipografi.
- Sampel Atlas adalah prolog terkunci 156,63 dtk model laneH2 pada
  540p, bukan segmen narasi/pertempuran biasa dan bukan render final
  1080p; tempo dan edge-nya belum membuktikan segmen war/micro.
- Durasi peta kosong Atlas, gradual-run Atlas di luar 2 run, dan
  beban baca subtitle belum terukur; klaim kelelahan mata adalah
  tafsir [inferred] dari edge+bright+cut rate, belum uji tonton.
- Gemini menerima angka ukur yang sama sehingga bukan bukti
  independen; Opus mereview laporan dan angka, bukan menonton
  sumbernya. Keduanya usulan, vonis rasa tetap mata/telinga Skipper.
- Resolusi salinan studi berbeda (640x360 s.d. 960x540, still/sheet
  Atlas lebih besar); edge density dan OCR sensitif resolusi,
  perbandingan antar gaya adalah perbandingan sampel, bukan laboratorium.
- Loudness sampel 180 dtk bukan loudness episode penuh; true peak
  Fern +0,65 dan Marche +0,09 menunjukkan sampel studi bukan master.
- Tidak ada skor di laporan ini, sesuai aturan tanpa rubrik terkunci;
  rekomendasi adalah urutan uji, bukan peringkat kualitas gaya.

## Do not copy

Daftar tolak, sepakat Opus dan Gemini: vignette pinggir peta, cut
rate Fern/Vox di tekstur Atlas, mint datar dan putih steril Vox,
loudness −14,65 LUFS Vox, kartu bernomor gaya web, grade gelap
Fern, permukaan flat, kinetic bounce modern. Teknik dan struktur
saja yang dipelajari; tidak ada teks verbatim, frame, artwork,
musik, atau kode sumber eksternal yang masuk output Atlas atau repo
ini. Temuan laporan ini [TEST pending Skipper]; integrasi empat
butir ke skill shot-plan/video-creator/raw-asset dilakukan
21:28 WIB sebagai [TEST] dan menunggu vonis Skipper.
