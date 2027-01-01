import hashlib,glob,os
from PIL import Image
ST04="""Oil painting in the manner of Eugene Delacroix, warm ochre and gold palette, visible brushwork, natural light, realistic human proportions. The Delacroix reference governs brushwork, light and palette ONLY. Do NOT copy its costumes, armour, architecture or composition. Do NOT add 19th-century Orientalist dress or ornament. Depict {w} in {t} exactly as specified below. Do NOT include any object, vehicle, clothing, material, or technology from after {t} — no electricity, engines, modern glass, plastic, or printed text."""
WT={1:("Baghdad","1258"),2:("western Persia","1257"),3:("Tabriz, Persia","1310"),4:("Baghdad","1258"),5:("Iraq","1258"),6:("Armenia","1265"),7:("Iraq","1258"),8:("Iraq","1258"),9:("Baghdad","1258"),10:("Persia","1262"),11:("Baghdad","1290"),12:("Baghdad","1258")}
NEG="""No text, no numerals, no writing, no signature, no letters, no inscriptions, no watermark inside the painting. No telescope, no glass lamps or lanterns, no firearms, no Ottoman pencil minarets, no modern objects, no blood, no corpses, no big flames."""
SUB="""Keep the bottom centre calm (the lowest 15 percent of the height, middle 60 percent of the width): only ground, carpet or cloth, no faces, hands or key objects."""
G=[
(1,"6, 7","b4-02-ramalan-fajar-gelap-UJI.png","2048 x 1152","Touch the caliph, the astrologer warned Hulagu, and the sun will not rise, nor the rain fall. A great king will die this year.",["A6","A7"],
 "Wide view across a dry plain toward the walled city of Baghdad on the far bank of a shrunken Tigris, at the hour when dawn should come. The sky is still dark slate and violet from edge to edge, no sun, no moon, no stars, only a dead grey line on the horizon. The foreground earth is cracked and pale, dead reeds, an empty irrigation ditch. In the centre of the skyline the caliph's palace and its dome stand unlit and black. Nobody in sight. Mood: a prophecy, the world stopped. Leave open sky in the centre above the palace, because the same composition will be repainted with a sunrise there.",
 "matahari, bulan, bintang, manusia, api. Komposisi ini dipakai ulang persis di gambar 12, jadi simpan berkas kerja dan seed-nya"),
(2,"8, 9, 11","b4-03-al-tusi-menjawab-hulagu-UJI.png","2048 x 1152","Then Hulagu asked al-Tusi. None of that will happen, al-Tusi said: you will simply take the caliph's place.",["A1","A3"],
 "Interior of the same large Mongol felt tent as reference A3, same lattice walls, carpets, low brazier and clay oil lamps. On the right third stands Nasir al-Din al-Tusi, seen from behind, dressed exactly as in reference A1: white turban, long brown robe with thin gold trim over a cream tunic. He is calm and upright beside the open tent flap, one open hand turned toward the ordinary evening sky outside as he answers. His face is not visible. On the left third, seated on furs and seen from behind, is Hulagu exactly as in reference A3: black hair, dark fur-trimmed cap, dark green quilted coat, leather belt. His head is turned toward al-Tusi, his face not visible. Between them a low table with a small plain brass astrolabe. Two Mongol guards far back in shadow. Lamplight falls on al-Tusi's shoulders and hand.",
 "wajah Hulagu dan wajah al-Tusi, juga dari samping; peramal dari gambar A3, takhta emas, bola dunia. Al-Tusi dan Hulagu harus cukup terpisah supaya kamera bisa mendekat ke salah satunya"),
(3,"10","b4-04-gulungan-juru-tulis-tabriz-UJI.png","2048 x 1152","That is how the story was told at a Mongol court, fifty years later.",["A8"],
 "A scriptorium in Tabriz, Persia, around 1310, daylight from a high window. In the centre a Persian scribe in a turban sits cross-legged on a rug, his head bowed low over his work, copying a very large manuscript on a wooden folding stand. The stand is turned so that we see the back of the leather binding and not the pages. Reed pens, an ink pot and stacked closed volumes beside him, one assistant carrying a closed volume in the background.",
 "halaman yang terlihat isinya, miniatur bergambar yang meniru naskah asli, kursi atau meja Eropa"),
(4,"13","b4-06-kartu-tegak-al-mustasim-UJI.png","768 x 1984","He had demanded that the caliph submit, and the caliph had refused.",["A1","A2","A5"],
 "Vertical character card in exactly the same template as references A1 and A2: same parchment, same rounded ornamental frame, same empty name plaque at the top, same circle behind the head, same small Baghdad skyline vignette at the bottom, same sepia-tinted drawing style. The figure is the last Abbasid caliph of Baghdad, al-Musta'sim, in his mid-forties, full length, side view facing right, dark trimmed beard, dignified and still. He wears the Abbasid black: a long plain black robe with a thin gold woven band on the upper sleeve and a black turban. Hands folded, holding nothing.",
 "mahkota, pedang, jubah berwarna, latar gelap. Tulisan nama AL-MUSTA'SIM dipasang dengan kode, huruf dan letaknya sama dengan A1, bukan digambar generator"),
(5,"16, 17","b4-08-prajurit-georgia-armenia-UJI.png","2048 x 1152","Christian soldiers from Georgia and Armenia marched in its ranks. Their kings had submitted to the Mongols years before.",["A7"],
 "A long army column crossing the flat winter plain of Iraq in cold morning light. In the foreground, Georgian and Armenian soldiers of the 1250s, some mounted and some on foot, moving left to right: lamellar and mail armour, conical iron helmets, wool cloaks, round or almond-shaped shields, a few plain banners with a small simple cross. Behind and beside them ride Mongol horsemen with fur-trimmed caps, quilted coats and composite bows on small sturdy horses, so the two groups are clearly different but in one column. Tired, resigned faces. Low dust, palm groves far away.",
 "zirah pelat atau helm tertutup ksatria Eropa, salib merah besar, gaya Perang Salib, pertempuran"),
(6,"18","b4-09-pangeran-armenia-bercerita-UJI.png","2048 x 1152","An Armenian prince was there, and told what he saw.",["A8"],
 "Quiet stone room of an Armenian monastery in the 1260s, soft daylight through a small arched window. On the left an ageing Armenian prince in a dark red wool coat with fur collar sits on a wooden bench, seen from behind, leaning forward, one hand raised as he remembers. His face is not visible. On the right an Armenian monk in a black hooded habit listens and writes with a reed pen in a bound manuscript on a slanted wooden desk. The desk faces the monk, so we see its wooden back and not the page. A plain carved stone cross on the wall between them.",
 "wajah pangeran, pemandangan perang di jendela, halaman yang terlihat isinya, jubah biarawan Katolik Eropa"),
(7,"20, 21","b4-10-panglima-di-tenda-medan-UJI.png","2048 x 1152","That night, the commander sat down to eat and drink. Tomorrow, he wrote to the caliph, I will finish the last of the Mongols.",["A5","A8"],
 "Night inside a military field tent on the open plain north-west of Baghdad, January 1258. The caliph's army commander, a strong man in a turban and a dark blue quilted coat over mail, sits on a carpet, seen from behind and slightly to the left, relaxed after a victory. His face is not visible. In front of him a low tray with flatbread, dates, meat and a metal cup. To the right of the tray his hand holds a reed pen over a small sheet that is mostly hidden by his sleeve and shows no writing. His sword and helmet lie carelessly behind him. The tent flap is open to the dark: rows of small campfires, tents and flat empty ground, no buildings at all. Light from two clay oil lamps.",
 "wajah panglima, istana, jendela, tembok atau menara Baghdad di latar, permadani dinding mewah. Itu kesalahan gambar lama yang diganti"),
(8,"22","b4-11-kanal-dijebol-malam-UJI.png","2048 x 1152","In the dark, the Mongols broke the canal banks and flooded the ground behind the caliph's army.",["A7"],
 "Moonless night on the plain north-west of Baghdad. In the foreground left, eight to ten Mongol soldiers in quilted coats and fur-trimmed caps dig silently with wooden spades and mattocks through the raised earthen bank of an irrigation canal. The bank has just given way: dark water pours through the gap and spreads in a wide shallow sheet across the flat ground toward the right. Far away on the right, small and warm, the campfires and tents of an army that has not noticed. Faint starlight reflected on the moving water.",
 "bendungan batu, ledakan, orang tenggelam, kota, jembatan"),
(9,"25","b4-12-khalifah-keluar-gerbang-UJI.png","2048 x 1152","On the tenth of February, the caliph came out and gave up his city.",["A4","A5"],
 "Repaint reference A4 with the same composition: on the left the brick city wall and open pointed-arch gate of Baghdad with palms, in the middle the last Abbasid caliph seen from behind in a long black robe and black turban, walking away from the gate with three attendants a few steps behind, on the right a waiting group of Mongol soldiers beside their horses with two plain dark red banners, grey clearing sky, wet winter ground. Correct the Mongols: fur-trimmed felt caps or conical helmets, quilted knee-length coats closed on the right side, leather boots, composite bows in cases, long braided hair.",
 "sorban pada prajurit Mongol (ini alasan gambar lama diganti), lambang di panji, wajah khalifah. Jubah khalifah harus sama hitamnya dengan A5"),
(10,"29","b4-16-gulungan-surat-hulagu-UJI.png","2048 x 1152","How many died? Hulagu claimed two hundred thousand.",["A8"],
 "Close view of a wooden table in a chancery, 1262, side daylight. In the centre a long parchment letter, folded shut and tied with a cord, with one large plain square patch of red ink on its outer side, held by the two hands of a messenger in a travelling cloak. An open leather document tube beside it. The outer side of the letter carries no writing, and the red square is flat colour with no design.",
 "tulisan atau pola di cap merah, surat yang terbuka, wajah, lilin Eropa mewah"),
(11,"30, 31","b4-16a-gulungan-kronik-baghdad-UJI.png","2048 x 1152","A Baghdad chronicle repeated a figure of more than eight hundred thousand. Neither number can be checked.",["A8"],
 "Close view of a thick bound chronicle, closed, on a low wooden stand in a dim Baghdad study, late 13th century. An old writer's hand rests on the worn leather cover, a reed pen laid down beside it as if he could write no more. An ink pot, a clay oil lamp and a few rolled sheets around it. The cover is plain, with no title and no writing.",
 "halaman terbuka, tulisan, angka, wajah"),
(12,"34","b4-18-matahari-terbit-UJI.png","2048 x 1152","And the next morning, the sun came up.",["gambar 1 hasilmu sendiri"],
 "Repaint image 1 (b4-02) with exactly the same viewpoint, horizon, river, walls, palace and dome, every building in the same place and size. Now an ordinary winter morning: the sun has just risen behind the palace in the centre, pale gold light over the city and the water, a clear soft blue sky, thin smoke rising from a few districts. The foreground is normal damp winter soil with green reeds. Nobody in sight. The feeling is plain and quiet, not triumphant.",
 "sinar dramatis, pelangi, manusia, api, sudut pandang yang berbeda dari gambar 1. Buat sesudah gambar 1 jadi"),
]
sha=lambda p:hashlib.sha256(open(p,'rb').read()).hexdigest()
L=["# Permintaan gambar blok 4 untuk Muse","",
"Dari: Claude, untuk Atlas Chronicle v2, episode Baghdad. Tanggal: 29 Des 2026.",
"Dasar: tabel tampilan blok 4 dikunci Skipper 29 Des 2026 16:17 WIB. Semua hasil berstatus UJI sampai Skipper menilainya.","",
"Berkas ini berdiri sendiri. Yang dibutuhkan hanya berkas ini dan folder `acuan/` di sebelahnya.","",
"## Ringkasan","","| No | Baris tabel | Berkas keluaran | Ukuran px | Acuan |","|---|---|---|---|---|"]
for n,b,f,u,k,a,p,x in G: L.append("| %d | %s | `%s` | %s | %s |"%(n,b,f,u,", ".join(a)))
L+=["","Urutan: kerjakan gambar 1 lebih dulu, lalu gambar 12 dari komposisi yang sama. Yang lain bebas.","",
"## Aturan untuk semua gambar","",
"1. PNG, sRGB, tanpa transparansi, ukuran persis seperti tabel.",
"2. **Tulisan \"AI generated\" wajib ada, utuh, dan terbaca.** Pasang dengan kode sesudah gambar jadi, jangan digambar generator. Letak: kanan bawah, bentuknya sama dengan yang ada di A7 dan A8 untuk still, dan A1 untuk kartu. Pada gambar 2048 x 1152 kotaknya sekitar x 1863 sampai 2035, y 1111 sampai 1142. Pada kartu 768 x 1984 sekitar x 531 sampai 751, y 1922 sampai 1967.",
"3. Area subtitle tenang: 15% bagian bawah, 60% bagian tengah lebar gambar. Tidak ada wajah, tangan, atau benda penting di situ. Tidak berlaku untuk kartu (gambar 4).",
"4. Wajah tokoh bernama tidak terlihat di still, juga dari samping: Hulagu, al-Tusi, khalifah, panglima, dan pangeran Armenia. Tokoh tanpa nama boleh terlihat wajahnya, asal bukan potret dekat. Kartu (gambar 4) mengikuti model kartu A1 dan A2, hadap samping.",
"5. Gaya mengikuti still blok 5 yang disetujui (A7, A8). Blok gaya dan larangan di tiap prompt disalin dari aturan still repo, jangan dipotong.",
"6. Tidak ada huruf atau aksara buatan generator di dalam gambar.",
"7. Gambar 3, 10, dan 11 masuk ke gulungan data sheet: tepinya dileburkan sekitar 110 px kiri-kanan dan 60 px atas-bawah, dan ukurannya mengecil. Taruh isi pentingnya di tengah, tidak lebih dekat dari 200 px ke tepi. Mesin memasang lagi tulisan \"AI generated\" di layar, tetapi berkasnya tetap wajib memuatnya.",
"8. Jangan memperbaiki gambar lama dengan tambalan. Buat dari nol memakai acuan.",
"9. Kalau satu hal di prompt bertentangan dengan fakta sejarah yang kamu tahu, tulis di catatan, jangan diubah diam-diam.","",
"## Gambar acuan","","| Kode | Berkas | Dipakai untuk | sha256 |","|---|---|---|---|"]
KET={"A1":"sorban dan jubah al-Tusi; bentuk kartu; tulisan AI generated di kartu","A2":"bentuk kartu tegak","A3":"tenda dan sosok Hulagu dari belakang","A4":"susunan gambar 9; prajuritnya salah kostum","A5":"jubah hitam khalifah","A6":"tembok dan bangunan Baghdad","A7":"gaya lukisan luar ruangan yang disetujui; tulisan AI generated di still","A8":"gaya lukisan dalam ruangan yang disetujui"}
AC={}
for p in sorted(glob.glob('acuan/*')): AC[os.path.basename(p)[:2]]=p; L.append("| %s | `%s` | %s | `%s` |"%(os.path.basename(p)[:2],p,KET[os.path.basename(p)[:2]],sha(p)))
L+=["","## Prompt per gambar","","Blok prompt sudah lengkap, jadi bisa disalin langsung."]
for n,b,f,u,k,a,p,x in G:
    ac=", ".join("`%s`"%AC[i] if i in AC else i for i in a)
    full=("" if n==4 else ST04.format(w=WT[n][0],t=WT[n][1])+" ")+p+" "+("" if n==4 else SUB+" ")+NEG
    L+=["","### Gambar %d: baris %s"%(n,b),"","- **Berkas:** `%s`"%f,"- **Ukuran:** %s px"%u,"- **Kalimat narasi:** %s"%k,"- **Acuan yang harus dipakai:** %s"%ac,"- **Tidak boleh ada:** %s."%x,"","```text",full,"```"]
