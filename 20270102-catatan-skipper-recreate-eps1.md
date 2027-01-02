# Catatan Skipper atas recreate episode 1 Konstantinopel

Dicatat 2027-01-02 18:55 WIB, kata Skipper sendiri, perintah "Catat dulu ini" — catatan saja, belum perintah perbaikan.

1. Wash terlalu jarang muncul.
2. Action map kurang banyak. Contoh Venice menyerang Zara, harusnya ada jalan menyala dari Venice ke Zara.
3. Opsi mengurangi aturan wash muncul ketika kamera berhenti.
4. Ketika dua wilayah berkaitan, contoh Venice dan Zara, keduanya harusnya menyala; dan ketika yang disebut kota, harusnya pin menyala.
5. Ketika ada penyebutan area berkurang atau bertambah, harusnya ada transisi wash.
6. Kartu tokoh berbeda style dengan Baghdad. Dan juga tidak ada kartu tokoh di map yang muncul.
7. Data sheet posisi image terhadap tinggi kanvas tidak centered.
8. Daftar kota waktu zoom out dan zoom in tidak berbeda. Harusnya waktu zoom out lebih sedikit, waktu zoom in lebih banyak. Ketika transisi, banyak glitch border atau nama kota dan berpindah-pindah terus. (ditambah Skipper 18:57 WIB)
9. Berharap lebih banyak action on map atau variasi still sejalan dengan naskah. (ditambah Skipper 19:04 WIB)
10. Kapal tidak ada transisi, kapal di tengah daratan. (ditambah Skipper 19:05 WIB)
11. Aturan target kota: ketika kota menjadi target bukan negaranya, pin kotanya yang menyala bukan negaranya; kalau kota yang diserang sebagai targetnya adalah negara atau wilayah, maka wilayahnya yang menyala. (ditambah Skipper 19:06 WIB)
12. Font label kota terhadap kotak labelnya terlalu mepet. (ditambah Skipper 19:07 WIB)
13. Art style beda jauh dengan Baghdad, utamanya kartu tokoh. (ditambah Skipper 19:23 WIB) Sebab terverifikasi: prompt still Delacroix ST-04 diterapkan lane recreate ke kartu, padahal kartu rumahnya data-sheets §9 sepia perkamen panel lengkung/sketsa sepia terkunci Skipper 26 Desember; Delacroix satu gaya 30–31 Desember untuk still Baghdad, kartu Baghdad tidak pernah digenerate ulang Delacroix. Perlu gerbang banding spesimen terkunci sebelum generate massal.

## Review Kowalski (ditambahkan atas perintah Skipper 19:04 WIB)

Vonis: layak ditonton, belum layak publikasi apa adanya. Metode: 36 frame sampel tiap ±2 menit, 12 frame titik kritis, loudnorm dan silencedetect penuh; bukan tonton 66 menit utuh. Laporan lengkap: `~/workspace/your_files/review-recreate-eps1-20270102/laporan-review.md`.

1. Subtitle menimpa plakat nama kartu, berulang 20:00 Arthur, 22:00 Dandolo, 28:00 Eleanor, 30:00 Kaloyan, 52:25 Temujin. Perbaikan murah bakar ulang subtitle geser posisi.
2. Label "AI generated" dobel bertumpuk 62:01, chip tahun 1215 di atas still epilog.
3. Teks Rel Timeline terpotong saat zoom 00:02 dan 61:58–62:00.
4. Audio mono 1 kanal, BGM ikut mono.
5. Hening >2 detik di bawah −50 dB pada 05:29, 32:51, 49:32.
6. Still sama dipakai lama: Konstantinopel 00:16–00:25, Temujin 52:25–52:31, Magna Carta 61:10–61:30.
7. Label zoom jauh kecil, hilang di layar kecil.
8. Wash titik kritis aman menurut frame; Navarre wash masuk bersama nama terasa membantu.
9. Lolos: kartu profil penuh, still Delacroix satu gaya, AI generated terbaca, api nol di sampel, wash opsi C bukan biru laut, loudness −16,32 LUFS true peak −1,17.
10. Pra-publikasi tetap: lisensi bingkai scroll belum terverifikasi, aset UJI kunci Kowalski auto, wash Latin/Nicaea snapshot 1206, naskah v3 belum vonis mata Skipper.

## Problem baru cek lane kedua (ditambahkan atas perintah Skipper 19:23 WIB)

