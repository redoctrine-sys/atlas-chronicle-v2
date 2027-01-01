import json,copy,re,hashlib,sys
sys.path.insert(0,'/home/user/kerja4')
import data
R='/home/user/repo/'
SP=R+'skill/04-shot-plan/story-and-shots/result/shot-manifest/20261229-baghdad-story-and-shots-shot-manifest-'
b5=json.load(open(SP+'blok05-v1.5.0.json')); pr=json.load(open(SP+'prolog-versi-2-uji-v1.0.0.json'))
B5={b['kode']:b for b in b5['beats']}; P={b['kode']:b for b in pr['beats']}
N10=R+'skill/01-script/script-forge/result/20261229-baghdad-script-forge-script-v2.10.0.md'
NT='/mnt/project-files/atlas-chronicle-v2-perbaikan/poles-naskah-script-forge/20261229-baghdad-script-forge-script-v2.11.0.md'
hit,total=data.hitung(); H={b['kode']:b for b in hit}
PECAH={ # kalimat panjang dibagi di jeda bicara
 "Touch the caliph, the astrologer warned Hulagu, and the sun will not rise, nor the rain fall.":["Touch the caliph, the astrologer warned Hulagu,","and the sun will not rise, nor the rain fall."],
 "None of that will happen, al-Tusi said: you will simply take the caliph's place.":["None of that will happen, al-Tusi said:","you will simply take the caliph's place."],
 "In January 1258, Hulagu's army closed on Baghdad from both banks of the Tigris.":["In January 1258, Hulagu's army closed on Baghdad","from both banks of the Tigris."],
 "Tomorrow, he wrote to the caliph, I will finish the last of the Mongols.":["Tomorrow, he wrote to the caliph,","I will finish the last of the Mongols."],
 "In the dark, the Mongols broke the canal banks and flooded the ground behind the caliph's army.":["In the dark, the Mongols broke the canal banks","and flooded the ground behind the caliph's army."],
 "The Armenian account says crowds climbed over each other at the gates, to be the first to surrender.":["The Armenian account says crowds climbed","over each other at the gates,","to be the first to surrender."],
 "By the same account, Hulagu's soldiers divided the crowds, led them from the walls, and killed them out of sight.":["By the same account, Hulagu's soldiers","divided the crowds, led them from the walls,","and killed them out of sight."],
 "Baghdad had opened its gates, and it was looted for about a week.":["Baghdad had opened its gates,","and it was looted for about a week."],
 "The siege itself took less than two weeks.":["The siege itself took","less than two weeks."],
 "He had demanded that the caliph submit, and the caliph had refused.":["He had demanded that the caliph submit,","and the caliph had refused."]}
def kartu(b):
    k=b['kode']; teks=[(t,r) for r in b['rows'] for t in PECAH.get(r['kalimat'],[r['kalimat']])]
    if k=='B4-R':
        out=[];t=data.VO_MULAI
        for r in b['rows']: out.append(dict(teks=r['kalimat'],mulai_detik=round(t,2),selesai_detik=round(t+r['vo'],2))); t+=r['vo']
        return out
    u=data._U[b['baris'][0]]; ts=u['kata_ts']; W=[x['kata'] for x in ts]
    semua=[r['kalimat'] for x in hit if x['baris']==b['baris'] for r in x['rows']]
    i=len(' '.join(semua[:semua.index(b['rows'][0]['kalimat'])]).split())
    awal=0.0 if k in data.SAMBUNG else 0.3
    batas=0.0 if k not in data.SAMBUNG else round((ts[i-1]['selesai_s']+ts[i]['mulai_s'])/2,3)
    out=[]; m=[]
    for t,_ in teks:
        n=len(t.split()); assert W[i:i+n]==t.split(),t; m.append((t,ts[i]['mulai_s'],ts[i+n-1]['selesai_s'])); i+=n
    for j,(t,a_,z) in enumerate(m):
        mul=awal if j==0 and k not in data.SAMBUNG else awal+a_-batas
        sel=awal+(m[j+1][1] if j+1<len(m) else z+0.25)-batas
        out.append(dict(teks=t,mulai_detik=round(mul,2),selesai_detik=round(min(sel,b['durasi']),2)))
    return out
def kata(k,w,n=0):
    """detik lokal beat saat kata ke-n `w` diucapkan (rekaman asli)"""
    u=data._U[H[k]['baris'][0]]['kata_ts']; L=[x['mulai_s'] for x in u if x['kata'].strip('.,;:!?').lower()==w.lower()]
    return round((0 if k in data.SAMBUNG else 0.3)+L[n],2)
