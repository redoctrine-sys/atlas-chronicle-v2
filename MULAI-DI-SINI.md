# Mulai di sini — satu halaman (Opus 2026-12-28 rek.9)

Repo ini membuat episode Atlas Chronicle dari naskah sampai MP4.
Target realistis: video sah dan konsisten, bukan identik antar-LLM.
Pilihan gambar tetap butuh vonis mata Skipper.

## Urutan kerja

Kerjakan berurutan. Langkah berikutnya baru dimulai sesudah "Selesai
bila" terpenuhi. Perintah lengkapnya ada di bawah tabel.

| Langkah | Masukan | Yang dikerjakan | Keluaran | Selesai bila |
|---|---|---|---|---|
| 1. Naskah, `skill/01-script` | riset bersumber | tulis satu kalimat per baris berkode (B5-01) | `result/…script-v*.md` | Skipper mengunci katanya; kata terkunci tidak diubah |
| 2. Suara, `skill/02-voice-over` | naskah terkunci | rekam satu berkas per baris | rekaman di luar repo, `vo-manifest` di repo | gate G-VO lulus; lama rekaman jadi penggaris semua langkah berikut |
| 3. Aset, `skill/03-raw-asset` | daftar yang diminta shot plan | cari atau buat; catat sumber, lisensi, status di MANIFEST | `<kategori>/result/` | tiap aset punya entri; TEST/UJI tidak naik jadi terkunci tanpa vonis Skipper |
| 4. Shot plan, `skill/04-shot-plan` | naskah, vo-manifest, MANIFEST | satu kalimat jadi satu beat, pilih tampilannya dari tabel "Narasi ke tampilan" di `shot-rules.md` | `result/shot-manifest/….json` | `shotplan_check.py --stage render` tanpa baris FAIL |
| 5. Render, `skill/05-video-creator` | shot plan, rekaman | `render_blok.py --cek`, lalu tanpa `--cek` | `<kerja>/seg/<KODE>.mp4` + deklarasi | semua beat jadi; tidak ada baris "tertolak di final" |
| 6. Suara dan rakit, `06-audio`, `07-assembly` | segmen, rekaman, `audio.json` | susun manifest, cek, rakit; subtitle dibakar di sini | satu MP4 per blok | `manifest_check.py` keluar 0 |
| 7. QC, `skill/08-qc` | MP4 | ukur berkas, lalu tonton sendiri frame demi frame | laporan QC, checklist pra-tampil | QC keluar 0 dan daftar di "Tonton sendiri" beres |
| 8. Skipper | MP4 satu blok | perlihatkan | vonis | koreksi umum masuk aturan skill, koreksi blok masuk shot plan |

Gate shot plan:
`python3 skill/04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py --manifest <manifest.json> --stage sheet`
PASS gate BUKAN bukti gambar ada: efek[], popup, dan inset tidak
digambar renderer sah (tabel satu sumber
`skill/05-video-creator/motion/creator/scripts/kemampuan_renderer.py`,
WARN EFEK-/POPUP-/PERAN-TAK-TERGAMBAR).

### Yang diputuskan agent dan yang tidak

| Hal | Siapa yang menentukan |
|---|---|
| warna, huruf, ukuran, detik transisi, gerak still, letak nama alam, letak kotak tahun, pelat "AI generated" | renderer, dari "Angka tampilan". Agent tidak mengatur dan tidak menulis ulang di plan |
| tampilan tiap kalimat, kota yang tampil, kata pemicu, batas dua beat | agent, memakai aturan pilih di `shot-rules.md` |
| kata naskah, penguncian gaya dan aset, izin push, biaya | Skipper |

## Merender satu blok sampai satu episode penuh

Berlaku untuk blok mana pun dan episode mana pun. Nama blok, durasi,
wilayah, dan gambar selalu dibaca dari naskah, vo-manifest, shot plan,
dan MANIFEST; jangan menulis pengecualian per blok di kode. Render
episode penuh hanya atas perintah Skipper.

