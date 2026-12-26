# icons-tokens

Stage: `skill/03-raw-asset/` · Version: see `VERSION` (history in
`CHANGELOG.md`).

## What this folder is

Select and prove Atlas map symbols: shield tokens, ship v4, castle marks, arrows, pins, troop blocks, banners, contact mark and terrain glyphs, with verified-charge and acting-troops rules. Bases live in environment, labels in typography.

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
YYYYMMDD-<episode-or-project>-icons-tokens-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-icons-tokens-token-selection-v1.0.1.md`

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository, including `result/`. The canonical naming
and versioning rules are in the repository root `README.md`
(`../../../README.md`); `result/README.md` repeats the short form.

## Specific asset names (Skipper 2026-12-26)

Assets are named for what they are: troop is `troop`, a movement
arrow is `panah-gerak`, a contact arrow/mark is `panah-contact`,
and so on. Code lives in `creator/scripts/`, image results in
`result/<asset-type>/`.

Code (`creator/scripts/`):

| File | Asset |
|---|---|
| `shield.py` | shield tokens enriched with CK3/EU4-referenced heraldic data, alpha PNG per party [UNSELECTED candidate] |
| `troop.py` | troop dot-wash blocks + unit/leader badge + gradient-A arrow + castle plan (was `micro_dot.py`) |
| `panah_gerak.py` | troop movement model + movement arrows (was `movement.py`) |
| `banner_troop.py` | troop banner/block + terrain/building glyphs (was `symbols.py`) |
| `shield_castle_banner.py` | shield, castle/tower/anchor/capital marks, banner, tag, contact X, legend, compass, scale bar (was `kit.py`) |
| `glyph_terrain.py` | terrain glyphs: mountain, hill, tree, hachure (was `sym16.py`) |
| `ship.py` | ship v4 per faction, gold oars (was `ship_v4_terkunci.py`) |
| `ship_venesia.py` | Venetian ship geometry (was `venice_symbol.py`) |
| `label_kota_negara.py` | city/country/sea/river label hierarchy + small shield (was `label_hierarki.py`) |
| `kota_kecil_region.py` | extra small region cities (was `kota_region.py`) |
| `wash_label.py` | polity wash palette/density + label fitting (was `info.py`) |
| `frame_peta.py` | map frame furniture: torn border, inset, legend, subtitle plaque, title (was `ep2_frame.py`) |
| `peta_region.py` | region map drawer (was `region_v17.py`) |

Results (`result/`): `troop/` (locked alpha PNG per variant —
infanteri/leader/cav/arch/vassal [LOCKED Skipper 2026-12-26],
rendered by `python3 creator/scripts/troop.py --alpha-dir
result/troop`; plus maju/mundur/rout candidates [UNSELECTED],
not part of the lock), `panah-gerak/` (locked alpha PNG per
gradient-A type — serang/flank/mundur/rout/tembakan [LOCKED
Skipper 2026-12-26], rendered by `python3
creator/scripts/panah_gerak.py --alpha-dir result/panah-gerak`),
`panah-contact/`,
`shield/` (per party + kinds/removed data; CK3/EU4-enriched
alpha PNG per party [UNSELECTED candidate awaiting Skipper
verdict], rendered by `python3 creator/scripts/shield.py
--alpha-dir result/shield`), `ship/` (per faction and
size, sheet, aturan), `castle/` (denah), `pin-api/`,
`contact-sheet/` (pasukan). Previous names are recorded per file in
`result/MANIFEST.json` (`old_name`).