Metode 199 frame tiap 20 detik; laporan `~/workspace/your_files/review-recreate-eps1-20270102/cek-baru/laporan-problem-baru.md`.

1. Kartu tokoh tegak pillarbox blur 19:10, 31:50, 41:10, 58:50; ±70% layar blur kosong, plakat nama kosong.
2. Chip tahun tidak cocok narasi 1279 dan 1261; chip melompat 1215 ke 1204 antarblok.
3. Transisi bocor 29:50 irisan adegan tetangga kedua tepi.
4. Chip tahun merah sendiri 42:30.
5. Dead air ±21 jeda >1 detik di bawah −45 dB, terpanjang 2,7 detik.
6. Aset berulang lintas blok: Innocent III 4×, Boniface/Tamar/Alexios III 3×.
7. Peta dunia Amerika dan Australia utuh pada 1203; label bertumpuk zoom jauh.
8. Sungai highlight biru terang Yellow River dan Nil.
9. Still aneh tiang gantungan kosong 47:10, salib raksasa 02:30.
10. Kompas mawar hanya dua kali; kredit data peta tertutup subtitle; chip kadang di still kadang tidak.
11. Penutup abrupt peta 1221 tanpa kartu kredit layar.
12. Bentuk wash Flanders/Almohad/Iberia 1248 meragukan, perlu cek mask.

## Acuan Blok 5 versi B scene al-Tusi (dimasukkan atas perintah Skipper 19:47 WIB)

Klip yang diingat Skipper: Blok 5 Baghdad versi B suara, titipan cabang `claude/serah-terima-sonnet`, `20261229-blok05-UJI-suara-versi-B.mp4` 122,6 detik; scene al-Tusi 90,5 detik sampai akhir, potongan 32,1 detik di `~/workspace/your_files/20261229-blok5-scene-al-tusi-30s-UJI.mp4`. Isinya: peta perkamen zoom out Baghdad, jalan Baghdad–Mosul–Maragha menyala merah, pin Maragha menyala, kartu tokoh al-Tusi tegak muncul di map kanan atas terhubung garis ke Maragha, chip tahun 1259, shield Mongol Empire, still observatorium dan al-Tusi mengukur planet, subtitle kotak perkamen. Action map, jalan menyala, kartu tokoh di map, pin target ada di versi B, hilang di recreate episode 1 — acuan perbaikan poin 2, 4, 6, 11.

## Re-review putaran baru (tiga lane, cacat lama tidak diulang)

Laporan `~/workspace/your_files/review-recreate-eps1-20270102/re-review/laporan-re-review.md`.

1. Micro kota kosong: lima micro nol pasukan/kapal/kontak; micro Konstantinopel sama 1203 dan 1204, rantai ke tenggara bukan Galata; Béziers still kosong 24,42 detik narasi pembantaian; pelabuhan Zara terbalik.
2. Rel Timeline ±7,5 detik tiap awal blok, ±157 detik total, thumbnail tujuan tidak cocok VO jembatan; AI generated dobel sistematis tiap awal blok dan semua micro.
3. Wash telat pola populasi: 98 wash median penuh 1,72 detik sesudah nama, 45 lebih 2 detik, 14 lebih 6 detik, Almohad prolog ±17 detik.
4. Musik putus semua 21 batas blok, blok genap hening digital 1,3–2,5 detik; loop restart 66:04,5 lonjakan +32,5 dB; bed meloncat ±7 dB, VO antarbaris rentang 4,9 dB.
5. Label negara zoom dunia jatuh wilayah lain; banner melintasi wilayah pihak lain; label kota jauh pin sampai laut; dua gaya label kota.
6. Banner Mongol kekaisaran tunggal 1202 saat narasi no single ruler; rute Otrar Samarkand melewati Bukhara; Qara Khitai tampil 1219 sesudah Kuchlug dibunuh; legend 0 dari 191 beat peta.
7. Pihak bergerak absen Seljuk Rum, Latin/Cuman, Ghurid, Alarcos; shield Castile di Atlantik.
8. Zoom burst 2–3 detik kecepatan berubah ±20× lalu diam; ±11% runtime nyaris statis.
9. Data sheet gambar tak cocok peristiwa; angka dan ejaan bersih.
10. Subtitle CPS bersih, 55% kartu >42 karakter satu baris lebar, potongan frasa menggantung.

Bersih: hard cut 21/21, zoom ease tanpa lompat, api nol, banner tidak salah pihak, musik tidak menenggelamkan VO, wash tidak hilang tengah kalimat. Keterbatasan sampel terarah, bukan tonton utuh.

