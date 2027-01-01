# Rencana musik dan suara: Baghdad v2.11, prolog dan blok 1-25

RANCANGAN, belum dilihat Skipper. Dibuat Claude (Sonnet) 30 Des 2026. Bukan render; tidak ada yang sudah didengar. Gaya acuan: A2 dan blok 5 versi B (`skill/06-audio/bgm-sfx-creator/creator/audio-rules.md`, "Musik mengalir"). Naskah tidak punya blok 7 dan 9. Kata naskah tidak diubah.

## Aturan campur, berlaku di semua blok
- **Ducking:** musik sekitar 13 LU di bawah narator; di jeda 1,5 detik ke atas 10 LU; tidak pernah lebih dekat dari 10 LU saat narator bicara. Gerak volume paling cepat 4 dB per detik.
- **Fade:** masuk paling sedikit 1,5 detik, keluar paling sedikit 2 detik. Mulai dan selesai di batas frasa lagu (`ukur_lagu.py`).
- **Masuk:** 0:00 di bawah kalimat jembatan. Jeda pembuka 2,6 detik; blok 4 0,9 detik; blok 25 narator sekitar detik ke-1 dan potong ke peta saat "map".
- **Tanpa silang:** `ukur_lagu.py` atas 9 lagu (30 Des) menyatakan semua pasangan JANGAN disilang. Blok dua lagu pindah lewat satu hening: lagu pertama meluruh, lagu kedua masuk sesudahnya.
- **Hening:** satu per blok. "kalimat X" = X dibacakan tanpa musik.
- **SFX dan suara tempat: tidak ada**, di semua blok. Gaya A2 yang diterima memang tanpa efek dan suara tempat, dan bunyi antarmuka dilarang di adegan sejarah.
- Posisi dipatok ke id baris. Angka detik (~) hanya perkiraan dari tabel narasi; hitung ulang dari rekaman saat membuat peta `peta-suara/1`.

## Per blok
| Blok | Durasi | Lagu, masuk dan keluar | Hening | Catatan |
|---|---|---|---|---|
| prolog | 2:36 | Crusade: 0:00 sampai akhir, keluar di hening | jeda sesudah P06 (~0:47-0:49) | Tema episode. Naik sesudah P06 kembali pelan |
| 01 | 2:00 | The Pyre: 0:00 sampai akhir, keluar di hening | jeda sesudah B1-10 (~1:30-1:32) | Pelan; turun sebelum B1-10 (anak-anak diambil) |
| 02 | 2:24 | Constance: 0:00 sampai akhir, keluar di hening | kalimat B2-13 (~2:00-2:07) | Lagu 2:20, blok 2:24: mepet. Akhiri di akor penutup lagu |
| 03 | 2:19 | Death of Kings: 0:00 sampai akhir, keluar di hening | kalimat B3-13 (~2:08-2:12) | Gelap dan lambat, puncak lagu ditaruh sebelum B3-13 |
| 04 | ~2:44 | **Terkunci:** Crusade, Long Note Two (`peta-suara-blok04-v1.json`) | ikuti peta | Jeda pembuka 0,9 detik |
| 05 | ~2:02 | **Terkunci:** Lost Time, Long Road Ahead (`peta-suara-blok05-versi-B.json`) | ikuti peta | "Versi B" |
| 06 | 2:39 | Meditation Impromptu 02: 0:00 sampai sebelum B6-10 (~1:39)<br>Long Note Two: sesudah B6-10 (~1:49) sampai akhir | kalimat B6-10 (~1:39-1:49) | Eropa tenang, lalu Acre |
| 08 | 2:24 | Achilles: 0:00 sampai sebelum B8-06 (~0:59)<br>Lost Time: sesudah B8-06 (~1:10) sampai akhir | kalimat B8-06 (~0:59-1:10) | Achilles sampai gajah berbalik (B8-05), Lost Time sesudah utusan mati |
| 10 | 2:47 | The Pyre: 0:00 sampai akhir, keluar di hening | kalimat B10-18 (~2:40-2:47) | Sultan mati: kalimatnya sendirian |
| 11 | 2:39 | Long Note Two: 0:00 sampai sebelum B11-08 (~1:21)<br>Meditation Impromptu 02: sesudah B11-08 (~1:28) sampai akhir | kalimat B11-08 (~1:21-1:28) | Tekanan pencatat, lalu duka |
| 12 | 3:23 | Crusade: 0:00 sampai sebelum B12-12 (~2:06)<br>Constance: sesudah B12-12 (~2:15) sampai akhir | kalimat B12-12 (~2:06-2:15) | Kampanye, lalu batu di Kholm dan tombak Sandomierz. Lagu kedua meluruh sebelum B12-19 selesai |
| 13 | 1:33 | The Pyre: 0:00 sampai akhir, keluar di hening | jeda sesudah B13-04 (~0:48-0:50) | Kematian Mongke |
| 14 | 2:52 | Constance: 0:00 sampai sebelum B14-09 (~1:22)<br>Long Road Ahead: sebelum B14-09 sesudah jeda (~1:24) sampai akhir | jeda sebelum B14-09 (~1:22-1:24) | Berita duka, lalu jalan ke utara membuka |
| 15 | 1:59 | Death of Kings: 0:00 sampai akhir, keluar di hening | kalimat B15-10 (~1:37-1:43) | Menunda dan menyerah |
| 16 | 3:23 | Crusade: 0:00 sampai akhir, keluar di hening | jeda sesudah B16-11 (~2:36-2:37) | Satu lagu: puncaknya ditaruh di B16-10 s.d. B16-10d (Ain Jalut) |
| 17 | 2:54 | Constance: 0:00 sampai sebelum B17-08 (~1:24)<br>Long Note Two: sesudah B17-08 (~1:36) sampai akhir | kalimat B17-08 (~1:24-1:36) | Ragu, lalu masuk kota |
| 18 | 2:19 | Lost Time: 0:00 sampai akhir, keluar di hening | kalimat B18-15 (~2:10-2:19) | Salé: kalimat terakhir sendirian |
| 19 | 2:37 | Long Note Two: 0:00 sampai sebelum B19-10 (~1:37)<br>Death of Kings: sesudah B19-10 (~1:47) sampai akhir | kalimat B19-10 (~1:37-1:47) | Gandum Almaliq, lalu kota diambil |
| 20 | 2:44 | The Pyre: 0:00 sampai akhir, keluar di hening | kalimat B20-11 (~1:54-1:58) | Puncak jatuh sebelum es pecah |
| 21 | 1:49 | Meditation Impromptu 02: 0:00 sampai akhir, keluar di hening | kalimat B21-08 (~1:16-1:21) | Intim, satu anak panah per nama |
| 22 | 1:32 | Achilles: 0:00 sampai sebelum B22-06 (~1:01)<br>Constance: sesudah B22-06 (~1:11) sampai akhir | kalimat B22-06 (~1:01-1:11) | Perang, lalu kehilangan di Florence |
| 23 | 3:00 | Long Road Ahead: 0:00 sampai sebelum B23-09 (~1:27)<br>Lost Time: sesudah B23-09 (~1:40) sampai akhir | kalimat B23-09 (~1:27-1:40) | Mindaugas dibunuh: hening, lalu Lost Time mulai di B23-10 |
| 24 | 2:22 | Meditation Impromptu 02: 0:00 sampai akhir, keluar di hening | kalimat B24-14 (~2:09-2:22) | Meja keluarga sudah hilang |
| 25 | 1:48 | Death of Kings: 0:00 sampai sebelum B25-06 (~0:48)<br>Long Road Ahead: sesudah B25-06 (~0:56) sampai akhir | kalimat B25-06 (~0:48-0:56) | Penutup; paduan suara Long Road Ahead sesudah B25-06. Musik mulai 0:00 di bawah rel timeline, narator sekitar detik ke-1 |

