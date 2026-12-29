# troop rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns troop only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26] Troop model, verdict on the
  per-asset troop image ("Aku kunci ini. Jadikan alpha png
  ya"): wash dot block, upright rectangle grid 5x13, one
  badge at the top-right corner — infantry no badge, leader
  solid shield (no banner at war/micro), cavalry/archer
  outline badge on a cream disc; vassal block in a
  different colour from its overlord, origin label declared
  in the shot (label is not part of the token). Locked
  variants are transparent alpha PNGs rendered by
  `creator/scripts/troop.py --alpha-dir result`, one file
  per variant (infanteri/leader/cav/arch/vassal), rerun
  byte-identical. Schematic candidates troop-maju/mundur/
  rout candidates were [UNSELECTED] and deleted 2026-12-26 cleanup (git history), NOT part of this lock.
- [LOCKED Skipper 2026-12-24] Acting-troops law (idle
  garrison not drawn, vassal block labelled, contact
  visible, castle exit only as scripted, legend only
  parties shown) lives in
  `../../05-video-creator/motion/creator/constraint-rules.md`,
  pointed to here, never restated. Micro block scale 0.70,
  logo 0.85 [LOCKED Skipper 2026-12-23]. Shown 1.33x
  outside the prolog since 2026-12-29, see "Ukuran dan kepekatan".
  Anti-stiffness rigging [TEST pending Skipper], default off.
- Troop appears only at war/micro, never together with the
  banner and never by morphing from it: environment §1A
  [LOCKED Skipper 2026-12-26], pointed to here.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Troop = blok titik war/micro saja; kain/pembawa panji di
  zoom jauh dan banner-nama milik `../banner-label/`.
- Varian ikut yang disebut VO: infanteri = pasukan tanpa
  jenis khusus disebut [TEST pending Skipper], cav =
  kavaleri disebut, arch =
  pemanah disebut; jangan menebak jenis yang tidak disebut.
  Leader = formasi dipimpin tokoh bernama/pihak utama,
  ada sejak frame pertama sesudah cut bersih. Vassal =
  kontingen vassal/subjek disebut VO dan beraksi, beda
  warna + label asal; varian vassal terkunci dirender
  dengan badge perisai leader. Vassal di zoom jauh
  [TEST pending Skipper, lihat ../banner-label/].
- PNG leader di `result/` memakai emblem contoh generik;
  di produksi lambang leader diambil dari token CoA
  `../shield/`, kredit ganda Paradox mengikuti
  `../flag/creator/flag-rules.md`.

## Superseded — aturan troop 19:02-19:03 direvert

Vonis Skipper 2026-12-28 19:12 WIB persis: "Revert kedua
aturan troop ini". Aturan troop 25% lebih kecil (banner kain
195px, blok war 0,75/micro 0,525) dan aturan titik awal
pasti/terduga (kepastian+dasar wajib) SUPERSEDED, tidak
berlaku. Ukuran kembali sebelumnya: banner kain 260px/1920,
blok micro skala 0,70 logo 0,85, war skala 1,0; shot-plan
kembali bentuk sebelumnya tanpa kewajiban kepastian/dasar
titik awal.

## Jalur produksi (vonis Skipper 2026-12-28 20:27 WIB)

- `scripts/troop_pakai.py`: pasukan `wujud: blok` wajib `kata_pemicu` yang ada di VO (gate 04 + adapter). Adapter menolak blok diam tanpa `gerak`/`kontak` (garnisun tidak digambar).
- Blok troop digambar renderer war/micro (`troop_pakai.gambar_blok`,
  lima varian) sejak motion 1.34; ukurannya tidak diubah di sini.

### Blok mengepung (prolog P04, 2026-12-29)

[Skipper 2026-12-29 12:31 WIB "Tambahkan ketiganya"] Pasukan yang
sedang mengepung bukan garnisun diam. Tandai `mengepung: true` dan isi
`kepung {kota, lonlat, pihak_dikepung, sumber}` di beat-nya.
`troop_pakai.cek_kepung` (gate 04 + adapter) menolak:

- cincin terbuka: celah antarblok lebih dari 75 derajat [TEST]
  (constraint-rules "A siege must be encircled");
- letak pengepung tanpa sumber. Arah yang tidak bersumber: cincin
  tanpa panah;
- pihak yang dikepung memakai tanda ini.
- blok yang sudah berdiri sejak awal. Mengepung digambar sebagai
  gerakan: tiap blok masuk dari luar lalu menutup lingkaran. Isi
  `posisi.dari_lonlat` (titik mulai) dan `masuk {mulai_detik,
  selesai_detik}`; paling cepat 1 detik, dan cincin tertutup tampil
  0,8 detik sebelum potong [TEST];