## Vonis review 12 catatan Skipper

11 dari 12 terbukti penuh, kapal separuh; laporan `~/workspace/your_files/review-12-catatan-skipper-20270102/laporan-review-12-catatan.md`. Akar bersama aturan wash/deklarasi per beat dan lapis jalan/kartu_peta Eropa belum ada.

## Banding detail transisi Blok 5 versi B lawan recreate (perintah Skipper 19:49 WIB)

Laporan penuh + bukti berdampingan: `~/workspace/your_files/review-recreate-eps1-20270102/banding-blok5b-vs-recreate/laporan-banding-transisi.md` dan `bukti-berdampingan.jpg` di folder sama. Metode frame Blok 5 tiap 1 detik, scene al-Tusi tiap 0,5 detik, jendela recreate Zara/prolog/Navarre/Khwarezm, timing VO dari subtitle.ass dan subtitle terbakar Blok 5 (±0,5 detik). Belum perintah perbaikan.

Inti: di Blok 5 animasi adalah kalimatnya — kamera bergerak selama VO, elemen muncul tepat pada kata yang menyebutnya, ditahan sampai gagasan selesai. Di recreate animasi dekorasi beat — zoom burst lalu diam, wash/pin serentak atau telat, hilang sebelum gagasan selesai, cut memutus peta tengah gagasan.

1. Al-Tusi 90,2–101,2 satu shot peta 11 detik: cut map Baghdad + chip 1259 saat "And the astronomer?", zoom out reveal Maragha, subtitle "In 1259…" mulai 92,5, ±94,5 kartu di map + pin menyala + rute merah Baghdad–Maragha muncul di tengah kalimat saat nama/tempat disebut, tahan ±6 detik sampai kalimat selesai, cut still observatorium di gagasan baru. Venice–Zara 4:40–5:11 dipecah peta–micro kosong–kartu Innocent–peta–still; pin Zara sudah menyala sebelum kata "Zara", Venice tidak menyala, tanpa rute, "Zara fell" tanpa perubahan visual.
2. Highlight Blok 5 masuk pada katanya: border Mongol ±33 saat zoom settle, Tigris biru ±38,5 saat sungai disebut lalu kamera mengikuti sungai. Recreate: wash Almohad prolog muncul ±15 detik sesudah kata; wash Navarre tiga kerajaan serentak 54:17 tengah daftar nama, bukan satu per nama, Almohad tidak menyala; wash Khwarezm timing benar 52:39 tetapi kilasan ±2 detik hilang sebelum gagasan lanjut.
3. Kartu Blok 5: di map terhubung pin, atau fullscreen ruang langit nama "DOQUZ KHATUN" reveal ±22 saat nama diucapkan, keterangan menyusul frasa. Recreate kartu fullscreen plakat sejak frame pertama, subtitle menimpa plakat, tidak ada kartu di map, kartu Innocent tampil saat VO soal Dandolo.
4. Kamera Blok 5 zoom satu arah selama kalimat lalu settle-tahan, zoom out kota sedikit zoom in detail bertambah, label stabil. Recreate zoom burst 2–3 detik lalu diam, daftar kota tidak berbeda, label berpindah/glitch.
5. Cut Blok 5 hanya batas gagasan (10 cut/122,6 detik, shot 6–17 detik), still lama dengan reveal bertahap; Rel ±5 detik tile tujuan terbaca cocok VO. Recreate cut per beat, Rel ±7,5 detik/blok thumbnail tidak cocok VO teks terpotong.
6. Subtitle Blok 5 kotak perkamen dua baris tidak menimpa subjek; chip tahun berubah pada gagasan; satu shield pihak dibicarakan. Recreate bar hitam lebar menimpa plakat, chip melompat/merah, shield+label ramai jatuh wilayah lain.
7. Seharusnya: satu gagasan satu shot; kamera hidup selama VO; reveal konteks→rute→pin→kartu mengikuti kata, pihak berkaitan keduanya menyala, target kota pin target wilayah wash; wash masuk <0,5 detik dari kata, majemuk satu per nama, tahan selama frasa, transisi wash pada kata expanded/lost/fell; kapal/pasukan bergerak di rute menyala; still lama hanya dengan reveal bertahap. Gerbang perbaikan harus cek timing elemen terhadap kata VO, bukan hanya frame bersih.
