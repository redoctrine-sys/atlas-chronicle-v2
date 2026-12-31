# Gate G-CONSTRAINT — constraint review checklist

Run on shot declarations + frames before assembly. Locked
violations FAIL; [TEST] rows report only. Script:
`python3 -I scripts/constraint_check.py --shots <shots.json>`;
fixtures: `python3 -I tests/run_fixtures.py`.

| # | Item | Runner | Pass condition |
|---|---|---|---|
| 1 | Acting troops only | script | no idle non-contact garrison drawn; no non-acting party drawn [LOCKED 2026-12-24] |
| 2 | Vassal blocks | script + MANUAL | VO-named vassal drawn, labelled with origin, different colour [LOCKED] |
| 3 | Visible contact | script + MANUAL | contact shot shows contact in frame, not only in data [LOCKED] |
| 4 | Castle exit | script | exit only with script exit/surrender/sortie [LOCKED] |
| 5 | Legend truth | script | legend = appearing parties + declared drawn symbols from the closed `legend_symbols` enum (Flood, arrows, ...; fire/api dihapus semua and shield has no legend entry, party names rejected), where a legend is carried [LOCKED] |
| 6 | Encircled siege | script + MANUAL | ring closed in declaration and frame [LOCKED 2026-12-21] |
| 7 | Schematic honesty | script + MANUAL | route/pin sourced or marked schematic; uncertainty dashed/hatched [LOCKED] |
| 8 | Manifest anti-revert | MANUAL | frames diffed vs one locked-asset manifest; withdrawn assets absent; no patched locked background [LOCKED 2026-12-23] |
| 9 | Figure/graphic limits | MANUAL | named figures: no frontal/three-quarter face (side profile, behind, far, silhouette); non-graphic stills [LOCKED] |
| 10 | Seek reproducibility | MANUAL | start/middle/end frames reproducible from data + fraction [TEST] |
| 11 | Licence record | MANUAL | every donor concept/tool in the shot declares code/model/data licence separately; NC weights absent from monetised production [TEST] |