**0. Mesin.** Python 3.9 ke atas dengan `numpy` dan `Pillow`, `ffmpeg`
dan `ffprobe`, Git LFS, ruang kosong 5 GB. OpenCV dan scipy hanya untuk
membuat panel peta baru. Aset diambil lewat LFS:

```text
git lfs install
git lfs pull
```

**1. Bahan di luar repo.** Rekaman suara tidak pernah masuk git. Taruh
semua rekaman di satu folder (`<rekaman>`); yang masuk repo hanya
vo-manifest di `02-voice-over/vo-production/result/`, berisi nama
berkas, durasi, dan sha256 tiap rekaman. Folder kerja (`<kerja>`) juga
di luar repo. Musik dan efek suara mengikuti `06-audio`.

**2. Cek dulu, belum merender.**

```text
python3 skill/05-video-creator/motion/creator/scripts/render_blok.py \
    --naskah <naskah.md> --vo-dir <rekaman> --kerja <kerja> --cek
```

Tiap blok ditulis SIAP atau BELUM beserta barang yang kurang: rekaman,
shot plan, gambar, font, atau aset yang masih penunjuk LFS. Lengkapi
yang disebut, ulangi. Jangan mengganti barang yang kurang dengan barang
blok lain.

Gambar atau panel peta belum ada tetapi alurnya mau diuji: buat kotak
penanda, lalu tambahkan manifestnya di perintah langkah 2 dan 3.

```text
python3 skill/05-video-creator/motion/creator/scripts/buat_penanda_uji.py \
    --shot-plan <plan.json> \
    --asset-manifest skill/03-raw-asset/environment/result/MANIFEST.json \
    --out-dir <kerja>/penanda
```

`--plan <plan.json>` dan `--asset-manifest
<kerja>/penanda/penanda-manifest.json` dipakai di `render_blok.py`.
Penanda hanya untuk mode uji; final menolaknya. Mask wilayah tidak punya
penanda.

**Waktu subtitle.** Isi sesudah rekaman ada, jangan dibagi menurut
jumlah huruf. Perintah pertama mengukur jeda rekaman ke vo-manifest,
yang kedua menulis waktu kartu di shot plan. Sorot, wash, dan sungai
ikut waktu yang sama dengan sendirinya.

```text
python3 skill/02-voice-over/vo-production/creator/scripts/vo_manifest.py \
    --isi-kata-ts <vo-manifest.json> --vo-dir <rekaman>
python3 skill/04-shot-plan/story-and-shots/creator/scripts/isi_field_shotplan.py \
    <plan.json> --waktu-subtitle <vo-manifest.json> --tulis
```

Yang paling sering tertahan saat menulis plan blok baru:

- Kalimat jembatan (JN) lebih panjang dari pembuka: tambah durasi fase
  `still-layar-penuh`, jangan memotong suara.
- Beat sesudah pembuka berupa still: pakai empat fase tanpa peta dunia.
  Berupa peta: lima fase, `world_ref` diisi (rel-timeline-rules).
- Kota tidak dikenal: tambahkan dulu ke data fakta peta dengan sumbernya
  (environment-rules "Cek fakta peta dan label alam").
- "kota hilang di frame settle": kotanya terlalu rapat. Kurangi kota yang
  tidak disebut narasi atau tukar `sisi_label`.

**3. Render.** `--blok` boleh diulang; tanpa `--blok` berarti semuanya.

```text
python3 skill/05-video-creator/motion/creator/scripts/render_blok.py \
    --naskah <naskah.md> --vo-dir <rekaman> --kerja <kerja> --blok <N>
```

Hasilnya `<kerja>/seg/<KODE>.mp4` dan `<KODE>.deklarasi.json`. Bila
terhenti, jalankan perintah yang sama: beat yang sudah jadi dan tidak
berubah dilewati. Catatan gagal per beat ada di `<kerja>/seg/<KODE>.log`.
Bawaannya mode uji. `--mode final` hanya sesudah tidak ada lagi baris
HELD; mode itu menolak aset UJI, gambar AI tanpa tulisan "AI generated",
dan aset bertanda `akan_diganti`.

