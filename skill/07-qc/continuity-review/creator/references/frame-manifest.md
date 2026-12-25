# Frame manifest — schema [TEST 2026-12-25]

The QC pack's single integration source (rules:
`../continuity-rules.md`). Judged mechanically by
`../../review-qc/scripts/manifest_audit.py`. Field names follow the
existing v2 vocabulary (`teks_kanon`, `potong_kata`, `fallback_tier`)
so the pack joins the VO and assembly manifests without translation.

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
        {"file": "img/b01-01.png", "sha256": "<64 hex>",
         "kind": "map", "display": "fullscreen", "owner": "04",
         "fallback_tier": 0, "potong_kata": null}
      ]
    }
  ],
  "sheets": [
    {"file": "sheets/block-01.png", "complete": true, "columns": 4,
     "panel_width_px": 480, "panels": 12, "filled": 12,
     "labels_match": true}
  ]
}
```

## Fields

- `schema` — exactly `frame-manifest/1`.
- `script_sha256` — sha256 of the locked script the pack was built
  against; with `--script` the audit recomputes it and compares every
  unit's `teks_kanon` against the official 02 parser
  (`parse_naskah`, via 06-assembly's `parse_locked_script`). Without
  `--script` that comparison is NOT MEASURED (exit 3), never PASS.
- `units[].id` — script line id, unique. JN lines carry their spoken
  text without the pause-marker prefix.
- `units[].claim` — one claim sentence per shot (narration + shot
  intent). Empty claim = FAIL: an unproven claim cannot be judged.
- `units[].fact_refs` — fact-sheet / period-profile / visual-reference
  codes the verdict is judged against. Empty is FAIL unless
  `unverified: true` is declared, which is a WARN that stays visible
  in the pack ([BELUM VERIFIED] is never hidden).
- `units[].important_names` — important names spoken in this unit;
  each must appear in `labels` (deferred item 15, pre-render half).
- `units[].labels[]` — on-screen labels with `kind`
  (`city|polity|fire|title|name|other`). Label wording must match the
  unit's `teks_kanon` (normalised substring). A label that cannot
  match verbatim (a year, a schematic note) declares
  `label_exception: "<reason>"` and is reported WARN, never silently
  passed.
- `units[].images[]` — ordered final images, per image: `file`,
  `sha256` (content identity; duplicates are judged by hash, not
  path), `kind` (`map|still|data-sheet|popup|rel|other`), `display`
  (`fullscreen|panel|inset|popup`), `owner` (stage that owns the
  asset), `fallback_tier` (must be 0), `potong_kata` (trigger word
  for every second-and-later image; must occur in `teks_kanon`).
  A multi-image unit may instead declare `single_image_reason` only
  when it truly shows one image. `placeholder: true` or
  `waiting: true` on any image = FAIL (a waiting unit is refused,
  never invented). A duplicate `sha256` in a different unit is FAIL
  unless the later image declares `echo_of: "<unit id>"` (declared
  prolog echo).
- Pop-up images additionally carry `popup_on` (`map` only; `still`
  is FAIL) and `collides_with` (must be empty; a non-empty list is
  FIX position/size before integration, recorded FAIL until fixed).
- `sheets[]` — every contact sheet in the pack: `complete` declared
  explicitly, `columns` (maximum 4), `panel_width_px` (minimum 480),
  `panels` vs `filled` (equal on a complete sheet), `labels_match`
  (label-vs-content checked by the reviewer; `false` or absent on a
  complete sheet = FAIL). Rel transition sheets use the same entry
  with 2 panels per transition.
- State fingerprint: each unit may carry `fingerprint` (hash of beat
  data / assets / config / code / frame number). A passed beat is
  not re-judged unless its fingerprint changes; the audit only
  reports a missing fingerprint as WARN [TEST].
