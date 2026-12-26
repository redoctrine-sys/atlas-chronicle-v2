# Flag review checklist (EU4)

Candidate set [UNSELECTED 2026-12-26], rules in
`../creator/flag-rules.md`. Nothing here is locked until
Skipper verdicts the set.

- Count check: files in `result/` equal the MANIFEST
  entries; the total printed by `ambil_flag.py` matches
  the eu4db.com tag count minus named failures.
- Every file has a MANIFEST entry with source URL, source
  page, licence note as found, sha256 of the PNG on disk,
  and `external-name: true`; no licence claimed beyond the
  source page's own statement.
- Names specific per tag (`<TAG>-<slug>.png`); no party
  substituted for a missing one, failures listed by tag.
- EU4 PNGs are 64x64 as served, no alpha invented.
- A copied EU4 flag is never used as proof of a period
  charge; the shield verified-charge note records
  which charges are historically verified.
- Credit rule [LOCKED Skipper 2026-12-26]: any video using
  an EU4 flag from this folder carries both credits in its
  description — eu4db.com as fan source and a mention of
  Paradox Interactive as art owner plus Europa Universalis
  IV as inspiration; the channel About carries the same
  two mentions in short form. Template in
  `../creator/flag-rules.md`. Missing either credit fails
  review.
- Ownership checker PASS with `flag` registered; code only
  in `creator/scripts/`, images only in `result/`.
