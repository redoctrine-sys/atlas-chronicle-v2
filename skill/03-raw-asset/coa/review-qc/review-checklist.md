# Coa review checklist (CK3)

Candidate set [UNSELECTED 2026-12-26], rules in
`../creator/coa-rules.md`. Nothing here is locked until
Skipper verdicts the set.

- Count check: files in `result/` equal the MANIFEST
  entries; the total printed by `ambil_coa.py` matches the
  ck3db.com record count minus named failures.
- Every file has a MANIFEST entry with source URL, source
  page, licence note as found, sha256 of the PNG on disk,
  and `external-name: true`; no licence claimed beyond the
  source page's own statement.
- Names specific per title (`<title_id>-<slug>.png`); no
  party substituted for a missing one, failures listed by
  title key.
- CK3 PNGs keep source alpha (128x128 RGBA).
- A copied CK3 coat is never used as proof of a period
  charge; the shield verified-charge note records
  which charges are historically verified.
- Credit rule [LOCKED Skipper 2026-12-26]: canonical home
  `../flag/creator/flag-rules.md`; coats used on screen
  carry ck3db.com plus Paradox mention, missing either
  fails review.
- Ownership checker PASS with `coa` registered; code only
  in `creator/scripts/`, images only in `result/`.
