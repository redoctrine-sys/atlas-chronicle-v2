# Review checklist — icons-tokens (gate G-ICONS)

| # | Check | Pass |
|---|---|---|
| 1 | Shield charges verified entity+date or plain; no banned defaults | yes |
| 2 | Ship v4 set/sizes; Mongol sea variant only if story needs it | yes |
| 3 | Castle denah any zoom, centre clean; disc logo far/mid | yes |
| 4 | Arrows actual travel only, ≤2/side battle, routes schematic-marked | yes |
| 5 | Acting troops: no still-garrison blocks, vassal blocks labelled, contact visible | yes |
| 6 | Readable colours, no near-black dots; contact ✕ present, name uncovered | yes |
| 7 | Legend = drawn symbols only (typography cross-check) | yes |
| 8 | Machine `icons_tokens_check.py` PASS; zoom-band sizes/banner [TEST] | yes |
| 9 | Troop model locked 2026-12-26: wash dot block 5×13, badge top-right (infantry none, leader solid shield no banner, cav/arch outline badge), vassal different colour + origin label in shot; alpha PNG per variant in `result/troop/` rerun byte-identical from `creator/scripts/troop.py --alpha-dir`; troop-maju/mundur/rout candidates [UNSELECTED], not part of the lock | yes |
| 10 | Terrain glyphs rejected by Skipper 2026-12-26 ("Glyph terrain aku ga cocok. Sepertinya better generatif"): no code-drawn tree/clump/rock/house/church/castle glyph in production frames, not locked; terrain direction generative, no new generative asset until ordered; glyph code/assets kept, not deleted | yes |
| 11 | Panah-gerak locked 2026-12-26: gradient-A five types (serang solid, flank thin, mundur dashed, rout hollow reversed, tembakan growing dots) from `creator/scripts/panah_gerak.py`; alpha PNG per type in `result/panah-gerak/` rerun byte-identical via `--alpha-dir`; specimen colour/path only, production route/colour/width are shot data | yes |
| 12 | Shield CK3/EU4-enriched candidate 2026-12-26 [UNSELECTED, awaiting Skipper verdict]: no Paradox asset copied, heraldic facts only redrawn by `creator/scripts/shield.py`; verified charge 8 parties, BELUM VERIFIED plain 10 parties, per-party source in script + MANIFEST; not locked before verdict | yes |
