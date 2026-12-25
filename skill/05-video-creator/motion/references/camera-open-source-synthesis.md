# Camera — open-source + beegnyc synthesis [TEST]

Concepts adopted as [TEST], tools not installed, no code copied.
Engagement checked 2026-12-25 on project/search pages.

| Source | Stars | Licence | Adopted concept | Lane |
|---|---:|---|---|---|
| MapLibre GL JS | ~12.4k | BSD-3-Clause | Camera as centre+zoom with overridable easing (`easeTo`/`flyTo` shape): declaration format for continuous zoom, not the renderer | creator |
| deck.gl | ~14.9k | MIT | View-state transition thinking (interpolate centre/zoom, not pixels) | creator |
| anime.js | ~76k | MIT | Open tween alternative if a JS engine is adopted; stagger/spring vocabulary | creator |
| GSAP | ~32.7k | proprietary no-charge, NOT open source | Concepts only (velocity-matched exit); code/licence not adopted | — |
| beegnyc 32 (map grammar) | — | trial proposal | Same base+camera on return, zoom out before region change, one move per sentence, route drawn at sentence speed (route home: keyframe-curve) | creator + review-qc |
| beegnyc 24 (signaling) | — | trial proposal | Marker only on the next target; temporal contiguity — visual change fires on its word (measurement: audio-visual-sync) | review-qc |

Rejected: Mapbox GL JS (non-OSS licence since 2020), oversized
cursor, lens/shot-size dictionary as map grammar, never-stopping
continuous camera as default.
