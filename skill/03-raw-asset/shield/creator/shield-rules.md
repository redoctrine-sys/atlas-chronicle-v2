# shield rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns shield only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26] Shield = flag/coa CK3-EU4
  asset (10:53 WIB "shield kita ganti pakai yang ini",
  10:56 WIB specific folders, no icons-tokens container):
  each party's shield is the copied game asset itself from
  `../coa/result/` (preferred, shield-shaped alpha) or
  `../flag/result/` (exact party where CK3 has no such
  title), rendered transparent alpha PNG 200x244 per party
  in `result/` (`*-flag-coa-alpha.png`) by
  `creator/scripts/shield_flag_coa.py --alpha-dir result`;
  mapping registry in that script (`PARTIES`) and MANIFEST.
  All 18 Baghdad parties map (16 CK3 coa, Mamluk + Teutonic
  EU4 flag clipped into a heater-shield silhouette); a
  party with no flag/coa asset is reported missing, never
  invented. Example size 50x61 px at 1080p starting value;
  dynamic damped shield scale per zoom: environment §1A
  [LOCKED Skipper 2026-12-26], numeric bands [TEST pending
  Skipper]. Solid leader
  shield beside war/micro formations, no banner there.
- Credit rule [LOCKED Skipper 2026-12-26]: game art (c)
  Paradox Interactive; attach both the fan web source
  (ck3db.com / eu4db.com) and a Paradox Interactive mention
  wherever these shields are used (template in
  `../flag/creator/flag-rules.md`).
- A game coat/flag is a game invention until checked and
  never proves a period charge; verified-charge record for
  1251-1264 (Byzantium, Castile, England, Georgia, Latin,
  Mamluk, Rum, Teutonic verified; Abbasid, Dai Viet, Dali,
  Delhi, Goryeo, Iceland, Mongol, Nizari, Novgorod, Song
  BELUM VERIFIED) stays in `creator/scripts/shield.py`.
- [SUPERSEDED 2026-12-26] Letter-emblem schematic shields
  and code-redrawn ck3eu4 shields replaced by the flag/coa
  shields; deleted 2026-12-26 cleanup, in git history; not for production.

## Kapan dipakai

Shield token adalah komponen, tidak menjawab sendiri dan
tidak berdiri sendiri di zoom jauh sebagai penanda unit.
Pemakaian: leader shield di samping pasukan war/micro
(environment §1A), layer CoA banner-nama
(`../banner-label/`), dan kartu/data bila memakai aset ini
(kredit ganda wajib, template di `../flag/`). Tidak
menggantikan banner pasukan di zoom jauh, tidak masuk
legend. Shield faksi di atas nama negara/kota penting di
label zoom jauh (typography T-09) vs gate leader shield
war/micro: bentrok lama, mana yang berlaku
[TEST pending Skipper] — jangan putuskan diam-diam.
Bentrok yang sama: layout lama meminta shield polos bila
charge belum terverifikasi, sedangkan token 18 pihak
[LOCKED Skipper 2026-12-26] memakai CoA game termasuk 10
pihak BELUM VERIFIED; jangan sebut CoA itu lambang historis
sampai Skipper memvonis [TEST pending Skipper].
