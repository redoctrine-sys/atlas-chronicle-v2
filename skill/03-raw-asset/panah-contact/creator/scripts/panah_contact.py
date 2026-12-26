"""Aset panah-contact alpha: X lingkaran merah + panah kontak.
Code painterly deterministik; aturan X terkunci di rules, bentuk
aset ini [TEST pending Skipper] 2026-12-26."""

import math, os, random
from PIL import Image, ImageDraw
SEPIA=(122,90,52,255); INK=(58,42,26,255); WOOD=(146,104,62,255)
WOOD_D=(104,72,40,255); CREAM=(246,236,212,255); OLIVE=(108,116,78,255)
RED=(154,44,36,255); GOLD=(176,132,62,255); EARTH=(150,116,76,255)
SS=4
def canvas(w,h): return Image.new("RGBA",(w*SS,h*SS),(0,0,0,0))
def finish(im,path):
    im=im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(path)),exist_ok=True); im.save(path); return path
def line(d,pts,fill,width,seed=1,jitter=1.2):
    r=random.Random(seed); pts=[(x*SS+r.uniform(-jitter,jitter)*SS,y*SS+r.uniform(-jitter,jitter)*SS) for x,y in pts]
    d.line(pts,fill=fill,width=int(width*SS),joint="curve")
def poly(d,pts,fill,outline=None,width=3,seed=1):
    r=random.Random(seed); pts=[(x*SS+r.uniform(-1,1)*SS,y*SS+r.uniform(-1,1)*SS) for x,y in pts]
    d.polygon(pts,fill=fill)
    if outline: d.line(pts+[pts[0]],fill=outline,width=int(width*SS),joint="curve")
def ell(d,box,fill=None,outline=None,width=3):
    d.ellipse([v*SS for v in box],fill=fill,outline=outline,width=int(width*SS))
def rect(d,box,fill=None,outline=None,width=3):
    d.rectangle([v*SS for v in box],fill=fill,outline=outline,width=int(width*SS))
def grain(d,w,h,seed,n=900,alpha=36):
    r=random.Random(seed)
    for _ in range(n):
        x,y=r.uniform(0,w)*SS,r.uniform(0,h)*SS
        d.point((x,y),fill=(90,64,36,alpha))

def x_lingkaran(path):
    im=canvas(600,600); d=ImageDraw.Draw(im,"RGBA")
    ell(d,(60,60,540,540),outline=RED,width=34)
    ell(d,(92,92,508,508),outline=(190,90,70,180),width=6)
    line(d,[(175,175),(425,425)],RED,42,seed=1,jitter=2)
    line(d,[(425,175),(175,425)],RED,42,seed=2,jitter=2)
    grain(d,600,600,31,400); return finish(im,path)
def panah_contact(path):
    im=canvas(900,600); d=ImageDraw.Draw(im,"RGBA")
    # panah gradasi masuk ke X lingkaran di kanan
    for i in range(24):
        x=60+i*18; a=int(40+215*i/23)
        line(d,[(x,300),(x+20,300)],(154,44,36,a),16+int(i*0.7),seed=i,jitter=1)
    poly(d,[(470,235),(610,300),(470,365),(505,300)],RED,INK,4,seed=5)
    ell(d,(585,95,895,405),outline=RED,width=26)
    line(d,[(665,175),(815,325)],RED,34,seed=6,jitter=2)
    line(d,[(815,175),(665,325)],RED,34,seed=7,jitter=2)
    grain(d,900,600,32,400); return finish(im,path)
TOKENS={"x-lingkaran":x_lingkaran,"panah-contact":panah_contact}
if __name__=="__main__":
    import sys
    out=sys.argv[sys.argv.index("--alpha-dir")+1] if "--alpha-dir" in sys.argv else "result"
    for nama,fn in TOKENS.items():
        print(fn(os.path.join(out,"20261226-umum-panah-contact-%s-alpha.png"%nama)))
