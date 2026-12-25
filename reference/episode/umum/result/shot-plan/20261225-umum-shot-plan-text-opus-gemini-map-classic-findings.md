# Map classic mengejar Vox/Fern — konsultasi Opus + Gemini

- Source: Opus via Claude CLI (`claude --print --model opus`, jawaban 15.741 byte) dan Gemini via Antigravity CLI (agy 1.6.4, gemini-helium-high, jawaban 26.396 byte), 2026-12-25 21:32 WIB, brief identik berisi angka ukur empat gaya, konsep terkunci, integrasi [TEST] 21:28 WIB, inventaris raw-asset v2
- Licence: Keluaran konsultasi usulan studi; angka ukur entri terukur rak umum; aset Atlas karya sendiri; tidak ada frame/teks/kode eksternal disalin
- Episode: umum
- Mode: text
- Target skill: shot-plan
- Status: [TEST pending Skipper]
- Verdict: none yet — [TEST pending Skipper]
- Recorded: 2026-12-25
- Detailed report: yes

Laporan detail mengikuti reference-rules §12 [LOCKED Skipper
2026-12-25 21:27 WIB]. Semua usulan [TEST pending Skipper]; tidak
ada yang menjadi aturan sebelum vonis Skipper.

## Question and sample

Pertanyaan Skipper 2026-12-25 21:32 WIB, substansi verbatim:
berdasarkan shot-plan dan kebutuhan video-creator untuk mengejar
gaya Vox dan Fern mulai dari transisi, komposisi, cut, information
delivery, namun gaya visual map classic itu bagaimana? Tambahan:
aset raw apa saja yang dibutuhkan untuk gaya itu, per folder
raw-asset, mana sudah ada mana belum?

Sampel yang menjadi dasar brief, bukan pengukuran baru:

| Sumber | Rentang | Angka kunci |
|---|---|---|
| Fern | 0:00-3:00 (+ pass penuh lama) | 19-39 cut/mnt, median 0,84-1,60 dtk (penuh 2,52), bright 0,0%, edge 0,0805, flow 4,24/0,45, onset VO-cut median 0,5 dtk |
| Vox | 0:00-3:00 | 21-29 cut/mnt, median 1,40-1,61, bright 62,3%, edge 0,0114, flow 3,84/0,32, anotasi stepped 0,7-1,5 dtk dlm hold maks 20,56 dtk, onset median 0,7 |
| Map-based | 0:00-3:00 x3 kanal | 0-0,33 cut/mnt, kamera kontinu, gradual Marche median 3,8 dtk |
| Atlas klasik | prolog penuh 156,63 dtk | 14 shot median 9,37 maks 24,8, 4,98 cut/mnt, bright 54,0%, parchment #f0d8aa 35,7%, ink brown 21,7%, edge 0,0920, flow 0,49/0,67, -16,45 LUFS |
| Raw-asset v2 | manifest 8 folder | still 178, environment 88, icons-tokens 33, textures-frames 26, data-sheets 21, typography 10, thumbnail 14, footage-finder 0 aset |

Konsultan tidak membuka file repo; mereka menjawab dari brief.
Keduanya menerima angka yang sama, jadi kesepakatan bukan bukti
independen. Yang tidak diukur: pacing tengah episode Vox/Fern,
durasi peta kosong Atlas, beban baca subtitle sebagai angka,
cakupan wash mask di luar prolog.

## Measurements

Angka di tabel atas adalah pengukuran sesi sebelumnya
(measure_video/image, scdet t10/t20, optical flow, colorgram,
OpenCV edge, OCR); discrepancy scdet Fern/Vox sekitar 2x karena
stepped terbaca cut, rentang dilaporkan tidak dirata-rata.
single-source untuk frame visual per gaya. Usulan angka konsultan
di bawah adalah proposal uji, bukan pengukuran dan bukan aturan
Skipper:

