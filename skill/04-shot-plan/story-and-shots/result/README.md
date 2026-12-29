# result — story-and-shots

Work results produced with the `story-and-shots` skill live here.

Naming (canonical rule: repository root `README.md`,
`../../../../README.md`):

```text
YYYYMMDD-<episode-or-project>-story-and-shots-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-story-and-shots-shot-plan-v1.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including this folder. Keep only
results that are meant to be tracked (scripts, plans, manifests,
reports, specs and the like).

## Contoh shot-manifest prolog

- `shot-manifest/20261228-baghdad-story-and-shots-shot-manifest-prolog-contoh-v29-uji-v4.0.0.json`
  — **UJI** contoh treatment isi VO kandidat v2.9 (belum dikunci)
  + hook/janji/aksi_cerita/jangkar_mata (Opus 2026-12-28 rek.5);
  bukan plan terkunci, bukan bukti PASS. Bentuk inventaris/
  geometri tetap tiru v3.0.0 di bawah; isi VO v3 bukan v2.9.

- [contoh bentuk saja: panel dummy, P-01 tahan belum bisa render]
  `shot-manifest/20261228-baghdad-story-and-shots-shot-manifest-prolog-contoh-inventaris-v3.0.0.json`
  — CONTOH BENTUK, bukan plan terkunci dan belum bisa dirender (panel dummy, P-01 `gerak: tahan` HELD): zoom
  kontinu dari_km = ke_km beat sebelumnya, deklarasi_layer,
  model_acuan + deklarasi_model_30s, environment_overlay,
  subtitle_kartu, base resep palet-v4, kontrak geometri
  panel[]/anchor_lonlat. Divalidasi `shotplan_check.py`
  (catatan batasnya — fixture dummy, mode_uji, HELD untuk
  FINAL — di field `catatan` file itu).
- `shot-manifest/20261228-baghdad-story-and-shots-shot-manifest-prolog-contoh-inventaris-v2.0.0.json`
  — **SUPERSEDED** 2026-12-28 bentuk lama (sebelum geometri;
  manifest-contract menunjuk v3.0.0). Dipertahankan sebagai
  riwayat, jangan ditiru.
- `shot-manifest/20261227-baghdad-story-and-shots-shot-manifest-prolog-contoh-inventaris-v1.0.0.json`
  — **SUPERSEDED** 2026-12-28 (review Opus P1-9: zoom
  loncat, regional A komposit, tanpa deklarasi model 30s).
  Dipertahankan sebagai riwayat, jangan ditiru.
