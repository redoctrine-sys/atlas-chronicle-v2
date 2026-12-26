# Rel Timeline review checklist

Locked model: collage v7 [LOCKED Skipper 2026-12-26 09:29 WIB],
rules in `../creator/rel-timeline-rules.md`. A render that breaks
a locked item fails; the script refusing to write is a fail to
fix in data/layout, never a check to weaken.

- Layers: locked plain parchment background, blurred-brush wash
  map multiply, generative gradient old-style font multiply;
  per episode only the font regenerated, text verified letter by
  letter; no patched layer.
- Title in the top left corner, letter pixels 15 px from the
  parchment safe edge left and top, no letter clipped, clear of
  stills and descriptions; font layer unscaled, lines not
  re-aligned.
- One thin rail per arc, not dominant, below frame centre, arc
  labels small at left; each leader line and node matches its
  arc colour and lands on that arc's rail. Whole composition
  shifted up about 20% as one unit (`GESER`), at least 20 px
  clear of the title's letter pixels.
- Still count equals prologue + blocks + epilogue in the current
  script, labelled PROLOG / BLOK n / EPILOG; deleted parts have
  no still; dates and captions from the script.
- Collage: upright or square stills, never landscape, crop still
  shows the block's subject; stacks rise and fall irregularly,
  not two tidy rows; top of frame open except the title.
- All stills the same width (`LEBAR`), lined up on one column
  grid above and below the rails; heights vary by ratio.
- Negative space between neighbouring stills exactly 5 px
  (`CELAH`), side by side and stacked; only leader lines cross
  it; year dividers stop short of stills, never inside a gap.
- Descriptions borderless on the parchment, small font (date 14,
  caption 13, label 11 px at 2048 px), each reads as belonging
  to its own still; no leader line crosses text.
- Every leader line ends in a round dot centred 10 px inside
  the rail-facing border of its own still, no arrowheads, never
  mid-image; rail end a round ring node; in stacks the outer
  line crosses the inner still and is not mistaken for the inner
  still's own.
- Alpha PNG and composite both rendered by
  `creator/scripts/rel_timeline_collage.py`; rerun reproduces
  the same files; placeholder or borrowed stills named in the
  report (Baghdad: PROLOG borrows Blok 5, Blok 22 still outdated).
- Skipper eye verdict on proof clip before production use; rail
  travel checked against the locked design, not v1 habit.