kartu_uji={k:kartu(H[k]) for k in H if k!='B4-Q'}
S='skill/03-raw-asset/still/result/'
ST='scene-still/20261225-baghdad-still-episode-1258-'
def still(k,ref,celah,akt,hub,jang=('tengah','tengah')):
    b=copy.deepcopy(B5['B5-01']); h=H[k]
    b.update(kode=k,baris=h['baris'],vo=' '.join(r['kalimat'] for r in h['rows']),durasi_detik=round(h['durasi'],3),
      subtitle_kartu=kartu(h),teks_layar=[],aksi_cerita=dict(zip(('pelaku','tindakan','sasaran','akibat'),akt)),
      transisi_masuk={'jenis':'cut','hubungan':hub,'alasan':'info-baru'},jangkar_mata={'dari':jang[0],'ke':jang[1]},
      catatan='RANCANGAN blok 4; durasi perkiraan dari jumlah kata, belum ada rekaman.')
    if ref: b.update(aset_ref=ref,still={'file':ref,'asal_popup':'pop-up' in ref},rute_aset='generate'); b.pop('celah_aset',None)
    else: b['celah_aset']={'aset':celah,'alasan':'belum dibuat; menunggu tabel disetujui Skipper','keputusan_fallback':'tidak ada fallback; HELD sampai aset ada'}
    if h['extra']: b['catatan']+=' Tahan %.1f detik: %s.'%h['extra']
    return b
def scroll(k,judul,desk,sumber,akt,hub):
    b=copy.deepcopy(B5['B5-08']); h=H[k]
    b.update(kode=k,baris=h['baris'],vo='' if k=='B4-Q' else ' '.join(r['kalimat'] for r in h['rows']),durasi_detik=round(h['durasi'],3),
      subtitle_kartu=[] if k=='B4-Q' else kartu(h),teks_layar=[judul],aksi_cerita=dict(zip(('pelaku','tindakan','sasaran','akibat'),akt)),
      transisi_masuk={'jenis':'cut','hubungan':hub,'alasan':'napas' if k=='B4-Q' else 'info-baru'},catatan='RANCANGAN blok 4.')
    b['kartu']['border']={'B4-04':'r2c1','B4-16':'r2c4','B4-16a':'r3c3'}[k]
    b['kartu']['deskripsi']={'teks':desk,'sumber':sumber}
    b['celah_aset']={'aset':'isi scroll '+judul,'alasan':'teks menunggu Skipper','keputusan_fallback':'tulis isi di atas base terkunci'}
    return b
beats=[]
r=copy.deepcopy(B5['B5-R']); h=H['B4-R']
r.update(kode='B4-R',baris=['JN3'],vo=' '.join(x['kalimat'] for x in h['rows']),durasi_detik=round(h['durasi'],3),subtitle_kartu=kartu(h),
  aset_ref=[r['aset_ref'][0],'still-card/20261226-baghdad-rel-timeline-still-card-blok04.png'],
  catatan='JN3 di atas pembuka; narator masuk di detik 0,8.')
r['rel_blok']['tile_ref']=r['aset_ref'][1]
r['rel_blok']['tile_rect_collage']=[671,224,795,389]  # diukur dari collage v1.6.0
r['rel_blok']['fase'][-1]['durasi_detik']=round(h['durasi']-5.5,3)
r['peta_jenis']='data'
beats.append(r)
h=H['B4-Q']
beats.append(dict(kode='B4-Q',baris=[],peran='data',keluarga_data='peristiwa',kartu={'varian':'quote'},durasi_detik=data.QUOTE,
  kutipan={'teks':'They came, they sapped, they burnt, they slew, they plundered and they departed.','sumber':'A survivor of Bukhara, 1220','hening_detik':0,'tahan_detik':data.QUOTE,
    'vonis_tahan':'Skipper 2026-12-29 17:07 WIB: "terlalu banyak hening di openingnya" (baris 3 blok 4 saja; aturan umum tidak berubah)'},
  aset_ref='rel-background/20261226-umum-rel-timeline-rel-background-parchment-polos.webp',rute_aset='pakai-ulang',fallback=0,efek=[],teks_layar=[],subtitle_kartu=[],
  deklarasi_warna={},furniture=['border'],fungsi_kalimat='peristiwa',lag_cut_detik=0.5,lag_detik=0,
  transisi_masuk={'jenis':'cut','hubungan':'pembuka ke jeda babak','alasan':'napas'},jangkar_mata={'dari':'tengah','ke':'tengah'},
  aksi_cerita={'pelaku':'penyintas Bukhara','tindakan':'bersaksi','sasaran':'serangan Mongol','akibat':'penonton tahu cara perang ini'},
  inventaris_aset=copy.deepcopy(B5['B5-08']['inventaris_aset']),catatan='Batas Babak I ke II. Kutipan dari naskah: Juwayni, terj. Boyle, hlm. 107; nama pencatatnya pindah ke kredit supaya kartu terbaca dalam 5 detik.'))
