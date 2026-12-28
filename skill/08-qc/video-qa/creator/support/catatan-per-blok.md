# Catatan per blok — kartu pendek lingkup U/P/L

Preventif tidak terlalu spesifik (vonis Skipper 2026-12-28
15:17 WIB persis: "Oke terapkan"). Satu kartu pendek per
blok; kolom lingkup adalah pencegah overfit. Default **L**
(lokal blok); naik **P** (profil seri) sesudah angka sama
lolos di 2 blok setipe beda isi; naik **U** (universal)
sesudah bertahan di 2 blok beda isi untuk aturan
keterbacaan (pendapat Kowalski), kebenaran
geometri/integritas boleh langsung U. Nama, koordinat, dan
daftar wajib tampil tinggal di `data_blok` beat — jangan
disalin jadi templat blok lain, jangan ditambah ke engine.

## Templat

```
blok / tipe / profil+versi:
acuan: sha klip + frame diam + kata vonis Skipper persis
diwarisi: universal (U) + profil seri (P)
lokal (L): nama, koordinat, daftar wajib (data_blok, bukan kode)
cacat: gejala -> penyebab -> yang harus benar -> lingkup U/P/L -> bukti
tidak diukur / warisan:
vonis terbuka:
```

## Kartu terisi — prolog Baghdad episode 2

```
blok / tipe / profil+versi: prolog Baghdad (P-R/P-02/P-03) /
  peta zoom kontinu / profil belum dibangun (angka di
  model_30s.py, calon profil seri)
acuan: sha256 18b48f32e45ddee4610bf5346fe9c1a34693f4cec610da8933f7f617c89ae7cd
  + vonis Skipper persis "Kunci ini. Perbaiki reponya juga
  jika ada" (2026-12-28 15:13 WIB)
diwarisi: U satu kamera pin/jalan/label, nama-pin satu
  kesatuan, tanpa artefak/blur upscale, wajib tampil =
  tergambar, satu subtitle satu kartu, aset UJI tidak ikut
  terkunci; P palet v4, tint 0,20 maks 5 dtk, font,
  pin 58/30/28/22, subtitle 28px, highlighter chip tahun,
  zoom 3,0 dtk + ramp label, urutan Rel tipe prolog
lokal (L): data_blok beat P-02/P-03 shot-manifest prolog v3
  (subjek Baghdad, kota regional/lokal, label wilayah
  wajib + koordinat Anatolia/Caspian Sea/MONGOL EMPIRE,
  sungai Tigris/Euphrates/Karun, chip 10 Feb 1258,
  prioritas label)
cacat: registri-cacat.md baris a-oo, kolom Lingkup
tidak diukur / warisan: tepi lunak 8,83-8,96 dtk tercatat;
  aset panel DEM/mask/road/collage UJI/TEST belum terkunci;
  audio fixture sine
vonis terbuka: Aleppo/Jerusalem sekunder tanpa
  highlighter; unduh 608 tile z5; konflik wash opsi C vs
  motif D, DEM Mercator vs Robinson, bingkai subtitle —
  tidak diputuskan diam-diam
```
