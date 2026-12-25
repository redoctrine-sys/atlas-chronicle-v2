---
name: animasi-code-peta
description: 'Animasi CODE peta Atlas Chronicle: efek digerakkan data (mask wilayah, poligon, rute, kata VO), bukan tempelan label. Mask wilayah dulu — belah, wash menyebar, arsir tumbuh, dim — lalu border morph/chase, rute march draw-on, pasukan, kamera, label/pin, data sheet, dan rasa/selera (easing per peran, staging, stillness). Use when planning, building, or QC-ing any animated map effect, territory split/merge, wash reveal, route draw-on, or camera move in an Atlas episode; before claiming an effect exists in a shot plan.'
---
> **Repo v2:** aturan aktif kanonik ada di `docs/ATURAN-AKTIF.md` (satu rumah). Skill ini hanya memuat cara kerja bidangnya; bila ada aturan lama yang bertentangan dengan ATURAN-AKTIF, ATURAN-AKTIF yang menang.


# Animasi Code Peta — efek digerakkan data (v0.5.0, 2026-12-24)

> Rumah kanonik: repo atlas-chronicle `skills/animasi-code-peta`.
> Sumber: katalog `~/workspace/your_files/katalog-efek-animasi-code-peta-20261224.md`
> (perintah Skipper 2026-12-24 23:03 WIB "Oke create based on ini").
> Status: **aturan uji, belum kunci final.** Tiap efek naik jadi aturan
> hanya sesudah frame berurutan contoh divonis mata Skipper, lalu klip
> bersuara divonis mata/telinga. Semua angka durasi/easing di skill ini
> usulan uji pengkodean, bukan angka Skipper.

Skill ini **menganimasikan peta**. `map-creator` membuat peta dasar +
mask border Cliopatria per tahun; `map-timeline` membuat episodenya;
`atlas-chronicle-engine` menjalankan render. Skill ini menentukan efek
apa yang boleh disebut di shot plan, data apa yang menggerakkannya, dan
gerbang apa yang membuktikan efek itu benar-benar ada — bukan caption
yang mengklaimnya.

## 0. Prinsip akar

1. **Efek digerakkan data, bukan tempelan.** Belah wilayah = mask +
   garis batas tumbuh + wash dua sisi bergradasi. Label "DAVID — west /
   DAVID — east" di atas terrain polos BUKAN belah; itu tempelan dan
   GAGAL (kegagalan B21-02, 2026-12-24). Kalau data penggeraknya tidak
   ada, efeknya tidak ada — shot plan tidak boleh menyebutnya.
2. **Motion is grammar.** Tiap beat animasi menjawab tiga hal: apa yang
   berubah, dari mana asalnya, rasa apa yang dibawa. Beat yang tidak
   bisa menjawab ketiganya dipotong atau diganti still/data sheet.
3. **Fraksi terikat kata VO.** Setiap efek punya `fraksi` 0→1 yang
   berjalan di kata VO yang disebut shot plan (zoom di kata tempat,
   still di kata kejadian — aturan uji prolog v5). Animasi yang jalan
   sendiri tanpa kata pemicu = hiasan, GAGAL.
4. **Satu titik menyala.** Staging: wilayah/pihak yang disebut VO tetap
   pekat, yang lain redup. Dua efek besar bersamaan = penonton tidak
   tahu melihat ke mana.
5. **Keputusan Skipper menang** atas katalog, skill luar, dan usulan
   agent. Vonis mata Skipper mengalahkan audit angka. Selera efek
   ditentukan Skipper lewat frame berurutan contoh, bukan karangan
   agent.
6. **Aset terkunci tidak diganti efek.** Wash dosis +1 (bukan HARD H3),
   gradasi tepi 16 px, border sobekan plat buku, Alegreya, banner
   hanya region+tactical, inset parent 272×154 — animasi menggerakkan
   lapisan terkunci itu, tidak menggambar ulang gayanya.

## 1. Urutan bangun (mask dulu)

Efek wilayah semua lahir dari mask yang sama. Bangun berurutan, jangan
lompat:

1. **Modul mask wilayah** dari dataset Cliopatria yang sudah dipakai
   `map-creator` → membuka belah, wash menyebar, arsir tumbuh, dim,
   gabung.