beats.append(still('B4-01',ST+'b4-01.webp',None,('peramal','memperingatkan','Hulagu','jawabannya tidak'),'kutipan ke tenda Hulagu'))
beats.append(still('B4-02',None,'still ramalan: Baghdad tanpa matahari',('peramal','meramal bencana','Hulagu','langit gelap, tanah kering'),'tenda ke isi ramalan'))
beats.append(still('B4-03',None,'still al-Tusi menjawab Hulagu di tenda',('al-Tusi','membantah ramalan','Hulagu','Hulagu berani menyerang'),'ramalan ke tenda'))
beats.append(scroll('B4-04','The Compendium of Chronicles','Written by Rashid al-Din, vizier to the Mongols in Persia, around 1310.',['https://en.wikipedia.org/wiki/Jami%27_al-tawarikh (vizier 1304-1316; selesai antara 1306 dan 1311)','https://www.iranicaonline.org/articles/tusi-nasir-al-din-bio/ (kisah jawaban Tusi dikutip dari Jame al-tawarikh hlm. 1007)'],('Rashid al-Din','menulis','kisah ramalan','penonton tahu sumbernya'),'adegan ke sumbernya'))
beats[-1]['vo_potongan']=True
x=still('B4-04b',None,'still al-Tusi menjawab Hulagu di tenda (gambar B4-03)',('Hulagu','memilih jawaban kedua','al-Tusi','perang'),'sumber kembali ke adegan'); x['vo_potongan']=True; beats.append(x)
# peta B4-06
m=copy.deepcopy(B5['B5-03']); h=H['B4-06']; m10=B5['B5-10']
MK='mask/20261229-baghdad-environment-mask-%s-1258-mercator-baghdad-span%d-uji.png'
m.update(kode='B4-06',baris=['B4-06'],vo=' '.join(q['kalimat'] for q in h['rows']),durasi_detik=round(h['durasi'],3),subtitle_kartu=kartu(h),
 panel=m['panel'][3:],tanggal_cerita='1257-09',tahun_layar=1257,event_negara=['mongol','abbasid'],negara_vo=[],mask=['mongol','abbasid'],
 mask_ref=[{'negara':n,'ref':MK%(n,24),'tahun':1258,'kata_pemicu_wash':k,'mask_panel_ref':[MK%(n,40),MK%(n,24)]} for n,k in(('mongol','war'),('abbasid','caliph'))])
m['zoom'].update(dari=40/24,ke=24/24,dari_km=m['panel'][0]['frame_km'],ke_km=2000,kata_pemicu='war',mulai_detik=0.4,durasi_detik=2.4,selesai_detik=2.8)
m['zoom']['dari'],m['zoom']['ke']=15,24
w=m['deklarasi_warna']['wash'][0]; wa=copy.deepcopy([q for q in P['P-04b']['deklarasi_warna']['wash'] if q['negara']=='abbasid'][0]); wa.pop('kata_pemicu_hilang',None)
kal=kata('B4-06','caliph'); w.update(penuh_detik=4.8,hilang_mulai_detik=9.2,hilang_setelah_detik=4.4); wa.update(penuh_detik=round(kal+1.5,2),hilang_mulai_detik=round(kal+3.5,2),hilang_setelah_detik=2.0)
m['deklarasi_warna'].update(wash=[w,wa])
m['kartu_peta']=copy.deepcopy(m10['kartu_peta']); m['kartu_peta'].update(tokoh_id='al-mustasim',pemakaian='perkenalan-pertama',potong=None,nama_detik=kal,kota='Baghdad',kota_detik=round(kal+0.4,2),vo_selesai_detik=round(0.3+sum(q['vo'] for q in h['rows']),2),celah_aset={'aset':"kartu tegak al-Musta'sim",'alasan':'belum dibuat','keputusan_fallback':'HELD sampai aset ada'})
m['aset_ref']=[p['base_ref'] for p in m['panel']]+[MK%('mongol',24),MK%('abbasid',24)]
m.update(transisi_masuk={'jenis':'cut','hubungan':'keputusan ke politik wilayah','alasan':'orientasi'},alasan_visual='sebab perang = siapa menguasai apa, jadi peta',aksi_cerita={'pelaku':'Hulagu','tindakan':'menuntut tunduk','sasaran':'khalifah','akibat':'ditolak'},catatan='RANCANGAN blok 4. Kota Hulagu waktu itu Hamadan (Wikipedia Siege of Baghdad).',teks_layar=['Baghdad'],alasan_peta_lama='dua wash dan kartu tokoh mengisi')
for e in m['efek']: e['kata_pemicu']='war'
for q in m['labels']:
    if q['kelas']=='negara': q['lonlat']=[54.4,28.6]
m['data_blok']['label_wilayah_koordinat']['MONGOL EMPIRE']=[54.4,28.6]
for q in m['labels']:
    if q['teks']=='Euphrates R.': q['lonlat']=[45.4,31.25]  # bagian hilir, supaya kartu punya tempat
