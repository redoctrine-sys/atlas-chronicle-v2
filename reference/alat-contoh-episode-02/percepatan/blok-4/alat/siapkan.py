"""Render UJI blok 4: plan dengan nama gambar akhir, kotak pengganti berketerangan, rekaman hening."""
import json,sys,os,re,wave,hashlib,copy
sys.path.insert(0,'/home/user/kerja4'); import data
from PIL import Image,ImageDraw,ImageFont
K='/home/user/uji4/'; R='/home/user/repo/skill/'
G={ # kode -> (berkas, ukuran, keterangan)
'B4-02':('b4-02-ramalan-fajar-gelap','Baghdad waktu fajar,\nlangit tetap gelap'),
'B4-03':('b4-03-al-tusi-menjawab-hulagu','Al-Tusi menjawab Hulagu\ndi dalam tenda'),
'B4-04b':('b4-03-al-tusi-menjawab-hulagu',''),
'B4-08':('b4-08-prajurit-georgia-armenia','Prajurit Georgia dan Armenia\nberbaris bersama Mongol'),
'B4-09':('b4-09-pangeran-armenia-bercerita','Pangeran Armenia bercerita,\nbiarawan menulis'),
'B4-10':('b4-10-panglima-di-tenda-medan','Panglima makan\ndi tenda medan perang'),
'B4-11':('b4-11-kanal-dijebol-malam','Mongol menjebol\ntepi kanal, malam'),
'B4-12b':('b4-12-khalifah-keluar-gerbang','Khalifah keluar\ndari gerbang'),
'B4-18':('b4-18-matahari-terbit','Matahari terbit\ndi atas Baghdad'),
'B4-04':('b4-04-gulungan-juru-tulis-tabriz','Juru tulis di Tabriz'),
'B4-16':('b4-16-gulungan-surat-hulagu','Surat Hulagu'),
'B4-16a':('b4-16a-gulungan-kronik-baghdad','Kronik Baghdad'),
'B4-06':('b4-06-kartu-tegak-al-mustasim',"Kartu tegak\nal-Musta'sim")}
KERTAS,TINTA=(214,204,180),(92,74,52)
F=R+'03-raw-asset/typography/result/font/alegreya-sans/'
F+=sorted(x for x in os.listdir(F) if x.endswith('.ttf'))[0]
def kotak(uk,teks,p):
    im=Image.new('RGB',uk,KERTAS); d=ImageDraw.Draw(im); w,h=uk; t=min(uk)//60
    d.rectangle((t,t,w-1-t,h-1-t),outline=TINTA,width=t//2)
    for a in range(0,w+h,h//6): d.line((a,0,a-h,h),fill=(206,195,169),width=t//3)
    isi='MENUNGGU GAMBAR\n'+teks; b=min(uk)//11
    while True:
        f=ImageFont.truetype(F,b); bb=d.multiline_textbbox((0,0),isi,font=f,align='center',spacing=b//3)
        if bb[2]-bb[0]<w*.8: break
        b-=2
    d.multiline_text((w/2,h*.45),isi,font=f,fill=TINTA,anchor='mm',align='center',spacing=b//3)
    im.save(p)
plan=json.load(open('/home/user/kerja4/blok04-rancangan.json')); ent=[]; sudah={}
os.makedirs(K+'kotak',exist_ok=True); os.makedirs(K+'vo',exist_ok=True)
for b in plan['beats']:
    if b['kode'] not in G: continue
    nm,ket=G[b['kode']]; kartu=b['kode']=='B4-06'; scroll=b['peran']=='data'
    ref=('character-card/' if kartu else 'scroll-still/' if scroll else 'scene-still/')+'20261229-'+nm+'-UJI.png'
    if ref not in sudah:
        p=K+'kotak/'+nm+'-KOTAK.png'; uk=(768,1984) if kartu else (2048,1152); kotak(uk,ket,p)
        sudah[ref]=1; ent.append(dict(id=ref,path=p,sha256=hashlib.sha256(open(p,'rb').read()).hexdigest(),penanda=True,jenis_penanda='KARTU' if kartu else 'STILL',beat=b['kode'],status='test: kotak penanda UJI, bukan aset',licence_status='own-code',width=uk[0],height=uk[1]))
    if kartu: b['kartu_peta']['kartu_ref']=ref; b['kartu_peta'].pop('celah_aset',None)
    elif scroll: b['kartu']['still_ref']=ref; b.pop('celah_aset',None)
    else: b.update(aset_ref=ref,still={'file':ref,'asal_popup':False},rute_aset='generate'); b.pop('celah_aset',None)
json.dump(plan,open(K+'blok04-siap-gambar.json','w'),ensure_ascii=False,indent=1)
ent.append(json.load(open(K+'base.json')))
json.dump(ent,open(K+'kotak/penanda-manifest.json','w'),ensure_ascii=False,indent=1)
# rekaman hening
teks={}
for k,bar,ex,rows in data.B4:
    for q in bar: teks.setdefault(q,[]).extend(r[0] for r in rows)
unit=[]
for i,(q,ks) in enumerate(teks.items(),1):
    ts=[];t=0
    for s in ks:
        d=data.dur(s); w=s.split(); bob=[len(x)+2 for x in w]; ucap=max(d-0.7,0.6*d); x=t+0.1
        for a,c in zip(w,bob):
            z=x+ucap*c/sum(bob); ts.append(dict(kata=a,i=len(ts),mulai_s=round(x,3),selesai_s=round(z,3),ts_sumber='estimated')); x=z
        t+=d
    n=round(t*24000); p=K+'vo/%s.wav'%q
    with wave.open(p,'wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(24000);f.writeframes(b'\0\0'*n)
    unit.append(dict(id_unit='u%03d'%i,id_baris=q,babak='BABAK II',teks_kanon=' '.join(ks),teks_tts=data.tts(' '.join(ks)),berkas=q+'.wav',sha256=hashlib.sha256(open(p,'rb').read()).hexdigest(),durasi_dtk=round(n/24000,3),onset_dtk=0.1,offset_dtk=round(n/24000-0.5,3),kata_kanon=len(ts),jeda_sesudah_rancang=0.0,kata_ts=ts))
json.dump(dict(versi_manifest='1.0',bahasa='en',naskah_sha256=plan['naskah_sha256'],catatan=['HENING, bukan rekaman. Durasi dan waktu kata = perkiraan rumus blok 5. Hanya untuk render UJI.'],unit=unit),open(K+'vo-manifest-hening.json','w'),ensure_ascii=False,indent=1)
print(len(ent),len(unit),sum(u['durasi_dtk'] for u in unit))
