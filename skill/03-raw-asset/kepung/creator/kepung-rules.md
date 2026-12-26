# kepung rules

One rule, one home: neighbouring asset folders are pointed at, not
copied. This folder owns siege symbols only; troop blocks live in
`../troop/`, contact mark in `../panah-contact/`, bases and map
furniture (kompas, scale bar) in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26 19:56 WIB] Ponton (boat bridge),
  tanggul (earth ramp/dike) and mesin kepung (trebuchet) are the
  generative alpha symbols in `result/`
  (`20261226-umum-kepung-*-alpha.png`), locked from the generative
  symbol sheet shown that evening. They are general symbols, not
  story-specific: the same three serve any siege, and they claim
  no exact historical form for a named siege. Alpha is separate
  per symbol (corner alpha 0, verified by
  `creator/scripts/kepung_check.py`).
- [LOCKED Skipper 2026-12-26 19:56 WIB] Scope of that verdict:
  panah-contact, kompas and scale-bar from the same sheet were
  explicitly excluded ("selain contact panah, kompas dan scale
  itu kunci") and are not locked by it.
- A shot using one names the action in the shot plan
  (acting-troops law home: motion constraint rules, pointed to
  from `../troop/`); an idle siege symbol with no narrated action
  is not drawn. Production scale/placement stay shot data; the
  locked PNGs are not redrawn per story.
- Superseded: the code-painterly tokens and
  `creator/scripts/kepung.py` (v1.0.0, [TEST]) are replaced by
  the locked generative symbols and deleted, recoverable from git
  history before this lock. Do not regenerate code tokens over
  the locked files.