**4. Rakit.** `<vo>` = `<kerja>/vo-manifest.json` (dibuat langkah 2);
`--plan` diulang untuk tiap blok yang dirakit; bentuk `audio.json` ada di
`07-assembly/assembly-and-delivery/creator/support/manifest-and-ffmpeg.md`.

```text
python3 skill/07-assembly/assembly-and-delivery/creator/scripts/susun_manifest.py --naskah <naskah.md> \
    --vo-manifest <vo> --vo-dir <rekaman> --plan <plan.json> \
    --segmen-dir <kerja>/seg --audio <audio.json> \
    --nama <nama>.mp4 --out <kerja>/asm.json
python3 skill/07-assembly/assembly-and-delivery/review-qc/scripts/manifest_check.py --manifest <kerja>/asm.json \
    --script <naskah.md> --vo-manifest <vo>
python3 skill/07-assembly/assembly-and-delivery/creator/scripts/assemble_ep2.py --manifest <kerja>/asm.json \
    --script <naskah.md> --vo-manifest <vo> --out <kerja>/rakit
```

**5. QC.** 07 mengukur berkas jadi, 08 membaca laporannya.

```text
python3 skill/07-assembly/assembly-and-delivery/review-qc/scripts/assembly_qc.py --file <kerja>/rakit/<nama>.mp4 \
    --manifest <kerja>/asm.json --script <naskah.md> --detect \
    --srt <kerja>/rakit/subs.srt --report <kerja>/rakit/assembly-qc-report.txt
python3 skill/08-qc/video-qa/review-qc/scripts/video_qc.py \
    --file <kerja>/rakit/<nama>.mp4 --expect 1920x1080 --expect-fps 24 \
    --assembly-report <kerja>/rakit/assembly-qc-report.txt
```

Arti kode keluar: `render_blok.py` 0 lengkap, 1 ada yang kurang atau
gagal, 2 mesin atau perintah belum benar. Gate dan QC: 0 lulus, 1 gagal,
2 tertahan atau tidak bisa jalan, 3 ada yang tidak terukur. Selain 0
bukan lulus; laporkan apa adanya.

**6. Tonton sendiri** sebelum menunjukkan. Buka satu frame tiap detik
dan jawab semuanya; satu "tidak" berarti dibetulkan dulu.

- Tampilan tiap kalimat memang yang dibicarakan kalimat itu?
- Ada yang bergerak atau menyala di tiap rentang 5 detik?
- Yang disebut narasi menyala di katanya dan sempat terlihat?
- Ada kotak atau tulisan yang menutupi kota, judul, atau nama lain?
- Kota, penguasa, dan batas wilayah benar untuk tanggal itu, termasuk
  sebelum atau sesudah kota itu jatuh?
- Semua gambar AI bertulisan "AI generated", utuh, sejak muncul?
- Subtitle sama persis dengan yang diucapkan?

**7. Perlihatkan ke Skipper** satu blok dulu, sebelum blok berikutnya.
Koreksi yang berlaku umum masuk ke aturan skill; koreksi untuk blok itu
saja masuk ke shot plannya.

Yang belum ada di repo dan harus disediakan pemilik produksi: layanan
suara Helio beserta leksikonnya, panel peta wilayah di luar Timur
Tengah (`MANIFEST-DATA-LUAR.md`), dan data jalan selain Baghdad.

## Angka tampilan

Satu-satunya daftar angka yang menentukan rupa video. Renderer membaca
konstanta di kolom ketiga; mengubah angka berarti mengubah konstanta itu
dan baris ini bersamaan (`scripts/tests/test_angka_tampilan.py` menolak
bila keduanya beda). LOCKED = vonis Skipper; TEST = belum.

