# State-machine rules — Atlas Chronicle

Single canonical home for shot/beat state and transition rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/state-machine-superseded.md`, one line each.

States: `map`, `still`, `data-sheet`, `rel`, `quote`. A sequence
is data; an undeclared state or transition does not render.

## Rel Fullscreen transitions

- [LOCKED Skipper 2026-12-23] Rel transition grammar (every
  block change, sequence, five-input checklist, JN over rail
  movement, silence/quote placement): home `04-shot-plan`
  shot-rules; JN content home `01-script` script-rules;
  executor `07-assembly`. All pointed to here, never restated.
  State consequence only: `rel` is a legal declared state
  between block states, and an undeclared transition into or
  out of it does not render. The timeline exists only inside
  this transition, never as a frame bar (layout).
- [LOCKED Skipper 2026-12-23] Rel background is one whole
  parchment sheet (not a split book, not clean white) with faint
  map/compass, regenerated whole per episode with the episode
  title inside the generation, style/position/hierarchy matching
  the locked reference. Patching/stacking title or elements over
  the generated background is forbidden.
- [LOCKED Skipper 2026-12-23] The rail stays clean: no year
  numbers on/in the rail, small nodes only; year lives in the
  small caption under the still (year + short description from
  the script).
- Quote placement conflict, PENDING Skipper, not decided here:
  `01-script` allows a verified quote only at an act boundary;
  `04-shot-plan`/`07-assembly` also allow the heaviest punch.
  Until he rules, the state machine declares whichever the shot
  plan records and G-STATE reports the conflict; neither reading
  is presented as settled. Subtitle hides only while a quote
  card shows (assembly gate).
- [SUPERSEDED Skipper 2026-12-29 10:37 WIB] The 1.4 s limit for
  entering the map after the fullscreen still is dropped; order and
  timing of block openings: rel-timeline-rules "Pembuka blok". Pending Skipper verdict, not
  decided here: map-entry style (push-in + clean cut is the
  current default), rail visible over the fullscreen still,
  non-verdict phase durations (zoom-out/hold/zoom-in/layang/
  zoom-still), and whether a block opens on a data sheet or a
  still (Rel checklist item 5, 04-shot-plan shot-rules, PENDING; G-STATE warns
  on rel -> data-sheet until verdicted).

## Information-beat states

- [TEST 2026-12-24, Skipper approved the trial] The visual unit
  is the VO information beat: map fullscreen, brief orientation,
  temporary keymap background, or absent; still clean preceded
  by location zoom; inset only on data sheet (layout/camera).
  One main visual per beat; four-question test (relation,
  visible, new, removal) decides the state. Percentages are
  audit, never quota. Beat existence/content is 04-shot-plan;
  this skill owns only the legal state sequence it produces.
- [TEST 2026-12-23] Cut/scene trial rules (Block 4): beat bound
  to VO word, panel minimum holds, still-dominant keymap limits,
  flashback caption without unverified year. Trial until a
  sounded clip is verdicted; numbers live in the shot plan
  declaration, not as locks here.
- [TEST 2026-12-25] Transition purpose is declared per join
  (continuity, place/time move, cause-effect, reveal, emotion,
  punctuation, hide-cut — beegnyc trial taxonomy). A join whose
  purpose cannot be written is decoration and is reported; the
  join returns to a clean cut (Rel only at a block change,
  locked). Canonical join reason is 04 `transisi_masuk.alasan`
  {info-baru, ikut-gerak, orientasi, napas}; this taxonomy is a
  reading aid, not a second vocabulary to declare.

## Phase sequences inside a state

- [TEST 2026-12-23] Rigging phase order per war model is owned
  by rigging profiles; this skill only requires phases to be an
  ordered declared sequence with no overlap and a legal end
  state (locked frame, or rout/boarding still moving).
- [TEST, date unknown] Seam ledger: every join records outgoing
  direction, incoming direction, and purpose; the ledger is
  checked, not remembered (motion-doctrine concept, downgraded
  from gate to test record).

- [TEST 2026-12-25] The declared state sequence exports as a plain
  timeline record (OpenTimelineIO concept, Apache-2.0: order, length,
  joins with purpose) beside the shot data, so assembly and QC read
  the same joins the plan declared. Export is an audit surface, not
  a second source of truth: shot data wins on conflict, and the
  conflict is reported.
- [TEST 2026-12-25, beegnyc 04/05 trial] A cut point is justified by
  naming which factor changed — movement, rhythm, story, emotion
  (beegnyc 04) — or which viewer question the beat answers/opens
  (beegnyc 05; reading aid only, canonical reason stays 04
  `transisi_masuk.alasan`). A join naming neither is reported and returns to
  a clean cut (Rel only at a block change, locked);
  this extends, and does not replace, the declared-purpose rule.

## Forbidden

- Block change without Rel; hard-cut picture + fading text card
  as block transition (superseded); silence at ordinary
  transitions; quote cards away from boundaries/heaviest
  boundaries; quote hold other than 7 s; unverified quote.
- Patching the Rel background; year numbers on the rail;
  summary spoken over a frozen still instead of rail movement.
- Engine render phases claimed as state rules: executor phases
  are recorded in
  `../../motion/creator/support/engine-executor.md`,
  not copied here.
