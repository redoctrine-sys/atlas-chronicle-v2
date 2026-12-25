# Atlas Chronicle engine — executor record

The engine is the **executor**, not a discipline and not a rule
home. It renders what the discipline skills declare; it does not
decide camera, colour, layout, rigging, effects, state, or sync.
No engine code is copied into this repository by this selection;
the v1 engines stay in the v1 repository until a separate,
explicit migration decision by Skipper.

## What exists in v1 (recorded, not migrated)

- Episode 1204 engine (data-shot, engine-block, map, format) —
  episode 1, published, not re-rendered.
- Episode 1258 Baghdad engine (data, data-shot, engine-block,
  map) — episode 2; beat path has known slow/black-frame history
  and the assembly panel path was measured as the episode-2
  route for effect units (keyframe-curve). Reuse is decided per
  production, not assumed here.
- Rel Fullscreen engine + examples — executes state-machine
  declarations.
- Thumbnail engine + locked assets — border regenerated from
  reference, never scaled flat; thumbnail home is
  03-raw-asset/thumbnail.
- Ship v4 locked asset + PNG — asset home is
  03-raw-asset/icons-tokens (locked there, I2); pointed to here
  only as executor input. This selection moves nothing. Naval
  rigging declares it; constraint gates its presence.

## Executor contract [TEST 2026-12-25]

- In: shot data declarations from the discipline skills (camera
  framing, layout rects, rigging phases, effect declarations,
  state sequence, sync bindings), locked assets from the one
  manifest (constraint).
- Out: frames/clips plus a render report naming inputs by hash;
  a declared effect/move the executor cannot render is reported
  [NOT IN ENGINE], never silently dropped or faked.
- Deterministic seek: any frame reproducible from data +
  fraction (constraint). Unknown declaration keys/values are
  rejected loudly, not ignored.
- Render hold and FINAL/ANIMATIC labelling are owned by
  07-assembly; the executor never declares a render final.

## Alternative executors (unselected)

Remotion / HyperFrames render routes and render-video chunked
rendering notes are recorded in `CLASSIFICATION.md` as
unselected alternatives. Adopting one is a Skipper decision with
licence check first (HyperFrames/Remotion terms are not plain
MIT for all uses); no route is adopted by this selection.
