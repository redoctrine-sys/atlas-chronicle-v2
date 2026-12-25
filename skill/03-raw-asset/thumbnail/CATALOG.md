# Thumbnail — Raw Asset Catalog (Atlas Chronicle v2)

Classification only, compiled 2026-12-25 from the v1 thumbnail-engine
locked assets. No asset files are copied into v2 by this catalog. A
"locked" status below is the item's **v1** status; it does not select
the item for v2. Every item is
**[UNSELECTED — awaiting Skipper selection]** until Skipper picks it.

Licence: all items are project material under the v1 repository
`LICENSE` (`~/workspace/engine-lanjut-20261218/LICENSE`: proprietary,
all rights reserved). The floral border was generated new for the
project following the scale/model Skipper chose (not a code redraw,
not an old image with its centre erased); no third-party licence is
recorded for it in the v1 sources. The map example is a project
render; its v1 rule document mentions Natural Earth river lines, and
no licence for that underlying data is recorded in the thumbnail
documents — verify before any v2 selection that reuses the render
recipe.

The v1 flow these assets belong to (Skipper 2026-12-22): two locked
sources — (1) border + font as the **top layer**, exactly as-is, never
redrawn in code and never squashed; for a new episode the border is
regenerated from this reference with the year/city text and the
episode's power shield replaced; (2) still/map as the **bottom
layer**, full-bleed 1280×720, centre-cropped if the ratio differs.
Compose is a plain alpha composite; no box masking, no brushing over
a finished image. Final check at 320×180 (year, city name, event-city
label and red disc readable), Skipper's eye verdict before upload.

