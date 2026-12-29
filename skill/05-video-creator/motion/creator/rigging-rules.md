# Rigging rules — Atlas Chronicle

Single canonical home for troop/ship movement-rig rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/rigging-superseded.md`, one line each. The five war-model
profiles live in `support/rigging-rig-profiles.md`.

Status honesty: the five rigs and the anti-stiff rig are
[TEST 2026-12-23, Skipper's order to build, feel awaiting his
verdict]. Their numbers/names are proposals, not locks. Locked
assets they move (blocks, logos, shields, gradient arrows, single
generative ship, furniture) do not change because a rig moves them.

## Shared data contract

- [TEST 2026-12-23] One war model per moving battle shot:
  `open_plain`, `open_plain_terrain` (terrain A–D), `naval`,
  `castle`, `micro`. Choose the model before writing data;
  without a model, plain group movement applies and the two
  systems are not mixed in one shot.
- [TEST 2026-12-23] Data: squads (`regu`: id, side, block
  indices, origin), phases (`fase`: squad, action, route,
  start/end, formation/arrow/heading/target), contacts, terrain
  zones, wind. Times are seconds from shot start or
  `{word, offset}` bound to VO word timing; word timing without
  measured word timestamps is an estimate and is declared as one
  (measurement home: `../../sync`).
- [LOCKED 2026-12-23] Every route/time carries a source or the
  mark `[BELUM VERIFIED] schematic`; an invented route presented
  as exact is forbidden. Contact/split only when point and sides
  exist in data; no block or location is invented for animation.
- [TEST 2026-12-23] Final movement phase returns to the locked
  static end frame (`pos_frac`), except rout and boarding, which
  are still moving when the shot ends. Route arrows grow first,
  columns move, sector arrows replace route arrows on arrival.
- [LOCKED, date unknown] Blocks stay upright facing camera;
  rotation along travel direction is not imitated from reference
  clips. [Superseded for war/micro beats with `langkah` or
  `gerak_peta`, Skipper 2026-12-29 17:10 WIB: blocks face their target;
  rule in troop-rules "Arah hadap".] Morph into points only at contact/rout. Ships are never
  points and never rotate (naval profile).
- Acting-troops/vassal/contact appearance law is owned and
  judged by `../../motion` (G-CONSTRAINT); the rig takes it
  as an input condition and does not restate it.

## Anti-stiff rig

- [TEST 2026-12-23, default off] Anticipation, follow-through,
  staggered departure, column stretch, arc into slot,
  split-regroup, contact push/wave. Installed in v1 default-off;
  not used in production data before Skipper verdicts the proof
  clip. Blocks stay rigid and upright before contact — squash
  acts on spacing between blocks, never on unit shape. Head of
  column still starts and last block still arrives on the VO
  word; end position stays `pos_frac`.
- [TEST 2026-12-23] Push/wave/regroup/split are story claims:
  only when VO or source says so. Unknown rig keys and
  out-of-range values are rejected by the executor gate, not
  silently ignored.

## Unit marks the rig moves

- [LOCKED 2026-12-21] War/micro units: small round wash-colour
  blocks moved by code, outline unit logo (infantry none), solid
  leader shield replacing the unit logo at its position.
  Gradient-A arrows, five types: attack solid gradient, flank
  thin curved gradient, retreat dashed+gradient, rout hollow
  reverse gradient, shot growing dot. At most 2 arrows per side
  at once [TEST 2026-12-23].
- [LOCKED Skipper 2026-12-26 16:51 WIB] The single generative
  ship alpha PNG is the locked naval unit asset (asset home
  03-raw-asset/ship: `20261226-umum-ship-single-generatif-alpha.png`,
  plain sail, no logo/CoA; a fleet places this one ship). Ship v4
  is [SUPERSEDED + DELETED 2026-12-26] and must not be required or
  used. Naval shots without a ship unit fail the gate; the gate
  checks `sektor.kapal` presence/truthiness only, never a v4
  faction name.
- [LOCKED 2026-12-23] Micro: 20 km zoom, troop block scale 0.70,
  logo scale 0.85, flat top-down castle plan (footprint walls,
  square towers, gate, roof blocks, roads, flat bridge) at any
  zoom; garrison tight to the inner wall, never floating in the
  town centre; town centre stays clean.

- [TEST 2026-12-25, beegnyc 32 trial] Route/column speed follows
  the sentence: a route finishes drawing on its destination word, a stop
  dot + label lands when the place is spoken, and the finished
  route fades only when a comparison needs the frame. Speed is
  derived from word timing, never a fixed px/second token.
  Acting-troops law is unchanged and owned by constraint: this
  speed rule never draws an idle non-contact garrison to fill a
  route.

## Forbidden

- All blocks moving in unison, or one side moving as one slab.
- Morph outside contact/rout; rotating blocks to travel
  direction (except troop-rules "Arah hadap"); feigned retreat without a pursuer; rout without
  contact; breach/sortie that is not in the source.
- Crossing walls except at gate/breach, crossing rivers except
  at drawn bridge/ford, ships on land or in narrow rivers.
- Drawing a new fortress, wall crack, or catapult without a
  locked asset — movement and arrows only.
