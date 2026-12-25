---
name: map-timeline
description: "Memproduksi frame dan gerak peta episode Atlas dari data wilayah dan shot plan."
---

# map-timeline

Aturan aktif per bahasan di `docs/aturan/` (indeks `docs/ATURAN-AKTIF.md`). Skill ini hanya
prosedur dan gerbang bidangnya; aturan tidak disalin ulang di sini.

## Prosedur

1. Baca `docs/aturan/03-visual-zoom.md` + `docs/aturan/04-pasukan-aset.md` + `docs/aturan/05-transisi-rel.md` sebelum membuat frame.
2. Siapkan base world bersih dan lapisan data wilayah per snapshot tahun.
3. Render frame per beat mengikuti shot plan; pin/label digambar code.
4. Gerakkan kamera kontinu antar beat; catat zoom level per beat.
5. Jalankan gate aset engine/cek_aset_basi.py atas frame yang memakai aset terkunci.
6. Kirim contact sheet frame untuk QC review_kontinuitas dan vonis Skipper.

## Gerbang

- Frame fullscreen tepi-ke-tepi.
- Label terbaca pada zoom terdalam yang direncanakan.
- Aset terkunci hanya yang diusulkan per unit dan lolos gate.
