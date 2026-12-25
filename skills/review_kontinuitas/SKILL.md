---
name: review_kontinuitas
description: "Periksa kewajaran isi frame hasil generate terhadap cerita, lembar fakta, dan shot bersaudara; lapis QC episode map-timeline (satu gaya Delacroix; peta v4 + layout v6.5 khusus ep1, ep2+ Rel Fullscreen tanpa rel samping; anakronisme still panel)."
---
> **Repo v2:** aturan aktif kanonik ada di `docs/ATURAN-AKTIF.md` (satu rumah). Skill ini hanya memuat cara kerja bidangnya; bila ada aturan lama yang bertentangan dengan ATURAN-AKTIF, ATURAN-AKTIF yang menang.


# Review Kontinuitas (v1.1.0)

> Rumah kanonik: repo atlas-chronicle `skills/review_kontinuitas`. Keputusan & pertimbangan: `docs/KEPUTUSAN-DAN-PERTIMBANGAN.md`; serah terima: `docs/CHECKLIST-SERAH-TERIMA.md`. Riwayat versi: `references/riwayat.md` (arsip, bukan aturan). Batas dengan video-qa satu rumah di skill ini (§"Batas dengan video-qa"); video-qa menunjuk ke sini.


Review kontinuitas adalah pemeriksaan kewajaran ISI frame terhadap cerita, lembar fakta, dan shot bersaudara — pekerjaan script supervisor di produksi film. Jalankan pada setiap gambar produksi dan frame sampel per blok **sebelum render final**; pemeriksaan file hasil akhir sesudah render/rakit milik video-qa (lihat batas di bawah).

- Bedakan tiga gerbang yang saling melengkapi: audit piksel mengukur WARNA dan mood (porsi hangat/dingin, saturasi, kepadatan tepi), gerbang konsistensi mengukur IDENTITAS tokoh utama terhadap sheet terkunci, review kontinuitas mengukur apakah isi gambar MASUK AKAL untuk adegannya.

- Sambungan hasil rakit (identitas, geografi, cahaya, arah gerak, suara di sambungan antar-blok) milik video-qa; skill ini memeriksa isi dan kontinuitas antar-shot/antar-blok sebelum render final.
## Batas dengan video-qa (dipertajam 2026-12-21, vonis Skipper)

Satu cek satu pemilik; tidak ada kewajiban dobel yang sama persis di
kedua skill.

| | review_kontinuitas (skill ini) | video-qa |
|---|---|---|
| Kapan | **Sebelum render final** — aset, contact sheet, frame sampel per blok | **Sesudah render/rakit** — file episode/blok hasil akhir |
| Miliknya | Kontinuitas antar-shot/antar-blok: cerita masuk akal, wash/label menurut fakta & zaman, cek masa/anakronisme still, gaya & wajah/glif still, transisi antar-shot direncanakan benar | Hasil akhir: frame QC berkala, loudness/true peak, subtitle, sambungan antar-blok (frame hitam/ghost), gate credits `--final`, klaim layar vs VO, sinkron panel–rail–narasi ter-render |
| Bukan miliknya | Loudness, subtitle ter-burn, sambungan hasil rakit, credits gate — itu video-qa | Mengulang cek masa/wajah/glif/gaya still yang sudah divonis di sini — cukup verifikasi label kredit/AI terlihat di frame akhir dan putusan review ini terlampir |

**Serah terima:** review ini menyerahkan daftar putusan per shot/still
(LULUS/PERBAIKI/GAGAL + cacat yang diterima Skipper sebagai keputusan,
bukan kelulusan) ke video-qa sebelum render final. Cacat isi yang baru
ketahuan video-qa di hasil akhir dikembalikan ke sini sebagai temuan
kontinuitas (diperbaiki di data/aset + skill), bukan divonis ulang
sebagai cek baru di video-qa.


## Pencegahan dan cek generik — arsip

Aturan hulu generik (lineup figuran, seragam/usia jenjang, sizing,
aksesoris khas, register render, proporsi tokoh–lingkungan) diarsipkan
ke `references/arsip/cek-figuran-generik.md` — tidak terpakai untuk
Atlas (tokoh bernama belakang/jauh/siluet, figuran anonim boleh
berwajah). Yang tetap berlaku di sini: kegagalan baru yang tertangkap
review harus melahirkan kunci di hulu (story-and-shots), bukan sekadar
item cek baru; teks terbaca di dalam still = GAGAL (tanpa glif,
story-and-shots §Generate still/artwork).

