---
name: script-forge
description: "Menulis dan merevisi naskah episode Atlas dari kartu fakta sampai baris VO bernomor siap kunci."
---

# script-forge

Aturan aktif: `skill/script-forge/aturan-naskah.md` (satu rumah kanonik; bahasan
konsep dan bahasan lain belum masuk repo v2, menyusul bertahap).
Skill ini hanya prosedur dan gerbang; aturan tidak disalin ulang di sini.
Contoh bunyi: `references/contoh-emas.md` (tiru geraknya, bukan kalimatnya).

## Prosedur — delapan stasiun

1. **Kerangka**: babak/blok, family, ironi satu kalimat per family
   (`skill/script-forge/aturan-naskah.md` §2). Kerangka disetujui Skipper sebelum prosa.
2. **Kartu fakta**: utama dan cadangan dipisah; tiap klaim bersumber,
   yang belum terverifikasi ditandai. Kartu mengikuti `skill/script-forge/aturan-naskah.md` §2.
3. **Satu draf penuh** format stage: `## PROLOG`, `## BABAK …`,
   `### Blok n — …`, baris `- **KODE** [TAHUN: …] — teks VO`, penanda
   `[NAPAS]` dan ringkasan jeda napas sebagai baris VO tersendiri.
   Prolog dan kilasan mengikuti `skill/script-forge/aturan-naskah.md` §2.1.
4. **Cek mesin**: `scripts/naskah_stage.py cek` GAGAL 0 dan
   `naskah_stage.py sumber` GAGAL 0; tiap BACA dijawab tertulis.
   Naskah GAGAL >0 tidak dikirim ke reviewer.
5. **Satu review penuh**: temuan WAJIB dan SARAN terpisah, tanpa skor
   angka; reviewer membuka sumber baris berisiko, tidak mengubah naskah.
   Brief review yang butuh verifikasi fakta menyatakannya eksplisit.
6. **Tambal semua WAJIB** dalam satu versi baru; versi lama tidak
   ditimpa. Putaran berikutnya hanya paket diff
   (`naskah_stage.py paket`) sampai 0 WAJIB. Paling banyak tiga versi.
7. **Baca keras**, lalu **kunci oleh Skipper**. Vonisnya kunci terakhir
   dan mengalahkan metrik. Maks 2 ronde revisi per gerbang.
8. **Sinkron satu kali** dari teks terkunci: shot plan dan subtitle,
   `naskah_stage.py sinkron` GAGAL 0 sebelum rakit. VO direkam hanya
   dari teks terkunci.

## Gerbang

- Gerbang mesin GAGAL 0; tidak ada baris tanpa kartu atau tanda
  [BELUM VERIFIED].
- Tiap baris berubah dibaca bersama dua tetangga di tiap sisi.
- Pindai baris kekerasan naskah baru; daftar ID-nya dicatat untuk
  nada dokumenter dan still non-grafis (`skill/script-forge/aturan-naskah.md` §2;
  bahasan QC belum masuk repo v2).
- Naskah bernomor utuh ditunjukkan untuk vonis; kunci hanya atas
  vonis Skipper.