2. **Border morph + chase** dari poligon yang sama.
3. **Rute draw-on + panah lengkung** menyatu `movement.py` yang sudah
   ada (blok pasukan bergerak sudah terpasang).
4. **Label/pin spring + leader line tumbuh.**
5. **Kamera**: base drift dan momentum handoff di atas gerak kamera
   per beat yang sudah terpasang (`kamera_world.py`/`frame_beat.py`,
   2026-12-24).
6. Tiap efek: frame berurutan contoh → vonis mata Skipper → baru
   aturan. Gerbang sheet mengecek panel melawan efek yang disebut
   shot plan (§8).

## 2. Wilayah (mask)

Semua efek di seksi ini menerima mask wilayah + `fraksi`. Tanpa mask,
tidak ada efek wilayah.

- **Belah wilayah** — mask satu wilayah utuh → garis batas tumbuh
  mengikuti mask (utara→selatan atau mengikuti garis belah data) →
  wash dua sisi bergradasi dari garis itu jadi dua warna berbeda →
  label kedua sisi muncul SESUDAH belah selesai. Urutan ini wajib:
  label sebelum belah = tempelan. Batas belah yang belum terverifikasi
  ditandai schematic [BELUM VERIFIED] di caption/label, tidak diklaim
  persis. Contoh pertama: B21-02 Georgia dua David dari mask engine
  `animasi_wilayah.belah_wilayah`, frame berurutan fraksi 0–1
  `contact-sheet-belah-b21-02-engine-20261224.png` (frame diam bukti
  engine; klip menunggu tahan render dibuka + vonis mata).
- **Gabung wilayah (merge)** — kebalikan belah: dua wash menyatu,
  garis tengah memudar terakhir, label gabungan sesudahnya.
- **Wash menyebar (reveal fill)** — wash tumbuh dari titik asal yang
  disebut VO (ibu kota, pasukan yang masuk, pelabuhan pendaratan)
  mengikuti mask; tepi penyebaran bergradasi 16 px terkunci, bukan
  tepi keras. Titik asal wajib punya alasan naratif; wash yang tumbuh
  dari tengah tanpa sebab = hiasan.
- **Arsir sengketa tumbuh** — pola arsir muncul mengikuti mask tanah
  sengketa (penuh, terbaca — keputusan map-creator), tumbuh dari sisi
  pihak yang mengklaim, bukan fade rata seluruh wilayah.
- **Dim wilayah lain** — wilayah yang disebut tetap pekat; wilayah
  lain turun saturasi/kepekatan selama beat itu. Dim adalah staging,
  bukan pewarnaan ulang: warna dasar terkunci kembali utuh di beat
  berikut.
- **Border morph antar tahun** — poligon tahun A → B diinterpolasi
  titiknya; syarat jumlah titik disamakan dulu (resample) supaya
  morph tidak melompat. Hanya dua snapshot dataset nyata ep2
  (1250–1259, 1260–1271); morph di luar snapshot = mask koreksi,
  ditandai schematic.
- **Border chase** — garis batas digambar berlari mengelilingi
  wilayah yang baru disebut, satu putaran, lalu berhenti jadi border
  biasa. Chase berulang/berdenyut terus = GAGAL (mengganggu).

## 3. Rute dan pasukan

- **Rute march draw-on** — garis rute digambar progresif
  (stroke-dashoffset / pathLength=1), ujung panah tumbuh di kata
  tujuan VO. Rute tidak muncul utuh sekaligus.
- **Panah lengkung tumbuh** — kurva Bezier digambar progresif, kepala
  panah muncul di akhir kurva, bukan di awal.
- **Blok pasukan bergerak di rute** — sudah ada `movement.py`;
  tambah easing ease-in-out (berangkat dan berhenti tidak menyentak)
  dan stagger antar blok supaya tidak bergerak serempak seperti robot.
  Aturan pasukan beraksi saja tetap berlaku: garnisun diam dan tidak melakukan kontak
  tidak digambar; kontingen vassal disebut VO wajib
  blok berlabel asal beda warna; legend hanya pihak yang tampil.
- **Jejak memudar** — rute yang sudah dilewati turun opacity, rute
  aktif tetap pekat. Jejak tidak dihapus mendadak.