## Border assets (3)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| H-01 | Floral thumbnail border, locked (`20261222-umum-thumbnail-png-border-thumbnail-terkunci.png`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/border-thumbnail-terkunci-20261222.png` | Image asset, PNG RGBA 1280×720, transparent centre (centre alpha 0 verified), sha256 `0349a7fc110bc6b4c9d724d0459e48716abea4673db32b64005379b54d5fb6cf` | **Locked, mandatory reference asset** (Skipper 2026-12-22: "Simpan contoh border ini… Jadikan ini reference dan aset wajib"): floral border offset −30, small castle top, small figures bottom-left, slim top border, power shields bottom pressed left, no compass shield, font bottom-left. Top layer as-is; new episodes regenerate from this reference/model, design and proportions unchanged | Project-proprietary (generated for the project; no third-party licence recorded) | [UNSELECTED — awaiting Skipper selection] |
| H-02 | Border preview on cream (`20261222-umum-thumbnail-jpg-border-thumbnail-terkunci-preview-cream.jpg`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/border-thumbnail-terkunci-preview-cream-20261222.jpg` | Preview image | Locked-set preview for eye verdict | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-03 | Border preview on checker (`20261222-umum-thumbnail-jpg-border-thumbnail-terkunci-preview-checker.jpg`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/border-thumbnail-terkunci-preview-checker-20261222.jpg` | Preview image (transparency proof) | Locked-set proof that the centre is transparent | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |

## Map-requirement assets (2)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| H-04 | Thumbnail map requirement example (`20261222-umum-thumbnail-jpg-map-thumbnail-syarat-zoom-out-bulat-kecil20.jpg`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/map-thumbnail-syarat-zoom-out-bulat-kecil20-20261222.jpg` | Image asset, 1280×720, sha256 `0f1ebc0abea8b0aad01dd27faf8eaeff27294925ac9e2e3b84fb9029b4e0f899` | **Locked requirement example** (Skipper 2026-12-22): region-map base zoomed out ±1.4× from the 2000 km region view, rendered 2560×1440 down to 1280×720; no territory wash/border colour, no shield on the map; cream grading, hardened texture; only the event-city label is firm (Alegreya Bold), other labels mid-faint (country AlegreyaSC-Bold, sea, other cities Alegreya Italic) — fainter was rejected; other cities gold dots, event city a small red disc 46 px diameter at 1280×720, not a castle logo. Map is judged without the border first | Project-proprietary render (font OFL 1.1; Natural Earth river data licence not recorded in v1 thumbnail docs) | [UNSELECTED — awaiting Skipper selection] |
| H-05 | Thumbnail map 320×180 check (`20261222-umum-thumbnail-jpg-map-thumbnail-syarat-zoom-out-bulat-kecil20-cek320.jpg`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/map-thumbnail-syarat-zoom-out-bulat-kecil20-cek320-20261222.jpg` | Check image, 320×180, sha256 `bfacab87d762441b77e3ddd621775c3ae172f4217f1986242db57f4fe3958856` | Locked-set legibility check for H-04 | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |

## Locked result example, episode 1 (2)

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| H-06 | Composed thumbnail result, final (`20261222-umum-thumbnail-jpg-result-thumbnail-border-map-terkunci-final.jpg`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/result-thumbnail-border-map-terkunci-final-20261222.jpg` | Image asset, 1280×720, sha256 `4cdeddff4151975ec240bf051d2728e7ca0fc871ca8fe981c197bb3978e11d23` | **Locked result example** (Skipper 2026-12-22: "Kalau udah ini juga disimpan sebagai result"); engine reproduction verified byte-for-byte against it | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-07 | Composed thumbnail result, 320×180 check (`20261222-umum-thumbnail-jpg-result-thumbnail-border-map-terkunci-cek320.jpg`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/result-thumbnail-border-map-terkunci-cek320-20261222.jpg` | Check image, 320×180, sha256 `552c6d9d05119e45dbf36fe40bd255a718c3e551f9442cbe8357e9438c173ec2` | Locked-set legibility check for H-06; reproduction verified byte-for-byte | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |

## Configs, scripts and rule documents (7)

Supporting material for the assets above; classified here so the
recipe is not separated from the assets, not as raw assets themselves.

| # | Name | v1 source (exact) | Type | v1 status | Licence | Selection |
|---|---|---|---|---|---|---|
| H-08 | Map thumbnail config (`20261222-umum-thumbnail-json-config-map-thumbnail-terkunci.json`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/config-map-thumbnail-terkunci-20261222.json` | Config (scale, colouring, font, symbols) | Locked config for H-04 (Skipper 2026-12-22: save the config from the region-map base) | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-09 | Thumbnail engine config (`20261222-umum-thumbnail-json-config-engine-thumbnail-terkunci.json`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/config-engine-thumbnail-terkunci-20261222.json` | Config (source 1, source 2, compose, result, mandatory checks) | Locked config for the two-source flow | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-10 | Map thumbnail render script (`render_map_thumbnail_terkunci.py`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/render_map_thumbnail_terkunci.py` | Reproduction script | Locked-set script; episode-1 centre/labels/city are hardcoded (known gap for new episodes, recorded in H-14) | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-11 | Thumbnail compose engine (`thumbnail_engine.py`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/thumbnail_engine.py` | Compose script (alpha composite, JPEG quality 95) | **Locked flow** (Skipper 2026-12-22: "Oke. Simpan flow ini sebagai engine"); rejects a top layer that is not exactly 1280×720 and rejects the episode-1 border with a different bottom unless explicitly allowed | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-12 | Border rules document (`20261225-umum-thumbnail-md-readme-aturan-border-thumbnail.md`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/README-aturan-border-thumbnail.md` | Rule document | Locked rules for H-01 and the two-source flow | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-13 | Map rules document (`20261225-umum-thumbnail-md-readme-aturan-map-thumbnail.md`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/aset-terkunci/README-aturan-map-thumbnail.md` | Rule document | Locked rules for H-04 (grading values, font sizes/alpha, symbol sizes) | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |
| H-14 | Engine flow document (`20261225-umum-thumbnail-md-readme-engine-thumbnail.md`) | `~/workspace/engine-lanjut-20261218/engines/thumbnail-engine/README-engine-thumbnail.md` | Rule/usage document | Locked flow, usage, mandatory checks, and the cancelled cream-outline border edit (2026-12-22, not carried) | Project-proprietary | [UNSELECTED — awaiting Skipper selection] |

**Total: 14 items** (3 border assets, 2 map-requirement assets,
2 locked result images, 7 supporting configs/scripts/documents).

## Explicitly not carried as candidates

- Code-redrawn border — cancelled by Skipper ("Kok bordernya
  beda??"); the border is regenerated from the H-01 reference, never
  redrawn in code.
- Gold border edited to outline + cream fill — cancelled 2026-12-22
  ("Gajadi. Pakai ini aja udah cukup bagus"); the cream candidate is
  not in the locked set.
- Box masking / brushing over a finished thumbnail — forbidden by the
  locked two-source flow.
- Generic or compass shield in the border — the bottom power shield
  must be the shield of the country the episode discusses, checked
  for correctness.
