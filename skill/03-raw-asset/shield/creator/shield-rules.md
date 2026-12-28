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
  in `result/` (`20261226-baghdad-shield-<party>-flag-coa-alpha.png`;
  nama lama `...-baghdad-icons-tokens-shield-...` kategori
  icons-tokens terhapus 2026-12-26 dibetulkan vonis Skipper
  2026-12-28 18:42 WIB "Perbaiki", old_name tercatat
  MANIFEST; path sumber MANIFEST `../coa/result/` /
  `../flag/result/`, bukan `ck3/result/ck3/` /
  `eu4/result/eu4/`) by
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
(environment §1A), layer CoA banner-nama + layer2 banner kain dua layer
(`../banner-label/`, centered margin>=8px), shield kartu/data, dan shield label
nama negara/kota penting (typography T-09) — semuanya shield
CoA terkunci yang sama dari `result/` [lane A rescan
2026-12-27: shield kartu/label = CoA terkunci, bukan token
polos dan bukan status ganda]. Token polos layout lama
superseded untuk kartu/label. Kredit ganda wajib di semua
pemakaian (template di `../flag/`). Tidak menggantikan banner
pasukan di zoom jauh, tidak masuk legend. Caveat tetap: CoA
game 10 pihak BELUM VERIFIED bukan bukti lambang historis
periode — jangan diklaim sebagai lambang asli; itu soal klaim,
bukan soal aset mana yang dipakai.

## Jalur produksi (vonis Skipper 2026-12-28 20:27 WIB)

- Satu definisi `scripts/shield_pakai.py` untuk simbol `shield` (leader di samping pasukan): war/micro saja, wajib ada pasukan `wujud: blok` pihak yang sama, `sumber_coa` cocok PARTIES, `kata_pemicu` di VO, `lonlat`, `aset_ref` token pihak persis. Kredit Paradox ikut dalam deklarasi render (teks kredit, belum digambar di frame). Daftar izin flag tidak diurus di sini.
- Field `tinggi_frac`: war 0.040..0.075 (anjuran 0.056), micro 0.045..0.090 (0.065) — shield; angka [TEST], rumah `../../ikon_proporsi.py`.
