# Mulai di sini — satu halaman (Opus 2026-12-28 rek.9)

Repo ini membuat episode Atlas Chronicle dari naskah sampai MP4.
Target realistis: video sah dan konsisten, bukan identik antar-LLM.
Pilihan gambar tetap butuh vonis mata Skipper.

## Urutan kerja
1. `01-script` naskah (kata terkunci tidak diubah tanpa izin).
2. `02-voice-over` VO per baris; timing VO = penggaris shot plan.
3. `03-raw-asset` aset terkunci per kategori (daftar 1-19 di
   `skill/03-raw-asset/README.md`); status TEST/UJI tidak naik
   jadi terkunci tanpa vonis Skipper.
4. `04-shot-plan` manifest per blok; gate:
   `python3 skill/04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py --manifest <manifest.json> --stage sheet`
   PASS gate BUKAN bukti gambar ada: efek[], popup, dan inset tidak
   digambar renderer sah (tabel satu sumber
   `skill/05-video-creator/motion/creator/scripts/kemampuan_renderer.py`,
   WARN EFEK-/POPUP-/PERAN-TAK-TERGAMBAR).
5. `05-video-creator` cek dan render per blok: panduan di bawah.
6. `06-audio`, `07-assembly` (subtitle dibakar di assembly),
   `08-qc` checklist pra-tampil + registri cacat.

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

**6. Perlihatkan ke Skipper** satu blok dulu, sebelum blok berikutnya.
Koreksi yang berlaku umum masuk ke aturan skill; koreksi untuk blok itu
saja masuk ke shot plannya.

Yang belum ada di repo dan harus disediakan pemilik produksi: layanan
suara Helio beserta leksikonnya, panel peta wilayah di luar Timur
Tengah (`MANIFEST-DATA-LUAR.md`), dan data jalan selain Baghdad.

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
