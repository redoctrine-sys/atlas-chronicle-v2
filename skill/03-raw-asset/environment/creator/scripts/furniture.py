"""Furniture peta alpha: border sobekan, kompas, scale bar.
Code painterly classic-medieval deterministik; [TEST pending Skipper]
form final (environment §1A/§1C), dibuat 2026-12-26 Opus+Gemini gap.
Scale bar tanpa angka: nilai skala data shot, bukan aset."""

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

def border_sobekan(path):
    W,H=1920,1080; im=canvas(W,H); d=ImageDraw.Draw(im,"RGBA"); r=random.Random(26)
    # pita sobekan di tepi: poligon cincin kasar sepia transparan bertahap
    for inset,alpha in ((0,150),(14,110),(30,70)):
        pts=[]
        pts+=[(x,inset+r.uniform(0,16)) for x in range(0,W,90)]
        pts+=[(W-inset-r.uniform(0,16),y) for y in range(0,H,90)]
        pts+=[(x,H-inset-r.uniform(0,16)) for x in range(W,0,-90)]
        pts+=[(inset+r.uniform(0,16),y) for y in range(H,0,-90)]
        d.line([(x*SS,y*SS) for x,y in pts+pts[:1]],fill=(116,84,50,alpha),width=int(10*SS),joint="curve")
    return finish(im,path)
def kompas(path):
    im=canvas(600,600); d=ImageDraw.Draw(im,"RGBA"); cx=cy=300
    ell(d,(70,70,530,530),fill=(246,236,212,210),outline=SEPIA,width=5)
    ell(d,(105,105,495,495),outline=(170,138,92,255),width=2)
    for i in range(16):
        a=math.radians(i*22.5); r1=205 if i%4==0 else 150 if i%2==0 else 105
        wdt=26 if i%4==0 else 13
        tip=(cx+r1*math.cos(a),cy+r1*math.sin(a))
        pa=a+math.pi/2; base=(cx+wdt*math.cos(pa),cy+wdt*math.sin(pa)); base2=(cx-wdt*math.cos(pa),cy-wdt*math.sin(pa))
        poly(d,[tip,base,(cx,cy)],RED if i==12 else GOLD if i%2==0 else SEPIA,INK,2,seed=i)
        poly(d,[tip,base2,(cx,cy)],INK if i%2==0 else CREAM,INK,2,seed=30+i)
    ell(d,(272,272,328,328),fill=GOLD,outline=INK,width=4)
    grain(d,600,600,21,500); return finish(im,path)
def scale_bar(path):
    im=canvas(800,170); d=ImageDraw.Draw(im,"RGBA")
    rect(d,(30,45,770,125),fill=(246,236,212,225),outline=SEPIA,width=4)
    for i in range(4):
        x=70+i*165
        rect(d,(x,70,x+165,105),fill=INK if i%2==0 else CREAM,outline=INK,width=3)
        line(d,[(x,58),(x,118)],INK,4,seed=i)
    line(d,[(730,58),(730,118)],INK,4,seed=9)
    grain(d,800,170,22,300); return finish(im,path)
TOKENS={"border-sobekan":border_sobekan,"kompas":kompas,"scale-bar":scale_bar}
if __name__=="__main__":
    import sys
    out=sys.argv[sys.argv.index("--out-dir")+1] if "--out-dir" in sys.argv else "result/furniture"
    for nama,fn in TOKENS.items():
        print(fn(os.path.join(out,"20261226-umum-environment-furniture-%s-alpha.png"%nama)))
