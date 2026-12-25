# ATURAN AKTIF — Atlas Chronicle (satu rumah kanonik)

Berlaku sejak 2026-12-25. Aturan Skipper menang atas saran reviewer/skill.
Aturan yang digantikan dicatat satu baris [DIGANTIKAN], tidak disalin penuh.

## Konsep dan naskah

- Premis = keadaan dunia pada potongan linimasa; kota judul = penanda
  waktu. Arc terkait = tulang + kilasan tak terkait; hidup orang biasa
  wajib; mekanisme "berita" ditolak; story hanya bila signifikan + ironi
  terang; durasi mengikuti napas. Standar Skipper: "aku cukup dengan
  video yang menggairahkan untuk ditonton".
- **Prolog (2026-12-25):** rentang tahun dulu ("This is the story of the
  years <awal> to <akhir>."), lalu penanda masa ("One marker of that age
  is the fall of <kota>."), lalu sebutan kota penanda, lalu tragedi
  penanda subjek-objek jelas, lalu kilasan area lain.
- **Kilasan area satu pola bahasa (2026-12-25, utamanya prolog):**
  "In <tempat>, <siapa melakukan apa>, padahal/karena <ironinya>."
  Menyapu barat ke timur; tiap kilasan janji yang dibayar di bloknya.
- Tanpa ambiguitas: pelaku/armada/pasukan dinamai asal + muatan +
  pemimpin; casus belli = pemicu + validasi; "peace" hanya sesudah
  perang sebelumnya diceritakan; kata ganti hanya bila calonnya tunggal.
- Blok penjelasan tanpa adegan dan tanpa tragedi dipotong/dijadikan adegan.
- **Tanpa skor tanpa rubrik** yang dikunci Skipper.
- Kata terkunci tidak diubah tanpa izin Skipper; narasi boleh di-twist
  mengikuti visual, yang belum verified ditandai [BELUM VERIFIED] dan
  tidak jadi fakta persis tanpa hedge/vonis.
- Quote layar hanya yang terverifikasi kata-per-kata (episode 2: Juwayni).

## Visual dan peta

- **Model Vox untuk world map (2026-12-25), pembedanya permainan zoom:**
  satu base world map, kamera kontinu, zoom di kata tempat, zoom-out
  kilasan area, pan menyusuri, tahan diam saat pukulan; satu gerak pelan
  per transisi, tidak sama dua beat berurutan. Pin/label selalu code,
  base bersih tanpa label terbakar.
- **Region/tactical dihapus (2026-12-25)** sebagai kategori frame,
  diganti zoom level kontinu (usulan keterbacaan: 1x world, 2–3x
  kawasan, 5–8x lokal hanya bila base ≥3840px).
  [DIGANTIKAN 2026-12-25: lima level world/region 2000/tactical 1000/
  war 350/micro 20 sebagai kategori frame; war/micro tetap untuk
  pertempuran.]
- Contour/relief: world Vox datar; lapisan relief fade-in saat zoom
  dalam (tile relief bersih sejajar base, bukan ekstrak frame berlabel).
- Peta fullscreen sampai tepi frame; peta berkotak margin krem = cacat.
  Data sheet boleh panel; still bersih, inset hanya data sheet.
- Peta, still, data sheet sejajar sebagai alat informasi; beat VO memilih.
  Peta kosong >3 dtk diperingatkan, >6 dtk wajib alasan tertulis/ganti
  visual ("Aku tidak ingin peta kosong tanpa action terlalu lama").
- Aset terkunci diajukan untuk dipakai di frame yang cocok (blok pasukan,
  shield token 50×61 emblem terverifikasi, ship v4, castle micro denah,
  panah gradasi A, banner, inset/legend) dan frame peta lolos gate
  acuan terkunci sebelum assembly.
- Tokoh bernama dari belakang/jauh/siluet; figurant anonim boleh menghadap
  kamera; still non-grafis tanpa darah; pertempuran tidak fullscreen,
  hanya akibat sesudah kontak. Pop-up tokoh penting, bukan fullscreen.
- Subtitle plakat Alegreya; grading render ulang base, bukan patch;
  background terkunci tidak di-patch.

## Pasukan (terkunci 2026-12-24)

- Blok pasukan hanya bila beraksi/bergerak. **Garnisun diam dan tidak
  melakukan kontak tidak digambar** (dua syarat). Vassal disebut VO =
  blok berlabel asal beda warna. Shot kontak wajib kontak terlihat.
  Keluar castle hanya bila naskah menyebut keluar/menyerah/sortie.
  Legend hanya pihak yang tampil. Biru Abbasid (45,105,185) terbaca;
  gate anti nyaris hitam. Landscape selalu ada di war map.

## Rel Fullscreen dan jeda napas

- Tiap perpindahan blok: rel berwarna per arc, kartu still ber-leader-line,
  zoom out → geser/zoom rel → still berikutnya fullscreen rel tetap
  terlihat → peta. Background parchment satu lembar utuh, tidak di-patch.
  Timeline hanya di transisi.
- Ringkasan blok/babak (JN) ditulis di naskah dan diucapkan VO di gerak
  rel; hening 3 dtk hanya batas babak/pukulan terberat; quote
  terverifikasi ditahan 7,0 dtk.
- Checklist 5 masukan (Background, Rel, Script, Still, Peta): satu gagal,
  render final menolak.

## Audio dan render

- VO terpisah, subtitle wajib, narator terkunci per seri (Helio).
  Pace kandidat **speed 88 + jeda 0,50 dtk** (terukur 2,19–2,21
  kata/dtk) — **belum kunci final**, vonis telinga Skipper.
- Loudness −16 LUFS ±0,5, TP ≤−1,0 (kunci skill sendiri, bukan aturan
  YouTube). BGM CC BY wajib atribusi kartu kredit + deskripsi.
- Final episode 2+ 1920×1080; 960×540 hanya tes/QC. Contact sheet dulu,
  render full hanya atas perintah Skipper.
- Audit monetisasi tiap episode: pindai kekerasan naskah, still
  non-grafis, nada dokumenter, badge AI kecil, label Altered/synthetic,
  upload Unlisted dulu; deskripsi+About menyebut inspirasi CK3/EU4.

## Cara kerja

- Vonis mata/telinga Skipper mengalahkan audit/gate/reviewer; vonis
  kualitatif diteruskan dalam kata-katanya, tidak diubah jadi angka.
- Revisi produksi disertai perbaikan skill terkait saat itu juga;
  keputusan format besar dipropagasi ke skill, tidak menunggu terbit.
- Paket visual/repo: hasil ditunjukkan, vonis Skipper dulu, commit/push
  sekali untuk paket yang disetujui. Mp4 belum rilis tidak di-push.
- QC still saat generate dengan review_kontinuitas. Log usage tiap
  generate. Satu file satu pemilik.
