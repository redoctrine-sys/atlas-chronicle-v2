# Atlas Chronicle engine — executor record

**SUPERSEDED as live executor instruction 2026-12-28.** Lawful
renderer for episode 2+ is `render_frame_peta.py`
(`skill/05-video-creator/motion/creator/scripts/`) [LOCKED
Skipper 2026-12-28 07:03 WIB, lima vonis]; engine v1 is
history/episode 1 only — do not call the pinned v1 below for
episode 2+. This file is kept as the v1 pin/history record.

The engine is the **executor**, not a discipline and not a rule
home. It renders what the discipline skills declare; it does not
decide camera, colour, layout, rigging, effects, state, or sync.
Engine code copies DO exist in v2 (split per stage 2026-12-25) as
INVENTORY ONLY: not canonical, not proven runnable in v2 (imports
such as `mapstyle.*` are absent; region/tactical builders that
Skipper ordered removed re-entered). Review Opus 2026-12-26:
inventory, not canonical. The old text here ("the executor
remains v1 at the pinned version below until a v2 running proof
passes Skipper's eye") is SUPERSEDED by the 2026-12-28 lock
above; the split copies themselves stay inventory, not canonical.

## Pinned call from v2 (2026-12-25) — SUPERSEDED for episode 2+, history/episode 1 only

- Pin (single home): `engine-pin.json` beside this file — v1 repo
  path `~/workspace/engine-lanjut-20261218`, full commit
  `6268ab1383ecc1e0db089d45e752cdeb1da42995`, and the entrypoints
  v2 may call (block engine, Rel Fullscreen engine, thumbnail
  engine).
- Before any engine call from v2, run
  `python3 skill/05-video-creator/motion/review-qc/scripts/engine_check.py`
  from the v2 root. It PASSes only when the pinned repo exists,
  its HEAD equals the pinned commit, every entrypoint exists in
  the worktree and the pinned tree, and the `engines/` tree is
  clean. A dirty `engines/` tree FAILs: the worktree code is then
  not the pinned version, and rendering with it would be
  unrecorded code. FAIL = do not call the engine; return to the
  v1 owner lane.
- Call shape: invoke the entrypoint by absolute path under the
  pinned repo, e.g.
  `python3 ~/workspace/engine-lanjut-20261218/engines/atlas-chronicle-1204/engine-block/block_engine.py <args>`,
  with episode inputs/outputs outside both repos as the producing
  stage declares. The render report records the pin commit.
- Bumping the pin is a deliberate v2 commit touching
  `engine-pin.json` (plus this skill's CHANGELOG/VERSION) after
  the new v1 commit exists and `engine_check.py` PASSes against
  it. Never edit the pin to match a dirty worktree.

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
  03-raw-asset/rel-thumbnail.
- Single generative ship alpha PNG [LOCKED Skipper 2026-12-26]
  — asset home is 03-raw-asset/ship (locked there; ship v4
  superseded+deleted); pointed to here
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