- **Kontak** — dua blok bertemu → tanda kontak muncul dengan overshoot
  kecil, bukan fade. Shot kontak wajib menampilkan kontak; shot
  sebelum kontak tidak menampilkan pembela diam sebagai pertempuran.
- **Rout** — blok pecah dan menyebar menjauh, kecepatan naik
  (ease-in exit: keluar lebih cepat dari masuk).
- **Banjir/wash tak beraturan** — air dari tanggul jebol adalah wash
  tak beraturan bergradasi dari titik jebol, bukan lingkaran radius
  (vonis Skipper 2026-12-24 "oke bagus", B4-09). Model lingkaran
  ditolak gerbang `banjir_bentuk`.

## 4. Kamera

- **Zoom di kata tempat, still di kata kejadian** — aturan uji prolog
  v5; engine per beat terpasang 2026-12-24. Satu gerak kamera pelan
  per transisi; transisi jangan terlalu cepat sampai memusingkan
  (Skipper 2026-12-24). "Pelan/tidak memusingkan" tidak diberi angka
  sampai klip bersuara divonis.
- **Base drift pelan** — zoom sangat pelan + pan diagonal selama beat
  peta panjang supaya peta tidak stand still; isi bergiliran api–
  still–zoom in/out, peta tidak sama dua beat berurutan. Drift yang
  terasa sebagai gerak = terlalu cepat.
- **Momentum handoff** — arah gerak keluar scene = arah masuk scene
  berikut (vector law seam). Kamera tidak berbalik arah tanpa alasan
  naratif.
- **Punch-in kata kunci** — zoom cepat lalu settle; BERISIKO tabrakan
  aturan satu gerak kamera pelan. Hanya uji kecil, vonis Skipper dulu
  sebelum dipakai di blok mana pun.
- **Orbit/tilt 3D ditolak** untuk gaya klasik (peta datar, keputusan
  map-creator) kecuali vonis baru Skipper.
- **Parallax layer** — furniture/label bergerak lebih lambat dari peta
  boleh diuji; label yang bergeser dari titik lokasinya = GAGAL.

## 5. Label dan pin

- **Pin drop spring** — pin jatuh ke lokasi dengan overshoot kecil
  (usulan uji 2–8%), lalu diam. Pin berdenyut terus = GAGAL.
- **Label pop stagger** — label muncul bergiliran mengikuti urutan VO
  menyebutnya (usulan uji jeda 100–150 ms), bukan semua sekaligus.
  Label 0 tumpang tindih tetap gate.
- **Leader line tumbuh** — garis dari kartu ke node digambar dulu,
  kartu fade sesudahnya. Untuk Rel Fullscreen dan pop-up still tokoh.
- **Api berdenyut** — titik api yang disebut besar berlabel nama VO;
  api lain redup (aturan uji prolog). Denyut pelan hanya pada api
  yang sedang disebut.

## 6. Data sheet dan teks

Model terpilih Vox style versi klasik Atlas (uji, belum kunci final);
T3/P3/A3/C3c terkunci tetap berlaku.

- **Wadah kosong terisi** — kolom/baris kosong tampil dulu, isi masuk
  di kata VO yang mengucapkannya (X3). Isi yang muncul sebelum
  katanya = spoiler visual, GAGAL.
- **Highlight satu frasa** — sorot merah berpindah mengikuti klaim
  yang sedang diucapkan; satu frasa tersorot pada satu waktu.
- **Counter berjalan** — angka naik ke nilai akhir dan dibayar di
  akhir blok; angka yang belum terverifikasi tidak di-counter sebagai
  fakta persis (hedge A3 tetap).
- **Waterfall entry** — baris masuk berurutan dari atas mengikuti
  urutan VO, bukan fade serempak.

## 7. Rasa / selera

Yang membuat agent tidak asal tempel:

- **Easing per peran**: masuk ease-out, keluar ease-in, pindah
  ease-in-out, overshoot hanya untuk penekanan (kontak, pin). Linear
  = mati, kecuali loop yang memang mekanis.
- **Durasi menurut jarak**: gerak jauh lebih lama dari gerak dekat;
  exit lebih cepat dari entrance. Angka durasi apa pun usulan uji
  sampai divonis di klip bersuara.
