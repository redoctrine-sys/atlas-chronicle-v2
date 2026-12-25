# Camera — open-source + beegnyc synthesis [TEST]

Concepts adopted as [TEST], tools not installed, no code copied.
Engagement checked 2026-12-25 on project/search pages.

| Source | Stars | Licence | Adopted concept | Lane |
|---|---:|---|---|---|
| MapLibre GL JS | ~12.4k | BSD-3-Clause | Camera as centre+zoom with overridable easing (`easeTo`/`flyTo` shape): declaration format for continuous zoom, not the renderer | creator |
| deck.gl | ~14.9k | MIT | View-state transition thinking (interpolate centre/zoom, not pixels) | creator |
| anime.js | ~76k | MIT | Open tween alternative if a JS engine is adopted; stagger/spring vocabulary | creator |
| GSAP | ~32.7k | proprietary no-charge, NOT open source | Concepts only (velocity-matched exit); code/licence not adopted | — |
| beegnyc 32 (map grammar) | no licence file in source repo — study only | trial proposal | Same base+camera on return, zoom out before region change, one move per sentence, route drawn at sentence speed (route home: keyframe-curve) | creator + review-qc |
| beegnyc 24 (signaling) | no licence file in source repo — study only | trial proposal | Marker only on the next target; temporal contiguity — visual change fires on its word (measurement: audio-visual-sync) | review-qc |

Rejected: Mapbox GL JS (non-OSS licence since 2020), oversized
cursor, lens/shot-size dictionary as map grammar, never-stopping
continuous camera as default.
## Deepening 2026-12-25 [TEST]

| Source | Licence | Adopted concept | Lane |
|---|---|---|---|
| D3 `interpolateZoom` (Van Wijk & Nuij) | ISC (D3) | Centre + viewport width interpolated as one curved path; curvature `rho` (default √2) and start/end viewports declared, path duration scaled to the VO sentence | creator + review-qc |
| beegnyc case 05 | trial proposal, not an Atlas rule | Labels enter after camera settle; camera speed reported (peak zoom/pan rate) with no threshold until a sounded clip is verdicted | creator + review-qc |

Rejected in this deepening: speed ramp, whip pan and match cut as
map grammar; pitch-bearing/orbit/3D-globe camera (deck.gl/Cesium
class) against the locked flat map; punch-in/oversized
cursor/zoom-blur as defaults (stay test-only/rejected as before);
discrete zoom steps against locked continuous Vox zoom.