## Cek map-timeline (World When — peta v4 + layout v6.5, ep1; ep2+ Rel Fullscreen)

Periksa frame hasil rakitan episode map-timeline terhadap peta v4 dan layout v6.5 yang terkunci (map-timeline §0 L12/L13, §4). Tiap butir yang gagal = GAGAL, bukan catatan.

- **Aturan peta (satu rumah, jangan disalin di sini):** peta dasar tanpa
  border polity, warna event per pihak + label nama polity di peta,
  M1/M2 sembunyi default, keadaan/border wilayah menurut waktu
  (aktif penuh, lampau k = 0,45, masa depan tidak berwarna) — rumusan
  berlaku di `map-timeline` §0/§4 dan `map-creator/references/data-peta.md`.
  Di review ini cukup vonisnya: frame rencana yang melanggar salah satu
  aturan itu = GAGAL, sebut butir yang dilanggar.
- **Kewajaran peta vs fakta.** Warna event menutupi wilayah yang benar menurut lembar fakta (bukan wilayah tetangga); label kota/faksi di posisi yang benar; garis batas perkiraan wajib garis putus-putus + label — batas tegas tanpa sumber = GAGAL.
- **Bingkai dan rel (rencana, sebelum render; ep1).** Rel di KANAN (ep1 saja; ep2+ Rel Fullscreen, tanpa rel samping), event aktif sama dengan event panel/kartu yang direncanakan, event masa depan tidak tampil. Sinkron ter-render panel↔rel↔ticker dan offset visual↔suara di file akhir milik video-qa, bukan dicek dobel di sini.
- **Panel vs lokasi.** Garis dot menghubungkan panel ke lokasi event yang benar di peta; marker event tetap di lokasi sesudah panel memudar; panel yang menunjuk lokasi yang salah = GAGAL.
- **Keadaan wilayah menurut waktu.** Wilayah event aktif berwarna penuh; wilayah event lampau diencerkan (k = 0,45); wilayah event masa depan TIDAK berwarna (darat pucat biasa). Wilayah masa depan yang sudah berwarna = GAGAL (membocorkan masa depan).
- **Border menurut waktu.** Border tetangga lebih redup dari border polity aktif (×0,6) dan hilang saat event menjadi lampau; border event lampau yang masih tampil = GAGAL.
- **Label vs rel + legenda ter-render** milik video-qa (frame akhir); di sini cukup pastikan rencana label/legenda tidak dirancang menabrak rel dan tidak memuat simbol yang tidak digambar.
- **Rel tidak sepi.** Rel memuat 10–20 event **setelah terisi (±4 mnt)**; kurang dari itu = GAGAL. Rel mulai dari 1 baris dan terisi bertahap (event masa depan disembunyikan — diputuskan Opus 2026-12-08) — rel sepi di menit-menit awal BUKAN cacat.
- **Cek masa / anakronisme still (L7, aturan Skipper 2026-12-08).** Berlaku
  untuk semua still — panel, selingan fullscreen, peta perang; generate baru
  maupun pakai ulang. Buka still pada ukuran penuh, bandingkan tiap kategori
  profil zaman episode untuk tiap pihak yang tampil (pakaian sipil dan
  rohaniwan, zirah dan senjata, pasukan berkuda, armada/kapal,
  bangunan/kastil/kota, heraldik, benda sehari-hari) dengan periode/wilayah
  event menurut profil zaman dan lembar acuan visual still itu — bukan
  rentang tetap di skill ini, dan bukan tebakan pemeriksa. Termasuk
  anakronisme gaya: busana Orientalis abad ke-19 dari anchor Delacroix tetap
  GAGAL walaupun sapuannya benar (gaya ≠ isi). Still generate yang memuat
  benda anakronistik = GAGAL dibuat ulang, bukan catatan, dan tidak bisa
  diselamatkan label; label tanggal hanya untuk lukisan/potret asli (L6).
  Batch still dicek semuanya, bukan sampel: contact sheet berlabel kode shot
  untuk vonis mata Skipper plus cek ukuran penuh per still; tiap still punya
  putusan tercatat sebelum batch serah terima. Aturan lengkapnya:
  `story-and-shots` subbagian "Cek masa / anti-anakronisme still",
  story-and-shots §Generate still/artwork profil zaman + checklist QC per still.