| Arti | Nilai | Konstanta | Status |
|---|---|---|---|
| Gambar per detik | 24 | `model_30s.FPS_KANONIK` | LOCKED |
| Zoom dari timeline ke kartu, detik | 3.2 | `model_30s.WAJIB["match_zoom_durasi_detik"]` | LOCKED |
| Pembuka blok: timeline diam, zoom ke kartu, kartu membuka, still ditahan, detik | {"rel-timeline": 1.3, "match-zoom-tile-blok": 3.2, "buka-still-landscape": 1.0, "still-layar-penuh": 2.0} | `rel_blok.FASE_DETIK` | TEST |
| Still, scroll, lembar data membesar sepanjang beat, persen | 4 | `model_30s.WAJIB["still_kenburns_persen"]` | LOCKED |
| Denah war/micro membesar sepanjang beat, kali | 1.04 | `render_frame_peta.ZOOM_PELAN_WAR` | TEST |
| Kartu tokoh: diam di awal, detik | 0.8 | `data_pakai.DIAM_AWAL` | TEST |
| Kartu tokoh: selesai turun, bagian dari beat | 0.9 | `data_pakai.TURUN_PORSI` | TEST |
| Layar tanpa gerak paling lama, detik | 5.0 | `model_30s.LAYAR_BEKU_MAKS_DETIK` | TEST |
| Jeda kamera berhenti sampai wash mulai, detik | 0.445 | `grammar_temporal_30s.HOLD_NONWASH` | LOCKED |
| Wash muncul, detik | 1.5 | `grammar_temporal_30s.REVEAL_DURASI` | LOCKED |
| Wash memudar, detik | 0.5 | `grammar_temporal_30s.FADE_HILANG` | LOCKED |
| Kartu subtitle terhadap suaranya, selisih paling besar, detik | 0.25 | `vo_manifest.SUBTITLE_SELISIH_MAKS` | TEST |
| Jeda rekaman yang dihitung sebagai batas kalimat, detik dan dB | [0.12, -38.0] | `[vo_manifest.JEDA_MIN_DTK, vo_manifest.JEDA_DBFS]` | TEST |
| Sorot tetap terlihat sebelum potong, detik | 0.7 | `plan_ke_beat.SOROT_TAHAN_MIN` | TEST |
| Sorot jalan dan sungai: cahaya, garis, lebar cahaya, lebar garis | {"jalan": [[255, 214, 92, 235], [150, 44, 28, 255], 22, 6], "sungai": [[226, 246, 248, 235], [38, 104, 132, 255], 24, 9]} | `grammar_temporal_30s.WARNA_SOROT` | TEST |
| Kotak tahun merah saat tahun berganti, detik | 0.6 | `grammar_temporal_30s.CHIP_POP` | LOCKED |
| Subtitle: huruf, tinggi kartu, jarak bawah, px | [28, 56, 51] | `[model_30s.SONNET_SUBTITLE_KARTU[k] for k in ("font_px", "height_px", "bottom_px")]` | LOCKED |
| Tinggi pin kota, px | {"subjek": 58, "penting": 30, "lokal": 28, "sekunder": 22, "subjek_world": 14} | `model_30s.SONNET_PIN_TINGGI` | LOCKED |
| Plakat kota: isi, garis | [[248, 235, 203, 242], [138, 106, 59, 255]] | `[model_30s.SOROT_KOTA[k] for k in ("fill", "outline")]` | LOCKED |
| Nama alam wajib tampil bila bentuknya mengisi bagian layar ini | 0.02 | `label_alam.LUAS_MIN` | TEST |
| Kontras nama alam ke peta, paling sedikit | 4.5 | `label_alam.KONTRAS_MIN` | TEST |
| Pelat "AI generated": huruf, jarak kanan, jarak bawah, px pada tinggi 1080 | [33, 12, 9] | `[still_pakai.PELAT_AI[k] for k in ("font_px", "kanan", "bawah")]` | TEST |
| Celah terlebar cincin pengepung, derajat | 75.0 | `troop_pakai.CELAH_KEPUNG_MAKS` | TEST |
| Scroll: judul, deskripsi, deskripsi paling kecil, px pada lebar 2048 | [50, 38, 32] | `[data_pakai.JUDUL_SCROLL_PX, data_pakai.DESKRIPSI_PX, data_pakai.DESKRIPSI_MIN_PX]` | TEST |
| Scroll: tepi gulungan, jarak gambar, batas bawah gambar, px pada 2048x1152 | [200, 40, 945] | `[scroll_peletakan1.GULUNGAN_X, scroll_peletakan1.JARAK_ISI, scroll_peletakan1.STILL_BAWAH]` | TEST |
| Scroll: kata per detik, judul dan deskripsi | 3.0 | `data_pakai.KATA_PER_DETIK` | TEST |
| Legend: mulai, lama, pudar, detik | [0.3, 4.0, 0.5] | `[legend_pakai.MULAI, legend_pakai.LAMA, legend_pakai.PUDAR]` | TEST |
| Musik dan suara ruang terhadap narasi, dB | [-18.0, -36.0] | `[assemble_ep2.MUSIK_DB, assemble_ep2.RUANG_DB]` | TEST |
| Keras suara akhir, LUFS | -16.0 | `model_30s.ASSEMBLY_TARGET_LUFS` | LOCKED |
| Meleset paling banyak dari angka itu, LU | 0.5 | `assemble_ep2.LOUDNESS_TOLERANSI` | LOCKED |
| Puncak suara sebelum dikodekan, dBTP | -1.5 | `model_30s.ASSEMBLY_TP_PRE_ENCODE` | LOCKED |
| Bingkai war/micro: gambar base dibesarkan paling banyak, kali | 1.35 | `plan_ke_beat.BINGKAI_MAKS` | TEST |
| Blok mengepung: gerak masuk paling cepat, cincin tertutup sebelum potong, detik | [1.0, 0.8] | `[troop_pakai.MASUK_MIN, troop_pakai.KEPUNG_TAHAN]` | TEST |

