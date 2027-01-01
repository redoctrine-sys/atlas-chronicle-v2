"""Aset UJI baris 14: potongan panel span24 -> span17, dan logo dua banner Mongol lain."""
import json,math,hashlib,os,sys
from PIL import Image
S='/home/user/repo/skill/03-raw-asset/'; K='/home/user/uji4/banner/'
sys.path[:0]=[S+'banner-label/creator/scripts',S+'shield/creator/scripts']
import banner_layers as bl
from coa_placement import fit_coa_size,coa_bbox_centered
B=[32.354736328125,27.495785872971293,56.3543701171875,38.76693348394694]
mer=lambda a:math.log(math.tan(math.pi/4+math.radians(a)/2)); inv=lambda m:math.degrees(2*math.atan(math.exp(m))-math.pi/2)
P=S+'environment/result/base-map/20261228-baghdad-environment-base-map-panel-dem-span24-uji%s.png'
W,H=1808,1017; X=lambda lon:(lon-B[0])/(B[2]-B[0])*2560; Y=lambda lat:(mer(B[3])-mer(lat))/(mer(B[3])-mer(B[1]))*1440
x0=round(X(45.6)-W/2); y0=round(Y(34.6)-H/2); print(x0,y0); assert x0>=0 and y0>=0 and x0+W<=2560 and y0+H<=1440
lon=lambda x:B[0]+x/2560*(B[2]-B[0]); lat=lambda y:inv(mer(B[3])-y/1440*(mer(B[3])-mer(B[1])))
bb=[lon(x0),lat(y0+H),lon(x0+W),lat(y0)]; ent=[]
def cat(name,path,**kw): ent.append(dict(name=name,path=path,size=os.path.getsize(path),sha256=hashlib.sha256(open(path,'rb').read()).hexdigest(),**kw))
src={x['name']:x for x in json.load(open(S+'environment/result/MANIFEST.json'))} if isinstance(json.load(open(S+'environment/result/MANIFEST.json')),list) else {x['name']:x for v in json.load(open(S+'environment/result/MANIFEST.json')).values() if isinstance(v,list) for x in v if isinstance(x,dict) and 'name' in x}
for a in('','-sungai-alpha'):
    n='20261229-baghdad-environment-base-map-panel-dem-span17-uji%s.png'%a
    Image.open(P%a).crop((x0,y0,x0+W,y0+H)).save(K+n); e=dict(src['base-map/'+os.path.basename(P%a)]); [e.pop(k) for k in('name','size','sha256')]
    e.update(bbox=bb,span_deg=round(bb[2]-bb[0],6),panel_px=[W,H],frame_km_panel=round((bb[2]-bb[0])*93,1),status='UJI: potongan panel span24 untuk baris 14 blok 4, piksel tidak diubah',turunan_dari=os.path.basename(P%a)); cat('base-map/'+n,K+n,**e)
MM=S+'environment/result/mask/20261229-baghdad-environment-mask-mongol-1258-mercator-baghdad-span24-uji.png'
im=Image.open(MM); assert im.size==(2560,1440); e=dict(src['mask/'+os.path.basename(MM)]); [e.pop(k) for k in('name','size','sha256','catatan_kerja')]
n=os.path.basename(MM).replace('span24','span17'); im.crop((x0,y0,x0+W,y0+H)).save(K+n); assert abs(e['bbox'][0]-B[0])<1e-6
e.update(bbox=bb,source='potongan mask span24, piksel tidak diubah (banner_aset.py)'); cat('mask/'+n,K+n,**e)
L1='/home/user/atlas-titipan/dari-muse/banner-kain/20261227-baghdad-banner-label-banner-mongol-swallowtail-layer1-base-alpha-uji-v0.2.0-b.png'
cat(os.path.basename(L1),L1,licence='Banner kain generatif proyek; pembawa Mongol dari Muse',status='UJI: pembawa Mongol, belum divonis Skipper',status_kunci='UJI',source='atlas-titipan dari-muse/banner-kain d1d0f9a',gambar_ai=True)
l1=Image.open(L1).convert('RGBA')
box=bl.cloth_bbox(l1,'swallowtail'); print('kain',box)
for nama,f in(('mongolia',S+'coa/result/e_mongolia-mongolia.png'),):
    s=Image.open(f).convert('RGBA'); s=s.crop(s.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()); z=fit_coa_size(box,s.size); q=coa_bbox_centered(box,z)
    l2=Image.new('RGBA',l1.size,(0,0,0,0)); l2.alpha_composite(s.resize(z,Image.LANCZOS),(q[0],q[1])); n='20261229-baghdad-banner-label-banner-mongol-swallowtail-layer2-coa-%s-alpha-uji.png'%nama; l2.save(K+n)
    c=l1.copy(); c.alpha_composite(l2); c.save(K+'lihat-%s.png'%nama); print(nama,q,bl.check_layers(l1,l2,c,box,q))
    cat(n,K+n,licence='CoA CK3 dari ck3db.com, Paradox Interactive; kredit keduanya wajib',status='UJI: layer2 CoA untuk banner unit, belum divonis Skipper',status_kunci='UJI',source=os.path.basename(f)+' lewat banner_layers.py')
json.dump(dict(ent=ent,bbox=bb,span=round(bb[2]-bb[0],6)),open(K+'ent.json','w'),ensure_ascii=False,indent=1); print(bb)
