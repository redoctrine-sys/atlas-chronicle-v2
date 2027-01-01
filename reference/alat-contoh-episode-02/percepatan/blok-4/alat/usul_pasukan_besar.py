"""Varian UJI: pasukan 1,33x dan pekat (usul, menunggu Skipper). Membaca blok04-siap-gambar.json."""
import json
p=json.load(open('blok04-siap-gambar.json'))
for b in p['beats']:
    for q in b.get('pasukan') or []:
        if q.get('wujud')!='blok': continue
        q['skala']=round(float(q.get('skala',1))*1.33,3); q['pekat']=True
        if b['kode']=='B4-12' and q['unit_id'] =='mongol-5': q['posisi']['lonlat'][1]=round(q['posisi']['lonlat'][1]+0.0012,6)
        if b['kode']=='B4-12' and q['unit_id']=='mongol-6': q['posisi']['dari_lonlat']=[44.4700,33.3095]
        if b['kode']=='B4-12' and q['unit_id']=='mongol-8': q['posisi']['dari_lonlat']=[44.360,33.2985]
        if b['kode']=='B4-11b':  # dua barisan direnggangkan supaya tidak menyatu
            g={'baiju':0.028,'barisan-khalifah':0.028,'sughunchaq':-0.028,'dawatdar':-0.028}[q['unit_id']]
            if q['unit_id']!='dawatdar': q['posisi']['lonlat'][1]=round(q['posisi']['lonlat'][1]+g,5)
            if q['posisi'].get('dari_lonlat'): q['posisi']['dari_lonlat'][1]=round(q['posisi']['dari_lonlat'][1]+g,5)
            if q['unit_id'] in('baiju','sughunchaq'): q['langkah'][0]['ke_lonlat'][1]=q['posisi']['lonlat'][1]
    if b['kode']=='B4-12':
        for q in b['pasukan']: q['posisi']['dari_lonlat']=[round(z+(a-z)*0.96,5) for a,z in zip(q['posisi']['dari_lonlat'],q['posisi']['lonlat'])]
    if b['kode'] in('B4-12','B4-15'): b['labels'][0]['lonlat']=[44.3835,33.3589]
json.dump(p,open('blok04-pasukan-besar.json','w'),ensure_ascii=False,indent=1)
