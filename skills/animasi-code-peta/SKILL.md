---
name: animasi-code-peta
description: "Membangun dan membuktikan efek animasi peta yang digerakkan data, mask, dan kata VO."
---

# animasi-code-peta

Aturan aktif: `docs/ATURAN-AKTIF.md` (satu rumah kanonik). Skill ini hanya
prosedur dan gerbang bidangnya; aturan tidak disalin ulang di sini.

## Prosedur

1. Baca ATURAN-AKTIF §3, §4, dan §6 sebelum menambah efek.
2. Nyatakan efek sebagai data beat: jenis, kata pemicu, durasi, data penggerak.
3. Implementasikan di engine/mapstyle; efek tanpa data penggerak ditolak skema.
4. Buktikan gerak dengan frame berurutan atau klip pendek di jalur render yang dipakai.
5. Catat efek yang belum ada di engine sebagai belum ada, bukan sebagai rencana diam-diam.

## Gerbang

- Efek terbukti bergerak, bukan hanya terdaftar.
- Trigger kata ada di dalam beat-nya.
- Rasa gerak menunggu vonis mata Skipper.
