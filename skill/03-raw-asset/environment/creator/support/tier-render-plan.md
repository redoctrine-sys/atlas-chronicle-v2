# Tier render plan — plain base, separate layers

Decision: [LOCKED Skipper 2026-12-26 17:59 WIB] plain base with
separate layers (wash / label / compass as layers), zoom rendered in
tiers from DEM + vector with a 1,500 km proof still, masks only for
polities named in the VO. Canonical rule: `../environment-rules.md`
§1D (this file is the plan, not a second rule home). Script:
`../scripts/tier_render.py` (`plan` / `proof1500` / `render`).

## Why tiers (measured, 2026-12-26)

The then-locked world base was one 3840×2160 composite raster; a
1,500 km-wide frame centred on Baghdad (44.37, 33.31) was only
**156×87 native px** (9.62 km/px) in that raster, a **12.3×**
upscale to 1920×1080 (measured 2026-12-26). That raster and the
tier-proof still were deleted from the repo 2026-12-27 on
Skipper's order (§1L palet v4 is the locked recipe now; frame
world v4 is reference, not a tier). Scaling
the single raster therefore cannot carry the continuous zoom; each
zoom tier is rendered fresh from DEM + vector at full frame size.

## Layer stack (draw order, nothing baked into the base)

0. **Plain base tier** — parchment tan/sepia + DEM relief + coastline/
   rivers only. No wash, no territory/city/sea label, no compass, no
   border/title/subtitle/credit baked in.
1. **Wash-mask layer** — one alpha mask per polity, composited over
   the plain base; **only polities named in the VO of that beat**
   (§1D mask gate, `tier_render.check_mask_gate`). Unnamed neighbours
   stay plain parchment: no background wash.
2. **Border-line layer** — opsi C thick border §1M (T5 wash-edge superseded), never baked into the base (E8).
3. **Label layer** — territory/city/sea labels drawn per zoom band
   (§1A counts), damped dynamic scale; never baked.
4. **Banner/troop/shield** — per §1A (banner world–theatre, troop +
   leader shield war/micro, never together).
5. **Compass layer** — locked sketch compass rose alpha
   furniture (§1A, locked 2026-12-26), world zoom only then
   fade. Scale bar not used (Skipper 2026-12-26).
6. **Furniture** — torn border, plaques, subtitle, date card (fixed
   screen px, §1A).
7. **Credit layer** — Cliopatria CC BY 4.0 + Terrarium attribution
   text (§2 E3/E4), drawn, not baked.

War 350 km / micro 20 km stay locked generative bases (E11) reached
by clean cut; they are not tiers of this renderer. Episode-1 v4
(baked ocean labels + compass) stays locked for ep1 only.

## Tiers [TEST spans pending Skipper]

Each tier renders 3840×2160 plain base from Terrarium DEM (tile zoom
by the locked 1.5× frame-density rule, `terrarium.py`) + vector
coastline/rivers/borders, then layers 1–7 composite per beat. Zoom
swaps tiers at matched scale (no crossfade/dissolve); a tier is never upscaled past its native
span. Numbers from `tier_render.py plan` (Baghdad latitude):

| span km | °lon wide | km/px @3840 | Terrarium z min |
|---|---|---|---|
| 12000 | 128.99 | 3.125 | 6 |
| 6000 | 64.49 | 1.562 | 7 |
| 3000 | 32.25 | 0.781 | 8 |
| 1500 | 16.12 | 0.391 | 9 |
| 750 | 8.06 | 0.195 | 10 |

Span set and motion feel stay [TEST pending Skipper]
until he verdicts the 1,500 km proof still and a tier-rendered still
at the same span. No proposal number here is locked.

## Inputs — keadaan 2026-12-26, basi sebagian

Panel DEM sekarang dirender (`render_panel_dem.py`, environment-rules).
Daftar di bawah berlaku untuk `tier_render.py` lama saja.

`tier_render.py render` refuses (exit 2) while any of these is
missing; nothing is fabricated or downloaded by the script:

- `cliopatria.geojson` — Cliopatria borders (CC BY 4.0); the 1258
  renderer reads it from outside the repo (`PETA_PROD_1204`).
- Natural Earth coastline/rivers vector (public domain).
- Terrarium DEM tiles per tier tile-zoom (fetched per project, E3;
  no stored cache assumed).
- Plain base tiers themselves — BELUM ADA; the locked framed/dasar
  PNGs are composite reference look, not plain bases. The old
  `--polos` mode still bakes wash + sea labels + credit, so it does
  not satisfy §1D either.
- VO polity list per beat (mask-gate input; comes from script/VO
  stage, not invented here).

## Build order

1. Secure inputs above into the repo (licence + attribution recorded
   in `result/MANIFEST.json` per asset-manifest contract).
2. Render plain tier at 1,500 km span (Baghdad centre) + wash/label/
   compass layers for VO-named polities only; still beside the
   2026-12-26 proof still for Skipper's eye verdict.
3. Implement `tier_render.py render` body (DEM hillshade aligned to
   parchment grade, vector stroke widths per tier, mask gate wired
   to the VO list); diff against the locked reference manifest (§4),
   colour included — only the ordered dimension changes.
4. Remaining tiers + continuous zoom; numeric bands locked only by
   Skipper verdict, then §1/§1A [TEST] notes are updated.
