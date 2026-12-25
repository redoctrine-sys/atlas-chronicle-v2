---
name: story-and-shots
description: "Mengubah naskah terkunci menjadi shot plan per beat: visual, gerak kamera, dan transisi."
---

# story-and-shots

Aturan aktif per bahasan di `docs/aturan/` (indeks `docs/ATURAN-AKTIF.md`). Skill ini hanya
prosedur dan gerbang bidangnya; aturan tidak disalin ulang di sini.

## Prosedur

1. Baca `docs/aturan/03-visual-zoom.md` §3 dan `docs/aturan/05-transisi-rel.md` §5 sebelum merencanakan.
2. Pecah tiap baris VO menjadi beat informasi; satu beat satu alat visual utama.
3. Tulis per beat: kode baris, kata pemicu, visual, gerak kamera, durasi dari manifest VO.
4. Tandai transisi antarblok dan kebutuhan aset per beat.
5. Jalankan scripts/rencana_cek.py dan validasi_rencana_episode.py.
6. Hasilkan contact sheet semua blok untuk vonis sebelum render.

## Gerbang

- Tiap beat terikat kode baris dan kata pemicu.
- Tidak ada beat peta kosong melanggar `docs/aturan/03-visual-zoom.md` §3.
- Sheet lolos `docs/aturan/07-qc-monetisasi.md` §7.