L+=["","## Yang harus dikembalikan","",
"Push ke repo `redoctrine-sys/atlas-titipan`, folder `dari-muse/blok-4/`: 12 PNG dan satu `MANIFEST-BLOK-4.json`. Berkas yang belum jadi boleh menyusul, asal manifestnya menyebut mana yang belum.","",
"Satu entri per gambar, semua field wajib:","","```json",
'''[
  {
    "no": 1,
    "nama_berkas": "b4-02-ramalan-fajar-gelap-UJI.png",
    "baris_tabel": [6, 7],
    "ukuran_px": [2048, 1152],
    "sha256": "<sha256 berkas akhir, sesudah tulisan AI dipasang>",
    "prompt_persis": "<prompt yang benar-benar dikirim, termasuk perubahanmu>",
    "alat": "<nama alat dan model>",
    "versi_alat": "<versi, atau 'tidak diketahui'>",
    "seed": "<angka, atau 'tidak tersedia'>",
    "dibuat": "2026-12-29T17:00:00+07:00",
    "acuan": ["A6", "A7"],
    "label_ai": {"teks": "AI generated", "kotak": [1863, 1111, 2035, 1142]},
    "percobaan": 1,
    "qc": "<yang kamu periksa dan hasilnya>",
    "catatan": "<beda dari prompt, atau kosong>",
    "status": "UJI"
  }
]''',"```","","## Periksa sebelum push","",
"- Ukuran persis, dan tulisan \"AI generated\" utuh.","- Sorban dan jubah al-Tusi sama dengan A1. Tidak ada wajah tokoh bernama yang terlihat di still.","- Jubah khalifah hitam di gambar 4 dan 9, sama dengan A5.","- Tidak ada prajurit Mongol yang memakai sorban di gambar mana pun.","- Gambar 1 dan 12 ditumpuk: tembok, kubah, dan garis cakrawala jatuh di tempat yang sama.","- Tidak ada huruf palsu, lampu kaca, atau teropong.","- sha256 di manifest cocok dengan berkas yang di-push.",""]
open('PERMINTAAN-MUSE-BLOK-4.md','w').write("\n".join(L))
print(len(G),len("\n".join(L)))