| Dimensi usulan | Opus | Gemini |
|---|---|---|
| Scene cut | 6-9/mnt di luar Rel; peta orientasi 6-9 dtk, gerak/kontak 8-14, still 3-6, sheet 7-12 | scene hold peta 5-10 dtk, still 3-6, sheet 4-8 (cut/mnt tidak dinyatakan) |
| Visual beat internal | perubahan bermakna tiap 2-3 dtk (20-30 kejadian/mnt) | 1,5-3,0 dtk per perubahan |
| Onset kata ke beat | dekat kata (Fern 0,5/Vox 0,7 acuan) | 0,3-0,8 dtk |
| Zoom kontinu | 2-4 dtk, mendarat nama tempat | ikut jarak/napas kalimat, mendarat kata tempat |
| Dissolve | 0,8-1,2 dtk, hanya waktu berlalu tempat sama | 0,3-0,6 dtk, waktu/kondisi sama atau antar-still |
| Data sheet masuk | inset 0,4-0,7 dtk, peta meredup | reveal bertahap dlm hold sheet |
| Rel masuk/keluar | tanpa dissolve tambahan; shot terakhir tenang, blok baru beda jenis gambar dari kartu Rel terakhir | masuk 0,5-0,8 dtk konsisten, keluar settle ke kota penanda |

## Findings

### Diagnosis bersama

- [TEST pending Skipper] [inferred] Yang dikejar adalah kerapatan
  perubahan bermakna, bukan jumlah cut: Vox/Fern memberi informasi
  baru lewat cut, Atlas bisa lewat kejadian di dalam peta (garis
  tergambar, wash berubah, pasukan bergerak, sheet terisi); scene
  cut naik sedikit, visual beat naik banyak. Tetap sebagai arah;
  angka rentangnya fleksibel uji. Tiru mekanismenya, abaikan rupa.
  Evidence: 0:00-3:00 sample; Atlas flow 0,49 median 9,37 dtk vs Vox anotasi 0,7-1,5 dtk dlm hold 20,56 dtk
- [TEST pending Skipper] [inferred] Frame Atlas harus dibaca
  (label, batas, legend, plakat, subtitle wajib), frame Fern cukup
  dikenali; itu sebab cut cepat mereka tidak bisa diimpor utuh di
  edge 0,0920 + bright 54,0%. Evidence: 0:00-3:00 sample; edge Atlas 0,0920 vs Vox 0,0114, bright 54,0% vs Fern 0,0%
- [TEST pending Skipper] [measured] Hold panjang Atlas terasa lama
  kemungkinan karena isi diam, bukan durasi: Vox menahan 20,56 dtk
  tetap hidup oleh anotasi. Evidence: 0:00-3:00 sample; Atlas maks shot 24,8 dtk, flow 0,49 koherensi 0,67

### Transisi

- [TEST pending Skipper] [inferred] Grammar sambungan menjawab
  hubungan gambar: tempat sama lebih dekat/jauh = zoom kontinu
  mendarat kata tempat; tempat ke peristiwa = hard cut ke still di
  kata peristiwa; peristiwa ke akibat = hard cut kembali ke peta
  yang sudah berubah; tempat ke angka = data sheet inset peta
  meredup; waktu berlalu tempat sama = dissolve/wash wilayah saja;
  antar-blok = Rel; babak terberat = hening 3 + quote 7 terkunci.
  Evidence: 0:00-3:00 sample; gradual Fern 1,1 Vox 1,2 Marche 3,8 dtk, onset median 0,5/0,7 dtk
- [TEST pending Skipper] [inferred] Hard cut hanya ganti kategori
  bidang (peta/still/sheet), bukan antar framing peta mirip yang
  terbaca jump cut di tekstur padat; stepped hanya garis,
  lingkaran, highlight, kamera/pasukan/wash tetap mulus;
  push-through simpan 1-2 momen per episode, belum tersambung.
  Evidence: 0:00-3:00 sample; integrasi [TEST] 21:28 stepped garis/lingkaran/highlight, push-through belum ada di engine
- [TEST pending Skipper] [inferred] Opus menambah match posisi:
  titik kota di peta dan fokus still di area layar sama saat cut,
  mata tidak mencari, tanpa efek baru. Gemini menambah konsistensi
  durasi masuk Rel sebagai penanda bab. Keduanya kompatibel.
  Evidence: 0:00-3:00 sample; cut Atlas di batas unit VO, zoom mendarat kata tempat

### Komposisi

- [TEST pending Skipper] [inferred] Satu pemimpin per saat:
  orientasi = wilayah+nama, gerak = panah/pasukan asal-tujuan,
  kontak = titik temu + legend dua pihak, peristiwa = still tanpa
  UI peta, data = sheet + lokasi asal. Pendukung diredupkan,
  bukan ditambah highlight semua. Evidence: 0:00-3:00 sample; bright Atlas 54,0% ink brown 21,7% jangkar gelap
