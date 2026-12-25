# Colour — open-source + beegnyc synthesis [TEST]

Concepts adopted as [TEST], tools not installed, no code copied.
Engagement checked 2026-12-25 on project/search pages.

| Source | Stars | Licence | Adopted concept | Lane |
|---|---:|---|---|---|
| OpenColorIO | ~2.2k | BSD-3-Clause | One declared colour config for the pipeline, target-screen transform named before judging colour; full ACES pipeline not adopted | creator |
| culori | ~1.3k | MIT | OKLCH/OKLab conversion + colour difference for numeric wash/palette comparison; JS dependency not adopted | review-qc |
| colour-science (`colour`) | ~2.7k | BSD-3-Clause | Python-side colour difference/appearance thinking if a checker is built | review-qc |
| beegnyc 11 (colour grading) | — | trial proposal | Order: management -> matching -> held highlights -> mute -> one pop hue -> grain off mid-tone; squint/skin/text/other-screen tests; slider numbers rejected | creator + review-qc |
| beegnyc 32 (map grammar) | — | trial proposal | Data colour: one hue darker = more, two hues = above/below middle; legend/source/year same position | creator |

Rejected: LUT/preset packs, look profiles from other channels,
emotion-to-colour tables, FABDEM-class NC data anywhere in the
base chain (map-creator pointer).