- **Anticipation** sebelum aksi besar (kamera menarik napas, wash
  menahan) dan **stillness sebelum klimaks** — diam yang disengaja
  adalah efek, bukan kekosongan. Peta kosong tanpa action >3 dtk
  diperingatkan, >6 dtk wajib alasan tertulis/ganti visual (aturan
  Skipper 2026-12-24) — stillness klimaks adalah alasan tertulis itu,
  disebut di shot plan.
- **Satu titik menyala, lain redup** (§0.4) berlaku untuk wilayah,
  api, label, dan data sheet.
- **Kadens grafis** (pin/rute/label digambar pada kadens lebih rendah
  dari frame rate render supaya terbaca grafis, bukan fotografis) —
  uji saja, belum tentu cocok gaya klasik; jangan pasang sebelum
  contoh divonis.
- **Boiling linework** (garis tangan bergetar halus) — mahal tanpa
  GPU; uji kecil saja, bukan default.
- **Token gerak satu sistem** (Fluke-Motion, integrasi 2026-12-24
  23:51): kurva bezier persis per peran — ease-out
  cubic-bezier(0,0,0.2,1), ease-in (0.4,0,1,1), ease-in-out
  (0.4,0,0.2,1) — dan token durasi per jenis efek di
  `mapstyle/selera_gerak.py` `TOKEN_DURASI` (label 0,25 dtk, pin
  0,45, leader 0,6, wash/rute 1,6, belah/gabung/morph 2,0, drift
  3,5; stagger label 0,12). Durasi diskala jarak tempuh maks +50%,
  exit 70% entrance. Angka token usulan uji adaptasi skala peta
  naratif, bukan angka Skipper; durasi beat jauh dari token
  (<0,4x atau >2,5x) wajib `alasan_durasi` tertulis atau GAGAL
  gerbang tells. Satu clock untuk semua efek: restraint di luar
  spotlight.

## 8. Gerbang

1. **Shot plan menyebut efek persisnya**, bukan kata sifat. Bukan
   "belah schematic", melainkan "wash Georgia terbelah dua warna,
   garis batas tumbuh di kata 'two kings', label sesudah belah".
   Panel contoh terkunci ditempel di shot plan tiap jenis visual.
2. **Gerbang QC contact sheet gabungan** (`review_kontinuitas`)
   mengecek panel melawan kalimat efek itu dan contoh terkunci:
   panel kosong/placeholder GAGAL, label tidak cocok isi GAGAL, panel
   still <480 px pada sheet 1920 px GAGAL, base region tanpa wash
   wilayah terbaca GAGAL. Panel baru di-diff melawan contoh; wash,
   border, atau label beda dari contoh = GAGAL sebelum sampai mata
   Skipper.
3. **Efek belum terpasang tidak boleh diklaim.** Shot plan menandai
   efek [BELUM ADA DI ENGINE] sampai modulnya terpasang dan frame
   berurutan contohnya ada. Caption tidak boleh mengklaim gerak yang
   frame-nya tidak memperlihatkan.
4. **Style brief sebelum gaya/efek baru** (bang-motion): tiga
   kandidat konsep, satu rekomendasi, fingerprint struktur, palet
   dengan sumber tiap warna (`selera_gerak.cek_style_brief`).
   Struktur dipilih, bukan disalin contoh; referensi luar hanya
   diambil ritme/energi/bahasa geraknya, bukan palet/font/layout.
   **Anti-slide struktural**: peta sama dua beat berurutan tanpa
   efek/gerak = slide, GAGAL (`cek_anti_slide`); satu dunia
   kontinu, kamera benar-benar bergerak, subjek persisten, teks
   hidup di dalam scene, background tidak pernah diam tanpa alasan.
5. **Varian berdampingan sebelum vonis** (genjutsu): efek/gaya
   baru ditunjukkan sebagai kandidat berdampingan fraksi 0/0,5/1
   (`rencana_varian`), ide default yang semua agent berikan dicoret
   dulu; Skipper memilih take, baru dibangun penuh.
6. **Katalog tells AI-slop** (genjutsu, versi Atlas
   `selera_gerak.TELLS`, dicek `cek_tells` di validasi dispatcher
   `efek_beat`): label tempelan, easing linear, dua efek besar satu
   beat, efek tanpa kata pemicu, inset di atas still, wash
   lingkaran, pin/chase berdenyut terus, durasi karangan. Satu
   kena = GAGAL sebelum sampai mata Skipper.