- [TEST pending Skipper] [inferred] Ruang negatif Atlas bukan
  mengosongkan parchment, tapi area tenang di sekitar fokus:
  turunkan kontras terrain/sungai/batas minor di luar fokus,
  parchment tetap; urutan redupkan sekitar lalu tandai fokus;
  maksimal satu anotasi aktif, lama memudar jadi jejak tipis.
  Evidence: 0:00-3:00 sample; edge 0,0920, data-sheet ruang negatif [TEST] 21:28
- [TEST pending Skipper] [unknown] Zoom kontinu butuh aturan yang
  belum ada: label ukuran layar relatif stabil muncul bertingkat
  negara-wilayah-kota berganti saat kamera melambat, token jangkar
  koordinat ukuran min-maks interpolasi kontinu, legend sudut
  tetap masuk sesudah mendarat hanya pihak tampil, inset sisi
  berlawanan fokus, border tetap di layar peta bergerak di dalam
  plat buku, pita bawah milik plakat subtitle. Evidence: 0:00-3:00 sample; region/tactical dihapus Skipper 2026-12-25, ukuran per level lama di katalog icons-tokens

### Cut dan pacing

- [TEST pending Skipper] [inferred] Rentang kerja proposal:
  visual beat tiap 1,5-3,0 dtk, scene peta 5-14 dtk menurut jenis,
  still 3-6, sheet 4-12, onset kata ke beat 0,3-0,8 dtk; ritme
  bervariasi, hindari metronom tepat tiap 2,5 dtk; sesudah frame
  padat baru beri 1-1,5 dtk sebelum anotasi pertama. Bukan aturan
  Skipper. Evidence: 0:00-3:00 sample; Vox beat 0,7-1,5 dtk edge 0,0114 vs Atlas edge 0,0920
- [TEST pending Skipper] [inferred] Anti peta kosong: lewat 3 dtk
  tanpa kejadian cek kata VO belum divisualkan, lewat 6 dtk alasan
  tertulis atau ganti visual; zoom saja bukan isi kecuali jarak
  dibicarakan; isi sah batas/rute/wash/label waktu/kontak, bukan
  garnisun diam. Evidence: 0:00-3:00 sample; median shot Atlas 9,37 dtk, durasi peta kosong belum terukur
- [TEST pending Skipper] [unknown] Putusan Skipper dibutuhkan:
  "peta sama tidak dua beat berurutan" berlaku beat naskah saja
  atau juga visual beat internal? Model hold bertahap Vox hanya
  bisa dipakai pada arti pertama. Evidence: 0:00-3:00 sample; aturan isi bergiliran terkunci, integrasi visual beat internal [TEST] 21:28

### Information delivery

- [TEST pending Skipper] [inferred] Pertanyaan-bukti-akibat cocok
  skala beat, melawan premis skala episode; terjemahannya
  keadaan-bukti-akibat, pertanyaan kecil per beat boleh, misteri
  tunggal seepisode tidak. Evidence: 0:00-3:00 sample; premis keadaan dunia terkunci Skipper 2026-12-24
- [TEST pending Skipper] [inferred] Urutan ungkap per blok: kota
  penanda + stempel kondisi, sebaran tekanan serentak stepped
  vassal beda warna pasukan aktif saja, kontak terlihat, akibat
  still non-grafis dan/atau sheet ringkas inset, ringkasan di
  gerak Rel. Anotasi 2-4 langkah tunjuk-hubungkan-namai lalu diam;
  sheet kerangka dulu baris bergiliran angka terpenting terakhir.
  Evidence: 0:00-3:00 sample; prolog laneH2 divonis "Pakai model ini" 2026-12-25 10:13 WIB
- [TEST pending Skipper] [inferred] Cold open versi Atlas: 3-4
  tempat menyala bergiliran tahun sama lalu hold peta dunia terus
  berubah, pernyataan "beginilah dunia saat ini" bukan "siapa
  pelakunya"; penutup peta melebar keadaan akhir + still manusia
  kecil dari belakang + kalimat siapa hidup di dunia baru, quote
  hanya batas babak. Evidence: 0:00-3:00 sample; Fern cold open stepped lalu hold 16,32 dtk

### Kebutuhan video-creator

