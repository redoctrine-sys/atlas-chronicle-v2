# Atlas Chronicle v2

Rumah kanonik baru Atlas Chronicle, dibuat 2026-12-25 atas perintah Skipper
karena repo lama (`atlas-chronicle`) banyak tumpang tindih aturan.
Repo lama tidak dihapus; v2 adalah rumah aturan dan kode yang berlaku.

## Konsep seri

Episode = **keadaan dunia pada satu potongan waktu** (gaya CK3/EU4).
Kebanyakan isinya kekacauan, tetapi kekacauan bukan premis tunggalnya.
Kota pada judul adalah **penanda waktu**, bukan pusat cerita.
Penonton tahu sechaos apa dunia itu dan menerima informasi, bukan dibuat
merasakan menjadi penduduk. Seri tidak terikat satu benang (Mongol/Salib);
usulan episode wajib menawarkan di luar benang itu juga.

## Status

- Episode 1 "The World When Constantinople First Fell (1198–1215)":
  **terbit** 2026-12-21, https://youtu.be/WeT3wTQCRa0 @AtlasChronicle1.
  Tidak diproduksi ulang.
- Episode 2 "The World When Baghdad Fell (1251–1264)": kandidat naskah
  v2.9 (379 baris VO sesudah revisi prolog 2026-12-25), belum divonis
  kunci final; draf render ada, bukan final. Render full menunggu vonis
  Skipper.

## Cara pakai repo

- `docs/ATURAN-AKTIF.md` — **satu-satunya rumah aturan aktif**. Skill dan
  engine menunjuk ke sana; aturan tidak disalin ulang di banyak tempat.
- `docs/CHECKLIST-PRODUKSI.md` — satu checklist gabungan produksi.
- `docs/AUDIT-TUMPANG-TINDIH.md` — alasan v2 dibuat, duplikasi repo lama.
- `skills/` — 8 skill inti: script-forge, story-and-shots, map-timeline,
  review_kontinuitas, animasi-code-peta, pencipta-bgm-sfx, produksi-vo,
  footage-finder.
- `engine/` — kode jalur sekarang: assembly panel/zoom Vox
  (`efek_assembly.py`, `frame_beat.py`, `kamera_world.py`), efek beat
  (`mapstyle/efek_beat.py`, `animasi_wilayah.py`, `animasi_efek.py`,
  `selera_gerak.py`), Rel Fullscreen (`rel_fullscreen_engine.py`), gate
  aset (`cek_aset_basi.py` + `acuan-terkunci.json`). Sisa `mapstyle/`
  adalah warisan jalur engine lima level: dipakai untuk war/micro dan
  aset terkunci, bukan jalur utama world map lagi. `block_engine.py`
  sengaja tidak dibawa (memuat hunk lama EDGE_AA; tinggal di repo lama).

Mp4/VO/aset episode belum rilis tidak pernah masuk repo ini.
