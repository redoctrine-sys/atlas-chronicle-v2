# Atlas Chronicle v2

Repo v2 dibangun bertahap sejak 2026-12-25 karena repo lama banyak
tumpang tindih. Repo lama tidak dihapus dan tidak diubah.

Yang sudah masuk dan divonis oke baru satu tahap:

- `skill/script-forge/` — skill naskah, dimigrasi dari v1.
- `skill/script-forge/aturan-naskah.md` — aturan naskah, satu rumah kanonik.

Skill lain, engine, dan bahasan aturan lain belum masuk; mereka menyusul
satu per satu sesudah divonis. Mp4/VO/aset episode belum rilis dan
kredensial tidak pernah masuk repo ini.

## Struktur folder yang direncanakan

Foldering meniru v1. Folder kosong diberi `.gitkeep` dan menunggu
giliran migrasi bertahap; baru `skill/script-forge/` yang terisi.

```text
arsip/          arsip riwayat
docs/           dokumen dan keputusan
engines/        engine produksi
peta/           data dan aset peta
skill/          skill produksi, satu folder per skill
  assembly-and-delivery/
  atlas-chronicle-engine/
  footage-finder/
  map-creator/
  map-timeline/
  pencipta-bgm-sfx/
  produksi-vo/
  review_kontinuitas/
  rigging-castle-war/
  rigging-micro/
  rigging-naval/
  rigging-open-plain/
  rigging-open-plain-terrain/
  script-forge/   <- sudah terisi dan divonis oke
  story-and-shots/
  video-qa/
tools/          alat bantu dan gate
```
