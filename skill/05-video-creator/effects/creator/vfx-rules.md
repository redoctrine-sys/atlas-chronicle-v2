# VFX & shader rules — Atlas Chronicle

Single canonical home for map-effect look rules.
[LOCKED Skipper 2026-12-25] Newer wins only between [LOCKED] rules.
[TEST]/[PROPOSAL] never override [LOCKED]. An undated [LOCKED] rule
counts as older than any dated one; two undated rules in conflict go
to Skipper. Superseded/rejected items live in
`support/vfx-shaders-superseded.md`, one line each.

Atlas effects are code-drawn map marks on parchment, not a shader
showcase. "Shader" here means the look of a declared effect
(keyframe-curve owns declaration/timing); no GPU shader pipeline
is adopted by this skill.

## Fire, flood, territory

- [SUPERSEDED 2026-12-27] Fire points: api dihapus semua
  termasuk Baghdad; no fire effect is active.
- [LOCKED Skipper 2026-12-24 08:02] Flood water is an irregular
  bluish gradient wash following terrain/canal, flowing from the
  breached dike/canal source over the camp, edge graded like sea
  wash; a geometric circle/oval is forbidden (B4-09 blue circle
  read as geometry, not water flooding a camp; v1 ATURAN-AKTIF
  flood row + animasi-code-peta B4-09 verdict). The flooded camp
  sits inside the water area; canal/dike and camp labels stay
  readable without covering the subject; legend carries Flood.
  Camp/dike points are schematic [BELUM VERIFIED] where sources
  are silent (constraint).
- [LOCKED Skipper 2026-12-27 18:24] Territory wash opsi C
  (environment §1M): thick ink border in area colour + tint
  0.20, shared border one dark neutral line; level dunia tint
  saja tanpa border/garis temu. Reveal sesudah kamera settle,
  area bergantian sesuai sebutan VO lalu hilang beberapa detik
  setelahnya (deklarasi reveal/giliran/hilang §1M). Gradient/
  dose +1/16px/peak-fill SUPERSEDED. Effects reveal/move
  toward that final state; they do not restyle it.
- [TEST 2026-12-24] Dimming non-named territories is staging:
  saturation/strength down during the beat, base colour returns
  whole next beat. Dim never recolours a polity into another
  polity's colour.

## Seams and ambience

- [TEST, date unknown] Seam guard: transitions composite on a
  declared ground so no white flash frame appears between shots;
  a flash frame is a defect, not a transition style. Ground
  colour follows the parchment base, never pure white except
  outside the torn border (layout).
- [TEST 2026-12-25] Ambient particles (snow/dust/parallax dust)
  are test vocabulary only, off by default on map frames; they
  may not cover labels, pins, or the contact point, and never
  imply weather the script does not state.
- [LOCKED, date unknown] Effects are non-graphic: no blood, no
  gore, battle consequence over contact spectacle (constraint).

- [TEST 2026-12-25] Hand-drawn wobble, if ever tested, is seeded and
  fixed per element (Rough.js concept, MIT): same seed every frame,
  so the line boils in place instead of flickering. It never touches
  locked assets (torn border, wash edge, shields, labels); first
  candidate surface is a leader line only, Skipper verdict before
  any block use. Boiling linework remains [NOT IN ENGINE] until
  connected.


## Ink trail [TEST]

- [TEST 2026-12-25, Opus+Gemini four-style review, Skipper order
  21:28 WIB; priority 4 of 4, last] Ink trail is a look only:
  the acting-party law it decorates is already locked in
  constraint-rules and is not restated here. A moving party may
  leave a temporary ink trail in its own party colour showing
  where it has just travelled.
- [TEST 2026-12-25] The trail is temporary and fades behind the
  party; it never accumulates into a permanent route, border, or
  territory claim. Its stroke, opacity, and fade must read
  distinctly from map borders, territory wash edges, and the
  contact symbol, so trail, boundary, and contact are never
  confused at phone size.
- [TEST 2026-12-25] Risk recorded: overlapping trails tangle
  into brown mud over the contact point. Where trails would
  cross or cover contact, the trail is dropped for that beat —
  contact visibility (locked) wins over the trail (test).

## Forbidden

- Shader/preset looks imported wholesale (grain/posterize Vox
  costume before evidence, glow/bloom over parchment, path-traced
  3D) — rejected donor material, see superseded.
- Three.js effects for locked labels/levels/thumbnail/fortress
  (standing limit).
- An effect look that changes a locked colour, border, or asset
  instead of moving it.