# kota yang tidak disebut dilepas supaya kartu tegak punya tempat dekat Baghdad
import os
BUANG=set(os.environ.get('BUANG','Damascus,Jerusalem,Karbala,Najaf,Kufa,Hillah,Hit,Anbar').split(','))
for f in ('labels','pin'): m[f]=[q for q in m[f] if q.get('teks') not in BUANG]
for f in ('kota_regional','kota_lokal'): m['data_blok'][f]=[q for q in m['data_blok'][f] if q not in BUANG]
[m['kartu_peta'].pop(x,None) for x in ('nama','gelar','potong')]; m['alasan_zoom']='Asia Barat ke Irak'
m.pop('jalan',None); m['furniture']=[f for f in m['furniture'] if f!='road']  # kalimatnya tidak menyebut jalan atau dagang
beats.append(m)
# denah perang
BB=[42.601,32.370,46.363,34.140]  # dihitung: Baghdad di gambar (0,4755; 0,452), lebar 350 km
WM='war-map/20261229-baghdad-environment-war-map-base-350-baghdad-16x9-uji.webp'  # potongan 1080 baris dari base 1088
PEDANG='20261226-umum-panah-contact-pedang-silang-alpha.png'
def pedang(kata,ll,a,b): return [dict(jenis='contact',kata_pemicu=kata,pihak=[a,b],lonlat=ll,aset_ref=PEDANG,skematik=True)]
def blok(uid,pihak,var,ke,dari,mul,sel,kata,neg=None,rgb=None,**kw):
    return dict(pihak=pihak,negara=neg or pihak,unit_id=uid,wujud='blok',varian=var,warna_rgb=rgb or {'mongol':[178,46,40],'abbasid':[45,105,185],'georgia':[20,118,122]}[pihak],skala=0.8,posisi={'lonlat':ke,'dari_lonlat':dari},masuk={'mulai_detik':mul,'selesai_detik':sel},gerak=True,aksi=kw.pop('aksi','maju'),kata_pemicu=kata,komandan=kw.pop('komandan',None),sumber=kw.pop('sumber','https://en.wikipedia.org/wiki/Siege_of_Baghdad'),**kw)
def war(k,pas,tgl,chip,akt,hub,simbol=(),negvo=(),leg=()):
    b=copy.deepcopy(P['P-04']); h=H[k]
    b.update(kode=k,baris=h['baris'],vo=' '.join(q['kalimat'] for q in h['rows']),durasi_detik=round(h['durasi'],3),subtitle_kartu=kartu(h),
      aset_ref=[WM],frame_km=350,kanvas={'id':'baghdad','frame_km':350},pasukan=pas,tanggal_cerita=tgl,chip_tengah=[{'detik':0.0,'teks':chip,'tahun_berubah':False}],
      negara_vo=list(negvo),alasan_zoom='medan perang sekitar Baghdad',transisi_masuk={'jenis':'cut','hubungan':hub,'alasan':'orientasi'},
      jangkar_mata={'dari':'tengah','ke':'tengah'},aksi_cerita=dict(zip(('pelaku','tindakan','sasaran','akibat'),akt)),catatan='RANCANGAN blok 4. Letak blok = skema; arah menurut sumber.')
    b['zoom'].update(jenis='war',dari_km=350,ke_km=350,kata_pemicu=None); b['zoom'].pop('kata_pemicu')
    b['panel']=[{'base_ref':WM,'bbox':BB,'span_deg':round(BB[2]-BB[0],3),'frame_km':350,'proyeksi':'mercator','anchor_lonlat':[44.39,33.34],'resep':'war-terkunci'}]
    for q in b['labels']: q['lonlat']=[44.39,33.485]  # di atas gambar kota, bukan menutupinya
    b.pop('kepung',None); b['vo_potongan']=k.endswith('b')
    b['furniture']=['pasukan','shield','subtitle','border',{'jenis':'legend','sifat':'sementara','durasi_detik':3.0,'entri':[{'pihak':p,'teks':t} for p,t in leg]}]+(['contact'] if any(x['jenis']=='contact' for x in simbol) else [])
    if simbol: b['simbol']=list(simbol)
    if any(x['jenis']=='contact' for x in simbol): b['kontak']=True; b['inventaris_aset']['panah-contact']={**b['inventaris_aset']['troop'],'ref':PEDANG,'trigger':'bentrok, kata '+simbol[0]['kata_pemicu'],'ukuran':[72,72]}
    b['identitas_pihak']=[{'pihak':p,'cara':'label-pasukan','alasan':'pihak di medan'} for p,_ in leg]
    iv=b['inventaris_aset']
    for v in iv.values():
        if 'zoom_frame_km' in v: v['zoom_frame_km']=350
    if any(x['jenis'].startswith('panah') for x in simbol): iv['panah-gerak']={**iv['troop'],'ref':'20261226-umum-icons-tokens-panah-gerak-serang-alpha.png','trigger':'serangan disebut VO'}
    return b
hb=lambda k:H[k]['durasi']
# baris 14: banner kain di zoom peta dunia (Skipper 17:13), lalu baris 15 peta perang
BN=json.load(open('/home/user/uji4/banner/ent.json')); L1='20261227-baghdad-banner-label-banner-mongol-swallowtail-layer%s-alpha-uji-v0.1.0.png'
L1A='20261227-baghdad-banner-label-banner-mongol-swallowtail-layer1-base-alpha-uji-v0.2.0-b.png'  # versi b dipilih Skipper 2026-12-29 17:38; v0.3.0-b menyusul
g=copy.deepcopy(m); h=H['B4-07']
g.update(kode='B4-07',baris=['B4-07'],vo=h['rows'][0]['kalimat'],vo_potongan=True,durasi_detik=round(h['durasi'],3),subtitle_kartu=kartu(h),tanggal_cerita='1258-01',tahun_layar=1258,
  event_negara=['mongol'],negara_vo=[],mask=['mongol'],efek=[],
  mask_ref=[{'negara':'mongol','ref':MK%('mongol',17),'tahun':1258,'kata_pemicu_wash':'January','mask_panel_ref':[MK%('mongol',24),MK%('mongol',17)]}],frame_km=1400,kanvas={'id':'baghdad','frame_km':1400})
