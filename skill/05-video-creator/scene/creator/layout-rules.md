# Layout rules — Atlas Chronicle

Single canonical home for frame-layout geometry.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/layout-superseded.md`, one line each.

Geometry lives here; font files, plaque style, and subtitle style
live in 03-raw-asset/typography (pointed to, never restated). Numbers are at 1920×1080 unless
stated.

## The Vox tension, recorded not resolved

- [LOCKED Skipper 2026-12-25 10:28-10:29] Region/tactical frame
  categories are deleted (home: `04-shot-plan` shot-rules,
  pointed to here). Furniture that was locked
  per category — inset parent chain, legend, banner icons —
  therefore has no category to attach to on continuous-zoom
  frames. **Which locked furniture rides a zoom frame, and at
  what zoom, is pending Skipper's verdict** (audit 2026-12-25:
  locked assets proposed per unit from the VO line, not fitted
  blindly). Until then: furniture numbers below remain locked
  for the frames that still exist (world, war, micro, data
  sheet), and a zoom frame carrying furniture declares each item
  in shot data as a test proposal. Neither silently dropping nor
  silently keeping the furniture is allowed.

## Border and frame

- [LOCKED 2026-12-22] Torn book-plate border: the border tears
  with the plate, pure white outside the tear, soft gradient
  outline; no separate edge line/wash. World frame has no oval
  globe border; sea colour runs unbroken to the frame edge.
- [LOCKED 2026-12-22] No timeline bar/scroll in episode-2+ frames;
  the timeline exists only inside Rel Fullscreen transitions
  (home: `../../effects`).
- [LOCKED 2026-12-23] Title top-centre `Act {act}. {Arc}: {Block}
  ({year})` (prologue/epilogue without act/arc), acanthus divider
  above the text only, 90% scale, never squashed; title shows at
  block start then fades, leaving the year in the top-left corner
  (war/micro: year shifted right of the compass). Title timing
  numbers (3.0 s + 0.5 s fade) are [TEST], not locked.
- [TEST 2026-12-25] Compass and scale-bar final form/timing were
  still unlocked at the last v1 record (micro scale bar 0–2–4 km
  exists); they are declared per shot, not assumed.

## Inset and legend

- [LOCKED 2026-12-22] Inset 272×154 top-right, 32 px from the
  inner border edge, showing the real parent map; legend B
  compact and contextual (only symbols drawn in that shot),
  width exactly 272, 20 px below the inset, no Shield entry;
  world frame has no legend. Border of both matches the subtitle
  plaque (style home: typography).
- [TEST 2026-12-24] Inset anchor lives on data sheets; stills are
  clean (no inset over a still), preceded by a zoom to the place
  (camera). Data-sheet inset is a readable region crop, not the
  whole world shrunk. On continuous-zoom frames the inset parent
  is a wider zoom framing of the same base [TEST pending
  Skipper]; war inset parent was the deleted tactical frame and
  is likewise pending re-homing — declared per shot until
  verdicted.

## Labels, shields, banners

- [LOCKED 2026-12-21] Label hierarchy locked in v1 (region/city/
  river/sea ranks); zero label overlap, labels never cover their
  own pin/location, a polity label never sits on another
  polity's wash, one name per place per frame (no duplicate base
  label + active tag). Label colour follows the wash of the
  polity it names.
- [LOCKED 2026-12-22] River labels `Name R.` on a smooth curve,
  shown only where the river line is visible; sea labels sit in
  water, maximising distance from coast, collision-free.
- [LOCKED 2026-12-22] Important-city mark is a castle disc only,
  no ring. Micro city-name label sits near its city (anchor at
  the plan edge, rect within 72 px at 1920 width, 2026-12-23).
- [LOCKED 2026-12-22] Shield token 50×61; charge/emblem only when
  verified for that entity and date, otherwise a plain shield in
  the documented dynasty colour. No default cross, no generic
  crescent. Light shield fields carry a dark sepia outline for
  contrast (2026-12-23).
- [LOCKED 2026-12-23, category deleted 2026-12-25] Banner troop
  icons were region/tactical only, shown when the shot declares
  acting troops. With those categories deleted, banner use on
  zoom frames is pending Skipper verdict; war/micro/world have
  no banner (unit blocks + outline logo + solid leader shield,
  home: `../../motion`).

## Data-sheet panels

- [LOCKED 2026-12-23] Panel set variation 3: T3 figure (portrait,
  name, shield 50×61 aligned with title), P3 event+consequence,
  A3 numbers hedge-first, C3c date chip. Vox-classic data-sheet
  model is [TEST 2026-12-24] and does not replace the locked set.
- [TEST 2026-12-24] Fullscreen vs panel follows amount of
  information: much detail fullscreen, little detail as a panel
  over map/still. Small generative vignette allowed, never fully
  generative. Panel content timing (empty container fills on its
  VO word) lives in `../../motion`.
- [LOCKED, date unknown] A panel/still never covers the event
  point or hard subjects (event pin, contact point, arrows,
  shields/troops); placement is dynamic per shot.

- [TEST 2026-12-25] A polity label anchor starts from the polygon's
  pole of inaccessibility (polylabel concept: the interior point
  farthest from the outline, not the centroid) when wash geometry
  exists; the pole distance is recorded in shot data as the label's
  readability margin. The pole is a candidate, not a lock: hierarchy,
  zero overlap, never on another polity's wash, and never covering its
  own pin (locked above) still win, and a hand-moved anchor records
  why. No wash geometry, no pole claim.
- [TEST 2026-12-25, beegnyc case 05 trial] Label reading floor is
  owned by 04 shot-rules (both candidate formulas recorded per
  label, never averaged); layout only checks the plaque keep-out
  below. A label that leaves
  before its reading time is reported, not failed, until a sounded
  clip is verdicted. Subtitle plaque keep-out is part of the label
  rect set: no label/furniture rect intersects the plaque rect.

## Forbidden

- Baked labels in a base map; manual label erasure/patching
  (patch = FAIL, base home is the map-creator pointer).
- Floral legend/inset border (cancelled 2026-12-22), legend
  width 304, inset 340×192, city/event rings, subtitle 40 px —
  superseded numbers, see `support/layout-superseded.md`.
- Caption drop/rail/embed overlay model (captions-overlay donor)
  for Atlas subtitles; subtitle placement is the locked plaque
  (typography style, assembly gate).
