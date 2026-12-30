# 09. Block result

Tempat mengirim dan menyimpan **hasil render** Atlas Chronicle,
sesudah tahap produksi 01–08. Ini rak hasil, bukan tahap
produksi dan bukan skill: tidak memuat aturan. Aturan tetap di
skill pemiliknya; berkas di sini bukti hasil render, bukan rumah
aturan. [Skipper 2026-12-30: folder ini diganti nama dari
`block-result` menjadi `09-block-result` dan dibagi tiga folder
menurut status hasil.]

## Tiga folder menurut status

- `uji/` — klip UJI/test dan contact sheet-nya: hasil render
  yang belum dikunci, termasuk yang statusnya tidak jelas.
  Aturan masuk: `uji/README.md`.
- `blok-final/` — hasil render **blok yang sudah dikunci**
  Skipper. Aturan masuk: `blok-final/README.md`.
- `episode-final/` — hasil render **episode final yang sudah
  dikunci** Skipper. Aturan masuk: `episode-final/README.md`.

Hasil naik status dengan dipindah folder (git mv, riwayat
terjaga) sesudah vonis kunci Skipper dicatat; jangan menyalin
berkas yang sama ke dua folder. Yang belum jelas statusnya masuk
`uji/` dan tidak boleh disebut terkunci.

Dalam urutan eksplorasi raw asset rak ini **kategori no. 9**
[LOCKED Skipper 2026-12-28 20:10 WIB], di antara kepung (8) dan
panah-contact (10); daftar bernomor lengkap ada di
`skill/03-raw-asset/README.md`. Nomor itu urutan eksplorasi
saja: rak ini tidak masuk inventaris 18 kategori shot-plan.

Penamaan mengikuti konvensi hasil repo:
`YYYYMMDD-<episode>-block-result-<result-type>-v<major.minor.patch>.<ext>`.
Berkas binary di sini disimpan dengan Git LFS.

## Isi sekarang

- `uji/20261227-baghdad-block-result-prolog-30s-aturan-baru-uji-v0.1.1.mp4`
  — klip bukti prolog Baghdad 30 detik (UJI, tidak terkunci),
  dirender manual 2026-12-27 sebelum renderer opsi C terhubung
  ke jalur produksi. Wash motif D vermilion, label di atas wash,
  pin kota daftar 87, jalan tampil. Berbeda dari prolog penuh
  sesudahnya lewat renderer terhubung (wash opsi C, label lebih
  jarang, tanpa jalan); Skipper memerintahkan versi 30 detik ini
  disimpan di sini sebagai block result.
- `uji/20261227-baghdad-block-result-prolog-30s-aturan-baru-uji-contact-sheet-v0.1.1.png`
  — contact sheet klip yang sama.
- `blok-final/` — kosong, belum ada blok terkunci yang dikirim.
- `episode-final/` — kosong, belum ada episode final terkunci
  yang dikirim.

Dipulihkan 2026-12-27 20:13 WIB atas perintah Skipper: entri
v0.1.0 hasil edit (label merah dihapus) dihapus dan asli
pra-edit diunggah ulang sebagai v0.1.1, label merah utuh.

## Tiru / jangan tiru (klip 30s di uji/)

Klip ini acuan rasa, bukan aturan: yang kanonik adalah
environment §1O (`skill/03-raw-asset/environment/creator/
environment-rules.md`), dan script + beat JSON pembuat klip
ini belum ada di repo — jangan mengarang resepnya dari klip.

- **Tiru:** gerak (zoom kontinu, settle, blend ujung 7/8),
  kepadatan label kaya zoom menengah/dekat, transisi label
  ramp span, chip tahun code merah blip putih 0,6 detik.
- Jalur renderer sah episode 2+ = `render_frame_peta.py`
  pada FPS 24, engine v1 hanya riwayat/episode 1 [LOCKED
  Skipper 2026-12-28 07:03 WIB "Kunci kelimanya sesuai saranmu"]; klip manual di rak ini
  bukti UJI, bukan jalur produksi.
- **Jangan tiru:** wash motif D vermilion (sudah diganti
  opsi C border+tint §1M), marker titik code (pin city-pin
  terkunci sejak world), bingkai pucat persegi tengah zoom
  (bug mask coverage, wajib 0), kompas code-drawn (kompas
  aset generatif alpha), mix audio satu-pass (hanya uji,
  generate ulang saat full mengikuti 06/07).
