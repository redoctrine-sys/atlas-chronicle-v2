# Pohon keluarga Mongol — alat data sheet baru (disetujui Skipper 2026-12-24 08:05 WIB)

Vonis Skipper: "Boleh ini aku sepakat saran opus" atas review Opus
`review-opus-fungsi-informasi-script-shotplan-20261224.md` §4/§5 #2.
Satu alat baru saja; sisanya tetap varian P3/A3 bergaya terkunci.
Tidak ada kata naskah terkunci yang diubah, tidak ada render video.

Frame contoh (render code Pillow dari data di bawah, bukan generate AI;
gaya mengikuti furniture terkunci: parchment 246,236,212, bingkai sepia
122,90,52, Alegreya, judul merah peristiwa 154,44,36, shield token polos
per rumah — token UI, bukan klaim coat of arms — border sobekan plat
buku, plakat subtitle):

- `20261224-umum-data-sheets-family-tree-pohon-keluarga-mongol-dasar.png` (1920×1080, keadaan 1257)
- `20261224-umum-data-sheets-family-tree-pohon-keluarga-mongol-retak.png` (1920×1080, keadaan 1260–1264)
- `contact-sheet-pohon-keluarga-mongol-20261224.png`
- Skrip render: `pohon-keluarga-mongol-render-20261224.py`

**Status gaya: varian bawah (retak 1260–1264) divonis Skipper
2026-12-24 08:13 WIB "Yang bawah better ya"** — gaya varian bawah jadi
gaya dasar alat: label relasi/rumah berwarna per rumah, garis
putus-putus berwarna untuk relasi tak langsung/retak, aksen merah
hanya untuk konflik, abu hanya untuk yang mati/keluar, sublabel kartu
berwarna rumah. Frame dasar 1257 dibuat ulang dengan bahasa visual
yang sama (isi/data tidak berubah; merah konflik dan abu tidak
dipaksakan ke 1257 yang belum retak). Bukti:
`contact-sheet-pohon-keluarga-gaya-bawah-20261224.png`.

## 1. Data silsilah — hanya yang eksplisit disebut naskah

Sumber: `naskah-draft-revisi-1258-baghdad-20261221.md` (terkunci v1.0)
+ script produksi `script-baghdad-rel-fullscreen-opus-20261223.md`.
Hubungan yang tidak eksplisit TIDAK digambar sebagai garis keturunan.

| Hubungan | Baris naskah | Di frame |
|---|---|---|
| Berke cucu Genghis Khan | B1-01 "a grandson of Genghis Khan" | garis Genghis→Berke, label "grandson" |
| Berke pangeran house of Jochi, sepupu Möngke | B1-02 | header "HOUSE OF JOCHI"; garis putus-putus "cousins" Berke–Möngke |
| Kublai saudara Möngke | B2-03 "his brother Kublai" | palang saudara |
| Hulagu saudara lain Möngke | B2-13/15 "another brother" / "Two brothers" | palang saudara |
| Ariq Böke adik Kublai | B14-13 "his younger brother, Ariq Böke" | palang saudara |
| Kublai–Ariq saling menyebut perampas | B14-14 | varian retak: garis merah putus-putus "each called the other a usurper" |
| Chagatai anak Genghis Khan | B19-02 "another son of Genghis Khan" | garis Genghis→Chagatai, label "son" |
| Alghu cucu Chagatai | B19-06 | garis Chagatai→Alghu, label "grandson" |
| Orghana janda, wali/regent untuk anak kecilnya | B19-03 | kartu Orghana "regent for her small son" (anak tidak bernama di naskah, tidak digambar) |
| Alghu menikahi Orghana | B19-12 | varian retak: garis "married" |
| Alghu menahan pajak Ariq Böke, berbalik melawan | B19-07/08, B19-14 | varian retak: garis merah "kept Ariq Böke's taxes" |
| Pangeran keluarga Berke bertugas di pasukan Mongol lain | B1-09 | simpul "His princes" (dasar) |
| Tiga pangeran house Berke mati di bawah Hulagu sebelum akhir 1261 | B20-05 | varian retak: simpul abu "Three princes … died under Hulagu" — **nama TIDAK ditulis** (belum terverifikasi) |
| Berke–Hulagu sepupu, berperang 1262 | B20-02, B20-10 | varian retak: "cousins — at war, 1262" |
| Berke sekutu Baybars | B20-17/19 | varian retak: kartu Baybars di luar pohon, "ally, not family", garis putus-putus |
| Möngke wafat 1259; Kublai & Ariq Böke diproklamasikan Great Khan 1260 (Kaiping / Karakorum) | B13-04, B14-12/13 | varian retak: kartu Möngke abu "died 1259", dua label Great Khan |
| Hulagu menguasai Persia & Irak termasuk Baghdad | B20-02 | label kartu varian retak |

