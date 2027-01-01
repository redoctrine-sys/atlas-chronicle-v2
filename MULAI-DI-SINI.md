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
| 3. Aset, `skill/03-raw-asset` | daftar yang diminta shot plan | cari atau buat; catat di MANIFEST, lihat "Catat setiap pekerjaan" | `<kategori>/result/` | tiap aset punya entri; TEST/UJI tidak naik jadi terkunci tanpa vonis Skipper |
| 4. Shot plan, `skill/04-shot-plan` | naskah, vo-manifest, MANIFEST | satu kalimat jadi satu beat, pilih tampilannya dari tabel "Narasi ke tampilan" di `shot-rules.md` | `result/shot-manifest/….json` | `shotplan_check.py --stage render` tanpa baris FAIL |
| 5. Render, `skill/05-video-creator` | shot plan, rekaman | `render_blok.py --cek`, lalu tanpa `--cek` | uji: lembar kontak `<kerja>/lembar`; final atau `--video`: `<kerja>/seg/<KODE>.mp4` + deklarasi | semua beat jadi; tidak ada baris "tertolak di final" |
| 6. Suara dan rakit, `06-audio`, `07-assembly` | segmen (`--video` atau final), rekaman, `audio.json` | susun manifest, cek, rakit; subtitle dibakar di sini | satu MP4 per blok | `manifest_check.py` keluar 0 |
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
| kata naskah, tabel narasi tiap blok, penguncian gaya dan aset, biaya, menghapus berkas, mengubah aturan terkunci | Skipper |
| push ke main | Claude boleh langsung bila paketnya lolos tes [izin Skipper 2026-12-29 17:02 WIB "Langsung push", atas pertanyaan "paket yang lolos tes langsung kupush, atau kutanya dulu tiap kali?"], kecuali ada berkas dihapus atau aturan terkunci berubah: itu tanya dulu. Agent lain tidak tercakup izin ini dan selalu tanya dulu |

### Blok baru, episode mana pun

Urutan yang dipakai di blok 5 dan blok 4 Baghdad. Untuk episode lain,
isi `CHECKLIST-EPISODE-BARU.md` lebih dulu.

1. **Tabel narasi, sebelum menggambar apa pun.** Tiap kalimat satu
   baris: tampil sebagai apa, yang terlihat, berapa detik, alasannya.
   Pilih dari tabel "Narasi ke tampilan" di `shot-rules.md`. Suaranya
   belum ada: detik = 0,301 x kata + 1,273 x kalimat + 0,181 x koma
   (dari 13 rekaman blok 5; paling meleset 1,1 detik per baris).
2. **Skipper mengoreksi lalu mengunci tabelnya.** Catat di shot plan
   sebagai `kunci_narasi` (manifest-contract 04). Sesudah itu isinya
   hanya berubah dengan vonis baru.
3. **Minta gambar dan suara** dari daftar yang ditulis tabel itu,
   dengan format di "Meminta pekerjaan ke agent lain".
4. **Catat hasilnya**, lihat "Catat setiap pekerjaan".
5. **Hitung ulang detik dari rekaman**, lengkapi shot plan, cek,
   render, tonton sendiri, baru perlihatkan.

Contoh yang lolos pemeriksa, untuk ditiru bentuknya, bukan isinya:

| Langkah | Contoh |
|---|---|
| Naskah terkunci | `skill/01-script/script-forge/result/20261229-baghdad-script-forge-script-v2.11.0.md` |
| Suara satu blok | `skill/02-voice-over/vo-production/result/20261229-baghdad-vo-production-vo-manifest-blok05-v1.2.0.json` |
| Aset dan catatannya | entri `mask/20261229-…` di `skill/03-raw-asset/environment/result/MANIFEST.json` |
| Shot plan sesudah ada suara, tabel terkunci | `skill/04-shot-plan/story-and-shots/result/shot-manifest/20261229-baghdad-story-and-shots-shot-manifest-blok05-v1.6.0.json` |
| Shot plan sebelum ada suara dan gambar | `…-shot-manifest-blok04-v1.0.0.json` di folder yang sama |
| Klip blok 5 (UJI, di luar repo) | 13 segmen, 122,6 detik, -16,1 LUFS, diam paling lama 2,7 detik |

Naskah terbaru v3.0.0 belum punya shot plan di repo; plannya dibuat
`buat_blok.py`.

## Catat setiap pekerjaan

