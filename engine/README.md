# Engine

Kode yang terbukti dipakai; tidak ditulis ulang pada v2. Aturan aktif:
`docs/ATURAN-AKTIF.md` §3–§6. Berkas ini hanya peta kode.

- Jalur world map sekarang: `kamera_world.py`, `frame_beat.py`,
  `efek_assembly.py`.
- Efek beat: `mapstyle/efek_beat.py`, `mapstyle/animasi_wilayah.py`,
  `mapstyle/animasi_efek.py`, `mapstyle/selera_gerak.py`.
- Transisi antarblok: `rel_fullscreen_engine.py`.
- Gate aset: `cek_aset_basi.py` + `acuan-terkunci.json`;
  `cek_aturan_aktif.py` memeriksa rujukan aturan.
- Sisa `mapstyle/` adalah warisan jalur lama untuk war/micro dan aset
  terkunci (§4), bukan jalur utama world map. Nama berkas warisan
  (region/tactical) adalah nama kode lama, bukan kategori frame aktif.
- `block_engine.py` sengaja tidak dibawa dari repo lama.