- blok yang tertutup kartu subtitle (`troop_pakai.cek_subtitle`,
  adapter), dihitung dengan ukuran kartu 07 dan zoom pelan beat.

Arah masuk mengikuti sumber. Baghdad 1258: Hulagu dari timur, Kitbuqa
dari selatan, Baiju dari utara lewat tepi barat Tigris (Wikipedia
"Siege of Baghdad"). Titik persis dan urutan blok = skema, jadi tanpa
panah dan tanpa nama komandan di layar.

### Gerak peta (war/micro, 2026-12-29)

[Skipper 2026-12-29 16:17 WIB "diperdalam animasi codenya. Tapi yang
tidak rentan eror", 16:18 WIB "Boleh lakukan dan tambahkan"] Enam
gerakan, semuanya bentuk yang sudah ada yang dipindah atau diwarnai.
Klip ujinya disetujui [Skipper 2026-12-29 17:34 WIB "video uji mu
keduanya oke", atas pertanyaan "Boleh kukunci semuanya seperti di klip
ini, lalu dipush ke main?"]: arah hadap, kecepatan, ukuran, dan panah
biru di "rode out" LOCKED; angka lainnya masih TEST. Klip acuannya 21
detik, lima adegan blok 4, sha256 berawalan `6528de469306`, di luar
repo. Satu definisi:
`scripts/gerak_pakai.py` (gate 04, adapter, renderer). Semua kolom
opsional; plan tanpa kolom ini tidak bergerak dengan cara baru.

| Narasi | Gerakan | Isi di plan |
|---|---|---|
| beberapa pasukan datang | 1 datang bergiliran dari luar layar | `langkah` tiap pasukan + `gerak_peta.bertahap: true` |
| maju, lalu dipaksa mundur | 2 dua langkah berurutan | dua isi `langkah`, yang kedua `gerak: mundur` |
| pasukan bergerak dan kata geraknya disebut | 3 panah tumbuh di jalurnya, habis saat tiba | `panah: true` di langkah itu |
| bertempur, satu pihak kalah | 4 saling dorong, barisan kalah pecah | `gerak_peta.bentrok` + satu simbol contact |
| dikepung | 5 cincin menutup dari arah datangnya | `gerak_peta.kepung_tutup`, tanpa `masuk` |
| kota jatuh, dijarah | 6 gerbang tertandai, lalu warna menyebar | `gerak_peta.kota_jatuh` (micro) |

Alur satu adegan [Skipper 17:17 WIB "jangan lupa setiap flowmu dicatat"]:

1. Baca kalimatnya, pilih satu gerakan dari tabel. Tidak cocok: pakai
   gambar still, jangan memaksakan pasukan.
2. Tulis letak dan arah datang tiap pasukan beserta sumbernya.
3. Ambil detik katanya dari `vo-manifest`; isi `langkah` dan
   `gerak_peta`. `skala` 1; kepungan 0,8.
4. Jalankan adapter. Pesan tolak menyebut pasukan, detik, dan
   perbaikannya; ubah plan sampai 0 ditolak.
5. Render adegan itu saja, pasang suara aslinya, lalu tonton sendiri:
   per setengah detik, dan per 1/6 detik saat berbelok dan bentrok.
6. Tanya: barisan menghadap sasarannya, nama kota terbaca, tidak ada
   yang bertumpuk, gerak selesai pada katanya. Baru kirim ke Skipper.

Bentuk isian: `manifest-contract.md` "Gerak peta". Yang wajib:

- Rute punya `sumber`. Titik yang tidak disebut sumber: `skematik:
  true`. Tidak ada rute buatan mesin.
- Waktu ditulis dari kata, `{"kata": ..., "geser": detik}`, bukan
  tebakan. Gerak paling jauh 1 detik dari kata pemicunya; pasukan yang
  dibutuhkan sebuah kata sudah di tempat (`siap_di_kata`).
- Pasukan yang belum disebut mulai dari luar layar.
- Lewat sungai besar hanya bila sumber menyebut jembatan atau perahu
  (`menyeberang`). Berhenti di air selalu ditolak.
- Pedang silang di beat bergerak selalu lewat `bentrok`. Yang pecah
  hanya pihak kalah, sesudah bentrok; pihak yang mundur tanpa pecah
  memakai langkah `mundur`.
- Kota tidak berganti warna sebelum tanggal jatuhnya di data fakta, dan
  warna baru muncul di gerbang yang sudah dilewati pasukan. Letak
  gerbang dari `denah` base di MANIFEST environment, bukan ditebak.
- Keadaan akhir terlihat minimal 0,5 detik sebelum potong.
- Kecepatan [LOCKED, Skipper 17:34 WIB, atas "terlalu cepat
  pergerakannya" 17:10]: puncak 260 px layar per detik, sekitar separuh versi pertama. Tidak muat di
  kalimatnya: pendekkan jalurnya atau mulai lebih dekat, bukan
  dipercepat. Panah tumbuh sambil pasukannya berangkat.

#### Arah hadap

[LOCKED, Skipper 2026-12-29 17:34 WIB "video uji mu keduanya oke",
atas klip versi 2. Asalnya 17:10 WIB "arah sudut miring block pasukan aneh.
tidak searah menghadap target (castle) atau pasukan"] Berlaku di beat
ber-`langkah` atau ber-`gerak_peta`, dan di situ menggantikan "upright"
di model terkunci dan "Blocks stay upright" di rigging-rules. Prolog dan
plan lama tetap tegak.

- Sisi lebar barisan (13 titik) = depannya. Saat berjalan ia menghadap
  arah jalurnya, saat tiba menghadap sasarannya, berputar halus 1 detik.
- Sasaran bawaan: kota di beat itu; pengepung ke pusat kota; yang
  bentrok saling berhadapan; yang mundur, lari, atau sudah di dalam kota
  ke arah jalannya, dan berbelok dulu sebelum menjauh. Lainnya diisi di
  `pasukan[].hadap`.
- Barisan simetris depan-belakang, jadi beloknya paling jauh 90 derajat.
- Perisai dan tulisan asal tetap tegak.

#### Ukuran dan kepekatan

[LOCKED, Skipper 2026-12-29 17:25 WIB "oke boleh, kunci"; sebelumnya
17:20 "yaa" atas usul sepertiga lebih besar dan lebih pekat] Semua blok war dan micro di luar prolog tampil 1,33
kali ukuran terkunci, titiknya 15% lebih besar dan dua lapis. Kode yang
memasangnya (`troop_pakai.tampilan`); plan tetap menulis `skala` 1, atau
kurang dari 1 bila banyak blok berbagi tempat (kepungan: 0,8). Bentuk,
warna, dan jumlah titik tidak berubah. Adapter menolak blok yang
bertumpuk lebih dari 30% atau menutupi nama kota; batas terhadap kastil
di bawah tetap berlaku.

Tidak dipakai: tentara berjalan, api, asap, 3D, gerak acak.

## Ukuran troop vs kastil [vonis Skipper 2026-12-28 20:23 WIB]

Vonis persis: "Oke minta sonnet terapkan. Lalu buat aturan ukuran troop di war and micro ukuran troop maksimal 2 kali ukuran kastil di war. Dan maksimal 0.8 ukuran kastil di micro map".

Rumah kanonik aturan ini; skill lain hanya menunjuk ke sini.

- **Batas:** war: troop <= 2,0 x kastil. Micro: troop <= 0,8 x
  kastil. Tepat di batas = PASS.
- **Ukuran** [definisi usulan penerap, angka batas dari vonis] =
  dimensi terpanjang bbox tampil, px pada lebar 1920, pada frame
  yang sama. Troop = satu blok titik beserta badge-nya (bukan
  gugus formasi; kapal dan banner bukan troop).
- **Kastil war** = penanda kota penting di frame war: city-pin besar
  ring emas (`shield_castle_banner.city_pin_icon`, setengah lebar
  30 px) = 76,8 px; batas troop 153,6 px.
- **Kastil micro** = dinding `denah_castle` tanpa jembatan =
  334 x 350 px pada skala 1 (ikut `denah_crop.skala`); batas troop
  280 px pada skala 1.
- Frame tanpa kastil tergambar diukur ke ukuran terkunci level itu.
- Terukur 2026-12-28, ukuran terkunci TIDAK diubah: war 84-103 px =
  1,09-1,34x; micro (0,70, logo 0,85) 88-105 px = 0,25-0,30x. Lolos.
- Penegakan fail-closed, tidak mengecilkan diam-diam:
  `creator/scripts/troop.py` (`cek_ukuran_troop`), dipanggil
  jalur gambar `troop_pakai.py` sebelum blok digambar, dan gate 04 atas
  `ukuran`/`skala` troop yang dideklarasikan.
