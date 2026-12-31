# 03-raw-asset — Raw assets

## What this stage is

Selects and proves the raw material an episode is built from: stills, footage, map bases/environment, typography, data sheets, rel thumbnail, rel timeline, and the specific asset folders flag, coa, troop, panah-gerak, panah-contact, shield, ship, city-pin, pin-api, banner-label, kepung (icons-tokens container deleted Skipper 2026-12-26; terrain deleted 2026-12-26, its base-map-only rule lives in environment §1C). Selection and proof live here; how assets move and compose on screen belongs to stage 05.

## Contents

| Skill | What it does |
|---|---|
| [`data-sheets/`](data-sheets/README.md) | Select and prove Atlas data sheets: tiga kelompok terkunci family-tree, scroll-fact, kartu-tokoh (panel T3/P3/A3 versi lama dihapus Skipper 2026-12-28 18:08; data sheet baru boleh recreate di folder baru ber-vonis Skipper). Stills/vignettes live in still, type in typography. |
| [`environment/`](environment/README.md) | Select and prove Atlas map bases and geographic data (world base, continuous zoom, DEM terrain, Cliopatria borders, Natural Earth, polity masks, war/micro terrain, locked references, palette/overrides) with licence attribution. Map furniture (kompas, legend plakat+isi — legend pindah dari typography vonis Skipper 2026-12-28 18:31) lives here; it does not draw type or stills. |
| [`footage-finder/`](footage-finder/README.md) | Data saja [LOCKED Skipper 2026-12-28 19:09 WIB "Perbaiki yang basi. Sebenarnta footage ini sebagai data aja ga sih? Jadi tidak diterapkan secara langsung ke video?"]: daftar calon per shot + bukti lisensi per file, tidak diterapkan langsung ke video; still terpilih masuk video lewat kategori `still`. Supporting skill: licence guard and era check; footage is not mandatory. It does not write the shot plan, generate stills, or assemble video. |
| [`troop/`](troop/README.md) | Troop blocks [LOCKED Skipper 2026-12-26], alpha PNG per variant. |
| [`panah-gerak/`](panah-gerak/README.md) | Gradient-A movement arrows, five types [LOCKED Skipper 2026-12-26], alpha PNG per type. |
| [`panah-contact/`](panah-contact/README.md) | Crossed-swords contact mark [LOCKED 2026-12-26]. |
| [`shield/`](shield/README.md) | Shield tokens rendered from flag/coa assets [LOCKED Skipper 2026-12-26], alpha PNG per party. |
| [`ship/`](ship/README.md) | Single generative ship alpha PNG, plain sail no logo [LOCKED Skipper 2026-12-26]; old ship v4 deleted. |
| [`city-pin/`](city-pin/README.md) | Round city pins (besar gold ring/sedang/kecil) [LOCKED Skipper 2026-12-26], satu-satunya penanda kota; denah castle/jangkar/bintang emas dihapus Skipper 2026-12-28. |
| [`pin-api/`](pin-api/README.md) | [SUPERSEDED Skipper 2026-12-27; raw dihapus 2026-12-28] Api dihapus semua termasuk Baghdad; 6 frame fire pin dihapus atas vonis Skipper 2026-12-28 17:20 WIB, folder tinggal tombstone tanpa frame, bukan material produksi. |
| [`banner-label/`](banner-label/README.md) | Banner pasukan (kain + bearer, 5 bentuk, zoom jauh) dan banner-nama (plakat nama 3 layer) [LOCKED Skipper 2026-12-26]; bukan label wilayah/font (`typography/`). |
| [`kepung/`](kepung/README.md) | Siege symbols ponton/tanggul/mesin kepung, generative alpha PNG, general not story-specific [LOCKED Skipper 2026-12-26 19:56 WIB]. |
| [`still/`](still/README.md) | Select, brief, generate and prove episode stills (original painting, AI Delacroix-style, artefact, pop-up, Rel and interlude stills) for Atlas: one style per episode, named figures never frontal/three-quarter (side profile allowed), period/glyph/non-graphic gates, ledger and credits manifest. It does not write the shot plan, build maps, or verify original-image licences (footage-finder). |
| [`rel-thumbnail/`](rel-thumbnail/README.md) | Rel Thumbnail episode thumbnail surface: locked plain parchment + locked blurred-brush wash map + generative gradient old-style font centred large, multiply composite; per episode only the font layer is regenerated (Skipper locked 2026-12-26). |
| [`rel-timeline/`](rel-timeline/README.md) | Rel Timeline collage model locked Skipper 2026-12-26: per-arc rails, still collage prolog+blocks+epilog, descriptions without border, leader lines ending in round dots. |
| [`flag/`](flag/README.md) | Every EU4 country flag copied, full set [LOCKED Skipper 2026-12-26 11:02] with dual credit (eu4db.com + Paradox mention), per-file source and licence in its MANIFEST. Shield tokens live in `shield/`. |
| [`coa/`](coa/README.md) | Every CK3 coat of arms copied, full set [LOCKED Skipper 2026-12-26 11:02] with dual credit (ck3db.com + Paradox mention), per-file source and licence in its MANIFEST. Shield tokens live in `shield/`. |
| [`typography/`](typography/README.md) | Select and prove Atlas type: Cormorant SC + Italianno (utama, permukaan plakat/label) dan Alegreya (SIL OFL 1.1), subtitle plaque, map label hierarchy, inset type, date chip, act title, year corner and AI label. Legend aset+aturan tampil di `environment/` (pindah vonis Skipper 2026-12-28 18:31); typography tetap rumah file font-nya. This folder owns fonts and text rules. |

Aturan ada di `creator/<skill>-rules.md`; `SKILL.md` = prosedur
dan gate. Each skill folder also carries `VERSION`,
`CHANGELOG.md`, its own `README.md`, and a `result/` folder for
work results. One rule, one home: this stage README points to the
skills, it does not restate their rules.

## Daftar eksplorasi raw asset (nomor urut)

[LOCKED Skipper 2026-12-28 20:10 WIB: "Skills/block result ini
jadikan no 9"] Urutan eksplorasi kategori raw asset (terpakai vs
belum terpakai produksi, dua bubble per kategori) adalah:

1. banner-label
2. city-pin
3. coa
4. data-sheets
5. environment
6. flag
7. footage-finder
8. kepung
9. **09-block-result** (`skill/09-block-result/`, rak hasil
   render di luar tahap ini)
10. panah-contact (sudah dieksplorasi 2026-12-28 sebagai nomor
    9 lama; nomornya kini 10, tidak dieksplorasi ulang)
11. panah-gerak
12. pin-api
13. rel-thumbnail
14. rel-timeline
15. shield
16. ship
17. still
18. troop
19. typography

Nomor ini nomor urut eksplorasi saja. Inventaris raw asset per
beat di shot-plan tetap 18 kategori folder tahap ini:
09-block-result adalah rak hasil render (output), bukan
input beat, jadi tidak masuk inventaris shot-plan dan foldernya
tidak pindah ke tahap ini.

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

**Position: sequential, after 02-voice-over, before 04-shot-plan.** Assets are gathered after VO so the shot plan is built on assets that actually exist. Inside the stage, asset types (still, footage, environment, typography, data-sheets, rel-thumbnail, rel-timeline, flag, coa, troop, panah-gerak, panah-contact, shield, ship, city-pin, pin-api, banner-label, kepung) can be gathered in parallel.

Full order (sequential / parallel / final): root `README.md`.
