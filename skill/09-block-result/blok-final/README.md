# blok-final

Hasil render **blok yang sudah dikunci** Skipper, dikirim ke
sini sebagai bukti blok final.

Aturan masuk: hanya blok yang vonis kuncinya sudah dicatat
(tanggal + kata vonis Skipper) di README `09-block-result`
atau catatan pendamping berkas, beserta sha256 berkasnya.
Blok yang belum dikunci tetap di `uji/`.
Pengiriman: `skill/05-video-creator/motion/creator/scripts/kunci_blok.py`
(menyalin video dan mencatat vonis serta sha256 di `KUNCI.md`; tidak
mengomit). Berkas binary
disimpan dengan Git LFS.
