# environment

Stage: `skill/03-raw-asset/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Maps + map furniture (Skipper 2026-12-25 23:15 WIB maps only; legend joined compass here vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"): the locked world map, the generative war map, and the generative micro map, plus their supporting data in `result/` (`kota/` 116 city coordinates, mask GeoJSON, `reference/` locked-reference manifest) and `furniture/` (kompas + legend plakat/isi terkunci). Code only in `creator/scripts/`.

The rules themselves live in `SKILL.md` (one rule, one home); this
README only explains the folder and points to them.

## Contents

- `CATALOG.md` — catalogue of the material this skill selects from
- `CHANGELOG.md` — dated record of every version: who changed what, and why
- `README.md` — this file
- `SKILL.md` — the skill itself: rules, lanes and gates (canonical; this README only points to it)
- `VERSION` — current version, kept in sync with the top entry of `CHANGELOG.md`
- `creator/` — creator lane: how the work is produced (incl. `creator/support/`)
- `result/` — migrated asset files + work results (see Results below)
- `review-qc/` — review/QC lane: how the work is checked (incl. `review-qc/tests/`)
  Maps only in `result/`: `base-map/` (palet v4 terkunci §1L:
  sheet + frame world + asal-aset; map lama opsi-b/rapat/
  plain-tier/tier-proof/world-3840 dihapus 2026-12-27),
  `war-map/`, `micro-map/`, `furniture/`
  (kompas sketsa [LOCKED Skipper 2026-12-26 20:08 WIB] + legend
  plakat kosong/isi [LOCKED 2026-12-26, pindah dari typography
  2026-12-28 18:31 WIB]; wash kuat + border sobekan dihapus
  2026-12-28 18:17),
  `road/` (zoom-luas/zoom-dekat alpha §1G),
  `font-style/` (dynamic-size specimen §1H), `mask/` (soft-alpha
  polity masks 1258/1264 for VO-named polities [TEST], §3),
  `contact-sheet/` (mask proof sheet [TEST], embedded in §3;
  plakat-legend-inset bersih terkunci), plus
  `MANIFEST.json` and the locked-reference manifest.
  Plain base tiers (§1D) BELUM ADA. No `assets/` folder (Skipper 2026-12-25 23:32 WIB).

## How to use

1. Read `SKILL.md` first; it defines the lanes, inputs, outputs and
   gates for this skill.
2. Produce in the creator lane and check in the review-qc lane, as
   `SKILL.md` directs. Do not restate its rules elsewhere — point to
   them.
3. Put the work result in `result/` (below), and record any change
   to this skill in `CHANGELOG.md` with a version bump (canonical
   rules in the repository root `README.md`).

## Results

Work results of this skill go in `result/`, named:

```text
YYYYMMDD-<episode-or-project>-environment-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-environment-map-base-selection-v1.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.