for x in('kartu_peta','alasan_peta_lama','pertanyaan_peta','label_baca'): g.pop(x,None)
g['panel']=[copy.deepcopy(m['panel'][1]),{**copy.deepcopy(m['panel'][1]),'base_ref':'base-map/20261229-baghdad-environment-base-map-panel-dem-span17-uji.png','sungai_ref':'base-map/20261229-baghdad-environment-base-map-panel-dem-span17-uji-sungai-alpha.png','bbox':BN['bbox'],'span_deg':BN['span'],'frame_km':1400,'frame_km_panel':round(BN['span']*93,1),'lebar_px':1808}]
g['zoom'].update(dari=24,ke=17,dari_km=2000,ke_km=1400,mulai_detik=0.0,durasi_detik=2.8,selesai_detik=2.8,kata_pemicu='January')
w=copy.deepcopy(m['deklarasi_warna']['wash'][0]); w.update(penuh_detik=0.0,hilang_mulai_detik=5.0,hilang_setelah_detik=5,lanjutan={'sisa':0.5,'turun_detik':1.2}); g['deklarasi_warna']['wash']=[w]; g['sungai_sorot']=[{'sungai':'Tigris','kata_pemicu':'both','durasi_detik':0.9}]
g['labels']=[q for q in g['labels'] if q['kelas']!='negara' and q['teks'] not in('Kermanshah','Anah','Samarra','Tikrit','Kirkuk','Maragha')]; g['pin']=[q for q in g['pin'] if q['teks'] not in('Kermanshah','Anah','Samarra','Tikrit','Kirkuk','Maragha')]
for f in('kota_regional','kota_lokal'): g['data_blok'][f]=[q for q in g['data_blok'][f] if q not in('Kermanshah','Anah','Samarra','Tikrit','Kirkuk','Maragha')]
g['data_blok'].update(label_wilayah_wajib=[],label_wilayah_koordinat={})
kota={'Hamadan':[48.51,34.80],'Mosul':[43.13,36.34],'Baghdad':[44.36,33.31]}
def bn(uid,dari,l2,coa,kata,henti,dur,sumber):
    t=lambda n:{'jenis':'kota-utama','nama':n,'lonlat':kota[n]}
    return dict(pihak='mongol',negara='mongol',unit_id=uid,komandan=uid,wujud='banner',gerak=True,aksi='maju',kata_pemicu=kata,posisi={'lonlat':kota[dari],'tinggi':260},
      banner=dict(bentuk='swallowtail',warna_kain='merah',tekstur='kain',layer1_ref=L1A,layer2_ref=l2,coa_centered=True,margin_px=29,coa_id=coa,checklist_coa=True,sumber_coa='coa'),
      jejak=dict(dari=t(dari),ke=t('Baghdad'),kata_pemicu=kata,durasi_detik=dur,henti=henti,laju='rata',lengkung=0.32 if uid=='baiju' else 0.12,busur_balik=uid=='baiju',warna_rgb=[168,52,42]),sumber=sumber)
WK='https://en.wikipedia.org/wiki/Siege_of_Baghdad'
g['pasukan']=[bn('hulagu','Hamadan',L1%'2-coa','e_mongol_empire-mongol-empire',"Hulagu's army",0.80,4.0,WK+' (musim panas 1257 di dataran Hamadan; tiba di timur Baghdad 22 Januari 1258)'),
  bn('baiju','Mosul','20261229-baghdad-banner-label-banner-mongol-swallowtail-layer2-coa-mongolia-alpha-uji.png','e_mongolia-mongolia',"Hulagu's army",0.80,4.0,WK+' (menyeberangi Tigris di Mosul, turun ke Baghdad lewat tepi barat)')]
g['furniture']=[f for f in g['furniture'] if f not in('banner-nama','label-wilayah')]+['banner']
g['identitas_pihak']=[{'pihak':'mongol','cara':'label-pasukan','alasan':'banner kain unit yang bergerak'}]
g['aset_ref']=[q['base_ref'] for q in g['panel']]
g['inventaris_aset']['banner-label'].update(ref=[L1A,L1%'2-coa'],trigger='pasukan bergerak jauh: banner kain + jejak titik',ukuran=[98,260],wash_state='wash',zoom_frame_km=1400)
for v in g['inventaris_aset'].values():
    if 'zoom_frame_km' in v: v['zoom_frame_km']=1400
    pass
g.update(transisi_masuk={'jenis':'cut','hubungan':'penolakan khalifah ke pasukan yang berangkat','alasan':'info-baru'},alasan_visual='pasukan datang dari jauh, jadi peta luas',alasan_zoom='Irak dan Persia barat, asal kedua pasukan terlihat',aksi_cerita={'pelaku':'Hulagu dan Baiju','tindakan':'mendekat dari dua tepi','sasaran':'Baghdad','akibat':'kota terjepit'},catatan='Skipper 2026-12-29 17:13: banner kain di zoom peta dunia. Pembawa banner Mongol versi b dari Muse, dipilih Skipper 17:38 (UJI sampai v0.3.0-b lolos periksa). Rute = busur skematik antara dua kota bernama.')
beats.append(g)
w7=war('B4-07b',[blok('hulagu','mongol','leader',[44.95,33.45],None,0,0,'not Mongol',komandan='hulagu'),blok('kitbuqa','mongol','leader',[44.5,33.0],None,0,0,'not Mongol',komandan='kitbuqa'),blok('baiju','mongol','leader',[43.97,33.483],None,0,0,'not Mongol',komandan='baiju'),
  blok('georgia','georgia','vassal',[43.72,33.293],[42.9,33.45],0.5,2.6,'not Mongol',label_asal='Georgia and Armenia')],
  '1258-01','Jan 1258',('pasukan Georgia dan Armenia','menyusul ke kepungan','Baghdad','bukan pasukan Mongol saja'),'peta luas ke medan perang',negvo=['mongol'],leg=[('mongol','Mongols'),('georgia','Vassals')])
