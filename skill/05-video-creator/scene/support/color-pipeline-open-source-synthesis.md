# Colour — open-source + beegnyc synthesis [TEST]

Concepts adopted as [TEST], tools not installed, no code copied.
Engagement checked 2026-12-25 on project/search pages.

| Source | Stars | Licence | Adopted concept | Lane |
|---|---:|---|---|---|
| OpenColorIO | ~2.2k | BSD-3-Clause | One declared colour config for the pipeline, target-screen transform named before judging colour; full ACES pipeline not adopted | creator |
| culori | ~1.3k | MIT | OKLCH/OKLab conversion + colour difference for numeric wash/palette comparison; JS dependency not adopted | review-qc |
| colour-science (`colour`) | ~2.7k | BSD-3-Clause | Python-side colour difference/appearance thinking if a checker is built | review-qc |
| beegnyc 11 (colour grading) | no licence file in source repo — study only | trial proposal | Order: management -> matching -> held highlights -> mute -> one pop hue -> grain off mid-tone; squint/skin/text/other-screen tests; slider numbers rejected | creator + review-qc |
| beegnyc 32 (map grammar) | no licence file in source repo — study only | trial proposal | Data colour: one hue darker = more, two hues = above/below middle; legend/source/year same position | creator |

Rejected: LUT/preset packs, look profiles from other channels,
emotion-to-colour tables, FABDEM-class NC data anywhere in the
base chain (map-creator pointer).
## Deepening 2026-12-25 [TEST]

| Source | Licence | Adopted concept | Lane |
|---|---|---|---|
| Okabe–Ito / Paul Tol / ColorBrewer / cividis | no formal licence (credit) / BSD-3 / Apache-style + attribution / CC0 | Red-green colour-vision simulation as a report on neighbouring-polity separation only; direct labels stay the backup identity channel | creator + review-qc |

Rejected in this deepening: any CVD palette replacing locked polity
colours or the wash-vs-parchment eye check; Rough.js-style hachure
costume over wash/border (effects/vfx home, leader-line test only).