Catatan bentuk: pohon ini mengelompokkan **rumah/cabang**, bukan tangga
generasi persis — karena naskah tidak menyebut orang tua Möngke bersaudara,
garis keturunan mereka ke Genghis tidak digambar (lihat §2). Itu disengaja:
alat ini tidak boleh mengarang silsilah yang tidak diucapkan VO.

## 2. Hubungan [BELUM VERIFIED] — tidak digambar, jangan ditambah tanpa sumber

Semua di bawah ini **tidak eksplisit di naskah/script produksi** (dicek
grep nama + kata kekerabatan, 2026-12-24). Pengetahuan umum bukan sumber.

- **Temujin** = nama lahir Genghis: nama "Temujin" tidak muncul di naskah.
- **Tolui** ayah Möngke/Kublai/Hulagu/Ariq Böke: nama Tolui tidak muncul;
  status mereka sebagai cucu Genghis juga tidak diucapkan eksplisit.
- **Jochi** anak Genghis / ayah Berke: naskah hanya "house of Jochi" dan
  "Ulus of Jochi" (B1-02, B24-09); hubungan Jochi–Genghis dan Jochi–Berke
  tidak eksplisit. Di frame Jochi hanya header rumah, bukan simpul orang.
- **Batu**: tidak muncul di naskah. Hubungan Batu–Berke [BELUM VERIFIED].
- **Ögedei**: tidak muncul di naskah.
- Nama **tiga pangeran** house Berke yang mati (B20-05): DILARANG ditulis
  sebelum terverifikasi (Opus §5 #2; script lampiran butir 8 sama).
- Nama **putra Hulagu** di Terek (B20-12; kandidat "Abaqa" di script
  SH316 bertanda [BELUM VERIFIED]): tidak digambar/ditulis di pohon.
- Nama **istri Kublai** pengirim pesan (B14-03), nama **suami/anak Orghana**
  (B19-03): tidak disebut, tidak digambar.
- Urutan lahir persis empat bersaudara selain "Ariq adik Kublai": tidak
  diucapkan; urutan kartu di frame mengikuti urutan kemunculan naskah
  (Möngke, Kublai, Hulagu, Ariq Böke), bukan klaim urutan lahir.

Bila Skipper mau simpul Tolui/Jochi/Batu masuk, jalurnya kartu fakta F-5
dulu, lalu garisnya ditambah — bukan sebaliknya.

## 3. Titik pakai: pohon menggantikan kartu/panel berulang

Delapan shot usulan Opus §5 #2, dipetakan ke isi script sekarang:

| Shot | Baris | Isi script sekarang | Pohon menggantikan/menambah |
|---|---|---|---|
| SH015 | B1-02 | T3:Berke di peta region | **Kemunculan pertama pohon (dasar)**: Berke menyala di house of Jochi, garis sepupu ke Möngke. T3 Berke tidak perlu tampil terpisah di shot ini |
| SH022 | B1-09 | SP panel pangeran Jochid | Pohon dasar, simpul "His princes" menyala + garis ke pasukan sepupu (setup B20-05) |
| SH026 | B2-01 | T3:Möngke callback di world | Pohon dasar, palang saudara menyala di kata "family business / divided among relatives"; menggantikan callback T3 |
| SH209 | B14-02 | P3 takhta kosong | Pohon retak tahap 1: Möngke abu, takhta kosong di atas palang saudara; P3 takhta boleh tetap sebagai chip kecil atau dilepas — satu visual utama |
| SH221 | B14-14 | banner dua saudara di region | Pohon retak: dua label Great Khan + garis "usurper"; banner peta turun jadi keymap orientasi |
| SH292 | B19-06 | T3:Alghu | Pohon, cabang Chagatai menyala: Alghu cucu Chagatai + Orghana tergeser; menggantikan T3 Alghu |
| SH310 | B20-05 | P3 sebab 2 | Pohon retak: simpul tiga pangeran abu (tanpa nama), callback visual SH022; P3 daftar sebab tetap di SH308–314, pohon hanya beat baris ini |
| SH385 | B24-11 | empat wash Mongol di world | Pohon retak penuh sebagai pasangan/penutup beat "One family, no longer one empire", lalu kembali ke peta empat warna; atau pohon di SH386 (Opus: SH386 putus ke panel/still) |

Usulan tambahan (beat kekerabatan lain yang sekarang yatim):

- **SH016 (B1-03)** Möngke jadi Great Khan 1251: pohon dasar pertama kali
  bisa masuk di sini lebih awal dari SH015? Urutan naskah B1-02 sebelum
  B1-03, jadi SH015 tetap pintu masuk; SH016 cukup Möngke menyala bila
  pohon masih tampil — jangan dua perkenalan.
- **SH028/SH039 (B2-03/B2-14)** Kublai ke Dali, Hulagu ke barat: bukan
  pohon penuh; cukup callback mini (palang saudara, dua panah berlawanan
  B2-15 "marching away from each other") bila beat-nya kekerabatan.
- **SH210 (B14-03)** pesan istri, Ariq mengerahkan pasukan: pohon retak
  tahap 1, kartu Ariq menyala; menggantikan T3 Ariq Böke di shot ini.
- **SH289/SH299 (B19-03/B19-13)** Orghana regent / loyalitas rumah tangga
  Chagatai: cabang Chagatai pohon; menggantikan T3 Orghana.
- **SH307 (B20-02)** "His cousin Hulagu": pohon retak, garis sepupu
  Berke–Hulagu berubah merah; menggantikan T3 Berke berulang.
- **SH321 (B20-17)** aliansi Berke–Baybars: kartu Baybars masuk di luar
  pohon (garis sekutu); menggantikan T3 Baybars berulang di shot ini.
- **SH382–384 (B24-08..10)** empat wilayah: pohon retak dengan empat
  kartu wilayah menyala bergantian mengikuti VO, peta world jadi keymap.

Yang **tidak** diganti pohon: kartu penuh enam tulang punggung pada
perkenalan pertama masing-masing (lihat §4), still hidup orang biasa,
peta kampanye/perang, P3 sebab bertumpuk Blok 20.

## 4. Pangkas T3: 36 tokoh → kartu penuh 6 tulang punggung

Hitungan dicek ulang dari kolom Panel script produksi: **36 tokoh berbeda,
49 kemunculan T3** (sama dengan Opus §4). Catatan: catatan SH255 menyebut
"Kartu T3 Baybars" padahal kolom panelnya CHIP — bila itu dihitung,
kemunculan jadi 50; samakan saat script direvisi.

**Kartu penuh T3 hanya enam tulang punggung** (Opus §4): Möngke, Berke,
Hulagu, Kublai, Ariq Böke, Baybars. Kemunculan T3 mereka sekarang:
Möngke 3 (SH016, 026, 131), Berke 3 (SH015, 024, 307), Hulagu 2 (SH039,
081), Kublai 2 (SH028, 208), Ariq Böke 3 (SH210, 220, 291), Baybars 2
(SH321, 392) = 15 kemunculan. Dengan pohon, kemunculan berulang mereka
(SH015, 026, 210, 307, 321) diambil alih pohon; kartu penuh tinggal
perkenalan pertama + callback yang memang beat tokoh, bukan beat relasi.

**30 tokoh lain turun jadi still + label nama** (tanpa kartu T3 penuh;
label nama mengikuti gaya label peta/plakat yang ada):

Alexander Nevsky (SH173), Alfonso X (SH111, 350), Alghu (SH292 — pohon),
al-Mustansir Cairo (SH275), al-Mustansir Tunis (SH104, 281), al-Tusi
(SH082), an-Nasir Yusuf (SH225), Balban (SH150), Baldwin II (SH265),
Bohemond VI (SH232), Burundai (SH191), Chandrabhanu (SH142), Daniel
(SH185), Henry III (SH087), Hetum (SH231), Jia Sidao (SH212), Kaykaus II
(SH338), Kitbuqa (SH249), Llywelyn (SH097), Manfred (SH088, 344),
Michael VIII (SH261), Mindaugas (SH186, 199), Orghana (SH289 — pohon),
Qutuz (SH241), Rajendra III (SH138), Rukn al-Din (SH043), Sandhya
(SH161), Sundara Pandya (SH136), Uriyangkhadai (SH120), Yuzbak (SH158).

= 30 tokoh, 34 kemunculan T3 yang turun kelas. Alghu dan Orghana tidak
kehilangan penjelasan: relasi mereka justru dijelaskan pohon, yang memang
beat-nya. Tokoh satu blok lain cukup still yang memuat benda/aksi kalimat
+ label nama; data yang sulit diingat telinga (angka, syarat, dua versi)
tetap P3/A3, bukan kartu tokoh.

Pengecualian yang perlu vonis Skipper bila mau dipertahankan: tidak ada
yang diusulkan di sini — daftar enam mengikuti Opus apa adanya. Bila
Skipper mau tokoh ketujuh (mis. Qutuz), itu vonis baru, bukan bawaan.

## 5. Aturan pakai alat

1. **Satu visual utama per beat.** Saat pohon tampil, ia visual utama;
   peta turun jadi keymap orientasi kecil atau tidak tampil. Tidak
   ditumpuk dengan T3/P3/pop-up di shot yang sama (maks satu panel + satu
   chip, aturan uji R10 yang sudah ada).
2. **Muncul hanya saat beat kekerabatan**: kata VO menyebut hubungan
   (cousin, brother, grandson, house, family, married, ally) atau
   perubahan relasi (proklamasi dua khan, perang sepupu, pajak ditahan).
   Bukan dekorasi pembuka blok, bukan latar tetap.
3. **Berubah antar kemunculan, tidak pernah sama persis**: tiap tampil
   ada satu perubahan keadaan yang terlihat — simpul menyala, kartu
   mengabu (wafat/tergeser), garis berubah merah/putus (retak), kartu
   sekutu masuk dari luar. Kemunculan tanpa perubahan = jangan tampilkan;
   itu pengulangan T3 yang sedang dipangkas.
4. **Keadaan mengikuti tahun cerita shot**, bukan pengetahuan akhir
   episode: pohon 1257 tidak menunjukkan retakan 1260; kilas balik
   mengembalikan keadaan tahun itu (caption kilas balik aturan yang ada).
5. **Hanya hubungan eksplisit naskah/sumber terverifikasi** (§1–2). Nama
   yang belum terverifikasi tidak ditulis di simpul — simpul peran saja
   ("Three princes of Berke's house"). Label negara anakronis dilarang
   sama seperti peta: tidak ada "Golden Horde/Yuan/Ilkhanate" di pohon
   untuk tahun sebelum namanya berlaku; pakai nama rumah/orang.
6. **Shield token polos per rumah** (warna wash cabang), bukan coat of
   arms; emblem hanya bila terverifikasi per entitas+tanggal (aturan
   shield terkunci yang ada). Baybars di luar pohon: sekutu, bukan
   keluarga — garis putus-putus, tidak pernah garis keturunan.
7. **Gaya terkunci tidak berubah**: parchment, Alegreya, judul merah
   peristiwa, border sobekan, plakat subtitle mengikuti furniture ep2;
   T3/P3/A3/C3c tetap seperti vonis 2026-12-23. Pohon adalah jenis data
   sheet baru di keluarga yang sama, bukan gaya baru.
8. Durasi tampil mengikuti aturan panel uji yang ada (panel tiba ≤1 dtk
   sesudah kata pemicu; tahan minimum mengikuti kelas panel sampai ada
   vonis khusus pohon). Angka khusus pohon belum divonis — jangan
   dikarang jadi gerbang.

## 6. Propagasi skill

- `map-timeline/PANEL-DATA-SHEET.md`: bagian "Pohon keluarga — jenis data
  sheet baru (disetujui Skipper 2026-12-24)".
- `story-and-shots/SKILL.md`: bagian akhir "Pohon keluarga + pangkas T3
  (Skipper 2026-12-24)".
- Gaya terkunci T3/P3/A3/C3c tidak diubah di kedua tempat.
