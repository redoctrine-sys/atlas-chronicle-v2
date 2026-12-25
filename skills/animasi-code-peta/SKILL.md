---
name: animasi-code-peta
description: "Membangun dan membuktikan efek animasi peta yang digerakkan data, mask, dan kata VO."
---

# animasi-code-peta

Aturan aktif per bahasan di `docs/aturan/` (indeks `docs/ATURAN-AKTIF.md`). Skill ini hanya
prosedur dan gerbang bidangnya; aturan tidak disalin ulang di sini.

## Prosedur

1. Baca `docs/aturan/03-visual-zoom.md` §3, `docs/aturan/04-pasukan-aset.md` §4, dan `docs/aturan/06-audio-vo-render.md` §6 sebelum menambah efek.
2. Nyatakan efek sebagai data beat: jenis, kata pemicu, durasi, data penggerak.
3. Implementasikan di engine/mapstyle; efek tanpa data penggerak ditolak skema.
4. Buktikan gerak dengan frame berurutan atau klip pendek di jalur render yang dipakai.
5. Catat efek yang belum ada di engine sebagai belum ada, bukan sebagai rencana diam-diam.

## Gerbang

- Efek terbukti bergerak, bukan hanya terdaftar.
- Trigger kata ada di dalam beat-nya.
- Rasa gerak menunggu vonis mata Skipper.
