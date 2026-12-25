# State-machine rules — Atlas Chronicle

Single canonical home for shot/beat state and transition rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`references/superseded.md`, one line each.

States: `map`, `still`, `data-sheet`, `rel`, `quote`. A sequence
is data; an undeclared state or transition does not render.

## Rel Fullscreen transitions

- [LOCKED Skipper 2026-12-23] Every block/story change passes
  through Rel Fullscreen: zoom out -> move/zoom along the rail
  -> next still fullscreen with the rail still visible -> map.
  The rail is coloured per arc; still cards connect by leader
  lines. The timeline exists only inside this transition, never
  as a frame bar (layout).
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
- [LOCKED Skipper 2026-12-23] Five-input checklist — Background,
  Rel, Script, Still, Map; one missing input and final render
  refuses. The summary (JN lines) is written in the script and
  spoken by VO over the rail movement, not over a frozen
  origin-block still; movement does not stop for long.
- [LOCKED Skipper 2026-12-23 17:40] Breathing silence 3 s only
  at act boundaries and the heaviest punches, after the spoken
  summary over the rail; ordinary block transitions carry no
  silence and no per-block breath hold. A verified quote card
  appears **only at an act boundary**, held **7 s** after the
  silence, separate from the caption (Baghdad example: Juwayni
  T03). Act title likewise only at act boundaries. Subtitle
  hides only while a quote card shows (assembly gate).
- [LOCKED Skipper 2026-12-23 17:40] Map entry at most 1.4 s
  after the fullscreen still. Pending Skipper verdict, not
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
  purpose cannot be written is decoration and returns to a clean
  cut or Rel.

## Phase sequences inside a state

- [TEST 2026-12-23] Rigging phase order per war model is owned
  by rigging profiles; this skill only requires phases to be an
  ordered declared sequence with no overlap and a legal end
  state (locked frame, or rout/boarding still moving).
- [TEST, date unknown] Seam ledger: every join records outgoing
  direction, incoming direction, and purpose; the ledger is
  checked, not remembered (motion-doctrine concept, downgraded
  from gate to test record).

## Forbidden

- Block change without Rel; hard-cut picture + fading text card
  as block transition (superseded); silence at ordinary
  transitions; quote cards away from boundaries/heaviest
  boundaries; quote hold other than 7 s; unverified quote.
- Patching the Rel background; year numbers on the rail;
  summary spoken over a frozen still instead of rail movement.
- Engine render phases claimed as state rules: executor phases
  are recorded in `../../atlas-chronicle-engine/EXECUTOR.md`,
  not copied here.
