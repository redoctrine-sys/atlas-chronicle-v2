# Flag review checklist

Candidate set [UNSELECTED 2026-12-26], rules in
`../creator/flag-rules.md`. Nothing here is locked until
Skipper verdicts the set.

- Count check: files in `result/ck3/` and `result/eu4/`
  equal the MANIFEST entries per game; totals printed by
  `ambil_flag.py` match the source counts (CK3 records,
  EU4 tags) minus named failures.
- Every file has a MANIFEST entry with source URL, source
  page, licence note as found, sha256 of the PNG on disk,
  and `external-name: true`; no licence claimed beyond the
  source pages' own statements.
- Names specific per title/tag (`<title_id>-<slug>.png`,
  `<TAG>-<slug>.png`); no party substituted for a missing
  one, failures listed by key.
- CK3 PNGs keep source alpha (128x128 RGBA); EU4 PNGs are
  64x64 as served, no alpha invented.
- Sheet shows total per game plus labelled examples with
  party name and game of origin; sheet is proof for
  Skipper's eye, not a lock.
- A copied game coat/flag is never used as proof of a
  period charge; icons-tokens verified-charge rule decides
  shield tokens.
- Credit rule [LOCKED Skipper 2026-12-26]: any video using
  a flag/coat from this folder carries both credits in its
  description — the fan web source actually used
  (ck3db.com and/or eu4db.com) and a mention of Paradox
  Interactive as art owner plus CK3/EU4 as inspiration;
  the channel About carries the same two mentions in short
  form. Template in `../creator/flag-rules.md`. Missing
  either credit fails review.
- Ownership checker PASS with `flag` registered; code only
  in `creator/scripts/`, images only in `result/`.