Warna peta, wash, dan huruf label: environment-rules §1L, §1M, §1H.
Kurva muncul-hilang label per jarak kamera: `model_30s.RAMP_FURNITURE_30S`.

## Kesalahan yang pernah terjadi

Daftar lengkap dan cara mengujinya:
`skill/08-qc/video-qa/creator/support/registri-cacat.md`. Yang paling
sering atau paling berat:

| Kesalahan | Cara mengenali | Cara membetulkan |
|---|---|---|
| Kota yang belum ada atau sudah jadi reruntuhan tampil di peta | "salah zaman" atau "belum dicek" di gate 04 | cari sumbernya, isi `zaman` di data fakta peta; tidak terbukti = jangan tampil |
| Wash memakai batas tahun yang sama untuk sebelum dan sesudah jatuh | "tulis tanggal_cerita" di gate 04 | isi `tanggal_cerita`; bila sudah jatuh, `mask_ref.gabung` |
| Nama sungai di garis sungai lain, jalan lewat laut | "bukan di garisnya", "melewati laut" | ambil dari data fakta peta, jangan mengetik koordinat |
| Subtitle atau sorot mendahului suara | "suaranya …" di gate 04 | `vo_manifest.py --isi-kata-ts`, lalu `isi_field_shotplan.py --waktu-subtitle`; jangan membagi waktu menurut jumlah huruf |
| Layar beku | "layar tidak berubah … detik" | perpanjang zoom, nyalakan yang disebut narasi, atau pecah beat |
| Sorot tidak sempat terlihat | "tidak sempat terlihat" di adapter | tambah lama beat |
| Gambar AI tampil tanpa "AI generated" di sebagian waktu (denah kota, kartu yang bergeser) | tonton seluruh lama gambar, bukan satu frame | pelatnya dipasang renderer dan diam di layar; pastikan asal gambarnya tercatat (`gambar_ai: true`) di MANIFEST |
| Pasukan mengepung sudah berdiri sejak awal | "tanpa posisi.dari_lonlat" di gate 04 | isi `posisi.dari_lonlat` dan `masuk`; arah menurut sumber |
| Subtitle menutupi pasukan atau nama di kartu | "menutupi … blok pasukan", "pelat nama tertutup" | geser blok, rapatkan `panel.bingkai_px`, atau ganti kartunya |
| Isi scroll menyentuh gulungan, atau bingkainya kosong | "menyentuh gulungan", "kartu.deskripsi scroll kosong" | letak diatur renderer; tulis `kartu.deskripsi` bersumber |
| Sambungan gambar terlihat di tepi peta war/micro | tonton keempat tepi | `panel.bingkai_px`; berkas terkuncinya tidak diubah |
| Wilayah jatuh, penggantinya tidak tampil | tidak ada warna sesudah kata "surrendered" | dua `mask_ref` di beat itu: yang lama dengan `kata_pemicu_hilang`, yang baru dengan `gabung` |
| Kotak menutupi tulisan lain | tonton frame pembuka dan frame berkartu | letaknya milik renderer; betulkan di renderer, bukan di plan |
| Warna wilayah bergeser dari peta | mask tanpa `proyeksi: mercator` | buat ulang dengan `buat_mask_panel.py --plan` |
| Gambar panel sudah ada, tetapi nama atau warnanya milik episode lain | "data episode" di gate | pakai data episode itu, jangan menyalin Baghdad |
| Render macet tanpa pesan | log kosong lebih dari 5 menit | hentikan, jalankan lagi; beat yang jadi dilewati |

