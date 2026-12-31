# Flag review checklist (EU4)

Locked set [LOCKED Skipper 2026-12-26 11:02 WIB, "kunci 1
dan 2"], rules in `../creator/flag-rules.md`.

- Count check: files in `result/` equal the MANIFEST
  entries; the total printed by `ambil_flag.py` matches
  the eu4db.com tag count minus named failures.
- Every file has a MANIFEST entry with source URL, source
  page, licence note as found, sha256 of the PNG on disk,
  and `external-name: true`; no licence claimed beyond the
  source page's own statement.
- Names specific per tag (`<TAG>-<slug>.png`); no party
  substituted for a missing one, failures listed by tag.
- EU4 PNGs are 64x64 as served, mode as served: 964 RGB +
  10 RGBA measured in MANIFEST (GAZ, HOB, HWK, ILI, INN, MJO,
  MSG, NAK, NEH, SHU); alpha neither invented nor stripped.
  Fixture FAILs if counts/RGBA names drift from this line
  (vonis Skipper 2026-12-28 18:42 "Perbaiki").
- Flag anakronistik: beat periode (episode mana pun) dengan tahun ≤1264
  (kilas balik ikut; R4 review Sonnet ulang 2026-12-28)
  tidak memakai flag negara modern/formable pasca-periode;
  daftar tolak eksplisit 49 tag (USA, AUS, CAN, MEX, dst)
  + slug party egypt/korea/mongolia/persia, ref tanpa
  `.png` ikut ditolak, wash negara Syria/Iraq/Arabia/Rus
  lolos (hanya ref flag ditolak); satu definisi
  `../creator/scripts/flag_periode.py`, gate 04
  shotplan_check + 08 gate_aturan FAIL, aturan di
  `../creator/flag-rules.md`, fixture negatif di
  `tests/run_fixtures.py`. Pihak periode = aset pihak
  persisnya, bukan negara modern penerusnya.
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
- Daftar izin + flag mentah (vonis 2026-12-28 20:23,
  `../creator/flag-rules.md`): `tests/test_flag_izin.py` PASS.
