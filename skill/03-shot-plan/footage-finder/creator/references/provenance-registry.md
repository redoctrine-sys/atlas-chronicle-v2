# Provenance registry — proven sources

Only sources that actually delivered a gate-passing asset enter
here. A source that merely looks good stays on the source map.
Entry requires: at least one file selected for a shot, licence
verified on its page, and the production licence gate passed.
Instructive failures are recorded as negative proof, never deleted.
Entries do not expire, but the licence is still re-read on the
download day: the registry proves a route, not a frozen licence.

## Positive proof

Historical entries below were proven under the K9 project allowlist
(including CC BY-SA); that is not the Atlas allowlist. Atlas SA
acceptance is pending Skipper.

### Wikimedia Commons (API) — PROVEN 2026-12-01

- Production: Juliane documentary v2. Delivered 30 archive photos
  (forest, river, locations, aircraft, base maps).
- Route: Commons API, one-by-one download, per-file licence
  metadata recorded; final ledger 64 entries, licence gate 0 FAIL,
  22 mandatory attribution lines exported.
- Licences read: CC BY-SA 4.0/3.0, CC BY 3.0, PD-US-Gov, NASA-Media.
- Proven trap, twice: licence version decides life or death — 6
  early CC BY-SA 2.0 assets withdrawn after selection, every
  Juliane Koepcke photo on Commons is 2.0, LANSA Electra photo is
  GFDL 1.2. Read the exact licence string before ranking.

### NASA Media via Commons — PROVEN 2026-12-01

- Delivered the opening-shot composite base replacing a withdrawn
  SA 2.0 base. Licence read: NASA-Media. Direct images.nasa.gov
  route not yet proven in our productions.

### US government archive / PD-US-Gov via Commons — PROVEN 2026-12-01

- Delivered the FAA Lockheed L-188 Electra photo replacing the GFDL
  LANSA photo. Proven variant trap: right aircraft, no LANSA livery;
  selected with a written variant note, narration does not claim
  the livery. That is the correct `ERA` decision pattern.

### Asset-package reuse across productions — PROVEN 2026-12-02

- Juliane Fern version reused 27 assets + 19 graphics byte-identical
  from v2, same ledger sha256, no re-search. A tidy package
  (systematic names + sha256 + per-file licence metadata) is itself
  an asset.

## Negative proof

### Pixabay direct domain — BLOCKED in the agent VM, recorded 2026-12-01

- pixabay.com fetch was blocked by the execution environment's
  policy; no file was taken from outside the tier instead. This is
  an environment limit, not a licence verdict.
- Since then a registered Pixabay API connector exists for
  discovery (search-images/search-videos, pageURL provenance). It
  has not yet delivered a gate-passing production asset, so Pixabay
  is not positive proof yet. Manual user download remains a legal
  route; the file page is still read for the licence.

### YouTube / Invidious — REFERENCE ONLY

- Fern videos studied via watch/study routes, legitimate as study.
  Never a positive registry entry; study files never cross into the
  production folder.
