"""Render UJI blok 4 dengan gambar dan suara Muse. JN3 belum direkam: hening."""
import json,hashlib,shutil,os
exec(open('/home/user/uji4/siapkan.py').read().split("KERTAS,TINTA")[0])
M='/home/user/atlas-titipan/dari-muse/blok-4/'; man=json.load(open(M+'MANIFEST-BLOK-4.json')); man=man if isinstance(man,list) else [v for v in man.values() if isinstance(v,list)][0]
man={e['nama_berkas']:e for e in man}
plan=json.load(open('/home/user/kerja4/blok04-rancangan.json')); ent=[]; ada=set()
for b in plan['beats']:
    if b['kode'] not in G: continue
    nm=G[b['kode']][0]; f=nm+'-UJI.png'; e=dict(man[f])
    if os.path.exists(M+nm+'-v2-UJI.png'): f=nm+'-v2-UJI.png'; e['sha256']=json.load(open(M+nm+'-v2-UJI.catatan.json'))['sha256']
    kartu=b['kode']=='B4-06'; scroll=b['peran']=='data'
    ref=('character-card/' if kartu else 'scroll-still/' if scroll else 'scene-still/')+'20261229-'+f
    if ref not in ada:
        ada.add(ref); p=M+f; s=hashlib.sha256(open(p,'rb').read()).hexdigest(); assert s==e['sha256']
        x=dict(name=ref,path=p,size=os.path.getsize(p),sha256=s,status='UJI: belum divonis Skipper',status_kunci='UJI',licence='AI generated (project)',source='Muse, atlas-titipan dari-muse/blok-4/'+f,gambar_ai=True,label_ai=dict(teks='AI generated',kotak=e['label_ai']['kotak']),
          catatan_kerja=dict(siapa='Muse (Kowalski)',tanggal=e['dibuat'],diminta='PERMINTAAN-MUSE-BLOK-4.md',alat=e['alat']+' '+str(e['versi_alat']),cara=e['prompt_persis'],versi_repo='di luar clone repo',diperiksa=e['qc']))
        if kartu: x['kotak_kartu']={'pelat':[72,78,698,292]}; x['tokoh_id']='al-mustasim'
        if scroll:  # tepi gambar dileburkan, jadi tulisan AI-nya tinggal separuh: potong 58 px bawah, mesin mencap ulang di layar
            from PIL import Image
            q=K+'kotak/'+nm+'-tanpa-pelat-UJI.png'; Image.open(p).crop((52,0,1997,1094)).resize((2048,1152),Image.LANCZOS).save(q)
            x.pop('label_ai'); x.update(path=q,size=os.path.getsize(q),sha256=hashlib.sha256(open(q,'rb').read()).hexdigest(),turunan_dari=s)
        ent.append(x)
    if kartu: b['kartu_peta']['kartu_ref']=ref; b['kartu_peta'].pop('celah_aset',None); b['kartu_peta'].pop('potong',None)
    elif scroll: b['kartu']['still_ref']=ref; b.pop('celah_aset',None)
    else: b.update(aset_ref=ref,still={**{q:v for q,v in (b.get('still') or {}).items() if q in('bidik','persen')},'file':ref,'asal_popup':False},rute_aset='generate'); b.pop('celah_aset',None)
ent.append(json.load(open(K+'base.json'))); ent+=json.load(open(K+'banner/ent.json'))['ent']
json.dump(ent,open(K+'aset-uji.json','w'),ensure_ascii=False,indent=1)
json.dump(plan,open(K+'blok04-siap-gambar.json','w'),ensure_ascii=False,indent=1)
v=json.load(open(K+'vo-manifest-asli.json')); h=[u for u in json.load(open(K+'vo-manifest-hening.json'))['unit'] if u['id_baris']=='JN3'][0]
v['unit']=v['unit'] if any(u['id_baris']=='JN3' for u in v['unit']) else [h]+v['unit']
json.dump(v,open(K+'vo-manifest-pakai.json','w'),ensure_ascii=False,indent=1)
print(len(ent),plan['naskah_sha256']==v['naskah_sha256'])
