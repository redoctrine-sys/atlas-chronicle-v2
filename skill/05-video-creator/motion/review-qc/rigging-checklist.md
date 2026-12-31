# Gate G-RIGGING — rigging review checklist

Run on `war.gerak` data + sequential frames. Rig feel/numbers are
[TEST] and reported, never holding the gate; false claims (route
without source/mark, contact without contact, naval without a
ship unit (single generative ship, LOCKED 2026-12-26; ship v4
superseded, never required), wall crossed outside gate/breach) FAIL. Whether troops may
appear at all is judged in constraint (G-CONSTRAINT).

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | One model, declared | MANUAL | exactly one war model per shot, data matches its profile; plain movement not mixed with a model |
| 2 | Source or schematic | MANUAL | every route/time sourced or `[BELUM VERIFIED] schematic` [LOCKED] |
| 3 | VO word binding | MANUAL | each phase bound to its verb/word; estimated word timing declared as estimate |
| 4 | End frame truth | MANUAL | last phase returns to `pos_frac` locked frame, except rout/boarding still moving |
| 5 | Upright units | MANUAL | blocks upright (war/micro with `langkah`/`gerak_peta` face their target, troop-rules "Arah hadap"), morph only contact/rout, ships whole/unrotated/never points |
| 6 | Obstacles honoured | MANUAL | walls only gate/breach, rivers only drawn bridge/ford, ring closed in siege, no ship on land |
| 7 | Arrow discipline | MANUAL | gradient-A types correct, at most 2 arrows per side at once [TEST], arrows precede movement |
| 8 | Anti-stiff honesty | MANUAL | anti-stiff off unless verdicted; squash on spacing only, head/tail still on VO word [TEST] |
| 9 | No invented story | MANUAL | no breach/sortie/push/regroup the source/VO does not state |
