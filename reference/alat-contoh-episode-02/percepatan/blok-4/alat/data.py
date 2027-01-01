import re
# rumus dari 13 rekaman blok 5: 0,301*kata + 1,273*kalimat + 0,181*koma
A,B,C=0.301,1.273,0.181
def tts(t):
    for a,b in (("1257","twelve fifty-seven"),("1258","twelve fifty-eight")): t=t.replace(a,b)
    return t
def dur(t):
    t=tts(t); return A*len(t.split())+B*len(re.findall(r'[.?!:]',t))+C*t.count(',')
# beat: kode, baris, tahan tambahan (detik, alasan), [baris tabel: kalimat, tampil, terlihat, alasan]
NEW='(baru)'; ADA='(sudah ada)'
B4=[
("B4-R",["JN3"],None,[
 ("And in 1257, Hulagu had a question for the stars.","Rel timeline","Timeline episode, zoom ke Blok 4, membuka jadi gambar pasar Baghdad sebelum perang","Pembuka tetap tiap blok"),
 ("Should he attack Baghdad?","Still","Gambar pasar yang sama satu layar, membesar pelan","Penonton melihat kota yang dipertaruhkan"),
]),
("B4-Q",[],None,[
 ("(tanpa suara) \"They came, they sapped, they burnt, they slew, they plundered and they departed.\"","Data sheet","Kutipan langsung muncul di perkamen dan ditahan 5 detik, dengan asalnya: penyintas Bukhara, 1220. Di bawahnya nada rendah atau angin pelan","Pergantian babak. Hening 3 detik di depannya dibuang (Skipper 17:07: \"terlalu banyak hening di openingnya\")"),
]),
("B4-01",["B4-01"],None,[
 ("So Hulagu asked the astrologer the Great Khan had given him.","Still","Peramal berlutut di depan Hulagu di dalam tenda "+ADA,"Dua orang yang disebut ada di gambar"),
 ("The answer was no.","Still","Gambar yang sama, kamera mendekat ke tangan peramal yang terangkat","Jawabannya terbaca dari tangannya"),
]),
("B4-02",["B4-02"],None,[
 ("Touch the caliph, the astrologer warned Hulagu, and the sun will not rise, nor the rain fall.","Still","Baghdad di waktu fajar, tetapi langitnya tetap gelap dan tanahnya retak "+NEW,"Ramalannya digambar supaya bisa dibalas di baris terakhir"),
 ("A great king will die this year.","Still","Gambar yang sama, kamera mendekat ke istana yang gelap","Masih ramalan yang sama"),
]),
("B4-03",["B4-03"],None,[
 ("Then Hulagu asked al-Tusi.","Still","Al-Tusi berdiri di depan Hulagu di tenda yang sama "+NEW,"Gambar lama jubahnya beda dengan al-Tusi di blok 5"),
 ("None of that will happen, al-Tusi said: you will simply take the caliph's place.","Still","Gambar yang sama, kamera mendekat ke al-Tusi","Ia yang sedang bicara"),
]),
("B4-04",["B4-04"],None,[
 ("That is how the story was told at a Mongol court, fifty years later.","Data sheet","Gulungan: siapa yang menulis cerita ini dan kapan","Penonton perlu tahu ini cerita yang ditulis belakangan"),
]),
("B4-04b",["B4-04"],None,[
 ("Hulagu took the second answer.","Still","Kembali ke gambar al-Tusi, kamera mendekat ke Hulagu","Keputusannya milik Hulagu"),
]),
("B4-06",["B4-06"],(0.7,"supaya kartunya sempat menutup"),[
 ("Hulagu already had a cause for war.","Peta","Zoom dari Asia Barat ke Irak dan Persia, wilayah Mongol diwarnai","Pindah dari ramalan ke politik"),
 ("He had demanded that the caliph submit, and the caliph had refused.","Peta + kartu kecil","Wilayah khalifah diwarnai, kartu tegak khalifah al-Musta'sim muncul dengan garis ke Baghdad "+NEW,"Ia tokoh utama blok ini, dan namanya belum pernah tampil"),
]),
("B4-07",["B4-07"],None,[
 ("In January 1258, Hulagu's army closed on Baghdad from both banks of the Tigris.","Peta + banner","Zoom peta dunia: dua banner Mongol berjalan pelan dengan jejak titik, Hulagu dari Hamadan ke tepi timur Tigris, Baiju dari Mosul ke tepi barat","Perjalanan jauh terbaca di peta luas (Skipper 17:13: \"ini gak lebih baik menggunakannya pada map world zoomed?\")"),
]),
("B4-07b",["B4-07"],None,[
 ("Much of that army was not Mongol.","Peta perang","Masuk ke medan perang: tiga blok Mongol sudah mengepung, pasukan Georgia dan Armenia menyusul, warnanya lain","Menyiapkan kalimat berikutnya"),
]),
("B4-08",["B4-08"],(1.0,"napas"),[
 ("Christian soldiers from Georgia and Armenia marched in its ranks.","Still","Barisan prajurit Georgia dan Armenia di antara penunggang Mongol "+NEW,"Kalimatnya tentang orang"),
 ("Their kings had submitted to the Mongols years before.","Still","Gambar yang sama, kamera mendekat pelan, lalu napas 1 detik","Menjelaskan kenapa mereka ikut"),
]),
("B4-09",["B4-09"],None,[
 ("An Armenian prince was there, and told what he saw.","Still","Pangeran Armenia bercerita, seorang biarawan menulisnya "+NEW,"Tiga kejadian berikutnya berasal dari saksi ini"),
]),
("B4-09b",["B4-09"],None,[
 ("The caliph's commander rode out against the Mongols, and won.","Peta perang","Pasukan khalifah bergerak keluar ke barat laut dan bertemu pasukan Mongol, lalu Mongol mundur","Serangan dan mundurnya terlihat di katanya"),
]),
("B4-10",["B4-10"],None,[
 ("That night, the commander sat down to eat and drink.","Still","Panglima makan di dalam tenda di medan perang, malam hari "+NEW,"Gambar lama terjadi di istana, padahal ia berkemah di luar kota"),
 ("Tomorrow, he wrote to the caliph, I will finish the last of the Mongols.","Still","Gambar yang sama, kamera mendekat ke surat yang ditulis","Suratnya yang dibicarakan"),
]),
("B4-11",["B4-11"],None,[
 ("In the dark, the Mongols broke the canal banks and flooded the ground behind the caliph's army.","Still","Prajurit Mongol menggali tepi kanal, air mengalir ke api unggun di kejauhan "+NEW,"Banjir belum bisa digerakkan di peta kita"),
]),
("B4-11b",["B4-11"],(1.2,"supaya bentroknya sempat terlihat"),[
 ("At daybreak, they attacked.","Peta perang","Pasukan Mongol menutup dari depan, tanda bentrok, sisa pasukan khalifah lari ke Baghdad","Akibat malam itu selesai dalam satu gerakan"),
]),
("B4-12",["B4-12"],None,[
 ("The siege itself took less than two weeks.","Peta perang","Denah Baghdad, pasukan Mongol menutup lingkaran, tanggal 29 Jan–10 Feb 1258","Sama dengan pengepungan di prolog"),
]),
("B4-12b",["B4-12"],None,[
 ("On the tenth of February, the caliph came out and gave up his city.","Still","Khalifah berjubah hitam keluar dari gerbang menuju pasukan Mongol yang memakai topi bulu, tanpa sorban "+NEW,"Kalimatnya persis isi gambar"),
]),
("B4-13",["B4-13"],None,[
 ("The Armenian account says crowds climbed over each other at the gates, to be the first to surrender.","Still","Kerumunan berdesakan di gerbang "+ADA,"Kalimatnya persis isi gambar"),
]),
("B4-14",["B4-14"],(1.0,"napas"),[
 ("By the same account, Hulagu's soldiers divided the crowds, led them from the walls, and killed them out of sight.","Still","Jalan kosong di luar tembok, hanya ada jubah yang tertinggal, lalu napas 1 detik "+ADA,"Pembunuhannya tidak diperlihatkan, sesuai kata out of sight"),
]),
("B4-15",["B4-15"],None,[
 ("Baghdad had opened its gates, and it was looted for about a week.","Peta perang","Denah Baghdad: pasukan yang tadi mengepung masuk lewat gerbang, lalu menyebar di dalam kota, tanggal 13–20 Feb 1258","Memecah deretan gambar diam, dan terlihat kota yang tadi terkepung sekarang dimasuki"),
]),
("B4-16",["B4-16"],None,[
 ("How many died? Hulagu claimed two hundred thousand.","Data sheet","Gulungan: 200,000, dengan asalnya sebagai klaim Hulagu sendiri","Angka harus tampil bersama siapa yang mengklaimnya"),
]),
("B4-16a",["B4-16a"],None,[
 ("A Baghdad chronicle repeated a figure of more than eight hundred thousand.","Data sheet","Gulungan kedua: more than 800,000 dan asal angkanya","Dua angka tidak dicampur dalam satu gulungan"),
 ("Neither number can be checked.","Data sheet","Gulungan kedua ditahan","Memberi waktu membaca"),
]),
("B4-17",["B4-17"],None,[
 ("On the twentieth of February, the caliph was executed.","Still","Senja, khalifah berjubah hitam digiring penunggang kuda menjauh dari tembok "+ADA,"Jubahnya sama dengan baris 25, jadi penonton mengenalinya"),
 ("The accounts do not agree on how.","Still","Gambar yang sama, kamera mendekat pelan","Caranya tidak digambar karena sumbernya berbeda-beda"),
]),
("B4-18",["B4-18"],(2.0,"hening penutup"),[
 ("And the next morning, the sun came up.","Still","Baghdad yang sama dengan baris 6, sekarang matahari terbit, ditahan 2 detik "+NEW,"Ramalan di baris 6 terbukti salah"),
]),
]
REL_TAHAN_JN=0.2; QUOTE=5.0; VO_MULAI=0.8
# --- rekaman asli Muse (JN3 belum ada, masih taksiran) ---
import json,os
_VM=os.environ.get('VO_ASLI','/home/user/uji4/vo-manifest-asli.json')
_U={u['id_baris']:u for u in json.load(open(_VM))['unit']} if os.path.exists(_VM) else {}
ASLI={}; MULAI_KATA={}   # (baris, urutan kalimat tabel) -> detik; detik kata pertama sesudah batas
SAMBUNG={'B4-07b','B4-04b','B4-09b','B4-11b','B4-12b'}
def _siapkan():
    per={}
    for k,bar,ex,rows in B4:
        for q in bar: per.setdefault(q,[]).extend((k,r[0]) for r in rows)
    for q,L in per.items():
        if q not in _U: continue
        ts=_U[q]['kata_ts']; i=0; batas=[0.0]
        for n,(k,t) in enumerate(L):
            assert [x['kata'] for x in ts[i:i+len(t.split())]]==t.split(),(q,t)
            MULAI_KATA[(k,t)]=ts[i]['mulai_s']-batas[-1] if n else 0.0
            i+=len(t.split())
            batas.append(round((ts[i-1]['selesai_s']+ts[i]['mulai_s'])/2,3) if i<len(ts) else _U[q]['durasi_dtk'])
            ASLI[(k,t)]=round(batas[-1]-batas[-2],3)