for q in w7['pasukan']: q['skala']=1.33; q['pekat']=True
w7['pasukan'][3]['warna_rgb']=[60,120,70]
for q in w7['pasukan'][:3]: q['posisi'].pop('dari_lonlat'); q.pop('masuk')
beats.append(w7)
beats.append(still('B4-08',None,'still prajurit Georgia dan Armenia berbaris',('prajurit Georgia dan Armenia','berbaris','pasukan Hulagu','bukan perang satu bangsa'),'peta ke orangnya'))
x=still('B4-09',None,'still pangeran Armenia bercerita pada biarawan',('Pangeran Prosh','bercerita','Kirakos','kesaksian tercatat'),'barisan ke saksinya')
x['vo']=x['vo']; x['vo_potongan']=True; beats.append(x)
beats.append(war('B4-09b',[blok('dawatdar','abbasid','leader',[44.02,33.6],[44.30,33.33],0.3,2.6,'rode out'),blok('sughunchaq','mongol','cav',[43.78,33.72],[43.95,33.62],3.2,4.5,'won',aksi='mundur')],
  '1258-01-16','16 Jan 1258',('panglima khalifah','menyerang','pasukan Mongol','menang'),'saksi ke medan',negvo=['mongol'],simbol=pedang('won',[43.985,33.72],'abbasid','mongol'),leg=[('abbasid',"Caliph's army"),('mongol','Mongols')]))
beats.append(still('B4-10',None,'still panglima makan di tenda medan perang',('panglima khalifah','makan dan menulis surat','khalifah','lengah'),'menang ke malamnya'))
x=still('B4-11',None,'still prajurit Mongol menjebol tepi kanal malam hari',('prajurit Mongol','menjebol kanal','pasukan khalifah','jalan mundur tergenang'),'tenda ke kanal'); x['vo_potongan']=True; beats.append(x)
rute=[[43.75,33.75],[44.0,33.62]]
beats.append(war('B4-11b',[blok('baiju','mongol','leader',[43.93,33.68],[43.6,33.85],0.2,1.8,'attacked',komandan='baiju'),blok('dawatdar','abbasid','leader',[44.15,33.49],[44.02,33.6],2.0,3.7,'attacked',aksi='lari')],
  '1258-01-17','17 Jan 1258',('pasukan Mongol','menyerang','pasukan khalifah','hancur'),'malam ke pagi',
  simbol=pedang('attacked',[44.0,33.85],'mongol','abbasid'),leg=[('mongol','Mongols'),('abbasid',"Caliph's army")]))
s12=copy.deepcopy(P['P-04']); h=H['B4-12']
s12.update(kode='B4-12',baris=['B4-12'],vo=h['rows'][0]['kalimat'],durasi_detik=round(h['durasi'],3),subtitle_kartu=kartu(h),tanggal_cerita='1258-02-09',chip_tengah=[{'detik':0.0,'teks':'29 Jan–10 Feb 1258','tahun_berubah':False}],transisi_masuk={'jenis':'cut','hubungan':'medan ke kota','alasan':'orientasi'},jangkar_mata={'dari':'tengah','ke':'tengah'},aksi_cerita={'pelaku':'pasukan Mongol','tindakan':'mengepung','sasaran':'Baghdad','akibat':'kurang dari dua minggu'},catatan='RANCANGAN blok 4; pasukan disalin dari prolog P-04.')
s12['zoom'].pop('kata_pemicu',None)
for p in s12['pasukan']:
    p['kata_pemicu']='siege'
s12['subtitle_kartu']=kartu(h)
for q_ in s12['pasukan']:
    if q_['unit_id']=='mongol-8': q_['posisi']['dari_lonlat']=[44.305,33.322]