7. **Frame berurutan dulu, klip kemudian.** Efek baru dibuktikan
   frame diam berurutan (awal → tengah → akhir) dari base/aset
   terkunci asli, divonis Skipper, baru masuk klip bersuara. Render
   video tetap mengikuti tahan render Skipper.

## 9. Sumber dan lisensi

Katalog lengkap + lisensi: `katalog-efek-animasi-code-peta-20261224.md`.
Ringkas: OpenAnimateMyMaps (MIT — reveal fill, border chase/morph,
merge/mask), MapStage (MIT — rute march, kamera ikut narasi, seek(t)),
map-animation skill (MIT menurut halaman — pin spring, rute
pathLength=1), LottieFiles motion-design (MIT — timing/easing/
choreography), VideoZero animation-basics (Apache-2.0 — 12 principles,
stagger), skill lokal gsap-motion (kamera kontinu), motion-doctrine
(vector law, stillness), map-creator (mask Cliopatria, wash terkunci),
claude-animation-base (boiling linework). Empat repo animasi style
diintegrasikan 2026-12-24 23:51 (ringkasan
`ringkasan-empat-repo-animasi-style-20261224.md`): bang-motion (MIT —
style brief tiga kandidat, anti-slide, vintage sketch/satellite
map), Fluke-Motion (MIT — token easing/durasi, satu sistem gerak),
genjutsu (MIT menurut README, metadata NOASSERTION — varian
berdampingan, katalog tells; cek LICENSE sebelum pakai kode),
awesome-ui-motion-skills (CC0 — indeks kulik saja, entri berikutnya
reanimate/papercraft di `selera_gerak.INDEKS_KULIK`, lisensi tiap
proyek dicek sendiri). animated-borders-d3js,
anymotion, iart-ai: lisensi belum diverifikasi dari repo langsung —
ide boleh, kode jangan disalin sebelum lisensi dicek. Moving Polygons
bukan open source — ide morph saja. Tidak ada unduh/install dari
katalog ini tanpa perintah Skipper.

## 10. Terpasang / belum terpasang

Terpasang 2026-12-24 23:04 WIB atas perintah Skipper "Kok skill
doang? Script? Engine?": modul mask wilayah
`engines/atlas-chronicle-1204/engine-block/mapstyle/animasi_wilayah.py`
— belah, gabung, wash menyebar (garis depan tak beraturan, bukan
lingkaran), arsir tumbuh, dim, border chase; semua murni
seek(fraksi), fraksi 0/1 persis, label belah hanya sesudah selesai
(`fase_belah`). Script contoh
`engine-block/tools/contoh_belah_b21_02.py` (mask Cliopatria 1264
Georgia West/East di base georgia-zoom-wash terkunci), tes
`engine-block/tools/test_animasi_wilayah.py` 25/25. Bukti frame diam:
`contact-sheet-belah-b21-02-engine-20261224.png` +
`contact-sheet-efek-wilayah-engine-20261224.png` — menunggu vonis
mata Skipper, belum aturan kunci, belum masuk klip (tahan render).
Sudah ada sebelumnya: movement blok pasukan (+banjir wash B4-09),
gerak kamera per beat. Sisa katalog terpasang 2026-12-24 23:14 WIB
atas perintah Skipper "Kenapa ga sekalian?": modul
`mapstyle/animasi_efek.py` — border morph (resample + sejajar
putaran), rute draw-on, panah lengkung Bezier (kepala hanya di
akhir), jejak memudar, kamera base drift sine + momentum handoff
(format bingkai kamera_world), pin spring overshoot, label stagger,
leader line tumbuh (kartu sesudah garis, `fase_leader`), api
berdenyut (disebut saja), data sheet wadah kosong/highlight satu
frasa/counter/waterfall. Script contoh
`engine-block/tools/contoh_animasi_efek.py`, tes
`engine-block/tools/test_animasi_efek.py` 44/44. Bukti frame diam:
`contact-sheet-animasi-efek-rute-morph-20261224.png`,
`contact-sheet-animasi-efek-kamera-label-20261224.png`,
`contact-sheet-animasi-efek-data-sheet-20261224.png` — menunggu
vonis mata Skipper, belum aturan kunci, belum masuk klip (tahan
render). Belum ada di efek_beat: kontak overshoot, rout (rout ada di `mapstyle/movement.py`, belum di efek_beat), punch-in kamera,
parallax, kadens grafis, boiling linework — tetap
[BELUM ADA DI ENGINE], tidak boleh diklaim shot plan.

