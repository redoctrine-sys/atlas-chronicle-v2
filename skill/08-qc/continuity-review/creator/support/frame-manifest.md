# Frame manifest — schema [TEST 2026-12-25]

The QC pack's single integration source (rules:
`../continuity-rules.md`). Judged mechanically by
`../../review-qc/scripts/manifest_audit.py`, which **opens every
image and sheet file** (paths relative to the manifest), checks
magic bytes, and verifies the real sha256 against the declared
one — declared hashes and booleans are never taken on trust.
Field names follow the existing v2 vocabulary (`teks_kanon`,
`potong_kata`, `fallback_tier`) so the pack joins the VO and
assembly manifests without translation.

```json
{
  "schema": "frame-manifest/1",
  "episode": "baghdad-1251-1264",
  "script_sha256": "<sha256 of the locked script file>",
  "units": [
    {
      "id": "B01-01",
      "teks_kanon": "Baghdad was the centre of learning and wealth.",
      "claim": "The frame shows Baghdad as a rich centre of learning before the fall.",
      "fact_refs": ["KF12", "period-profile:abbasid-1250s"],
      "unverified": false,
      "important_names": ["Baghdad"],
      "labels": [{"text": "Baghdad", "kind": "city"}],
      "images": [
        {"file": "img/b01-01.png", "sha256": "<real sha256 of that file>",
         "kind": "map", "display": "fullscreen", "owner": "05",
         "fallback_tier": 0, "potong_kata": null}
      ]
    }
  ],
  "sheets": [
    {"file": "sheets/block-01.png", "sha256": "<real sha256>",
     "complete": true, "columns": 4, "panel_width_px": 480,
     "panels": 1, "filled": 1,
     "panels_detail": [{"unit_id": "B01-01", "label": "B01-01"}]}
  ]
}
```

## Fields

- `schema` — exactly `frame-manifest/1`.
- `script_sha256` — sha256 of the locked script the pack was built
  against; with `--script` the audit recomputes it and compares
  units against the official 02 parser (`parse_naskah`, via
  07-assembly's `parse_locked_script`) **both ways**: a locked
  script line missing from the manifest FAILs exactly like a
  manifest unit missing from the script. Without `--script` that
  comparison is NOT MEASURED (exit 3), never PASS.
- `units[].id` — script line id, unique. JN lines carry their
  spoken text without the pause-marker prefix.
- `units[].claim` — one claim sentence per shot (narration + shot
  intent) [TEST fact pack]. Empty claim = WARN, never silently
  passed.
- `units[].fact_refs` — fact-sheet / period-profile /
  visual-reference codes the verdict is judged against. Empty is
  WARN [TEST]; `unverified: true` declares [BELUM VERIFIED], which
  stays visible in the pack, also WARN.
- `units[].important_names` — important names spoken in this
  unit, possibly `[]`. Absent field = WARN reported (item 15
  cannot be checked for that unit); declared empty = WARN
  reported (confirm no important name is spoken). A listed name
  with no matching label is WARN (deferred item 15 [TEST pending
  Skipper: holds G-CONT or report-only undecided — none of these
  holds the gate until he decides]).
- `units[].labels[]` — on-screen labels with `kind`
  (`city|polity|fire|title|name|other`). Label wording is matched
  against the unit's `teks_kanon` as a word-boundary phrase (a
  substring inside another word, "Ur" in "court", is not a match);
  mismatch = WARN [TEST item 15]. A label that cannot match
  verbatim (a year, a schematic note) declares
  `label_exception: "<reason>"` and is reported WARN.
- `units[].single_image_reason` — read by the audit: on a
  one-image unit it is recorded INFO; on a multi-image unit it is
  FAIL and never excuses a missing `potong_kata`.
- `units[].images[]` — ordered final images, per image: `file`
  (opened by the audit; missing/unreadable/not an image = FAIL),
  `sha256` (must equal the real file hash; duplicates are judged
  by real hash, not path), `kind`
  (`map|still|data-sheet|popup|rel|other` — any other value,
  typo included, FAILs), `display`
  (`fullscreen|panel|inset|popup` — any other value, e.g.
  `full-screen`, FAILs and never lowers the dimension floor),
  `owner` (stage that owns the asset), `fallback_tier` (the
  integer 0 exactly; `false` FAILs), `potong_kata` (trigger word
  for every second-and-later image; must occur in `teks_kanon` as
  a word-boundary phrase). `placeholder: true` or `waiting: true`
  on any image = FAIL (a waiting unit is refused, never invented).
  Dimensions are parsed (PNG/JPEG/WebP VP8/VP8L/VP8X/GIF) and
  integrity checked: PNG IHDR must be legal (colour type/bit
  depth) and IDAT must decode to exactly the declared raster
  size (Adam7 included); JPEG must carry DQT/DHT/SOF/SOS and
  an entropy scan plausibly sized for its dimensions
  (operational floor; structural only, pixels not decoded).
  Header-only, stub, truncated or below-minimum files
  (fullscreen 960x540, panel 480x270, inset/pop-up 240x135;
  operational floors) are FAIL, and unreadable dimensions are
  FAIL + NOT MEASURED. A duplicate real
  hash in a different unit is FAIL unless the
  later image declares `echo_of: "<unit id>"` naming an **earlier
  unit that really contains that exact hash** (declared prolog
  echo); any other `echo_of` value = FAIL.
- Pop-up images additionally carry `popup_on` (`map` expected;
  anything else = WARN [TEST pending Skipper]). Collision with
  label/legend/contact is a **reviewer finding** recorded in the
  verdict list — `collides_with` is not a creator-manifest field
  and is ignored with a WARN if present.
- `sheets[]` — every contact sheet in the pack: `file` (opened and
  hashed; declared `sha256`, when present, must be 64 hex and
  match), `complete` declared explicitly as a JSON boolean
  (`complete: false` = FAIL: an incomplete sheet cannot pass
  G-CONT; `"false"`/`"true"` strings FAIL as non-boolean),
  `columns` (integer, maximum 4),
  `panel_width_px` (measured by the audit as sheet image width /
  columns; a declared value differing from the measured one =
  FAIL; measured under 480 px = WARN [TEST]), `panels` and
  `filled` (both must equal the `panels_detail` count), and
  `panels_detail[]` — one entry per panel, `{unit_id, label}`,
  where `unit_id` must exist in the manifest, the displayed
  `label` must name that unit (equal, or unit id plus separator),
  and every unit must appear on at least one panel. Sheet
  dimensions/integrity are checked like images (minimum 240x135;
  unreadable dimensions FAIL + NOT MEASURED, panel width never
  silently skipped). `panels_detail` matching does not prove the
  sheet image shows those panels/labels: the audit WARNs on
  every sheet that the in-image check is MANUAL and mandatory
  (checklist B), so a plain/blank sheet never passes silently.
  Label-vs-content beyond the displayed code is a reviewer
  verdict-list finding — `labels_match` is not a creator-manifest
  field and is ignored with a WARN if present. Rel transition
  sheets use the same entry with 2 panels per transition [TEST
  format].
- `units[].fingerprint` — state fingerprint (hash of beat data /
  assets / config / code / frame number), required per unit. A
  passed beat is not re-judged unless its fingerprint changes;
  a missing fingerprint WARNs [TEST, pending Skipper — does not
  hold the gate], and without it the exemption cannot be proven,
  so the beat is re-judged.
