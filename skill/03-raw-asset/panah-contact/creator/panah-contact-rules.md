# panah-contact rules

One rule, one home: neighbouring asset folders are pointed
at, not copied. This folder owns panah-contact only; flag/coa assets
live in `../flag/` and `../coa/`, shield tokens in
`../shield/`, bases in `../environment/`, labels in
`../typography/`.

- [LOCKED Skipper 2026-12-26 20:00 WIB "Contact pakai yang A",
  20:08 WIB "Oke. Simpan dan kunci", push approved 20:12 WIB]
  Contact mark form: option A, two crossed vermilion swords
  inside a sepia ring — generative alpha symbol, general (not
  by-story), `result/20261226-umum-panah-contact-pedang-silang-alpha.png`
  (543x543 RGBA, corner alpha 0). It marks the contact point
  where two armies meet, not covering the place name; a battle
  shot without the contact mark fails. Contact must be visible
  in contact shots (acting-troops law, home in motion
  constraint-rules, pointed to from `../troop/`).
- The earlier red circled-X form (locked rule, date unknown;
  code-painterly alpha proof [TEST] 2026-12-26) is superseded
  by the crossed-swords lock above: its two [TEST] PNGs and
  renderer `panah_contact.py` were deleted in the same package
  (recoverable from git history before this lock) so the old
  form cannot return. `creator/scripts/panah_contact_check.py`
  fails if the locked file/manifest diverge or a superseded
  form reappears.
- Licence: generative artwork made for this project from the
  option sheet Skipper verdicted; prompt/model not recorded in
  generation metadata, recorded as-is in `result/MANIFEST.json`.

## Kapan dipakai (lane A + Opus review 2026-12-26)

- Meski bernama panah, aset ini bukan panah arah; panah
  arah ada di `../panah-gerak/`.
- Contact shot (dua pasukan bertemu/kontak terlihat,
  "clashed / met / fought / stormed / won / attacked") tanpa tanda contact
  gagal review. Shot sebelum kontak, pasukan yang hanya
  bergerak, atau pengepungan tanpa bentrokan tidak memakai
  tanda ini. Tidak menutup nama tempat.
- Kontak yang dinarasikan di zoom kontinu: cut bersih ke war.
  Kontak sepintas: tetap banner + jejak dotted, tanpa
  `kontak` dan tanpa tanda, isi `alasan_visual`. Tanda di
  kontinu/Rel FAIL (dulu WARN; diterapkan dari saran, lihat
  bagian Penerapan renderer).
- X merah engine lama [dimatikan 2026-12-28]: `movement.py`,
  `rigging.py`, `war_anim.py`, `block_engine.py` dan
  `panah_gerak.py` sekarang gagal dengan pesan jelas pada shot
  kontak, tidak menggambar X dan tidak diam-diam tanpa tanda.
  Checker folder ini tetap hanya menjaga file di `result/`.

## Penerapan renderer (vonis Skipper 2026-12-28 20:07 WIB persis: "Oke. Minya sonnet terapkan ini dan saran penerapan flag")

Menerapkan saran Sonnet 20:04 + pendapat Kowalski. Vonis itu
memerintahkan penerapan; **rincian bentuknya menunggu vonis
mata Skipper**. Satu definisi `scripts/contact_pakai.py` untuk
gate 04, adapter `plan_ke_beat`, renderer `render_frame_peta`.

- Shot-plan: `simbol[]{jenis: contact, lonlat, pihak: [A, B],
  kata_pemicu, aset_ref, tinggi?, skematik?}`; `kontak: true`
  wajib punya entri dan sebaliknya; `furniture` contact saja
  tanpa entri berposisi FAIL.
- War/micro still saja. Kontinu, Rel, beat non-peta FAIL.
- `kata_pemicu` ada di VO dan memuat clashed/clashes/met/
  meets/fought/stormed/won/attacked. marched/approached/besieged
  saja FAIL.
- "won" dan "attacked" [LOCKED Skipper 2026-12-29 16:45 WIB "Boleh",
  atas pertanyaan 'Boleh kata "won" dan "attacked" memunculkan pedang
  silang di peta blok 4?']: hanya bila kalimatnya pertempuran yang
  terjadi. "never attacked", "had they won", "won the throne", "won
  over the nobles" FAIL; "rode out against the Mongols, and won",
  "won the battle", "At daybreak, they attacked" sah. Naskah Baghdad
  v2.11 dicek utuh: "won" hanya di B4-09, "attacked" hanya di B4-11
  dan B23-05, ketiganya pertempuran. B23-05 masih [UNVERIFIED].
- Dua pihak berbeda, keduanya ada di `pasukan[]` (dicek gate 04
  dan adapter; beat renderer tidak membawa pasukan[] dari
  adapter).
- Aset: hanya PNG pedang silang terkunci (renderer mencocokkan
  sha256 MANIFEST).
- Posisi = PUSAT tanda (`lonlat` plan, `xy` beat). Banner,
  kepung, pin memakai `xy` pojok kiri atas.
- Ukuran default 72 px pada lebar 1920 [TEST], rentang uji
  56/72/96.
- Lapisan: paling atas troop-banner, di bawah label.
- Label nama: renderer FAIL bila kotak tanda menimpa kotak
  label beat. Gate 04 dan adapter tidak mengukurnya.
- Tidak dijamin mesin: "met" diplomatik, kalimat negatif,
  pengepungan tanpa bentrokan sungguhan, label yang sudah
  terbakar di base.
- Satu beat dengan pasukan yang bergerak: lewat `gerak_peta.bentrok`
  (troop-rules "Gerak peta"); tandanya muncul saat kedua barisan
  bertemu. Pasukan ber-`masuk` tanpa bentrok tetap ditolak renderer.
- Armada laut: tanda sama (pendapat Kowalski) — **menunggu
  vonis Skipper**.
- Belum dibangun: animasi pop/fade, timing kata, troop blok di
  renderer.
