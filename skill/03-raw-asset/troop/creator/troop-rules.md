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
  logo 0.85 [LOCKED Skipper 2026-12-23]. Anti-stiffness
  rigging [TEST pending Skipper], default off.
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
