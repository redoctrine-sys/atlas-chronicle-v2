# Shot Manifest and Schema — classification catalog

[Historical classification — disposition recorded in `../creator/support/selection-ledger.md` (2026-12-25); UNSELECTED below is the pre-ledger standing, not current]

Material gathered from Atlas v1, custom skills, and beegnyc, classified by kind. Nothing here is an active v2 rule until Skipper selects it one by one. Standing notes record the material's standing in v1 (locked / test / proposal / archive), not a v2 verdict. Shot plan is based on raw asset (stage 03): every visual decision below names the raw material it depends on.


| Material | Source in v1 / custom skills / beegnyc | Standing in v1 | Note |
|---|---|---|---|
| Block JSON source of truth, Markdown table generated [SP-1]; mandatory beat fields | v1 story-and-shots SP-1 | ep2+ contract | kode, vo, peran, level+km, base/fokus/zoom, efek, still, teks_layar; script sha256 head |
| Schema-2 shot_plan.json contract, per-shot and event/mt fields | v1 story-and-shots documentary section | binding in v1, pilot schema | format map-timeline key mandatory for lint |
| On-screen text English for viewers; codes/status only in catatan [SP-3] | v1 story-and-shots SP-3 | ep2+ contract | Hedge as plain words |
| Still status read from result manifest + cek_aset_basi, not typed [SP-8] | v1 story-and-shots SP-8 | ep2+ contract | Fullscreen pop-up needs vonis_fullscreen |
| Troop block only with motion/contact that beat; no action = not drawn, not in legend [SP-7] | v1 story-and-shots SP-7 | ep2+ contract, Skipper locked 2026-12-24 | Garrison idle+no contact not drawn |
| Scripts rencana_cek.py lint, validasi_rencana_episode.py, bangun_rencana_segmen.py | v1 story-and-shots scripts/ (1488+208+1476 lines) | tools in v1 | Not copied; classify at selection |
| Moving-map renderer spec peta_gerak.py + satellite prep | v1 story-and-shots support/peta-gerak.md (306) + scripts | archive/generic; satellite banned for Atlas 1204 | Environment/video-creator overlap |
| Credits manifest single licence schema | v1 story-and-shots lines 156-185 | active in v1 | Now shared credits-manifest/1 across stages |
| Extra beat data columns from four-repo integration | v1 story-and-shots lines 1534-1547 | test integration 2026-12-24 | Fields not yet filled in real beat data |