beats.append(s12)
x=still('B4-12b',None,'still khalifah keluar gerbang, Mongol tanpa sorban',('khalifah','keluar menyerah','Hulagu','Baghdad jatuh'),'denah ke gerbang'); x['vo_potongan']=True; beats.append(x)
beats.append(still('B4-13',ST+'b4-13.webp',None,('warga Baghdad','berdesakan menyerah','gerbang kota','keluar dari tembok'),'khalifah ke warganya'))
beats.append(still('B4-14',ST+'b4-14.webp',None,('prajurit Hulagu','membunuh di luar pandangan','warga yang menyerah','jalan kosong'),'kerumunan ke jalan kosong'))
s15=copy.deepcopy(s12); h=H['B4-15']
def masuk(uid,dari,ke,a,z,var='infanteri'): return dict(pihak='mongol',negara='mongol',unit_id=uid,wujud='blok',varian=var,warna_rgb=[178,46,40],skala=0.8,posisi={'lonlat':ke,'dari_lonlat':dari},masuk={'mulai_detik':a,'selesai_detik':z},gerak=True,aksi='masuk kota dan menjarah',kata_pemicu='opened its gates',komandan=None,sumber='https://en.wikipedia.org/wiki/Siege_of_Baghdad (penjarahan mulai 13 Februari, kira-kira seminggu); jalur tiap blok = skema')
s15.update(kode='B4-15',baris=['B4-15'],vo=h['rows'][0]['kalimat'],durasi_detik=round(h['durasi'],3),
 subtitle_kartu=kartu(h),
 tanggal_cerita='1258-02-13',chip_tengah=[{'detik':0.0,'teks':'13\u201320 Feb 1258','tahun_berubah':False}],
 pasukan=[masuk('masuk-timur',[44.4247,33.3430],[44.4010,33.3430],0.4,3.4,'leader'),masuk('masuk-timurlaut',[44.4124,33.3650],[44.3965,33.3530],0.8,4.0),
  masuk('masuk-tenggara',[44.4230,33.3299],[44.4010,33.3335],1.0,4.2),masuk('masuk-barat',[44.3435,33.3430],[44.3790,33.3440],0.6,4.4,'leader')],
 transisi_masuk={'jenis':'cut','hubungan':'luar tembok ke seluruh kota','alasan':'orientasi'},
 aksi_cerita={'pelaku':'pasukan Mongol','tindakan':'masuk dan menjarah','sasaran':'Baghdad','akibat':'kota dijarah sekitar seminggu'},
 catatan='Baris 28, dikunci Skipper 16.17 sebagai peta denah. Letak blok = skema.')
s15.pop('kepung',None); s15['zoom']['skala_akhir']=1.08
beats.append(s15)
beats.append(scroll('B4-16','200,000',"From Hulagu's 1262 letter to the French king, written to impress him.",['Naskah v2.11, dipakai atas keputusan Skipper 2026-12-29 16.18 WIB. Sumber berbeda untuk surat yang sama: Iranica (Jackson, mengutip Meyvaert hlm. 256) 2.000.000; History Today lebih dari 200.000; Wikipedia menulis dua-duanya'],('Hulagu','mengklaim','korban Baghdad','angka tak terbukti'),'kota rusak ke jumlah korban'))
beats.append(scroll('B4-16a','More than 800,000','An anonymous chronicle of the city. It adds only: "It was said."',['Brack, Biran, Amitai, Medical History 68(4) 2024, cat. 26 dan 38: al-Hawadith al-jamia'],('penulis kronik','mengulang','korban Baghdad','angka tak terbukti'),'angka pertama ke angka kedua'))
beats.append(still('B4-17',ST+'p03a.webp',None,('Hulagu','menghukum mati','khalifah','garis khalifah Baghdad putus'),'angka ke satu orang'))
beats.append(still('B4-18',None,'still matahari terbit di atas Baghdad (pasangan B4-02)',('matahari','terbit','Baghdad','ramalan gugur'),'senja ke pagi'))
plan={k:copy.deepcopy(v) for k,v in b5.items() if k!='beats'}
sha=hashlib.sha256(open(NT,'rb').read()).hexdigest()
plan.update(blok='B4',naskah_sha256=sha,vo_manifest='vo-estimasi',baris_wajib=['JN3']+[k for b in data.B4 for k in b[1] if k!='JN3' ] ,
 hook={'beat_akhir':'B4-03','siapa':'Hulagu','mau_apa':'menyerang Baghdad','penghalang':'ramalan bahwa matahari tidak akan terbit','lapis':{'suara':'JN3 sampai B4-03','visual':'pasar sebelum perang, tenda, langit gelap','teks':'-'}},
 janji=[{'id':'matahari','tanam':'B4-02','bayar':'B4-18','motif_visual':'Baghdad di waktu fajar','beda_saat_bayar':'gelap menjadi matahari terbit'}],
 catatan='Tabel tampilan dikunci Skipper 2026-12-29 16.17 WIB ("Kunci"). Belum ada rekaman: semua durasi perkiraan. JN4 milik pembuka blok 5.')
BIDIK={'B4-01':[.72,.33],'B4-02':[.59,.52],'B4-03':[.73,.35],'B4-04b':[.34,.40],'B4-08':[.32,.45],'B4-10':[.46,.70],'B4-17':[.37,.66]}
for b in beats:
    if b['kode'] in BIDIK: b.setdefault('still',{}).update(bidik=BIDIK[b['kode']],persen=12)