- [TEST pending Skipper] [measured] Hambatan utama produksi beat,
  bukan kurang efek: animasi code per beat baru 3/379 unit.
  Bentuk minimum beat di shot-plan: kata pemicu, aksi, target,
  durasi, yang diredupkan, state akhir; 5-6 aksi reusable (gambar
  rute, lingkari, wash, gerakkan pasukan, isi baris, redupkan)
  lebih berguna dari animasi khusus per unit. Evidence: 0:00-3:00 sample; repair-all 2026-12-25 cakupan animasi 3/379 unit
- [TEST pending Skipper] [unknown] Scene: satu scene banyak beat
  state peta bertahan, peta sebelum/sesudah state sama, legend
  otomatis pihak tampil, collision guard subtitle/inset. Motion:
  word-anchor keyframe, skala token/label kontinu, kontak
  overshoot + rout, punch-in still, parallax terakhir. Effects:
  stepped draw-on, redup luar fokus, ink trail memudar,
  push-through, kadens, boiling ditunda risiko shimmer edge
  0,0920. Sync: timestamp per kata ke pemicu (baru terbukti batas
  unit), validator peta kosong, gate hening/quote. Evidence: 0:00-3:00 sample; overshoot/rout/punch-in/parallax/kadens/boiling BELUM ADA di engine

### Aset raw per folder

- [TEST pending Skipper] [measured] Tabel kebutuhan di
  Recommendation; ringkasnya environment blocker zoom, still
  seleksi dulu, icons shield + skala kontinu, data-sheet isi luar
  Blok 4, typography lisensi acanthus, textures cukup, thumbnail
  cukup, footage cadangan saja. Evidence: 0:00-3:00 sample; manifest still 178 environment 88 icons 33 textures 26 data-sheets 21 typography 10 thumbnail 14 footage 0

## Comparison

| Dimensi | Opus | Gemini | Kowalski |
|---|---|---|---|
| Diagnosis | kerapatan perubahan bermakna; frame Atlas dibaca vs Fern dikenali | peristiwa visual per waktu kurang; edge+bright risiko kedip | sepakat keduanya; rumusan Opus lebih tajam |
| Transisi | grammar hubungan + match posisi + border tetap layar | grammar kategori bidang + durasi Rel konsisten | ambil dua-duanya, kompatibel |
| Dissolve | 0,8-1,2 dtk hanya waktu berlalu | 0,3-0,6 dtk waktu/kondisi/antar-still | arti Opus (satu makna tetap), durasi uji dua varian |
| Pacing | 6-9 scene cut/mnt, beat 2-3 dtk, sheet 7-12 | beat 1,5-3,0, hold peta 5-10, sheet 4-8 | rentang gabungan proposal, vonis mata Skipper |
| Information | keadaan-bukti-akibat, contoh beat, cold open banyak tempat | tabel cocok/melawan premis, urutan ungkap 5 langkah | sepakat; contoh Opus ilustratif belum verifikasi naskah |
| Video-creator | produksi beat hambatan, 5-6 aksi reusable, boiling tunda | per fungsi lengkap, boiling prioritas belakang | sepakat |
| Aset raw | base bertingkat/render ulang, uji path garis sebelum 134 mask, pop-up tokoh risiko tak ada tempat | blocker base >=3840 + 134 mask + garis-v4 + M1/M2 sebelum render massal | beda urutan: uji B dulu aset ada, blocker menyusul terukur |
| Uji terkecil | A/B/C prolog 25-35 dtk hold terpanjang | 30-45 dtk ep1258 A/B/C1-C3 terisolasi | A/B dulu, C sesudah still dipilih |

Kesepakatan bukan bukti independen: brief dan angka sama.
Perbedaan nyata hanya tiga: durasi dissolve, urutan blocker aset
vs uji, dan penekanan match posisi (Opus) vs collision guard +
word-anchor (Gemini). Sisanya saling melengkapi.

Pendapat Kowalski: Opus benar soal urutan — jangan bangun 134 mask
dan base raksasa sebelum terbukti beat internal menyelesaikan rasa
lambat; Gemini benar soal daftar blocker sebelum render massal dan
lisensi acanthus. Base >=3840 saja tidak cukup zoom 5x di 1080p
(crop tanpa upscale butuh 9600px; 3840 cukup 2x), jadi base
bertingkat/render ulang DEM-vektor per rentang zoom lebih masuk
akal daripada satu raster raksasa. Pop-up tokoh 74 memang rawan:
inset hanya data sheet, tokoh bernama belakang/jauh/siluet, jadi
seleksinya untuk potret sheet/Rel bukan tempel peta.

## Recommendation

Prioritas, semua [TEST pending Skipper]:

