#!/usr/bin/env python3
"""Layer alpha dari frame asli Opus generatif (sisa-opus-pin/01-typography-generatif.png).
Border/plakat = piksel asli frame. Tulisan diangkat jadi layer teks (bentuk huruf persis asli).
Interior plakat/legend dikosongkan dengan tekstur perkamen dari area kosong frame yang sama.
Layer legend (plakat-legend-kosong + isi-legend) hasil script ini
disimpan sebagai aset environment/result/furniture/20261226-umum-
environment-furniture-legend-{plakat-kosong,isi}-alpha.png (vonis
Skipper 2026-12-28 18:31 "Pindahkan legend ke environment"), bukan
typography/result/plaque/ lagi."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np, os
from collections import deque

import sys
_HERE=os.path.dirname(os.path.abspath(__file__))
SRC=sys.argv[1] if len(sys.argv)>1 else os.path.join(_HERE,'../../result/contact-sheet/20261226-umum-typography-contact-sheet-opus-frame-asli.png')
OUT=sys.argv[2] if len(sys.argv)>2 else os.path.join(tempfile.gettempdir(),'typography-opus-asli-layer')
os.makedirs(OUT,exist_ok=True)
orig=Image.open(SRC).convert('RGB'); W,H=orig.size
a=np.asarray(orig).astype(np.float32); lum=a.mean(axis=2)

# tekstur perkamen kosong dari frame sendiri (area tengah kosong), dibalik agar tak sama persis
tex_src=orig.crop((880,380,1520,900)).transpose(Image.FLIP_LEFT_RIGHT)
def parchment(w,h):
    t=Image.new('RGB',(w,h)); 
    for y in range(0,h,tex_src.height):
        for x in range(0,w,tex_src.width): t.paste(tex_src,(x,y))
    return t.filter(ImageFilter.GaussianBlur(1.2))

def flood_exterior(box, thresh=185):
    """mask True = di dalam bentuk tertutup (border gelap) di dalam box"""
    x0,y0,x1,y1=box; sub=lum[y0:y1,x0:x1]
    wall=sub<thresh; h,w=sub.shape
    ext=np.zeros((h,w),bool); dq=deque()
    for x in range(w):
        for y in (0,h-1):
            if not wall[y,x] and not ext[y,x]: ext[y,x]=True; dq.append((y,x))
    for y in range(h):
        for x in (0,w-1):
            if not wall[y,x] and not ext[y,x]: ext[y,x]=True; dq.append((y,x))
    while dq:
        y,x=dq.popleft()
        for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
            ny,nx=y+dy,x+dx
            if 0<=ny<h and 0<=nx<w and not ext[ny,nx] and not wall[ny,nx]:
                ext[ny,nx]=True; dq.append((ny,nx))
    return ~ext

def erode(mask,n):
    m=mask.copy()
    for _ in range(n):
        m[1:,:]&=mask[:-1,:]; m[:-1,:]&=mask[1:,:]; m[:,1:]&=mask[:,:-1]; m[:,:-1]&=mask[:,1:]
        mask=m.copy()
    return m

def blank_plaque(box, inset=10):
    """plakat kosong: bentuk+border asli, interior diganti perkamen kosong"""
    x0,y0,x1,y1=box; crop=orig.crop(box).copy()
    shape=flood_exterior(box)
    interior=erode(shape,inset)
    tex=parchment(x1-x0,y1-y0)
    ca=np.asarray(crop).astype(np.float32); ta=np.asarray(tex).astype(np.float32)
    # samakan nada tekstur dengan perkamen interior asli (median piksel terang interior)
    bright=interior&(lum[y0:y1,x0:x1]>200)
    if bright.sum()>100:
        shift=np.median(ca[bright],axis=0)-np.median(ta[bright],axis=0)
        ta=np.clip(ta+shift,0,255)
    # feather tepi interior
    m=Image.fromarray((interior*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3))
    ma=np.asarray(m).astype(np.float32)[...,None]/255
    out=ca*(1-ma)+ta*ma
    alpha=(shape*255).astype(np.uint8)
    alpha=np.asarray(Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.6)))
    res=Image.new('RGBA',(W,H),(0,0,0,0))
    res.paste(Image.fromarray(np.dstack([out,alpha]).astype(np.uint8)),(x0,y0))
    return res

def ink_layer(box, color=(74,52,36), hi=205, lo=110):
    """angkat tinta/tulisan di box jadi alpha, warna tinta cokelat frame"""
    x0,y0,x1,y1=box; sub=lum[y0:y1,x0:x1]
    alpha=np.clip((hi-sub)/(hi-lo),0,1)*255
    alpha[sub>hi]=0
    img=np.zeros((y1-y0,x1-x0,4),np.uint8); img[...,:3]=color; img[...,3]=alpha
    res=Image.new('RGBA',(W,H),(0,0,0,0)); res.paste(Image.fromarray(img),(x0,y0)); return res

def content_layer(box, interior_box):
    """isi legend: piksel yang beda dari perkamen (swatch warna + teks)"""
    x0,y0,x1,y1=interior_box; sub=a[y0:y1,x0:x1]
    # perkamen acuan ~ (238,226,200); jarak warna
    dist=np.sqrt(((sub-np.array([240,228,202],np.float32))**2).sum(axis=2))
    alpha=np.clip((dist-18)/45,0,1)*255
    img=np.dstack([sub,alpha]).astype(np.uint8)
    res=Image.new('RGBA',(W,H),(0,0,0,0)); res.paste(Image.fromarray(img),(x0,y0)); return res

TITLE=(430,40,1620,320); LEGEND=(40,848,415,1092); SUB=(515,965,1485,1110); INSET=(1544,652,2008,1108)
layers={}
layers['plakat-judul-kosong-alpha']=blank_plaque(TITLE)
layers['teks-judul-alpha']=ink_layer((500,78,1555,292))
layers['label-kota-alpha']=ink_layer((320,345,840,845))
layers['plakat-legend-kosong-alpha']=blank_plaque(LEGEND,inset=8)
layers['isi-legend-alpha']=content_layer(LEGEND,(62,872,394,1068))
layers['plakat-subtitle-kosong-alpha']=blank_plaque(SUB)
# inset: border saja (band tepi asli) + isi terpisah
border=Image.new('RGBA',(W,H),(0,0,0,0)); ba=np.zeros((H,W,4),np.uint8)
oa=np.asarray(orig)
bands=[(652,674,1544,2008),(1086,1108,1544,2008),(652,1108,1544,1568),(652,1108,1984,2008)]
for y0,y1,x0,x1 in bands: ba[y0:y1,x0:x1,:3]=oa[y0:y1,x0:x1]; ba[y0:y1,x0:x1,3]=255
layers['inset-border-alpha']=Image.fromarray(ba)
isi=Image.new('RGBA',(W,H),(0,0,0,0)); isi.paste(orig.crop((1568,674,1984,1086)).convert('RGBA'),(1568,674))
layers['inset-isi-alpha']=isi

for name,im in layers.items(): im.save(f'{OUT}/{name}.png')
# gabungan di atas perkamen kosong frame sendiri
gab=parchment(W,H).convert('RGBA')
for name in ['plakat-judul-kosong-alpha','teks-judul-alpha','label-kota-alpha',
             'plakat-legend-kosong-alpha','isi-legend-alpha','plakat-subtitle-kosong-alpha',
             'inset-isi-alpha','inset-border-alpha']:
    gab.alpha_composite(layers[name])
gab.convert('RGB').save(f'{OUT}/gabungan.png')
print('layers',list(layers))
for n,im in layers.items():
    al=np.asarray(im)[...,3]; print(n,'alpha max',al.max(),'px>0',int((al>0).sum()))
