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

## Furniture on continuous zoom — locked

- [LOCKED Skipper 2026-12-25 10:28-10:29] Region/tactical frame
  categories are deleted (home: `04-shot-plan` shot-rules,
  pointed to here).
- [LOCKED Skipper 2026-12-26 13:46 WIB] Furniture per zoom is
  locked (canonical home 03-raw-asset/environment §1A, pointed to
  here, not restated): no permanent inset/legend under continuous
  zoom, conditional brief inset+legend after the war/micro cut
  then fade; banner world-to-theatre only, troop+leader shield
  war/micro only, never together, no morph; dynamic damped
  banner/shield/label scale, furniture fixed screen px, threshold
  fades. Geometry numbers below stay as locked; numeric zoom
  bands stay [TEST pending Skipper].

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
  (war/micro: date card instead of the year — furniture per zoom
  [LOCKED Skipper 2026-12-26], home environment §1A). Title timing
  numbers (3.0 s + 0.5 s fade) are [TEST], not locked.
- [LOCKED Skipper 2026-12-26] Scale bar REMOVED (never drawn, any
  zoom); compass world/continuous-zoom only, never war/micro.
  Furniture per zoom canonical home: 03-raw-asset environment §1A.
  Inset/legend conditional after a war/micro cut, then fade —
  never permanent. Banner world-theatre only, never with troops.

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
  whole world shrunk. Inset behaviour per zoom is locked
  2026-12-26 13:46 (environment §1A): no inset at
  regional/tactical-equivalent zoom; conditional brief inset after
  the war/micro cut, then fade. Inset parent = wider zoom framing
  of the same base; numeric bands [TEST].

## Labels, shields, banners

- [LOCKED 2026-12-21] Label hierarchy locked in v1 (region/city/
  river/sea ranks); zero label overlap, labels never cover their
  own pin/location, a polity label never sits on another
  polity's wash, one name per place per frame (no duplicate base
  label + active tag). Label colour is fixed §1H/§1L,
  drawn above wash (§1N) — never follows wash colour.
- [LOCKED 2026-12-22] River labels `Name R.` on a smooth curve,
  shown only where the river line is visible; sea labels sit in
  water, maximising distance from coast, collision-free.
- [LOCKED Skipper 2026-12-26] Important-city mark is the round
  city pin besar with gold ring (home 03-raw-asset/city-pin;
  castle disc superseded 2026-12-26, not drawn). Micro city-name
  label sits near its city (anchor at
  the plan edge, rect within 72 px at 1920 width, 2026-12-23).
- [LOCKED Skipper 2026-12-26, home 03-raw-asset/shield
  shield-rules] Shield = the locked flag/CoA CK3-EU4 game asset
  itself per party (shield-shaped alpha from coa/, EU4 flag
  where CK3 has no such title), shown 50×61 at 1080p with
  dynamic damped scale per zoom (§1A); the same locked CoA
  serves leader shield war/micro, banner-nama CoA layer, card/
  data shield and country/city name-label shield — not a plain
  dynasty-colour token (superseded). A party with no flag/coa
  asset is reported missing, never invented: no plain shield,
  no default cross, no generic crescent. Dual credit mandatory
  (fan source ck3db.com/eu4db.com + Paradox Interactive mention,
  template flag-rules); a game CoA recorded BELUM VERIFIED in
  shield.py is not claimed as verified period arms.
- [LOCKED Skipper 2026-12-26 13:46 WIB, environment §1A] Banner
  marks troop units at world-to-theatre zoom only, shown when the
  shot declares acting troops; troop block + leader CoA shield at
  war/micro only; banner and troop never together, no morph (the
  change is the clean cut into war). Region/tactical-only banner
  is superseded with those categories.

## Data sheets

- [DELETED Skipper 2026-12-28 18:08 WIB "Hapus"; superseded]
  Panel set variation 3 (T3 figure, P3 event+consequence, A3
  numbers hedge-first, formerly [LOCKED 2026-12-23]) is dead:
  not a layout choice, not a style reference. Active forms are
  the sepia scroll and kartu tokoh (data-sheets §6–§9); gate
  and renderer reject card_type/model T3/P3/A3. Year chip code
  red-blip §1O remains. Vox-classic data-sheet model is
  [TEST 2026-12-24] and does not replace the locked scroll/
  kartu-tokoh forms.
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
