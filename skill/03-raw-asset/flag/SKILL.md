---
name: flag
description: "Flag: every CK3 coat of arms and every EU4 country flag copied as a candidate set (Skipper 2026-12-26, 'Semua flag aja'), own raw-asset folder beside icons-tokens. Fetched by creator/scripts/ambil_flag.py from ck3db.com and eu4db.com, source and licence recorded per file in result/MANIFEST.json, status UNSELECTED awaiting Skipper's lock verdict. Shield tokens stay in icons-tokens; this folder owns the copied game flag/coat images only."
---

# flag

Two lanes:

- **Creator** — `creator/flag-rules.md`, canonical home for
  flag rules; code in `creator/scripts/` (`ambil_flag.py`,
  run from this folder).
- **Review/QC** — `review-qc/review-checklist.md`.
- `result/` holds the copied flag images: `result/ck3/`
  (one PNG per CK3 title with a written coat) and
  `result/eu4/` (one PNG per EU4 country tag), plus
  `result/MANIFEST.json` with source URL and licence note
  per file.

Neighbouring homes, pointed at not copied: shield tokens and
verified-charge rules in `../icons-tokens/`, labels in
typography, bases in environment.