_siapkan()
def lama(k,t): return ASLI.get((k,t)) or dur(t)
def hitung():
    out=[];t=0;n=0
    for k,bar,extra,rows in B4:
        d=[lama(k,r[0]) for r in rows]
        if k=="B4-R": dd=[VO_MULAI+d[0], d[1]+REL_TAHAN_JN]
        elif k=="B4-Q": dd=[QUOTE]
        else:
            dd=d[:]; dd[0]+=0 if k in SAMBUNG else 0.3; dd[-1]+=(0 if k+'b' in SAMBUNG else 0.3)+(extra[0] if extra else 0)
        rr=[]
        for r,x in zip(rows,dd):
            n+=1; rr.append(dict(no=n,mulai=t,detik=round(x,1),kalimat=r[0],tampil=r[1],lihat=r[2],alasan=r[3],vo=lama(k,r[0]),kode=k)); t+=x
        out.append(dict(kode=k,baris=bar,rows=rr,durasi=sum(dd),extra=extra,mulai=rr[0]['mulai']))
    return out,t
if __name__=='__main__':
    o,t=hitung()
    from collections import Counter
    c=Counter()
    for b in o:
        print(b['kode'],round(b['durasi'],1),[ (r['no'],r['detik']) for r in b['rows']])
        for r in b['rows']: c[r['tampil']]+=r['detik']
    print(t,c)
    # cocokkan kata dengan naskah
    N=open('/mnt/project-files/atlas-chronicle-v2-perbaikan/poles-naskah-script-forge/20261229-baghdad-script-forge-script-v2.11.0.md').read()
    nas={m[0]:m[1].strip() for m in re.findall(r'- \*\*([A-Z]+\d+(?:-\d+[a-z]?)?)\*\* \[TAHUN[^\]]*\] — (.*)',N)}
    got={}
    for b in o:
        for k in b['baris']: got[k]=(got.get(k,'')+' '+' '.join(r['kalimat'] for r in b['rows'])).strip()
    for k in got: print(k, 'SAMA' if got[k]==nas[k] else ('BEDA',got[k],nas[k]))
    print('kurang',[k for k in nas if k.startswith('B4-') and k not in got])