# ---- gerakan baru (percepatan/gerak-war-micro), detiknya dari rekaman asli
UG=json.load(open('/home/user/kerja4/kolom-gerak-v1.json'))['beats']
WAKTU={('B4-07','hulagu'):[dict(tiba=3.1,lama=2.1)],('B4-07','kitbuqa'):[dict(tiba=5.2,lama=2.8)],('B4-07','baiju'):[dict(mulai=4.4,lama=2.0,kata_pemicu='closed on Baghdad')],('B4-07','georgia'):[dict(tiba=9.6,lama=2.1)],
 ('B4-11b','dawatdar'):[dict(mulai=2.3,lama=1.1)],('B4-11b','baiju'):[dict(mulai=0.6,lama=1.1)],('B4-11b','sughunchaq'):[dict(mulai=0.6,lama=1.1)],
 ('B4-09b','dawatdar'):[dict(mulai=0.6,lama=1.45),dict(mulai=3.1,lama=1.1)],('B4-09b','sughunchaq'):[dict(mulai=0.6,lama=1.4),dict(mulai=3.1,lama=1.1)]}
for b in beats:
    if b['kode'] not in UG or b['kode']=='B4-07': continue
    b.update(copy.deepcopy(UG[b['kode']]))
    for q in b['pasukan']:
        for l,w_ in zip(q.get('langkah') or [],WAKTU.get((b['kode'],q['unit_id']),[])): l.pop('mulai',None); l.pop('tiba',None); l.update(w_)
        if b['kode']=='B4-07' and q['unit_id']=='baiju': q['kata_pemicu']='closed on Baghdad'
    if b['kode']=='B4-09b':
        L={q['unit_id']:q['langkah'] for q in b['pasukan']}; L['dawatdar'][0]['ke_lonlat']=[43.835,33.605]; L['sughunchaq'][0]['ke_lonlat']=[43.605,33.765]; L['dawatdar'][1]['ke_lonlat']=[43.53,33.80]
        for q in b['pasukan']:
            if q['unit_id']=='dawatdar': q['posisi']['lonlat']=[43.53,33.80]
        b['simbol']=pedang('won',[43.72,33.69],'abbasid','mongol'); b['kontak']=True
        b['gerak_peta']={'bentrok':{'mulai':2.05,'lama':1.0,'menang':'abbasid','kalah':'mongol'}}
        b['furniture']=[f if isinstance(f,str) else f for f in b['furniture']]
        if 'contact' not in b['furniture']: b['furniture'].append('contact')
        b['inventaris_aset']['panah-contact']={**b['inventaris_aset']['troop'],'ref':PEDANG,'trigger':'bentrok, kata won','ukuran':[72,72]}
    if b['kode']=='B4-11b':
        b['simbol'][0].pop('kata_uji',None); b['gerak_peta']['bentrok'].update(mulai=1.7,lama=1.0,pecah_mulai=2.3,pecah_lama=1.05,unit=['baiju','sughunchaq','barisan-khalifah'])
    if b['kode']=='B4-12': b['gerak_peta']['kepung_tutup']['selesai']=2.5
    if b['kode']=='B4-12':
        for q in b['pasukan']: q['posisi']['dari_lonlat']=[round(z+(a-z)*0.85,5) for a,z in zip(q['posisi']['dari_lonlat'],q['posisi']['lonlat'])]
    if b['kode']=='B4-15': b['gerak_peta']['kota_jatuh']['selesai']=4.65
U2=json.load(open('/home/user/kerja4/kolom-gerak-v2.json'))['beats']
for b in beats:
    v=copy.deepcopy(U2.get(b['kode']) or {})
    if b['kode']=='B4-07b':  # jumlah blok = jumlah banner di baris 14; Kitbuqa tidak disebut kalimatnya
        [v.pop(x) for x in('subtitle_kartu','durasi_detik','transisi_masuk','aksi_cerita','catatan','baris','vo')]
        v['pasukan']=[q for q in v['pasukan'] if q['unit_id']!='kitbuqa']
        for x in('kepung','simbol'): b.pop(x,None)
    b.update(v)
KUNCI='TERKUNCI Skipper 2026-12-29 17:25 WIB "oke boleh, kunci" (gambar dan waktu; nada di jeda kutipan menyusul)'
for b in beats[:2]: b['vonis']=KUNCI; b['catatan']+=' '+KUNCI
KUNCI_BANNER='TERKUNCI Skipper 2026-12-29 17:52 WIB "Kunci banner" (banner Mongol versi b di peta blok 4). Perbaikan helm, sudut kain, dan pita dari Muse boleh masuk sebagai v0.3.0-b.'
for b in beats:
    if b['kode']=='B4-07': b['vonis']=KUNCI_BANNER; b['catatan']+=' '+KUNCI_BANNER
ALB={'B4-06':'tidak ada pasukan yang bergerak; kalimatnya tentang tuntutan','B4-07b':'baris 15: pasukannya sudah tiba, geraknya sudah diperlihatkan banner di B4-07','B4-08':'kalimatnya tentang siapa prajuritnya, bukan perjalanannya','B4-09b':'keluar dari Baghdad sekitar 50 km, di dalam satu medan perang'}
for b in beats:
    if b['kode'] in ALB: b['alasan_tanpa_banner']=ALB[b['kode']]
plan['baris_wajib']=list(dict.fromkeys(plan['baris_wajib'])); plan['beats']=beats
assert [b['kode'] for b in beats]==[b['kode'] for b in hit]
json.dump(plan,open('/home/user/kerja4/blok04-rancangan.json','w'),ensure_ascii=False,indent=1)
print(len(beats),round(total,1))