- **Baris kredit panel.** Lukisan asli memuat pelukis + tahun di baris kredit panel (mis. "Eugène Delacroix, 1840"), yang sekaligus menjadi label anakronisme (L6). Still generate memuat "AI generated". Baris kredit hilang = GAGAL.
- **Acuan.** `proyek-pilot/peta/tes-90-detik-v4.mp4` BUKAN peta v4 / layout v6.5 yang dikunci — jangan dipakai sebagai acuan.
- **Marker lampau dan posisi panel (DIPUTUSKAN #3/#7, disetujui Skipper 2026-12-09; diselaraskan dengan lapisan kolase L14):** aktif 22 px; lampau 14 px; titik 5 px sesudah **6** event atau ganti bab; cincin denyut sekali per event; kilasan 0,6 dtk DITOLAK. Pelanggaran = GAGAL. **Posisi panel:** panel still **posisi dinamis per shot** (ukuran panel mengikuti `story-and-shots` §"Aturan still episode 2+" (ep1 560×315 dinamis; ep2+ uji panel besar di 1080p, ukuran final menunggu vonis mata; di war boleh di bawah lantai 440 sampai lebar 320 skala ep1)), dan lokasi event dijaga tetap terlihat lewat kamera/pemilihan slot. Yang digerbang: **lokasi event tidak tertutup panel/lembar fakta selama panel tampil** = GAGAL bila tertutup; posisi tetap bukan gerbang.
- **Wajah dan glif still AI (K1=A; story-and-shots "Tanpa glif").** Wajah tokoh BERNAMA terlihat (termasuk profil sebagian/tiga perempat) = GAGAL. Glif apa pun di still (huruf, angka, tanda tangan, tulisan di buku/gulungan) = GAGAL. **K1-B — arah hadap per peran (ditempel 2026-12-11, rework still segmen 2; Skipper 2026-12-11 08:26):** satu still GAGAL bila ada kelompok anonim dominan yang membelakangi kamera tanpa alasan narasi (menghadap subjek/altar/takhta/tawanan, atau berjalan menjauh) — kecuali kelompok itu berkerudung/berhelm penuh atau jauh-tak-berwajah. Aturan dari-belakang HANYA untuk tokoh bernama; figuran anonim BOLEH menghadap kamera (map-timeline §5, K1-B; video-prompt-craft). Kasus nyata: 4 still segmen 2 v1 (s17/s23/s24/s28) gagal karena prompt menulis "all seen from behind" untuk figuran anonim; digenerate ulang sebagai v2.

## Cek still bersih + inset data sheet ep2+ (aturan uji, 24 Des)

Redaksi penuh di `../map-timeline/ATURAN-AKTIF.md`; semua butir di bawah
**aturan uji**, temuannya dicatat WARN untuk vonis mata, bukan GAGAL
otomatis. Cek kebenaran isi, masa, wajah, dan glif di atas tetap
berlaku penuh.

- Inset anchor hanya di data sheet [G24-INSET] (belum kunci): pin dan
  nama sesuai tempat beat itu, terbaca di lebar ponsel; isinya
  potongan wilayah, bukan dunia utuh [UP-INSET]. Still fullscreen bersih tanpa inset; still penanda
  tempat wajib didahului zoom-in lokasi (catatan Skipper 2026-12-24
  12:05, [UP-URUT], [UP-STILL]). Status [UP-…]:
  ATURAN UJI PROLOG, belum kunci final sampai klip bersuara divonis mata/telinga Skipper.
- Isi still cocok dengan kata kejadiannya: siapa yang bertindak di VO
  harus terbaca bertindak di gambar (kasus: pelabuhan untuk kalimat
  tentang raja berperang, ditolak di v5).
- Label api = nama yang diucapkan VO [UP-API].
- V1 (2 dtk, aturan uji) hanya untuk still; jangan dipakai menilai
  peta, pohon keluarga, atau data sheet [G24-V].
- V2: still orang biasa punya tempat, benda, tindakan khas blok; detail
  tanpa sumber tetap [BELUM VERIFIED] [G24-V].
- S1: still rel memuat masalah blok [G24-S1].
- S2: kedua shot pasangan janji ada dan berubah keadaan [G24-S2].

## Gerbang QC contact sheet gabungan (Skipper 2026-12-24 22:52)

QC per still/aset tidak cukup: contact sheet gabungan yang ditunjukkan
ke Skipper wajib lolos gerbang sheet ini sendiri sebelum disebut
lulus QC. Satu butir gagal = sheet GAGAL (bukan catatan), walaupun
tiap still di dalamnya lulus cek ukuran penuh. Kasus lahirnya gerbang:
sheet still v2.7 (74 panel @320 px, 4 slot kosong) dan sheet Blok 21
v2.7 (placeholder basi, region tanpa wash) lolos QC per aset.

1. **Panel kosong = GAGAL.** Slot grid kosong, panel placeholder
   ("STILL BELUM ADA" dan sejenisnya), atau panel tanpa gambar pada
   sheet yang diklaim selesai/lulus = GAGAL. Placeholder hanya boleh
   pada sheet yang dinyatakan belum selesai, dan sheet itu tidak boleh
   disebut lulus QC. Jumlah panel terisi wajib cocok dengan manifest/
   daftar kode; selisih tanpa penjelasan tertulis = GAGAL.
2. **Label tidak cocok isi = GAGAL.** Kode/judul/caption tiap panel
   dicocokkan dengan isi gambarnya dan dengan manifest aset terkini:
   label menunjuk still/peta/data sheet yang lain, isi tertukar antar
   panel, atau caption menyatakan aset belum ada padahal asetnya sudah
   ada (sheet basi) = GAGAL. Panel peta berlabel still (atau sebaliknya)
   termasuk butir ini.
3. **Still terlalu kecil untuk dinilai = GAGAL.** Panel still pada sheet
   yang ditunjukkan wajib cukup besar untuk menilai anakronisme, glif,
   dan wajah tanpa membuka file satu-satu: lebar panel < 480 px pada
   sheet selebar 1920 px (lebih dari 4 kolom) = GAGAL untuk vonis QC;
   pecah jadi beberapa sheet (maks 4 kolom) atau tampilkan versi
   ponsel yang panelnya terbaca. Ambang 480 px adalah ambang
   operasional gerbang ini, bukan vonis angka Skipper. Cek ukuran
   penuh per still tetap wajib dan tidak menggantikan butir ini.
4. **Base region tanpa wash wilayah = GAGAL.** Panel berlabel region
   (termasuk inset region di data sheet) wajib memperlihatkan wash
   wilayah yang terbaca beda dari parchment/terrain polos sesuai gaya
   terkunci (wash dosis +1, gradasi tepi; bukan HARD H3). Base terrain
   polos tanpa pewarnaan wilayah yang terbaca seperti world map
   kosong = GAGAL, walaupun labelnya menulis region.

Hasil gerbang dicatat per sheet (nama file, jumlah panel, lebar panel,
butir yang gagal) di laporan QC; sheet gagal tidak ditunjukkan sebagai
bukti lulus.

## Gerbang integrasi draf — propagasi perbaikan v2.9 (2026-12-25)

Status jujur: butir di bawah **terbukti dari cacat nyata draf v2.9 +
review Opus 2026-12-25, aturan uji menunggu vonis mata/telinga
Skipper** — bukan kunci Skipper baru, kecuali yang ditandai terkunci.
Ambang piksel adalah ambang operasional gerbang, bukan angka Skipper.
Satu butir gagal = integrasi/render final menolak (mode draf hanya
dengan kegagalan tercatat eksplisit, bukan lulus diam-diam).

5. **Peta fullscreen tepi frame; margin krem/putih kotak = FAIL.**
   Dicek pada **frame hasil assembly**, bukan hanya panel sumber
   (panel sumber fullscreen pun berkotak bila assembly menerapkan
   cabang panel+pad — kasus Lane G, hanya mata Skipper menangkapnya).
   Gerbang piksel strip tepi 24 px: fraksi nyaris warna pad krem
   (`0xF2E1B8`) + putih polos **>0,45 = FAIL**; putih polos saja
   **>0,10 = FAIL** (sudut putih di luar border sobekan, P1-8 Opus).
   Berlaku semua level peta. Catatan jujur 2026-12-25: implementasi
   Lane I baru menolak putih >0,10 dan memberi **peringatan** krem+
   putih >0,45 — menaikkan peringatan itu jadi penolakan adalah utang
   kode integrasi, bukan alasan melemahkan gerbang ini.
6. **Fallback = 0 sebelum render.** Hitung tier frame-fallback di
   peta-unit/manifest gabungan; >0 = render menolak (kasus 32 fallback
   Blok 1–5 lolos ke draf v2.9, Lane B).
7. **Duplikat isi antar-unit beda konteks = FAIL.** Cek hash/isi gambar
   antar-unit, bukan hanya path (kasus B12-06 = sheet B11-02 lolos
   karena path beda). Duplikat sah hanya gema prolog yang dinyatakan
   tertulis di manifest.
8. **`potong_kata` wajib untuk unit bergambar >1.** Unit dengan
   `panel_semua`/daftar gambar >1 wajib `potong_kata` terisi untuk
   tiap gambar kedua dst., atau alasan tertulis satu gambar (kasus 15
   gambar kedua tidak pernah tampil, Lane B). Jumlah gambar =
   jumlah `potong_kata` + 1; kata pemicu wajib ada di teks unit.
9. **Teks unit manifest == naskah persis.** Gerbang membandingkan teks
   tiap unit dengan baris naskah versi aktif kata-per-kata (JN tanpa
   prefix penanda jeda), bukan hanya kode unit (P0-1 Opus: kode sama,
   teks prolog lama). Kode bergeser sesudah revisi prolog/naskah =
   panel kedua, Rel, sampel pace, manifest, onset musik, subtitle
   ikut dipetakan ulang sebelum assembly.
10. **Manifest gabungan satu per unit = satu-satunya sumber
    integrasi.** Tiap unit: daftar gambar final berurutan +
    `potong_kata` + jenis/tampilan/pemilik keputusan **per gambar** +
    teks persis naskah. Cabang fullscreen/panel ditentukan per
    gambar, bukan per kode unit/tier (P0-2/P0-3 Opus). Konflik antar
    lane/paket tersisa terhitung wajib 0; unit berstatus menunggu
    (visual belum ada) ditolak render dengan pesan jelas, tidak
    dikarang.
11. **Pop-up hanya di shot peta, bukan di atas still bersih.**
    Still fullscreen bersih tanpa pop-up/inset (still bersih aturan
    uji 2026-12-24; pop-up tokoh penting terkunci Skipper 2026-12-23
    untuk shot peta). Kasus 13 pop-up di atas still fullscreen
    dihapus Lane I (P1-4 Opus). Pop-up wajib dipetakan ulang ke
    kalimat naskah aktif — kode lama bukan bukti cocok; cocokkan
    adegan still dengan teks VO versi aktif, gugur/dobel dicatat
    (kasus 74 kandidat → 63 terpasang, 11 gugur, Lane E).
12. **Cek tabrakan pop-up.** Panel pop-up tidak menutup label, legend,
    label kontak, pin/panah/pasukan/shield/kontak; tabrakan =
    PERBAIKI posisi/ukuran dari base bersih sebelum integrasi
    (kasus 6 unit Lane I; B17-10 menutup legend micro-nya sendiri).
13. **Contact sheet transisi Rel masuk gerbang sheet gabungan:**
    2 panel per transisi (fase rel + still-fullscreen), panel
    ≥480 px, tanpa slot kosong; butir 4 region-wash dinyatakan tidak
    berlaku untuk panel transisi Rel.

## Putusan dan pencatatan

- Beri setiap gambar satu putusan: LULUS, PERBAIKI (sebutkan variabel tunggal yang diubah), atau GAGAL (generate ulang dengan kunci prompt yang diperketat).

**Pengecualian map-timeline G4 (QC v1, map-timeline §3.11):** PERBAIKI dan GAGAL hanya ditulis ke catatan revisi — tidak ada generate ulang atau render ulang sampai Skipper meninjau v1 di G5. Generate ulang hanya sah di review aset pra-rakit (map-timeline §3.8).

- Kenali cacat LENGKET: kelas cacat yang muncul lagi pada generate ulang berapa pun kunci prompt-nya diperketat (kasus terbukti: glyph hidung kecil pada wajah di scene dengan shading kaya — muncul di sudut profil, 3/4, dan near-frontal). Untuk cacat lengket, jangan mengulang lemparan yang sama dan jangan mengandalkan patch piksel buta (dua dari tiga percobaan patch gagal, satu sempat memudarkan mata tokoh): DESAIN ULANG shot-nya untuk menghilangkan permukaan gagal (wajah profil/3/4 menjadi tampak belakang atau frontal datar), sejalan doktrin referensi yang menghindari shot rawan. Patch elips berbulu hanya terbukti untuk tanda interior kecil dengan koordinat yang diukur dari crop zoom gambar yang sama, dan wajib diverifikasi di zoom sebelum dipakai.

- Catat hasil review di kolom Status scene plan, di samping hasil audit piksel, supaya kedua gerbang terlihat sekaligus.

- Laporkan cacat yang masih ada kepada pengguna bersama hasilnya, termasuk teks karangan generator yang dibiarkan; jangan sembunyikan cacat yang sudah diketahui.

- **Map-timeline: catatan ≠ lulus.** Cacat yang tercatat = GAGAL sampai diperbaiki, atau Skipper menerimanya secara eksplisit di G5 dan penerimaan itu dicatat sebagai **keputusan Skipper**, bukan sebagai kelulusan QC (map-timeline §3.11). Jangan tulis cacat lalu beri LULUS.

## Anti-PPT mekanis + tells cacat nyata Atlas (integrasi empat repo, 2026-12-24)

Sumber: peruntukan empat repo animasi style 2026-12-24 langkah 3
(bang-motion anti-PPT struktural, Fluke-Motion purpose test +
anti-pattern + specimen, genjutsu tells berkatalog + design-audit
satu script + the room). Yang diambil prinsip, bukan kode repo luar.
**Status: ATURAN UJI untuk ambang baru** (60% through-line, zoom
1,08, teks ponsel 30 px, >2 level teks — ambang operasional audit,
bukan angka Skipper); butir yang sudah terkunci (garnisun diam dan tidak melakukan kontak,
inset hanya data sheet, gerbang sheet di atas) tetap GAGAL penuh.
Tesis/konsep/kelas tujuan yang diaudit di sini didefinisikan di
`story-and-shots` §"Tesis gerak, konsep blok, dan kelas tujuan
efek"; token/katalog tells efek tetap milik
`animasi-code-peta`/`selera_gerak.py`. Seksi ini milik QC sebelum
render final (batas video-qa di atas tidak berubah): yang diperiksa
adalah data beat + contact sheet/frame sampel, bukan file hasil
rakit.

### Satu audit script, laporan panel:beat (genjutsu: design-audit)

- Cek mekanis shot plan + sheet **dijalankan satu script**, bukan
  grep tangan tersebar:
  `engines/atlas-chronicle-1204/engine-block/tools/audit_shotplan_qc.py
  <plan.json>` (tes: `test_audit_shotplan_qc.py`). Masukan JSON
  plan/data beat + panel sheet; `--json` untuk laporan mesin,
  `--ketat` menjadikan WARN ikut menggagalkan.
- Tiap temuan beralamat persis **`panel:beat`** (panel `-` bila
  temuan beat/blok, beat `-` bila temuan panel murni) dan berformat
  **bukti + pertanyaan tesis**:

  ```
  ERROR P02:B4-09 [sheet-basi-label] bukti: label panel 'peta' tetapi isi 'still' (...) | tanya tesis: Panel ini bukti untuk klaim yang mana?
  WARN -:B4-10 [konsep-sama-berurutan] bukti: konsep 'sebelum-sesudah' sama dengan blok sebelumnya (B4) | tanya tesis: Apa yang berubah di mata penonton bila struktur blok ini sama dengan sebelumnya?
  ```

- **Bukti** = yang terukur (angka, field, hash, warna), bukan rasa.
  **Pertanyaan tesis** = pertanyaan balik ke `tesis_gerak` blok
  (genjutsu tells): temuan tidak selesai dijawab "sudah diperbaiki",
  melainkan dengan jawaban atas pertanyaannya atau perbaikan yang
  membuat pertanyaannya gugur. Kritik gerak wajib angka, bukan rasa
  (Fluke mode critique).
- Satu ERROR = sheet/plan GAGAL ditunjukkan sebagai lulus QC (sejalan
  gerbang sheet di atas); WARN dicatat untuk vonis mata Skipper,
  bukan disembunyikan dan bukan dinaikkan jadi gerbang diam-diam.
- Audit script adalah bukti regresi mekanis, **bukan bukti rasa**:
  lolos audit tidak menggantikan vonis mata/telinga Skipper pada
  sheet/klip bersuara, dan cacat yang tertangkap mata tetapi lolos
  audit wajib melahirkan entri tells/cek baru di sini (kunci di hulu,
  story-and-shots), bukan sekadar catatan.

### Anti-PPT mekanis (bang-motion, diterjemahkan ke data beat)

Larangan struktural yang bisa dicek mesin; tiap butir = kode audit:

| Kode audit | Bukti mekanis | Level |
|---|---|---|
| `section-fade-tanpa-alasan` | transisi `fade`/`fade-through` tanpa alasan tertulis | WARN |
| `through-line-hilang` / `through-line-tipis` | blok tanpa subjek persisten / subjek tampil <60% durasi blok | ERROR / WARN |
| `teks-lebih-dua-level` | >2 level teks dalam satu beat/panel | WARN |
| `ken-burns-saja` | zoom <1,08 sebagai satu-satunya gerak beat | WARN |
| `transisi-template` | semua transisi satu blok berjenis sama (≥4) | WARN |
| `peta-sama-dua-beat` | peta sama dua beat berurutan tanpa efek/aksi | WARN |
| `latar-diam-tanpa-alasan` | beat peta tanpa efek/aksi dan tanpa alasan diam tertulis; perubahan wash tanpa kata pemicu = `efek-tanpa-kata` | WARN / ERROR |
| `highlight-tanpa-klaim` | highlight teks tanpa klaim VO yang ditegaskannya | WARN |
| `teks-ponsel-kecil` | teks <30 px pada stage 1080 (tak terbaca di ponsel) | WARN |
| `panel-terlalu-kecil` | panel sheet <480 px (miniatur; gerbang sheet butir 3 di atas) | ERROR |
| `dekorasi-tanpa-alasan` | efek kelas dekorasi tanpa alasan tertulis (purpose test Fluke) | ERROR |
| `konsep-sama-berurutan` / `fingerprint-sama-berurutan` | struktur blok sama dengan blok sebelumnya | WARN |
| `spektakel-berurutan` | dua blok spektakel berurutan satu babak (anggaran gerak bocor) | WARN |

Ken Burns pada still panel mengikuti aturan still yang sudah ada
(zoom pelan terencana story-and-shots §Generate still/artwork);
`ken-burns-saja` menilai beat peta/data yang satu-satunya geraknya
rayapan kamera — bukan melarang gerak still yang direncanakan.

### Tells cacat nyata Atlas (genjutsu: katalog tells)

Katalog di bawah lahir dari cacat yang **sudah tertangkap mata
Skipper/gerbang**, bukan daftar generik AI-slop. Tiap entri: bukti
terukur + pertanyaan balik ke tesis. Katalog tells efek di
`selera_gerak.py` (label-tempelan, easing-linear, dua-efek-besar,
efek-tanpa-kata, inset-di-atas-still, wash-lingkaran,
pin-berdenyut-terus, durasi-karangan) tetap berlaku di dispatcher;
entri di sini adalah lapis QC plan/sheet-nya, termasuk yang tidak
bisa dilihat dispatcher.

| Tell | Bukti terukur (kasus nyata) | Pertanyaan ke tesis | Vonis |
|---|---|---|---|
| `titik-hitam` | blok pasukan/titik pihak warna nyaris hitam (semua kanal <40; kasus biru Abbasid lama terbaca hitam, diganti biru terbaca 45,105,185 + gate anti nyaris hitam) | Pihak apa yang dibaca penonton dari titik hitam ini? | GAGAL |
| `garnisun-diam-digambar` | blok pasukan digambar padahal **diam dan tidak melakukan kontak** (syarat gabungan persis aturan terkunci 2026-12-24; diam tapi kontak = sah, bergerak tanpa kontak = sah) | Aksi apa yang dilakukan blok ini di beat ini? | GAGAL |
| `label-tempelan` | label tanpa objek/data penggerak yang ditempelinya; label klaim efek tanpa data penggerak di baliknya | Label ini menempel pada apa, dan apa yang menggerakkannya? | WARN, GAGAL bila label mengklaim kejadian yang tidak digambar |
| `wash-lingkaran` | wash/banjir model radius lingkaran (`model: lingkaran`), bukan poligon wilayah/tanggul jebol tak beraturan (banjir B4-09 yang divonis "oke bagus" adalah wash tak beraturan) | Batas nyata apa yang dilanggar lingkaran ini? | GAGAL |
| `inset-di-atas-still` | inset anchor di atas still fullscreen; inset hanya di data sheet, still penanda tempat didahului zoom lokasi (aturan uji 2026-12-24) | Kenapa still ini butuh inset, bukan zoom lokasi sebelumnya? | GAGAL (aturan uji: dicatat, vonis mata) |
| `panel-kosong` | slot grid kosong/placeholder pada sheet yang diklaim selesai; jumlah panel ≠ manifest (gerbang sheet butir 1; kasus sheet still v2.7) | Panel ini menjanjikan bukti apa yang belum ada? | GAGAL sheet |
| `sheet-basi-*` | label ≠ isi (`sheet-basi-label`), caption "belum ada" padahal aset ada (`sheet-basi-aset`), hash panel ≠ hash manifest (`sheet-basi-hash`); kasus sheet Blok 21 v2.7 placeholder basi | Sheet ini digenerate dari manifest yang mana, dan versi aset mana yang sedang divonis? | GAGAL sheet |
| `region-tanpa-wash` | panel berlabel region tanpa wash wilayah terbaca (gerbang sheet butir 4) | Wilayah mana yang sedang dibahas panel ini? | GAGAL sheet |
| `margin-krem-putih` | frame assembly peta berfraksi strip tepi 24 px krem+putih >0,45 atau putih >0,10 (gerbang integrasi butir 5; kasus peta berkotak draf v2.9) | Kenapa peta ini tidak sampai tepi frame? | GAGAL |
| `popup-di-atas-still` | pop-up panel di atas still fullscreen bersih, bukan shot peta (kasus 13 unit P1-4 Opus) | Shot ini peta atau still — pop-up ini menempel pada apa? | GAGAL |
| `popup-menutup-legend` | panel pop-up menutup legend/label kontak/label peta (kasus B17-10, 6 unit Lane I) | Informasi apa yang ditutup pop-up ini? | PERBAIKI posisi |
| `vignette-berulang` | satu gambar vignette dipakai >3 slot data sheet (kasus pengulangan 14/13/7 Lane E) | Kenapa gambar yang sama menjanjikan peristiwa yang beda? | WARN; >7 slot = GAGAL sheet |
| `duplikat-isi` | hash/isi gambar sama antar-unit beda konteks tanpa pernyataan gema (kasus B12-06 = B11-02) | Unit mana yang sebenarnya ditunjukkan gambar ini? | GAGAL |

- Temuan tells dicatat dengan format bukti + pertanyaan tesis di
  atas, di laporan QC per sheet/blok (nama file, alamat panel:beat,
  kode tell). Cacat tercatat ≠ lulus (aturan di §Putusan): tell
  GAGAL diperbaiki di data/aset + skill, atau diterima Skipper
  eksplisit sebagai keputusan, bukan kelulusan QC.
- Tell baru hanya masuk katalog dari cacat nyata yang tertangkap
  (mata Skipper, gerbang, audit), dengan kasusnya disebut; jangan
  mengimpor daftar tells repo luar mentah-mentah.

### Specimen efek untuk vonis (Fluke showcase + genjutsu the room)

- Efek baru / varian efek **divonis dari specimen**, bukan dari
  deskripsi: satu halaman sheet frame diam, tiap efek (tiap
  kandidat varian) satu baris panel **fraksi 0 / 0,5 / 1
  berdampingan** pada fraksi yang sama, berlabel jenis efek +
  `kelas_tujuan` + kata pemicu, catatan terpin per panel, kolom
  vonis kosong untuk Skipper (pilih/tolak + alasan).
- Spesifikasi specimen dikeluarkan audit script:
  `audit_shotplan_qc.py --spesimen belah-wilayah,pin-spring` atau
  fungsi `spesimen_efek([{jenis, kelas_tujuan, kata_pemicu,
  kandidat: [...]}])` — kandidat >1 = varian berdampingan (the
  room), kandidat paling generik dicoret dulu di shot plan
  (story-and-shots §"Coret kandidat generik") sebelum specimen
  dibuat. Padanan engine yang sudah ada: `rencana_varian` di
  `selera_gerak.py`.
- Specimen adalah frame diam untuk vonis sebelum efek masuk blok;
  ia **bukan render video** dan tidak menggantikan klip bersuara
  untuk vonis rasa/timing. Efek tanpa vonis specimen tidak masuk
  blok besar; efek yang ditolak di specimen dicatat alasannya,
  bukan dicoba diam-diam di blok lain.
- Detik kunci specimen/sheet diambil dari kata pemicu beat (padanan
  bang-motion `snap.mjs`): panel specimen menyebut kata pemicu dan
  fraksinya, supaya yang divonis adalah keadaan di kata itu, bukan
  frame acak.