**Terintegrasi ke jalur render 2026-12-24 23:38 WIB** (Skipper
"Lanjut dong"): beat data menyebut `efek: [{jenis, kata_pemicu,
durasi_detik, data penggerak}]`; `block_engine` → `frame_beat.
ambil_bergerak` menghitung fraksi mulai kata pemicu (proporsi kata,
PERKIRAAN) dan `mapstyle/efek_beat.py` menerapkan
animasi_wilayah + animasi_efek di atas visual beat (visual `peta` =
base peta aset dipotong proyeksi data). Semua 17 jenis katalog bisa
disebut data beat; jenis tak dikenal/kata pemicu di luar beat/data
penggerak hilang = galat eksplisit, bukan efek karangan. Shot
ber-beats tidak lagi membangun variant peta jalur lama. Tes
`tools/test_efek_beat.py` 11/11. Bukti frame diam B21-02 lewat
block_engine sungguhan (bukan script contoh):
`tools/bukti_efek_blok21.py`, paket aset `bukti-efek-blok21/`,
sheet `contact-sheet-belah-b21-02-block-engine-20261224.png` —
menunggu vonis mata Skipper, rasa gerak belum teruji klip.

**Selera gerak terpasang 2026-12-24 23:51 WIB** (Skipper "Oke
integrasikan"): modul `mapstyle/selera_gerak.py` — token bezier +
durasi 17 jenis, `cek_style_brief`, `cek_anti_slide`, `cek_tells`
(terpasang di `efek_beat.validasi_efek`), `rencana_varian`,
`INDEKS_KULIK`. Tes `tools/test_selera_gerak.py` 27/27;
test_efek_beat 11/11 (fixture pin/label/leader diselaraskan token),
wilayah/efek tetap SEMUA LULUS. Status aturan uji, vonis mata
Skipper terpisah, rasa gerak belum teruji klip.

## 11. Integrasi dalam empat repo (2026-12-24 23:55 WIB, Skipper "Lakukan")

Rencana `peruntukan-empat-repo-animasi-style-20261224.md` dijalankan
urut baca penuh → SHOTPLAN → QC → ENGINE → ORKESTRASI. Status tetap
**aturan uji, belum kunci final**; vonis mata Skipper per efek/specimen
sebelum naik aturan; render video tetap ditahan.

1. **Baca penuh tuntas**: bang-motion `peta-satelit/techniques/
   explainer`, Fluke `advanced-techniques/storytelling-and-pageload/
   kinetic-typography` — laporan
   `baca-penuh-sisa-repo-animasi-20261224.md`. Konflik ditolak:
   base satelit/morf bola (kunci parchment menang), tanpa-subtitle
   default explainer (subtitle Atlas wajib), physics/glitch/magnetic/
   marquee kinetic. Yang diambil: jadwal sorotan bertingkat + muatan
   rute, zoom titik-tetap skala log, akresi elemen per frasa, FLIP
   kartu Rel, state murni dua arah, kosakata teks terbatas.
2. **SHOTPLAN** (`story-and-shots` v1.3.0): `tesis_gerak` per blok +
   `kaitan_tesis` tiap efek, `kelas_tujuan` Fluke (dekorasi = tells
   kecuali alasan tertulis), menu `konsep_blok` 6 struktur (sama
   berurutan = peringatan), `through_line` wajib, pohon keputusan
   transisi, `fingerprint` antar-blok, coret kandidat generik,
   anggaran gerak babak. Data lama tidak ditulis ulang retroaktif.
3. **QC** (`review_kontinuitas` v1.1.0): anti-PPT mekanis 13 kode,
   tells cacat nyata Atlas (titik-hitam, garnisun-diam-digambar,
   label-tempelan, wash-lingkaran, inset-di-atas-still, panel-kosong,
   sheet-basi, region-tanpa-wash) format bukti + pertanyaan tesis
   beralamat `panel:beat`, specimen efek fraksi 0/0,5/1. Script
   `tools/audit_shotplan_qc.py`, tes 48/48.
4. **ENGINE**: token expo/quint/back/sine bernama per peran; audit
   satu clock menemukan + memperbaiki smoothing ganda drift/momentum/
   pin (progress mentah, easing tepat sekali); kelas tujuan +
   gerak_latar/alasan_diam digerbang dispatcher; push-through level
   sebagai transisi data (fungsi+validasi siap, belum dipanggil
   frame_beat/block_engine); fingerprint antar-blok. Tes
   selera 64/64, efek_beat 19, beat 20, frame_beat 19, wilayah/efek
   SEMUA LULUS. Ukur ms/frame `tools/ukur_ms_frame_efek.py`: frame
   diam 0,39 ms, wilayah termahal dim 388/wash 303/belah 227 ms
   (mask sintetis besar = batas atas).
5. **ORKESTRASI**: `docs/BRIEF-LANE-ANIMASI.md` brief lane 6 bagian +
   evidence packet + cold eyes + stop rule + skala cast/paint/
   bunshin + mode spec/prototype/critique;
   `docs/antrean-kulik-animasi.json` reanimate/papercraft/awesome-
   claude-video-skills menunggu persetujuan Skipper, lisensi belum
   terverifikasi.

Belum: pengisian medan shotplan baru di data beat nyata + specimen
pertama, penyambungan push-through ke jalur render, migrasi data beat
produksi lama ke `tujuan`+`gerak_latar` (beat bukti B21-02 BELUM
lolos preflight 2026-12-25: `efek-tanpa-tujuan` +
`latar-diam-tanpa-alasan` atas `bukti-efek-blok21/data-shot.json`
— jangan klaim sudah dimigrasi sebelum preflight exit 0),
rasa gerak klip bersuara.

## Jalur render ep2 — propagasi Lane D/I (2026-12-25, aturan uji)

Status: **jalur terpilih terukur, rasa gerak belum divonis
mata/telinga Skipper** (skill ini aturan uji). Cakupan animasi
(berapa unit berefek) menunggu keputusan Skipper.

- **Assembly panel/still + segmen visual efek per unit berefek**
  (`tools/efek_assembly.py`) adalah jalur ep2, BUKAN block_engine
  beat path untuk episode penuh: furniture `compose_ep2` terukur
  18,6–31,1 dtk/frame dan data beat berefek produksi baru 3/373
  unit contoh (B4-07, B16-10, B21-02) — block_engine penuh membayar
  furniture per frame untuk data yang belum ada. Perbaikan P0
  block_engine (regresi hitam variant ber-beats, furniture/gerbang
  beat) tetap berlaku bila jalur itu dipakai per blok, tapi tidak
  diklaim jalur render full episode ini.
- **Overlay furniture sekali hitung:** furniture statis beat
  diturunkan sekali jadi overlay (hitam+alpha dari dua compose),
  diterapkan per frame bergerak (85 ms/frame vs compose langsung
  18,6 dtk; beda piksel maks 2). Overlay ±30–41 dtk/unit sekali
  hitung; unit berefek banyak → cache overlay ke disk per hash beat.
- **`chip_dy` anti tumpang tahun pojok:** chip efek digeser di bawah
  tahun pojok bila furniture tampil (kasus "1258 1258"); tanpa
  furniture posisi lama identik.
- **Animasi tidak boleh lebih miskin dari panel diam (P1-1 Opus):**
  segmen efek yang kehilangan nama tempat/pasukan/kepungan/tanda
  kontak panel lengkapnya tidak diintegrasikan apa adanya —
  animasikan di atas panel lengkap. Shot kontak wajib kontak
  terlihat (aturan terkunci 2026-12-24). Kasus B4-07/B16-10 Lane D
  ditahan Lane I atas dasar ini.
- Kontrak `efek_assembly` + hash beat: rumahnya
  atlas-chronicle-engine; timing kata proporsi jumlah kata bukan
  timing VO per kata nyata — efek bisa meleset dari kata pemicu,
  dicatat apa adanya.