[Skipper 2026-12-29 16:11 WIB "Jadi walaupun muse yang mengerjakan.
Harusnya tetap bisa di record"; 16:20 WIB "Selalu record dan update repo
sehingga nanti agent lain seperti muse bisa recreafe video dengan
kualitas yang sama untuk episode lainnya juga"] Berlaku untuk siapa pun:
Claude, Muse, agent lain, atau orang. Ukurannya: orang yang tidak ikut
bekerja bisa mengulangnya dari catatan itu saja.

| Yang dikerjakan | Dicatat di | Yang memeriksa |
|---|---|---|
| Gambar, peta, mask, lambang, font | entri `catatan_kerja` di `03-raw-asset/<kategori>/result/MANIFEST.json` | `asset_manifest.py --cek-catatan` |
| Gambar jadi yang menunggu vonis (berkasnya belum masuk repo) | `celah_aset.calon[]` di shot plan | sama |
| Rekaman suara | `catatan_kerja` di vo-manifest; nama berkas dan sha256 per baris | sama |
| Musik dan efek suara | `06-audio/bgm-sfx-creator/creator/assets/asset-catalog.json` | sama, ditambah `ledger_check.py` untuk lisensi |
| Naskah, shot plan, aturan, kode | `CHANGELOG.md` + `VERSION` skill itu: Who, What, Why, Tests, dengan kata asli Skipper | tes skill itu |
| Render | otomatis: `<kerja>/catatan-render.json`; isi `--oleh`. Kirim bersama videonya | sha256 tiap segmen |
| Pekerjaan luar yang belum selesai | tabel di `MANIFEST-DATA-LUAR.md` "Sedang dikerjakan di luar repo" | dibaca orang |

Isi `catatan_kerja`: siapa, tanggal, diminta (kata aslinya), alat dan
versinya, cara (perintah atau prompt utuh), versi_repo (commit), dan
diperiksa (siapa, bagaimana). Rinciannya di
`skill/03-raw-asset/asset-manifest-contract.md` "Catatan kerja". Satu
perintah menghitung sha256 dan menulis entrinya:

```text
python3 skill/03-raw-asset/asset_manifest.py --daftar <berkas hasil> \
    --manifest skill/03-raw-asset/<kategori>/result/MANIFEST.json \
    --siapa "<nama>" --diminta "<kata asli permintaannya>" \
    --alat "<alat dan versinya>" --cara-berkas <prompt.txt> \
    --diperiksa "<siapa, bagaimana, hasilnya>" \
    --source "<asal>" --licence "AI generated (project)" \
    --status "UJI: menunggu vonis Skipper" --gambar-ai
python3 skill/03-raw-asset/asset_manifest.py --cek-catatan
```

Yang tidak diketahui ditulis `tidak diketahui: <sebabnya>`, jangan
dikosongkan dan jangan dikarang. Aset baru tanpa catatan: `--cek-catatan`
keluar 1, adapter menahannya di mode uji dan menolaknya di final.

### Meminta pekerjaan ke agent lain

Tulis permintaannya lengkap dulu; prompt yang ditulis di permintaan
langsung menjadi isi `cara`. Satu gambar:

- nama berkas keluaran, ukuran px, baris tabel dan kalimatnya;
- gambar acuan beserta sha256;
- prompt utuh dalam satu kotak yang bisa disalin: blok gaya wajib
  still-rules ST-04, tempat dan tahun, isi adegan, area subtitle tenang
  (15% terbawah, 60% tengah), larangan;
- yang tidak boleh ada, termasuk benda yang salah zaman;
- tulisan "AI generated" dipasang dengan kode, letak dan ukurannya.

Mengganti gambar yang sudah ada: urutan langkah, daftar periksa hasilnya,
dan contoh permintaan yang benar-benar dikirim ada di
`skill/03-raw-asset/asset-manifest-contract.md` "Meminta atau mengganti
aset lewat agent lain".

Suara: daftar `kode` + `teks_tts` persis, suara, bahasa, speed, satu
berkas per baris bernama `<KODE>.mp3`. Rekam satu blok dulu, perdengarkan
ke Skipper, baru sisanya dengan setelan yang sama.

Data peta mentah, bila mesin ini tidak bisa mengunduh: minta datanya,
bukan peta jadinya, supaya petanya dibuat dengan skrip repo ini. Kirim
daftar tile (z/x/y) per wilayah; tile yang sama antarwilayah ditulis
sekali. Minta kembali satu tar per wilayah, paling besar 90 MB, beserta
sumber, atribusi, jam unduh, perintah dan skrip pengunduhnya, dan sha256
tiap tar.

Hasil dititipkan di repo privat `atlas-titipan` (tanpa Git LFS, paling
besar 100 MB per berkas): Muse di `dari-muse/`, Claude di `dari-claude/`
pada cabangnya sendiri. Bahan uji dan gambar yang belum divonis tidak
masuk repo ini. Penyimpanan bersama bisa menambah metadata sehingga
sha256 berubah; pindahkan berkas dalam tar, lalu cek sha256 sesudah
dibuka.

Minta dikembalikan bersama berkasnya, per berkas: sha256 berkas akhir,
prompt atau teks yang benar-benar dikirim, alat dan versinya, seed bila
ada, percobaan ke berapa, letak tulisan AI, yang diperiksa dan
hasilnya. Tanpa itu pekerjaannya belum selesai. Contoh yang rugi: prompt
sembilan gambar blok 5 dan perintah 15 efek suara tidak pernah disimpan,
jadi berkasnya tidak bisa dibuat ulang persis walau lognya sudah dicari.

### Mengirim paket ke main

Siapa yang boleh: tabel "Yang diputuskan agent dan yang tidak".

1. Satu pekerjaan, satu paket. Pekerjaan yang jalan bersamaan tidak
   menyunting berkas yang sama, dan hanya satu sesi yang mendorong ke
   main; yang lain menyerahkan patch atau bundel kepadanya.
2. Pasang di atas main terbaru. CHANGELOG dan VERSION yang bentrok
   digabung: nomor baru di atas nomor main, kedua isinya tetap ada.
3. **Paket membawa catatan alurnya**: siapa meminta dengan kata aslinya,
   langkahnya, perintah atau teks yang dikirim, cara memeriksa, status
   (UJI atau terkunci), dan yang belum selesai [Skipper 2026-12-29 17:17
   WIB "jangan lupa setiap flowmu dicatat dan dipush ya"]. Alur yang
   berguna untuk episode lain masuk petunjuk skillnya; sisanya cukup di
   CHANGELOG. Tidak ada catatannya = kembalikan ke pembuatnya.
4. Jalankan semua tes sebelum dan sesudah. Bandingkan nama tes yang
   gagal, bukan jumlahnya; yang tadinya lulus tidak boleh gagal.
5. `git diff --name-status origin/main` tidak boleh memuat baris `D`.
   Bila ada, sebut berkasnya ke Skipper dan tunggu jawabannya.
6. Dorong tanpa force, lalu cocokkan commit di GitHub dengan
   `git ls-remote`. Berkas LFS baru pernah ditolak jaringan sesi cloud
   (2026-12-29); paket seperti itu dikirim dari PC.
7. Laporkan nomor commit, berkas yang berubah, dan tes yang masih gagal.
   Yang salah sesudah masuk main dibetulkan dengan commit baru.

## Merender satu blok sampai satu episode penuh

Berlaku untuk blok mana pun dan episode mana pun. Nama blok, durasi,
wilayah, dan gambar selalu dibaca dari naskah, vo-manifest, shot plan,
dan MANIFEST; jangan menulis pengecualian per blok di kode. Render
episode penuh hanya atas perintah Skipper.

**0. Mesin.** Python 3.9 ke atas dengan `numpy` dan `Pillow`, `ffmpeg`
dan `ffprobe`, Git LFS, ruang kosong 5 GB. OpenCV hanya untuk membuat
panel peta baru. scipy tidak wajib: bila tidak ada, `ndimage_np.py`
menggantikannya. `ffmpeg` harus dengan libass
(`skill/00-tools/TOOLS.md`). Semua pustaka (termasuk shapely, scipy,
OpenCV, pytest) dipasang dari `requirements.txt`. Aset diambil lewat LFS:

```text
pip install -r requirements.txt
git lfs install
git lfs pull
```

**1. Bahan di luar repo.** Rekaman suara tidak pernah masuk git. Taruh
semua rekaman di satu folder (`<rekaman>`); yang masuk repo hanya
vo-manifest di `02-voice-over/vo-production/result/`, berisi nama
berkas, durasi, dan sha256 tiap rekaman. Folder kerja (`<kerja>`) juga
di luar repo. Musik dan efek suara mengikuti `06-audio`.

Buat vo-manifest dari rekaman (opsi lain: `02-voice-over/vo-production/SKILL.md`):

```text
python3 skill/02-voice-over/vo-production/creator/scripts/vo_manifest.py \
    --naskah <naskah.md> --vo-dir <rekaman> --bahasa en --speed <speed> \
    --napas-dtk <detik> \
    --keluar skill/02-voice-over/vo-production/result/<nama>-vo-manifest-<…>.json
```

`--napas-dtk` episode 2: `1.8` untuk semua `[NAPAS]`.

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
    --naskah <naskah.md> --vo-dir <rekaman> --kerja <kerja> --blok <N> \
    --oleh "<siapa>"
```

Mode uji menghasilkan lembar kontak di `<kerja>/lembar` (keputusan
2026-12-31). Tambahkan `--video` (atau `--mode final`) untuk
`<kerja>/seg/<KODE>.mp4` dan `<KODE>.deklarasi.json`, dan satu
catatan baru di `<kerja>/catatan-render.json`. Bila
terhenti, jalankan perintah yang sama: beat yang sudah jadi dan tidak
berubah dilewati. Catatan gagal per beat ada di `<kerja>/seg/<KODE>.log`.
Bawaannya mode uji. `--mode final` hanya sesudah tidak ada lagi baris
HELD; mode itu menolak aset UJI, gambar AI tanpa tulisan "AI generated",
dan aset bertanda `akan_diganti`.

**Satu blok dari rencana visual.** `04-shot-plan/story-and-shots/`
`creator/scripts/buat_blok.py <blok> --kerja <kerja> --titipan <repo
atlas-titipan>` menyusun plan (dan `audio.json`) sesuai
`story-and-shots/model-blok.md`; cek plan dengan
`review-qc/scripts/cek_model_blok.py PLAN.json`. Lembar kontak dibuat
sesudahnya (`<plan>` = isi `<kerja>/kerja-blok/B<NN>/plan.path`):

```text
python3 skill/05-video-creator/motion/creator/scripts/render_blok.py \
    --naskah <naskah.md> --vo-dir <kerja>/kerja-blok/B<NN>/rekaman \
    --kerja <kerja> --plan <plan> --blok <N>
```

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

Musik mengikuti emosi adegan: tulis peta suara blok (`peta-suara/1`)
dari tabel narasi terkunci, lalu isi `audio.peta_suara` dan
`audio.katalog`. Perintah campur, periksa, dan kredit ada di
`skill/06-audio/bgm-sfx-creator/SKILL.md` "Commands"; bisa juga
mengganti suara klip yang gambarnya sudah jadi tanpa merender ulang.
Contoh yang diterima Skipper (2026-12-29 17:13 WIB, "ini udah oke"):
`skill/06-audio/bgm-sfx-creator/result/20261229-baghdad-bgm-sfx-creator-peta-suara-blok05-v2.0.0-uji.json`,
satu lagu dalam dua potongan, tanpa efek. Versi sebelumnya, sembilan
potongan dari lima lagu, ditolak: "kurang halus transisinya".
Lagu baru dipilih Skipper, dan agen melaporkan ukuran, bukan rasa.

**5. QC.** 07 mengukur berkas jadi, 08 membaca laporannya.

```text
python3 skill/08-qc/video-qa/review-qc/scripts/video_qc.py \
    --file <kerja>/rakit/<nama>_UJI.mp4 --expect 1920x1080 --expect-fps 24 \
    --expect-codec h264 --expect-duration-s <detik = output.durasi_s di asm.json> \
    --subtitle <kerja>/rakit/subs.srt --whitelist <kerja>/whitelist.json \
    --assembly-report <kerja>/rakit/assembly-qc-report.txt
```

`assemble_ep2.py` sudah menjalankan assembly_qc; laporannya
`<kerja>/rakit/assembly-qc-report.txt`. Nama berkas: FINAL `<nama>.mp4`;
klip sebagian `_UJI`; episode penuh ANIMATIC `_ANIMATIC`; FINAL blok
`_BLOK` (satu blok lengkap, langkah di
`skill/09-block-result/blok-final/README.md`; untuk FINAL blok beri
`susun_manifest.py --kind FINAL --blok`, `asm.json` tidak diubah tangan).
Berkas gate FINAL yang dibuat sendiri: `states.json`, `rects-*.json`,
`frame-manifest.json`, `effects.json` dan `sync.json` (butuh render
baru; `sync.json` juga butuh `kata_ts` `ts_sumber: asr`; kartu kutipan
butuh `kutipan.verified` di plan). `shots.json` tidak dibuat: nyatakan
flag pasukan di plan, jalankan `adapter_04_05.py`, lalu
`--gate-input constraint_check=shots.json`. Room tone
(`audio.room_tone`) opsional [Skipper 2027-01-01]. Bentuk
`whitelist.json` ada di
`skill/08-qc/video-qa/creator/support/evidence-pack.md`.

Arti kode keluar: `render_blok.py` 0 lengkap, 1 ada yang kurang atau
gagal, 2 mesin atau perintah belum benar. Gate dan QC: 0 lulus, 1 gagal,
2 tertahan atau tidak bisa jalan, 3 ada yang tidak terukur. Selain 0
bukan lulus; laporkan apa adanya.
`assemble_ep2.py`: 0 FINAL, 3 ANIMATIC/UJI jadi (qc PASS), 1 gagal,
2 ditahan (episode penuh atau FINAL tanpa
`--skipper-order {tanggal,kutipan,episode}`) atau tidak bisa jalan.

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
saja masuk ke shot plannya. Skill dianggap siap bila dua blok berbeda
berturut-turut tidak memerlukan koreksi umum baru [cara kerja disetujui
Skipper 2026-12-29 11:32 WIB].

Membuktikan hasilnya bisa diulang [UJI]: render lagi dari repo, lalu
bandingkan gambar tiap segmen dengan yang disetujui; keluaran yang sama
berarti sama di setiap frame. Terakhir dicoba: 12 dari 13 segmen blok 5
sama, satu beda karena aturannya berubah sesudah klip dibuat.

```text
ffmpeg -v error -i <segmen.mp4> -map 0:v -f md5 -
```

Yang belum ada di repo dan harus disediakan pemilik produksi: layanan
suara Helio (di Muse: `tts speak`, `avocado_v2:MAI_03`, bahasa en, speed
88) beserta daftar cara baca nama, panel peta wilayah di luar Timur
Tengah (`MANIFEST-DATA-LUAR.md`), dan data jalan selain Baghdad.


**Alat tambahan dari render uji blok 6 (2026-12-30):**

- Kartu subtitle belum ada: tambahkan `--pecah-kartu` pada perintah
  `--waktu-subtitle` di atas (memakai pemecah yang sama dengan perakit;
  beat `vo_potongan` tetap diisi tangan). Kartu terakhir tiap baris
  otomatis sampai ujung rekaman. Kartu lebih dari 7 detik tetap ditolak
  perakit: pecah di koma.
- Panel peta baru: daftarkan PNG dan `-sungai-alpha.png` dengan
  `skill/03-raw-asset/asset_manifest.py --daftar <png> ... --jenis-base polos`.
  Di Windows jalankan `render_panel_dem.py` seperti biasa (meta UTF-8).
  Wilayah yang tile-nya belum ada butuh `--izinkan-unduh`.
- Kota yang harus terbaca di bingkai lebar: `tampil_sejak_span` pada
  label dan pin kota itu.
- Negara tanpa lambang: `banner_nama: {"tanpa_lambang": true, "lebar_px": 270}`.
- Label `geografi`/`laut`/`pegunungan` dari plan TIDAK digambar di beat
  ber-`label_alam` (nama alam diambil dari data).

### Pratinjau sebelum render

`render_blok.py ... --blok N --pratinjau` menggambar frame kecil tiap beat peta ke `<kerja>/pratinjau/` dalam hitungan menit atau kurang. Lihat PNG-nya, perbaiki plan, baru render penuh. Aturan: `skill/05-video-creator/motion/creator/constraint-rules.md`.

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
| Peta suara: musik di bawah narasi, saat jeda, jarak terkecil, LU | [13.0, 10.0, 10.0] | `[campur_suara.MUSIK_BAWAH_VO, campur_suara.MUSIK_CELAH, campur_suara.MUSIK_MIN_LU]` | LOCKED |
| Peta suara: gerak volume dihaluskan, fade masuk, fade keluar, detik | [3.0, 2.0, 3.0] | `[campur_suara.HALUS_S, campur_suara.MASUK_S, campur_suara.KELUAR_S]` | TEST |
| Keras suara akhir, LUFS | -16.0 | `model_30s.ASSEMBLY_TARGET_LUFS` | LOCKED |
| Meleset paling banyak dari angka itu, LU | 0.5 | `assemble_ep2.LOUDNESS_TOLERANSI` | LOCKED |
| Puncak suara sebelum dikodekan, dBTP | -1.5 | `model_30s.ASSEMBLY_TP_PRE_ENCODE` | LOCKED |
| Bingkai war/micro: gambar base dibesarkan paling banyak, kali | 1.35 | `plan_ke_beat.BINGKAI_MAKS` | TEST |
| Blok mengepung: gerak masuk paling cepat, cincin tertutup sebelum potong, detik | [1.0, 0.8] | `[troop_pakai.MASUK_MIN, troop_pakai.KEPUNG_TAHAN]` | TEST |
| Gerak peta: panah tumbuh, panah memudar, jeda antar kedatangan, jarak ke kata, keadaan akhir terlihat, detik | [0.6, 0.5, 0.4, 1.0, 0.5] | `[gerak_pakai.PANAH_TUMBUH, gerak_pakai.PANAH_PUDAR, gerak_pakai.JEDA_DATANG, gerak_pakai.KATA_DEKAT, gerak_pakai.AKHIR_TAHAN]` | TEST |
| Blok pasukan war/micro di luar prolog: kali ukuran, kali besar titik | [1.33, 1.15] | `[troop_pakai.BESAR_PASUKAN, troop_pakai.PEKAT]` | LOCKED |
| Pasukan berjalan: puncak kecepatan px layar per detik, lama berbelok detik | [260.0, 1.0] | `[gerak_pakai.LAJU_MAKS, gerak_pakai.BELOK]` | LOCKED |
| Mesin kepung: muncul, lama lemparan paling cepat, detik; lemparan per adegan; tinggi mesin px | [0.35, 1.0, 2, [80, 150]] | `[mesin_pakai.PUDAR, mesin_pakai.BATU_MIN, mesin_pakai.BATU_MAKS, list(mesin_pakai.TINGGI)]` | LOCKED |
| Bentrok: jauh dorongan px, lama dorong, lama barisan pecah, detik | [18.0, 1.0, 0.9] | `[gerak_pakai.DORONG_PX, gerak_pakai.DORONG_MIN, gerak_pakai.PECAH_MIN]` | TEST |
| Kota jatuh: gerbang tertandai, warna menyebar, terlihat penuh, detik | [0.5, 1.2, 0.8] | `[gerak_pakai.KOTA_GERBANG, gerak_pakai.KOTA_SEBAR_MIN, gerak_pakai.KOTA_TAHAN]` | TEST |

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
| Trebuchet ditolak | "tanpa `sumber`", "bukan pengepungan", "tidak menyebut mesin pelontar" | cari kutipan sumber untuk pengepungan yang sama dan tulis di `sumber`; tidak ada: hapus mesinnya |
| Gerak pasukan ditolak | "keluar layar", "menutupi nama", "melintasi sungai besar", "terlalu cepat", "jauh dari kata", "tanpa sumber" | pesannya menyebut pasukan, detik, dan perbaikannya; ubah `langkah` di plan, jangan longgarkan angkanya |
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

- Gambar blok 5: empat still disetujui dilihat, lima gambar kartu dan
  still penutup menunggu vonis; catatannya di `celah_aset.calon`. Gambar
  kartu tokoh: Doquz Khatun dan al-Tusi sudah ada sebagai UJI,
  menunggu persetujuan Skipper. Tokoh lain belum punya. Tiap tokoh perlu
  gambar mendatar dan tegak; caranya di data-sheets-rules §9.
- Bingkai scroll: gambar pihak ketiga, lisensinya belum terbukti, akan
  diganti. Final menolaknya.
- Panel peta, mask, layer jalan, dan kolase: UJI. Prolog versi 2: UJI.
- Peta di luar Timur Tengah: panel blok 6 (Eropa, Mediterania, Acre) ada
  sebagai UJI. Data jalan selain Baghdad: belum ada.
- Rekaman suara: tidak disimpan di repo. Rekaman terbaru di
  `atlas-titipan`: `dari-muse/vo-v3.0.0/` dan `vo-v3.0.1/` (ralat menang);
  `dari-muse/vo-v2.11/` untuk naskah v2.11 (belum divonis seluruhnya). Nada
  suara blok 5 disetujui untuk seluruh episode [Skipper
  2026-12-29 16:10 WIB "Udah pas"], speed 88 menurut perekamnya. Lama
  napas (R-51): jeda 1,8 detik di 1:29 klip blok 5 LOCKED [Skipper
  2026-12-29 18:02 WIB "sudah"].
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

Contoh alat dan rencana dari episode 2:
`reference/alat-contoh-episode-02/`.

## Mesin lama

Sebagian skrip lama (peta dunia 1258, prolog, rel fullscreen) meminta mesin
yang tidak ada di repo ini. Letaknya (jawaban Skipper 2027-01-01):

- Repo `redoctrine-sys/atlas-chronicle` (repo sebelumnya; dicek pada komit
  `6268ab1`): `engines/atlas-chronicle-1204/`, `engines/atlas-chronicle-1258/`,
  `engines/rel-fullscreen-engine/`.
- Mesin lokal Muse: ruang kerja lama, termasuk
  `~/workspace/engine-lanjut-20261218/`.

Skrip di repo ini mencari `engines/atlas-chronicle-1204/` di bawah
`skill/03-raw-asset/`: salin folder itu ke sana di salinan kerja, jangan
dikomit. Belum pernah diuji dari salinan baru.

## Episode baru: profil episode

`buat_blok.py` membaca data episode dari satu berkas profil
(`--profil`, lihat `skill/04-shot-plan/story-and-shots/result/episode/README.md`).
Episode baru: salin profil Baghdad, ganti nilainya, hapus `khusus`.

## Bahan episode: ambil di mana [user 2026-12-31]

**Episode 2 (Baghdad):** ambil di repo privat
`redoctrine-sys/atlas-titipan`. **Aksesnya harus diberikan pemilik**
(akun GitHub diundang ke repo itu). Tanpa akses, episode 2 tidak bisa
diulang: minta dulu, jangan mengganti bahannya.

| Folder di titipan | Cabang | Isi |
|---|---|---|
| `dari-muse/vo-v3.0.0/`, `vo-v3.0.1/` | `main` | rekaman VO (ralat di v3.0.1 menang) |
| `dari-muse/gambar-v3*/`, `gambar-v2.11/`, `kartu-tanpa-halo/` | `main` | still dan kartu |
| `dari-muse/peta-mentah/`, `peta-micro/`, `bgm-sfx/` | `main` | Cliopatria, sungai, tile, denah micro, musik dan efek |
| `dari-claude/serah-terima-sonnet/MALAM-20261230/RENCANA-VISUAL.json` | `claude/serah-terima-sonnet` | rencana visual per blok; **tidak ada di `main`** |

Clone, lalu **tinggal di cabang `claude/serah-terima-sonnet`**:
`buat_blok.py` membaca rencana visual dari berkas di folder kerja git,
sedangkan VO dan gambar diambilnya sendiri dari `origin/main`. Riwayatnya
besar (sekitar 3,5 GB).

```text
git clone https://github.com/redoctrine-sys/atlas-titipan <titipan>
git -C <titipan> checkout claude/serah-terima-sonnet
```

Jangan buat ulang bahan yang sudah ada di sana: suara dan wajah bisa
berubah.

### Menyiapkan folder kerja episode 2

`<kerja>` di luar repo. Jalankan di Git Bash atau shell POSIX dari akar
repo ini (jangan PowerShell: `>` di sana merusak berkas biner).

```text
K=<kerja>
T=<titipan>
mkdir -p "$K/clio" "$K/peta/dari-muse/peta-mentah" "$K/muse-v2" "$K/audio"
cp skill/01-script/script-forge/result/20261230-baghdad-script-forge-script-v3.0.0.md "$K/naskah-v3.md"
git -C "$T" cat-file blob origin/main:dari-muse/peta-mentah/cliopatria.geojson.zip > "$K/clio/cliopatria.geojson.zip"
python -m zipfile -e "$K/clio/cliopatria.geojson.zip" "$K/clio"
git -C "$T" cat-file blob origin/main:dari-muse/peta-mentah/ne_10m_rivers_lake_centerlines.zip > "$K/peta/dari-muse/peta-mentah/ne_10m_rivers_lake_centerlines.zip"
git -C "$T" cat-file blob origin/main:dari-muse/peta-micro/micro-20-baghdad-v2-UJI.png > "$K/muse-v2/micro-20-baghdad-v2-UJI.png"
python -X utf8 skill/06-audio/bgm-sfx-creator/creator/scripts/unduh_audio.py --keluar "$K" --titipan "$T"
ffmpeg -f lavfi -i anullsrc=r=48000:cl=stereo -t 60 "$K/audio/senyap.wav"
sha256sum "$K/clio/cliopatria.geojson.zip" "$K/peta/dari-muse/peta-mentah/ne_10m_rivers_lake_centerlines.zip"
```

Dua sha256 terakhir harus berawalan `20d8e38b` dan `ded71b01`
(`MANIFEST-DATA-LUAR.md`). `unduh_audio.py` mengisi `<kerja>/audio/masuk/`
dan keluar 1 bila ada berkas yang tidak didapat; efek suara hanya ada di
titipan. `tiles/`, `vo/`, `gambar/`, `kerja-blok/` dibuat alat.

### Urutan membuat ulang satu blok episode 2

```text
python -X utf8 skill/04-shot-plan/story-and-shots/creator/scripts/buat_blok.py <N> --kerja "$K" --titipan "$T" --unduh
PLAN=$(cat "$K/kerja-blok/B<NN>/plan.path")
python -X utf8 skill/05-video-creator/motion/creator/scripts/render_blok.py --naskah "$K/naskah-v3.md" --vo-dir "$K/kerja-blok/B<NN>/rekaman" --kerja "$K" --plan "$PLAN" --blok <N> --cek
python -X utf8 skill/04-shot-plan/story-and-shots/review-qc/scripts/cek_model_blok.py "$PLAN"
```

Sesudah bersih: perintah `render_blok.py` yang sama tanpa `--cek` (lembar
kontak), periksa, lalu `--video` hanya atas perintah Skipper. Untuk rakit
(langkah 4 "Merender"), `<vo>` = `<kerja>/kerja-blok/B<NN>/vo-manifest.json`,
`<rekaman>` = `<kerja>/kerja-blok/B<NN>/rekaman`, `<audio.json>` =
`<kerja>/kerja-blok/B<NN>/audio.json`. Blok yang ada: 1–6, 8, 10–25
(7 dan 9 memang tidak ada di naskah).

`--unduh` mengambil tile DEM dari AWS. Tanpa bertanya hanya untuk daftar
di `environment/creator/support/daftar-peta-ep2.md`; di luar itu minta
izin user.

Dua jalur: `buat_blok.py` dipakai bila ada rencana visual (naskah v3.0.0;
baru terbukti untuk episode 2 di satu PC). Langkah 1–7 dengan shot plan
ditulis tangan tetap berlaku untuk selain itu.

**Cadangan hasil kerja (2027-01-01):** `redoctrine-sys/atlas-titipan`, cabang
`claude/cadangan-20270101`, folder `dari-claude/cadangan-20270101/` (isi dan
susunannya di `README.md` folder itu). Berisi draf dan bahan UJI episode 2 yang
belum masuk repo ini: mask, shot manifest, VO manifest, peta suara. Belum
divonis; jangan dipakai sebagai hasil jadi. PNG panel peta ikut (752 berkas, 1,8 GB).

**Episode lain:** bahan episode 2 hanya **contoh** susunan dan mutu,
jangan dipakai sebagai isi. Buat rekaman, gambar, dan rencana visual
sendiri. Data episode dibaca dari profil
`skill/04-shot-plan/story-and-shots/result/episode/` (`--profil` atau
`ATLAS_PROFIL`); `--titipan` boleh lewat `ATLAS_TITIPAN`. Yang masih di
kode: tata posisi adegan perang blok 4 (khusus episode 2) dan daftar nama
negara umum, yang bisa ditambah lewat data.

## Episode baru
Ikuti `CHECKLIST-EPISODE-BARU.md` + `MANIFEST-DATA-LUAR.md`.

Urutannya: naskah dikunci -> tabel narasi dikunci -> minta suara dan
gambar -> data episode (pihak, kota, mask, Rel Timeline:
`skill/03-raw-asset/rel-timeline/creator/support/data-episode/README.md`)
-> profil episode -> rencana visual
(`skill/04-shot-plan/story-and-shots/creator/support/rencana-visual.md`)
-> `buat_blok.py` per blok -> cek, render, rakit, QC. Baca "Menunggu
owner" lebih dulu: beberapa bahan belum bisa dibuat tanpa jawaban pemilik.

## Menunggu owner

Hanya pemilik yang tahu. Jangan ditebak dan jangan diganti diam-diam.

| MENUNGGU OWNER | Yang diketahui dari repo | Pertanyaan |
|---|---|---|
| Akses titipan | repo privat | Siapa yang diundang, dan cara memintanya? |
| Pembuat gambar | Model, ukuran, cara memberi acuan | diisi Muse (Skipper 2027-01-01: Muse punya akses repo penuh dan alat ini); Muse menuliskan jawabannya di sini saat pertama dipakai |
| Gambar acuan gaya | Berkas, sha256, lisensi | diisi Muse (Skipper 2027-01-01: Muse punya akses repo penuh dan alat ini); Muse menuliskan jawabannya di sini saat pertama dipakai |
| Suara Helio | Rekaman VO | diisi Muse (Skipper 2027-01-01: Muse punya akses repo penuh dan alat ini); Muse menuliskan jawabannya di sini saat pertama dipakai |
| Leksikon cara baca nama | `lexicon-<seri>.tsv` | diisi Muse (Skipper 2027-01-01: Muse punya akses repo penuh dan alat ini); Muse menuliskan jawabannya di sini saat pertama dipakai |
| Font judul | Alat dan prompt font | diisi Muse (Skipper 2027-01-01: Muse punya akses repo penuh dan alat ini); Muse menuliskan jawabannya di sini saat pertama dipakai |
| Base war/micro | Alat, prompt, ukuran, kalibrasi | diisi Muse (Skipper 2027-01-01: Muse punya akses repo penuh dan alat ini); Muse menuliskan jawabannya di sini saat pertama dipakai |
| Vonis Skipper | gambar, suara, lagu, naskah diputus Skipper | Tunjukkan langsung di sesi dengan Skipper (langkah 8), catat tanggal dan kata persisnya; blok terkunci dikirim dengan `kunci_blok.py` |
| Tabel narasi sebelum ada plan | contoh `percepatan/blok-4/TABEL-NARASI-BLOK-4.md` di titipan | Nama dan tempat berkas yang baku? |
| Prolog naskah v3.0.0 | `buat_blok.py` hanya blok bernomor; rencana visual tidak memuat prolog | Diproduksi dengan apa? |
| Kartu fakta Baghdad (`templates.md` §2) | kartu lama tidak pernah masuk repo; yang ada `20261230-baghdad-script-forge-fact-notes-v3.0.0.md` (dibuka ulang, sebagian besar sumber sekunder) | Boleh dan perlu dibuat ulang (Skipper 2027-01-01): satu kartu per baris VO dari sumber yang dibuka sendiri, sebelum naskah dikunci |
Data episode lama (Baghdad: collage, tahun, periode flag) tidak
boleh dipakai diam-diam untuk episode lain; pihak/mask yang belum
ada = penolakan menyebut data yang kurang, bukan tebakan lambang.

## Berhenti dan tanya Skipper bila
Daftar lengkap yang menunggu vonis: `CHECKLIST-EPISODE-BARU.md`
bagian "Menunggu vonis Skipper".

- mau mengunci still/ukuran/mask/banner UJI, mengubah kata
  terkunci, mengubah aturan terkunci, menghapus file/branch,
  mengeluarkan uang, atau push yang belum diizinkan (tabel "Yang
  diputuskan agent dan yang tidak");
- port vs pensiun `efek_beat.py`: keputusan tertunda, jangan diputus
  sendiri.