## Yang belum ada atau belum dikunci

Jangan ditebak. Kalau butuh salah satunya, berhenti dan tanyakan.

- Gambar kartu tokoh: Doquz Khatun dan al-Tusi sudah ada sebagai UJI,
  menunggu persetujuan Skipper. Tokoh lain belum punya. Tiap tokoh perlu
  gambar mendatar dan tegak; caranya di data-sheets-rules §9.
- Bingkai scroll: gambar pihak ketiga, lisensinya belum terbukti, akan
  diganti. Final menolaknya.
- Lambang tujuh pihak masih UJI: Venice, Genoa, Norway, Lithuania,
  Golden Horde, Ilkhanate, Ayyubid.
- Panel peta, mask, layer jalan, dan kolase: UJI. Prolog versi 2: UJI.
- Peta di luar Timur Tengah dan data jalan selain Baghdad: belum ada.
- Rekaman suara: baru blok 5 yang memakai naskah v2.10. Prolog belum.
- Waktu tiap kata diukur dari jeda rekaman, bukan dari pengenal suara.
  Di dalam satu penggalan kalimat selisihnya bisa sampai 0,3 detik,
  berstatus `estimated`, dan ditolak di final sampai didengar Skipper.
- Pop-up, inset, dan sebagian `efek[]` belum digambar renderer.
- Tabel "Narasi ke tampilan" dan semua angka berstatus TEST.

## Mesin yang dipakai

Hanya jalur ini: `render_blok.py` memanggil `shotplan_check.py`,
`plan_ke_beat.py`, lalu `render_frame_peta.py`; perakitannya
`susun_manifest.py`, `manifest_check.py`, `assemble_ep2.py`. Skrip lain
yang masih ada di folder `creator/scripts/` tetapi tidak dipakai jalur
ini didaftar di `skill/00-tools/ENGINE-MAP.md`. Jangan memanggil atau
menirunya.

## Episode baru
Ikuti `CHECKLIST-EPISODE-BARU.md` + `MANIFEST-DATA-LUAR.md`.
Data episode lama (Baghdad: collage, tahun, periode flag) tidak
boleh dipakai diam-diam untuk episode lain; pihak/mask yang belum
ada = penolakan menyebut data yang kurang, bukan tebakan lambang.

## Berhenti dan tanya Skipper bila
Daftar lengkap yang menunggu vonis: `CHECKLIST-EPISODE-BARU.md`
bagian "Menunggu vonis Skipper".

- mau mengunci still/ukuran/mask/banner UJI, mengubah kata
  terkunci, push, menghapus file/branch, mengeluarkan uang;
- port vs pensiun `efek_beat.py`, v2.9 vs v1.1:
  keputusan tertunda, jangan diputus sendiri.