1. **Uji A/B prolog** 25-35 dtk memuat hold terpanjang, VO/musik/
   subtitle sama: A versi sekarang, B cut sama + beat internal per
   kata + redup fokus. Berhasil: suara mati penonton bisa menunjuk
   apa berubah di mana, mata langsung ke fokus, label terbaca
   tanpa pause, frame acak jelas Atlas. Gagal: efek diingat bukan
   kejadian, dua hal berebut perhatian, subtitle terlewat, label
   melompat. Ini membuktikan atau membunuh hipotesis isi diam.
2. **Varian C** sesudah still dipilih Skipper: B + satu cut still
   kata peristiwa + kembali peta berubah, match posisi.
3. **Aset raw per folder** (dibutuhkan / sudah ada / belum):

| Folder | Dibutuhkan | Sudah ada | Belum/kurang | Prioritas |
|---|---|---|---|---|
| environment | base tahan zoom kontinu, garis bisa digambar, wash per wilayah | 88: world base, DEM locked, Cliopatria/Natural Earth, wash 26+15, terrain war/micro, coastline/rivers | 134 border-line mask ABSENT, mask garis-v4 hilang, overlay M1/M2 absen, base 1920 pecah zoom 5x | tertinggi, tapi uji path garis + base bertingkat dulu |
| still | peristiwa/akibat/detail, resolusi punch-in, Rel card | 178: 74 valid, 74 pop-up, 25 Rel | semua test/UNSELECTED, pasangan wide-detail + layer parallax tak tercatat | seleksi dulu baru buat bolong |
| icons-tokens | pihak/pasukan/kapal/kontak/akibat skala kontinu | 33: shield 50x61, ship v4 locked 21, castle, panah A, blok, banner, pin | registry shield belum lengkap, aturan skala zoom kontinu, pose rout tak tercatat | tinggi pihak tampil |
| data-sheets | sheet isi bergiliran ruang negatif | 21: T3/P3/A3/C3c locked renderer/config/portrait contoh | isi kebanyakan Blok 4, family-tree cacat contoh | isi blok lain yang diucapkan VO |
| typography | label bertingkat, plakat, angka sheet | 10: Alegreya/SC OFL locked, label font, divider | lisensi acanthus belum tercatat, skala font zoom kontinu | lisensi sebelum publikasi |
| textures-frames | border tetap, wash, plakat, tinta, redup fokus | 26: parchment, wash+sea locked, border/plaque/plate locked, inset, subtitle plaque, Rel bg 7 | mask redup fokus + tekstur goresan tak tercatat, bisa kode | sedang |
| thumbnail | janji visual sama video | 14 border floral + engine locked | tak ada kebutuhan flow baru | akhir |
| footage-finder | koin/manuskrip/segel/arsitektur bukti | skill + peta sumber lisensi | 0 aset tersimpan | cari per shot, jangan campur mentah |

4. **Engine**: word-anchor + skala token/label kontinu + redup
   fokus + aksi reusable, lalu overshoot/rout satu kontak,
   push-through, parallax/boiling terakhir bila masih perlu.
5. **Putusan Skipper**: arti "peta sama dua beat", potongan prolog
   uji A/B/C, seleksi still subset uji.

## Limitations

Sampel hook 180 detik, satu frame visual per gaya, konsultan dari
brief bukan file repo, kesepakatan bukan bukti independen, pacing
tengah episode Vox/Fern unknown, durasi peta kosong dan beban
subtitle belum terukur, cakupan wash luar prolog unknown, contoh
beat Konstantinopel Opus ilustratif belum diverifikasi naskah,
resolusi output final mempengaruhi hitungan base zoom.

## Do not copy

Jangan: cut 20-39/mnt, kamera cepat mengejar flow, zoom/pasukan
stepped, flash/glitch/shake/whip/dissolve penutup sambungan lemah,
inset di still, pertempuran fullscreen, pasukan diam pengisi,
parchment flat Vox, gelap Fern, mint/putih steril, kartu bernomor
web, hening/quote transisi biasa, loudness -14,65, garnisun diam,
vassal menyatu warna, legend pihak tak tampil, wajah dekat tokoh
bernama, kategori region/tactical kembali, dissolve panjang segmen
aksi, boiling sebelum uji shimmer, render massal sebelum blocker
aset + lisensi selesai. Technique and structure only; no verbatim
text, frames, artwork, music or code from external sources.