## Berkas ada dan kurang
| Aset | Lagu | Durasi | Dipakai di blok | sha256 sama dengan katalog |
|---|---|---|---|---|
| bgm01 | Crusade | 3:19 | 4: prolog, 04, 12, 16 | ya |
| bgm02 | The Pyre | 3:53 | 4: 01, 10, 13, 20 | ya |
| bgm03 | Long Note Two | 7:42 | 5: 04, 06, 11, 17, 19 | ya |
| bgm04 | Constance | 2:20 | 5: 02, 12, 14, 17, 22 | ya |
| bgm05 | Death of Kings | 2:24 | 4: 03, 15, 19, 25 | ya |
| bgm06 | Achilles | 1:01 | 2: 08, 22 | ya |
| bgm07 | Meditation Impromptu 02 | 4:09 | 4: 06, 11, 21, 24 | ya |
| bgm08 | Lost Time | 3:47 | 4: 05, 08, 18, 23 | ya |
| bgm09 | Long Road Ahead | 2:26 | 4: 05, 14, 23, 25 | ya |

- **Ada:** 9 lagu di `dari-muse/bgm-sfx/audio/masuk/`. Rencana utama tidak butuh unduhan baru.
- **Durasi mepet:** 16: Crusade 3:19, blok 3:23; 22: Achilles 1:01, perlu 1:01.
- **Belum ada:** berkas peta `peta-suara/1` (JSON) untuk prolog dan blok selain 4 dan 5; campuran dan `suara_check.py` belum dijalankan.
- **Pengulangan:** beberapa lagu muncul di 4-5 blok. Kalau mau paling banyak 3 (usulan sesi cloud, bukan aturanmu), calon penggantinya: Lost Frontier (11, 14, 19), Night Vigil (15, 18), Virtutes Instrumenti (12, 22), The Parting (14, 21), Hero Down (20). Semua CC BY 4.0 menurut `CALON-LAGU-DAN-SUARA.md`, **belum diunduh, belum diukur, belum dipilih**.
- **Diputuskan Skipper 30 Des 2026 ("Buang"):** video FINAL tanpa suara ruang buatan mesin. Suara ruang itu hanya boleh di ANIMATIC. Saat membuat peta JSON untuk FINAL, jangan isi `"ruang": "sintetis-uji"` (peta blok 5 versi B masih memuatnya).

## Kredit (kartu penutup dan deskripsi YouTube)
```text
MUSIC

"Crusade" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"The Pyre" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Long Note Two" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Constance" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Death of Kings" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Achilles" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Meditation Impromptu 02" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Lost Time" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

"Long Road Ahead" Kevin MacLeod (incompetech.com)
Licensed under Creative Commons: By Attribution 4.0 License
http://creativecommons.org/licenses/by/4.0/

Changes: the music was shortened, its volume was adjusted, and it was mixed with narration.
```
- Lisensi: CC BY 4.0 untuk kesembilan lagu, menurut `asset-catalog.json` (halaman lisensi tidak kubuka ulang hari ini).
- **Content ID:** bgm08 dan bgm09 tanpa penanda di halaman lagu (catatan unduhan 29 Des). bgm01-bgm07: **tidak kuperiksa**. Jangan menjanjikan bebas klaim.
- Kredit final dibuat `kredit_suara.py` dari berkas yang benar-benar terpakai; hapus judul yang tidak jadi dipakai. SFX tidak dipakai, jadi tanpa kredit SFX. Kredit gambar dan peta (termasuk Cliopatria) di luar daftar ini.
