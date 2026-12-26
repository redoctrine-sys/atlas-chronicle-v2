# 03-raw-asset — Raw assets

## What this stage is

Selects and proves the raw material an episode is built from: stills, footage, map bases/environment, typography, icons/tokens, textures/frames, data sheets, rel thumbnail, rel timeline, and the specific asset folders flag, coa, troop, panah-gerak, panah-contact, shield, ship, castle, pin-api, banner-label, terrain (icons-tokens container deleted Skipper 2026-12-26). Selection and proof live here; how assets move and compose on screen belongs to stage 05.

## Contents

| Skill | What it does |
|---|---|
| [`data-sheets/`](data-sheets/README.md) | Select and prove Atlas data sheets: locked T3/P3/A3/C3c cards, family tree, test comparison/timeline/chain types, Vox-classic display model, claim states and inset anchor. Stills/vignettes live in still, type in typography, plaque surface in textures-frames. |
| [`environment/`](environment/README.md) | Select and prove Atlas map bases and geographic data (world base, continuous zoom, DEM terrain, Cliopatria borders, Natural Earth, polity masks, war/micro terrain, locked references, palette/overrides) with licence attribution. It does not draw symbols, type, textures, or stills. |
| [`footage-finder/`](footage-finder/README.md) | Find and prove visual assets (archive photos, stock clips, document images, original artwork) per shot for an Atlas episode: ranked candidate set, licence verification per file on its own page, quality floor, gap ladder, credit-manifest entries. Supporting skill: licence guard and era check for original images; footage is not mandatory in the Atlas format. It does not write the shot plan, generate stills, or assemble video. |
| [`troop/`](troop/README.md) | Troop blocks [LOCKED Skipper 2026-12-26], alpha PNG per variant. |
| [`panah-gerak/`](panah-gerak/README.md) | Gradient-A movement arrows, five types [LOCKED Skipper 2026-12-26], alpha PNG per type. |
| [`panah-contact/`](panah-contact/README.md) | Red circled-X contact mark. |
| [`shield/`](shield/README.md) | Shield tokens rendered from flag/coa assets [LOCKED Skipper 2026-12-26], alpha PNG per party. |
| [`ship/`](ship/README.md) | Ship v4 tokens [LOCKED Skipper 2026-12-22]. |
| [`castle/`](castle/README.md) | Castle flat-plan denah + disc marks. |
| [`pin-api/`](pin-api/README.md) | Place pins and prolog fire pins. |
| [`banner-label/`](banner-label/README.md) | Banners, tags, legend, place labels. |
| [`terrain/`](terrain/README.md) | Terrain glyphs [REJECTED Skipper 2026-12-26, generative direction] + map-frame code. |
| [`still/`](still/README.md) | Select, brief, generate and prove episode stills (original painting, AI Delacroix-style, artefact, pop-up, Rel and interlude stills) for Atlas: one style per episode, named figures faceless, period/glyph/non-graphic gates, ledger and credits manifest. It does not write the shot plan, build maps, or verify original-image licences (footage-finder). |
| [`textures-frames/`](textures-frames/README.md) | Select and prove Atlas surfaces and frames: parchment, Rel Fullscreen background, torn book-plate border, thumbnail floral border frame, watercolour/sea/flood wash, acanthus divider, plaques and torn-paper plates. Type on plaques lives in typography; thumbnail composition in rel-thumbnail. |
| [`rel-thumbnail/`](rel-thumbnail/README.md) | Rel Thumbnail episode thumbnail surface: locked plain parchment + locked blurred-brush wash map + generative gradient old-style font centred large, multiply composite; per episode only the font layer is regenerated (Skipper locked 2026-12-26). |
| [`rel-timeline/`](rel-timeline/README.md) | Rel Timeline collage model locked Skipper 2026-12-26: per-arc rails, still collage prolog+blocks+epilog, descriptions without border, leader lines ending in round dots. |
| [`flag/`](flag/README.md) | Every EU4 country flag copied as a candidate set [UNSELECTED] awaiting Skipper lock verdict, per-file source and licence in its MANIFEST. Shield tokens live in `shield/`. |
| [`coa/`](coa/README.md) | Every CK3 coat of arms copied as a candidate set [UNSELECTED] awaiting Skipper lock verdict, per-file source and licence in its MANIFEST. Shield tokens live in `shield/`. |
| [`typography/`](typography/README.md) | Select and prove Atlas type: Alegreya family (SIL OFL 1.1), subtitle plaque, map label hierarchy, legend/inset type, date chip, act title, year corner and AI label. Plaque shapes live in textures-frames; this folder owns fonts and text rules. |

Each skill folder carries `SKILL.md` (the rules), `VERSION`,
`CHANGELOG.md`, its own `README.md`, and a `result/` folder for
work results. One rule, one home: this stage README points to the
skills, it does not restate their rules.

## Folder rule: code in creator, images in result

[LOCKED Skipper 2026-12-26 09:34 WIB] For every folder in this
stage: scripts/code live in `creator/` (`creator/scripts/`);
jpg/image results live in `result/`. Nothing code-shaped in
`result/` except `MANIFEST.json`, no images outside `result/`.
Enforced by `scripts/check_ownership.py`. This README is the
canonical home; skill folders point here, not copy it.

## How to use

Work the skills in the order `SKILL.md` files and the episode's
shot plan require; each skill's README explains its folder, and
`SKILL.md` defines its lanes, inputs, outputs and gates. Results
go in the producing skill's `result/` folder.

## Results and naming

```text
YYYYMMDD-<episode-or-project>-<skill>-<result-type>-v<major.minor.patch>.<ext>
```

Example: `20261225-baghdad-data-sheets-data-sheet-selection-v1.0.1.md` (in `data-sheets/result/`).

Episode assets enter this repository under their owning skill
(Skipper 2026-12-25 17:05); unreleased episode MP4 and VO audio
never enter this repository. Canonical naming and versioning rules:
repository root `README.md` (`../../README.md`).

## Workflow position

**Position: sequential, after 02-voice-over, before 04-shot-plan.** Assets are gathered after VO so the shot plan is built on assets that actually exist. Inside the stage, asset types (still, footage, environment, typography, textures-frames, data-sheets, rel-thumbnail, rel-timeline, flag, coa, troop, panah-gerak, panah-contact, shield, ship, castle, pin-api, banner-label, terrain) can be gathered in parallel.

Full order (sequential / parallel / final): root `README.md`.
