# Keyframe & curve rules — Atlas Chronicle

Single canonical home for data-driven effect and curve rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/keyframe-curve-superseded.md`, one line each.

Status honesty: the effect system is [TEST 2026-12-24, Skipper's
order to build it data-driven; feel awaiting his eye on sequential
frames, then a sounded clip]. Numbers below are test proposals,
not Skipper's numbers, except where marked [LOCKED].

## Root principles

- [TEST 2026-12-24] **Effects are driven by data, not pasted on.**
  Territory split = mask + growing border line + two-sided wash
  opsi C (§1M). Labels over plain terrain claiming a split is a
  pasted label and FAILs (v1 failure B21-02). No driving data,
  no effect; the shot plan may not name it.
- [TEST 2026-12-24] Every effect answers three things: what
  changes, where it comes from, what feeling it carries. A beat
  that cannot answer is cut or replaced by still/data sheet.
- [TEST 2026-12-24] Fraction 0->1 runs on the VO trigger word
  named in the shot plan (zoom on place word, still on event
  word — camera). Animation running on its own without a trigger
  word is decoration and FAILs declaration check (false claim).
- [TEST 2026-12-24] One lit point: the territory/party the VO
  names stays saturated, others dim. Two large effects in one
  beat WARN in the tells check [TEST].
- [LOCKED, date unknown] Locked assets are moved, not redrawn:
  wash opsi C §1M, torn border, Alegreya,
  inset/legend geometry (homes: color-pipeline, layout).
  Animation moves the locked layer; it does not restyle it.

## Effect vocabulary (declaration contract)

- [TEST 2026-12-24] Territory from mask: `split`, `merge`,
  `wash-reveal`, `hatch-grow`, `dim`, `border-morph`,
  `border-chase`. Split order is mandatory: whole mask -> border
  line grows -> two washes grade apart -> side labels only after
  the split completes. Wash-reveal grows from the narratively
  named origin (capital, entering army, landing port) with the
  opsi C final state (§1M: thick border + tint 0.20, level
  dunia tint saja tanpa border); reveal sesudah kamera settle,
  giliran bergantian sesuai VO lalu hilang beberapa detik
  setelahnya (§1M deklarasi reveal/giliran/hilang); reveal
  front may grade, final frame may not be peak/fill gradient. Hatch grows from the claiming side. Dim is staging,
  not recolouring: base colour returns whole next beat. Border
  morph resamples point counts first; only real dataset snapshots
  morph as fact, anything else is a correction mask marked
  schematic. Border chase runs one circuit then stops; repeating
  pulse WARNs [TEST].
- [TEST 2026-12-24] Routes: `route-draw`, `arrow-grow`,
  `trail-fade`. Route timing/fade behaviour is owned by rigging-rules
  (route speed follows the sentence; finished route fades only
  when a comparison needs the frame) — this file owns only the
  curve/token side, and the 1.6 s wash/route token below never
  overrides word timing.
- [TEST 2026-12-24] Marks: `pin-drop` (small overshoot, then
  still; continuous pulse WARNs [TEST]), `label-stagger` (labels in VO
  mention order, zero overlap remains layout's gate),
  `leader-grow` (line first, card after),
  `contact-pop` (overshoot mark at contact; contact truth is
  constraint's gate). `fire-pulse`/`api-berdenyut` SUPERSEDED:
  api dihapus semua termasuk Baghdad [LOCKED Skipper
  2026-12-27], never declared or rendered.
- [TEST 2026-12-24] Data sheet: `container-fill` (empty
  container first, content enters on its spoken word; content
  before its word is a visual spoiler and FAILs), `highlight`
  (one phrase lit at a time, following the claim), `counter`
  (number climbs to its value and is paid off in-block;
  unverified numbers are never countered as exact fact),
  `waterfall` (rows enter in VO order, not simultaneous fade).
- [TEST 2026-12-25] Not yet in the v1 beat dispatcher and marked
  [NOT IN ENGINE] until connected: contact overshoot in the beat
  path, rout in the beat path (rout exists in troop movement,
  rigging), punch-in, parallax, graphic cadence, boiling
  linework. Shot plans may not claim them as rendered.

## Curves and duration tokens

- [TEST 2026-12-24] Easing by role: enter ease-out, exit ease-in,
  move ease-in-out, overshoot only for emphasis (contact, pin).
  Linear is dead except genuinely mechanical loops. One clock for
  all effects; easing applied exactly once (double smoothing is
  a defect found and fixed in v1).
- [TEST 2026-12-24] Token curves: ease-out cubic-bezier(0,0,0.2,1),
  ease-in (0.4,0,1,1), ease-in-out (0.4,0,0.2,1); named
  expo/quint/back/sine variants per role. Duration tokens by
  kind: label 0.25 s, pin 0.45, leader 0.6, wash/route 1.6,
  split/merge/morph 2.0, drift 3.5; label stagger 0.12. Duration
  scales with travel distance up to +50%; exit is 70% of
  entrance. A beat duration far from token (<0.4x or >2.5x)
  needs a written `alasan_durasi` or WARNs in tells.
- [TEST 2026-12-24] Anticipation before a large action and
  designed stillness before the climax are effects, not
  emptiness; stillness is the written reason for the empty-map
  limit (camera), named in the shot plan.

## Tells and anti-slide

- [TEST 2026-12-24] Tells catalogue, one hit WARNs and is
  reported before Skipper: pasted label, linear easing, two large effects in one
  beat, effect without trigger word, inset over still, circular
  wash, continuously pulsing pin/chase, invented duration.
- [TEST 2026-12-24] Anti-slide: same map two beats running
  without effect/move is a slide and WARNs [TEST]. One continuous world,
  camera really moves, subject persists, text lives in the scene,
  background never still without a reason.
- [TEST 2026-12-24] New effect/style: style brief first (three
  concept candidates, one recommendation, palette with a source
  per colour), variants side by side at fraction 0/0.5/1, generic
  first idea struck before building. Outside references lend
  rhythm/energy/motion language only, never palette/font/layout.

- [TEST 2026-12-25] Effect names map to one explanatory-motion
  grammar (Manim vocabulary as concept, MIT): Create = route-draw /
  leader-grow / border-chase; Transform = split / merge /
  border-morph (shared dimension required, else cut — flubber
  concept, MIT); Indicate = highlight / one lit point (a single
  emphasis that settles, never a continuous pulse); Fade = dim /
  trail-fade. Grammar verbs are vocabulary only: route-draw +
  highlight (one lit point) is not two large effects and does not
  WARN on that ground.
- [TEST 2026-12-25] Counter digits are tabular with final width
  reserved before counting (beegnyc 35 trial): no width jitter, no
  overshoot past the spoken value on serious numbers, separator
  fixed. Hedge-first A3 rule is unchanged: an unverified number is
  never countered as exact fact.


## Stepped annotation [TEST]

- [TEST 2026-12-25, Opus+Gemini four-style review, Skipper order
  21:28 WIB; priority 3 of 4] Stepped annotation is limited to
  the appearance and progression of simple shapes only: a line
  grows, a circle closes, a highlight steps on. The underlying
  map, camera zoom, and troop movement stay continuous; stepped
  timing never applies to them.
- [TEST 2026-12-25] The Vox gradual-run median (1.2 s measured)
  is evidence, not a rhythm to lock to: step timing follows the
  VO trigger word and the label reading floor, never a copied
  donor cadence. No numeric step gate.
- [TEST 2026-12-25] Risk recorded: on Atlas texture (edge
  density 0.092, about 8x Vox flat graphic) a stepped shape can
  read as a dropped frame or render bug. A stepped variant that
  reads as a defect at phone size fails the test by Skipper's
  eye, however correct its timing table is.

## Forbidden

- Naming an effect in a shot plan by adjective ("schematic
  split") instead of the exact visible change and trigger word.
- Claiming an effect the frames do not show; caption claiming
  movement the sequential frames do not contain.
- Copying donor code without a licence check; unlicensed donors
  inspire concepts in our own words, mechanics import only from
  MIT/BSD sources and are marked in place.
