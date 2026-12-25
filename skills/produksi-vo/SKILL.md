---
name: produksi-vo
description: "Merekam VO per unit dari naskah terkunci dan menerbitkan manifest waktu."
---

# produksi-vo

Aturan aktif: `docs/ATURAN-AKTIF.md` (satu rumah kanonik). Skill ini hanya
prosedur dan gerbang bidangnya; aturan tidak disalin ulang di sini.

## Prosedur

1. Baca ATURAN-AKTIF §2 dan §6; kata naskah tidak diubah di tahap ini.
2. Rekam per unit dengan suara terkunci seri; catat speed dan jeda yang dipakai.
3. Ukur pace kata/detik dari WAV nyata, bukan dari parameter.
4. Terbitkan vo-manifest.json: kode, teks persis, durasi, onset.
5. Jalankan scripts/gvo_cek.py; sampel dengar untuk vonis telinga Skipper.

## Gerbang

- Manifest cocok teks naskah kata-per-kata.
- Pace terukur dilaporkan dengan angkanya.
