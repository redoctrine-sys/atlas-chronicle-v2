# troop review checklist

Rules in `../creator/troop-rules.md`.

- Troop alpha variants rerun byte-identical from `creator/scripts/troop.py --alpha-dir result`; deleted [UNSELECTED] candidates not used as locked.
- Acting-troops law obeyed: no idle-garrison blocks, vassal labelled, contact visible.
- Troop war/micro only, never with banner, no morph: environment §1A locked 2026-12-26.
- Ownership checker PASS with `troop` registered; code only
  in `creator/scripts/`, images only in `result/`.
- Ukuran troop vs kastil (war <= 2,0x, micro <= 0,8x;
  `../creator/troop-rules.md`): `tests/test_ukuran_troop.py` PASS.
