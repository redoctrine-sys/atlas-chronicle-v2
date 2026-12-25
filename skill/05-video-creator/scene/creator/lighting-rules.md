# Lighting rules — Atlas Chronicle

Single canonical home for shot-lighting rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/lighting-superseded.md`, one line each.

Atlas is a flat parchment map plus stills, not a lit 3D scene.
Lighting here means three things only: relief shading direction on
the map, terrain shading in war/micro shots, and the light named in
a generative terrain/still brief. Everything else is a pointer.

## Map relief light

- [LOCKED 2026-12-15, map-creator] The map is flat: relief is flat
  shading on paper. Perspective/extrusion/3D tilt is forbidden;
  orbit/tilt camera moves are rejected in `../../motion`.
- [TEST 2026-12-25, pending raw-asset selection] One light
  direction and one paper palette across all zoom levels; only
  relief strength changes with scale (v1 map-creator relief
  ladder). The base itself is a raw-asset/environment candidate
  (`references/map-creator-pointer.md`); this rule governs
  shot use,
  not base production, and is not claimed locked in v2 until that
  selection lands.
- [TEST 2026-12-25] When continuous zoom deepens, relief may
  fade in as a clean DEM hillshade layer parallel to the world
  base (Vox zoom note, 2026-12-25); extracting relief from an old
  tactical frame is forbidden (ghost labels ride along). Whether
  the fade reads well is Skipper's eye, not decided here.

## War/micro terrain light

- [LOCKED 2026-12-21] Landscape is always present in a war map,
  whatever happens. An empty flat field with troop blocks is a
  defect, not a style.
- [LOCKED, date unknown] War/micro terrain is generative and
  representative: it may be invented where the sources are silent,
  but event-deciding terrain (the river that stops the army, the
  hill the ambush uses) stays true to the source and is named in
  the shot data.
- [LOCKED, date unknown] Moving objects are code, never baked
  into the terrain image; terrain shading must not paint shadows
  where code troops/ships will stand, or the contact reads false.
- [TEST 2026-12-25] Terrain shading direction agrees with the
  base map relief direction in the same shot; a generative base
  lit from the opposite side is regenerated or flipped before
  use, not graded over (grading home: `../../scene`).

## Still/terrain brief vocabulary

- [TEST 2026-12-25, donor synthesis] Every generative terrain or
  still brief names time of day, light source, and light quality
  (hard/soft, warm/cool) in one line, or explicitly inherits the
  episode default. The still itself, its style, and its QC live
  in 03-raw-asset/still; this is only the lighting line of the
  brief.
- [TEST 2026-12-25, beegnyc trial proposal] Light and contrast
  are judged before colour: a shot that is too dark or flat is
  fixed in the asset/brief, never rescued by grade alone
  (grade order lives in `../../scene`).

- [TEST 2026-12-25] Relief/hillshade fade-in on deep zoom declares
  its light azimuth in shot data; azimuth agrees with the base relief
  direction of the same episode. A fade that changes apparent light
  direction mid-zoom is reported as a lighting defect, not graded
  over.

## Forbidden

- 3D-lit scenes, cast shadows from code objects, or a second
  light direction inside one shot without a story reason recorded
  in the shot data.
- Three-point / studio lighting setups as map rules (live-action
  donor material; rejected, see `support/lighting-superseded.md`).
- Using three.js scene lighting for locked labels, zoom levels,
  thumbnail, or fortress (standing v1 limit, kept).
