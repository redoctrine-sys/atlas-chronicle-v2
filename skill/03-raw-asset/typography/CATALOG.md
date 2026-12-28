# Typography — Raw Asset Catalog (Atlas Chronicle v2)

**Riwayat v1, bukan status aset.** Status [UNSELECTED] di
katalog ini adalah klasifikasi v1 saat katalog dibuat;
sebagian isinya sudah terkunci/digantikan sesudahnya (mis.
Alegreya furniture, Cormorant SC + Italianno label peta §1H,
chip tahun code §1O, C3c dihapus). Status aset yang berlaku
dibaca dari `result/MANIFEST.json` + `creator/
typography-rules.md`, bukan dari katalog ini.

Classification only, compiled 2026-12-25 from the v1 sources named in
each row. No asset files are copied into v2 by this catalog. A
"locked" or "test" status below is the item's **v1** status; it does
not select the item for v2. Every item is
**[UNSELECTED — awaiting Skipper selection]** until Skipper picks it.

Licence shorthand used below:

- **OFL 1.1** — SIL Open Font License 1.1, checked in the v1
  `LICENSE-Alegreya.txt` files beside the fonts (Alegreya and Alegreya
  Sans, Juan Pablo del Peral / Huerta Tipográfica; fonts may be used,
  studied, modified and redistributed freely under the OFL, and may
  not be sold by themselves).
- **Project-proprietary** — code-drawn or generated for Atlas
  Chronicle; covered by the v1 repository `LICENSE`
  (`~/workspace/engine-lanjut-20261218/LICENSE`: proprietary, all
  rights reserved; third-party assets such as the Alegreya fonts keep
  their own licences). No third-party licence is recorded for these
  items in their v1 sources.
- **Not recorded** — the v1 source states no licence.

