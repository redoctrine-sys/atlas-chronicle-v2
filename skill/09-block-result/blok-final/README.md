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

## Membuat FINAL blok [Skipper 2027-01-01, disetujui di sesi]

Jenis tersendiri: satu blok naskah **lengkap**, VO asli, aset final
berlisensi, semua gate lulus, tanpa bahan UJI/placeholder. Klip
sebagian atau lebih dari satu blok tidak memenuhi. FINAL episode
penuh tetap menuntut seluruh naskah.

1. `render_blok.py ... --blok N --mode final` (segmen per beat).
2. `susun_manifest.py ... --plan <plan blok N> --kind FINAL
   --blok --gate-input NAMA=FILE ...`
3. `--blok` menulis `"cakupan": "blok"` di `asm.json`; tidak perlu diedit
   tangan.
4. `assemble_ep2.py --manifest <kerja>/asm.json --script <naskah>
   --vo-manifest <kerja>/asm.vo.json --out <kerja>/rakit
   --skipper-order perintah.json` (menjalankan `manifest_check.py`
   dan QC sendiri) menghasilkan `<nama>_BLOK.mp4`.
5. Sesudah vonis kunci: `kunci_blok.py <nama>_BLOK.mp4 --blok N
   --vonis "..." --tanggal YYYY-MM-DD`.

`kunci_blok.py` hanya menerima nama berakhiran `_BLOK` tanpa "uji".
