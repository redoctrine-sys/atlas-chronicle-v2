# Open-source synthesis — environment [TEST pending Skipper]

Concepts adopted, tools not installed, nothing downloaded, no tiles
fetched by this selection. Engagement checked 2026-12-25.

| Source | Engagement | Licence | Adopted concept | Lane |
|---|---|---|---|---|
| MapLibre GL JS | official project, BSD-3-Clause | BSD-3-Clause | continuous-zoom mental model: one world, zoom as a continuous variable, style layers by zoom band — concept only, Atlas renders offline frames | creator |
| Cliopatria / Seshat | dataset in v1 use | CC BY 4.0 | per-year snapshot + attribution (already E4) | creator |
| Natural Earth | official | public domain | coastline/rivers (already E5) | creator |
| AWS Terrain Tiles (Terrarium) | official open data | per-constituent (see rules §2) | DEM hillshade/tint (already E3) | creator |
| Pillow | ~14.1k stars | MIT-CMU | deterministic base diff/hash proof vs locked manifest | review-qc |

Rejected: FABDEM (CC BY-NC-SA, non-commercial), Copernicus GLO-30
(v1 lock says not used), live tile/style services as production
dependency (offline deterministic render + attribution control),
modern border datasets as historical borders.