## Fonts (7)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| T-01 | Alegreya variable font (`Alegreya-VF.ttf`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/fonts/Alegreya-VF.ttf` (+ `LICENSE-Alegreya.txt` beside it) | Font file (variable weight) | Locked furniture family ep2+: subtitle Regular 24 px, legend title Bold 19 px, legend label Medium 18 px, inset tab Bold 15 px (`frame_furniture.furniture_font()`) | OFL 1.1 | [UNSELECTED — awaiting Skipper selection] |
| T-02 | Alegreya Italic variable font (`Alegreya-Italic-VF.ttf`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/fonts/Alegreya-Italic-VF.ttf` | Font file (variable, italic) | Locked use in map labels: river names "Name R.", sea names, ordinary-city names (label hierarchy, 2026-12-21) | OFL 1.1 | [UNSELECTED — awaiting Skipper selection] |
| T-03 | Alegreya SC Bold (`AlegreyaSC-Bold.ttf`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/fonts/AlegreyaSC-Bold.ttf` | Font file (small caps) | Locked: top act title (31 px at 1080p after 90% scale), data-sheet figure name in event red, territory labels | OFL 1.1 | [UNSELECTED — awaiting Skipper selection] |
| T-04 | Alegreya static (`Alegreya.ttf`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/peta/fonts/Alegreya.ttf` (+ `LICENSE-Alegreya.txt` beside it) | Font file | Episode-1 / `peta/fonts` set; also the font file passed to the ep2+ subtitle plaque renderer (`block_engine.py` calls `draw_subtitle_plakat` with `peta/fonts/Alegreya.ttf`) | OFL 1.1 | [UNSELECTED — awaiting Skipper selection] |
| T-05 | Alegreya Sans Regular (`AlegreyaSans-Regular.ttf`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/peta/fonts/AlegreyaSans-Regular.ttf` | Font file (sans) | Episode-1 paper/UI text family; superseded for ep2+ legend/inset furniture (2026-12-22: "not Alegreya Sans anymore"), still referenced by v1 block engine labels | OFL 1.1 | [UNSELECTED — awaiting Skipper selection] |
| T-06 | Alegreya Sans Medium (`AlegreyaSans-Medium.ttf`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/peta/fonts/AlegreyaSans-Medium.ttf` | Font file (sans) | Same as T-05 | OFL 1.1 | [UNSELECTED — awaiting Skipper selection] |
| T-07 | Alegreya Sans Bold (`AlegreyaSans-Bold.ttf`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/peta/fonts/AlegreyaSans-Bold.ttf` | Font file (sans) | Same as T-05 | OFL 1.1 | [UNSELECTED — awaiting Skipper selection] |

## Text furniture and label systems (11)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| T-08 | Subtitle plaque A — parchment plaque, Alegreya 24 px | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/subtitle_plakat.py`; rule in `~/workspace/engine-lanjut-20261218/skills/map-timeline/ATURAN-AKTIF.md` (Subtitle row) | Code-drawn subtitle furniture | **Locked ep2+** (Skipper 2026-12-22): parchment plaque, double sepia rule, radius 8, Alegreya 24 px/1080p (replacing 40 px), reference 2-line box 515×71 px (total width ×1.30), max 2 lines × 42 characters, base y=1029, bottom-centre; hidden only during quote cards | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| T-09 | Map label hierarchy (territory / important city / ordinary city / troops / sea / river / event) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/SKILL.md` §"Hierarki label TERKUNCI"; engine `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/label_hierarki.py` | Label system (code-drawn text + glyphs) | **Locked ep2+** (Skipper 2026-12-21): spaced sepia territory labels along the territory axis (max 3/region frame, 2 tactical, none war); important city = round city pin besar gold ring [LOCKED 2026-12-26, castle disc superseded] + large serif label, faction shield above the country name; ordinary city = red dot + italic name (1.65× region); troop/route labels small in faction colour under the banner (1.30×); sea label italic, spaced, parallel to wave lines (1.25×, full alpha region); river italic blue following the course, format "Name R." (1.25× region); event label at the event point, faction serif with paper halo, registered as hard keep-out; region label scale 0.75×, tactical/war 1.0×. River/sea names come from episode data, not invented by the engine | Project-proprietary (font OFL 1.1; underlying Natural Earth river data licence not recorded in these sources) | [UNSELECTED — awaiting Skipper selection] |
| T-10 | Legend B — compact contextual legend | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py`; rule in `~/workspace/engine-lanjut-20261218/skills/map-timeline/ATURAN-AKTIF.md` (Legend row) | Code-drawn legend furniture | **Locked ep2+** (Skipper 2026-12-22): only symbols actually drawn in the shot; width exactly 272 px (same as inset), 20 px below the inset, region height 112 px; border identical to the subtitle plaque (radius 8, double sepia rule — floral border cancelled); Alegreya Bold 19 px title / Medium 18 px labels; no Shield entry; world level has no legend | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| T-11 | Inset panel + tab (parent-map inset) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py`; rule in `~/workspace/engine-lanjut-20261218/skills/map-timeline/ATURAN-AKTIF.md` (Inset row) | Code-drawn inset furniture | **Locked ep2+** (Skipper 2026-12-22): 272×154 px/1080p, top-right, 32 px from the inner border edge; real parent map (region=world, tactical=region, war=real tactical, micro=war; world has no inset); border identical to the subtitle plaque; tab Alegreya Bold 15 px. The larger data-sheet inset anchor is a separate test item (see `../data-sheets/CATALOG.md` D-14) | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| T-13 | Top act title with acanthus divider | `~/workspace/engine-lanjut-20261218/skills/map-timeline/ATURAN-AKTIF.md` (Judul atas row); renderer in `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/frame_furniture.py` | Code-drawn title furniture | **Locked** (Skipper 2026-12-22, 90% scale): centred `Act {act}. {Arc}: {Block} ({year})`, prologue/epilogue without Act/arc; acanthus ornament above the text, plain rule below, no side borders or rectangular panel; AlegreyaSC-Bold 31 px, y=62/1080p below the border; title zone is a keep-out for map labels; shown briefly at block start, then fades (timing in T-14) | Project-proprietary (font OFL 1.1; ornament T-18) | [UNSELECTED — awaiting Skipper selection] |
| T-14 | Year corner marker (year left after title fade) | `~/workspace/engine-lanjut-20261218/skills/map-timeline/ATURAN-AKTIF.md` (Judul atas row) | Corner year label | Rule **locked** (Skipper 2026-12-23: title fades, year stays top-left; war/micro shifted right of the compass); the numbers 3.0 s display + 0.5 s fade are **test, not locked** | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| T-15 | "AI generated" label | `~/workspace/engine-lanjut-20261218/skills/map-timeline/SKILL.md` (L6); `~/workspace/custom-skills/captions-overlay/SKILL.md` (Label AI) | Disclosure label | **Locked**: generated illustrations labelled "AI generated" on screen, apparent height at least 14 px at 1280 (22 px font), below that fails; collective faint label on act curtains; must not be covered by the subtitle band | Project-proprietary (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| T-16 | Reserved subtitle band 97 px (episode-1 frame v6.4/v6.5) | `~/workspace/custom-skills/captions-overlay/SKILL.md` §"Pilot 1204 / map-timeline" | Burn-in subtitle band | **Locked for episode 1** format: solid edge-to-edge 97 px band, two 22 px cream lines, Alegreya; max 2 lines, 42 chars/line, ≤20 chars/s, cue 1.0–7 s, phrase-boundary breaks, timing from measured VO onset; empty during act curtains and big silences, hidden during quote cards. Superseded for ep2+ by the plaque T-08 | Not recorded in source (font OFL 1.1) | [UNSELECTED — awaiting Skipper selection] |
| T-17 | Caption model drop / rail / embed + overlay law | `~/workspace/custom-skills/captions-overlay/SKILL.md` (v1.1.1) | Caption doctrine (general video, not map format) | Doctrine for non-map formats: filler dropped, verbatim rail as default lower-third, embed as scarce earned peak behind the subject; captions overlay the film, no reserved band — explicitly **replaced** by T-16/T-08 rules inside the map-timeline format | Not recorded in source | [UNSELECTED — awaiting Skipper selection] |
| T-18 | Acanthus divider ornament (`20261225-umum-typography-png-divider-acanthus-sepia.png`) | `~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/mapstyle/assets/divider-acanthus-sepia.png` | Generated ornament asset (single original) | **Locked** as part of T-13 (Skipper 2026-12-22 "Pakai ini saja"): generated once as an original work, not a copy of the reference image; text and position assembled in code so it repeats exactly | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |

**Total: 18 items** (7 font files, 11 text-furniture/label systems).

## Explicitly not carried as candidates

Recorded so they are not revived by accident; none of these is a
catalog item above:

- Subtitle B (classic cream outline) and C (ink halo) — not chosen
  2026-12-22; subtitle 40 px — replaced by 24 px.
- Floral border for legend/inset — cancelled 2026-12-22; legend and
  inset borders equal the subtitle plaque. (The floral border that
  remains locked is the thumbnail border; see
  `../rel-thumbnail/creator/rel-thumbnail-rules.md`.)
- Timeline bar / scroll under the frame ep2+ — removed 2026-12-22.
- Date-chip C3/C3c — deleted 2026-12-27 20:03 (Skipper: never locked); year chip = code red-blip 30s model, environment §1O.
- Alegreya Sans for ep2+ legend/inset — replaced 2026-12-22 by
  Alegreya at furniture sizes (T-05–T-07 remain episode-1 material).
- T-01/T-10 legend Alegreya Bold 19/Medium 18 + lebar 272 px
  (baris katalog v1 di atas = bukti sejarah, bukan aturan aktif)
  SUPERSEDED untuk permukaan legend: font isi legend
  Cormorant SC + Italianno [LOCKED Skipper 2026-12-26], aset
  legend pindah typography → environment [vonis Skipper 2026-12-28 18:31 WIB persis: "Pindahkan legend ke environment"],
  canonical environment §1A; ukuran px font baru [TEST].
