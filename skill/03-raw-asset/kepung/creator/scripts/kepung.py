"""Token kepung alpha: ponton, tanggul, mesin kepung (trebuchet).
Code painterly classic-medieval, deterministik; [TEST pending Skipper]
2026-12-26 (Opus+Gemini gap, Skipper: generatif boleh — code dipilih
agar alpha bersih + rerun identik). Bukan klaim bentuk persis alat
sejarah tertentu; token skematik per shot."""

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

def ponton(path):
    im=canvas(800,420); d=ImageDraw.Draw(im,"RGBA")
    # jembatan papan di atas perahu ponton
    for i,x in enumerate(range(90,720,70)):
        poly(d,[(x,250),(x+52,250),(x+38,330),(x+14,330)],WOOD_D,INK,3,seed=i)
        line(d,[(x+8,272),(x+46,272)],INK,3,seed=i+20)
    for i in range(14):
        x=60+i*50; poly(d,[(x,205),(x+46,205),(x+46,248),(x,248)],WOOD if i%2 else WOOD_D,INK,2,seed=40+i)
    line(d,[(55,205),(745,205)],INK,5,seed=7); line(d,[(55,248),(745,248)],INK,5,seed=8)
    for x in (120,400,680): line(d,[(x,205),(x,150)],WOOD_D,7,seed=x)
    line(d,[(120,155),(680,155)],SEPIA,4,seed=9)
    grain(d,800,420,11); return finish(im,path)
def tanggul(path):
    im=canvas(800,420); d=ImageDraw.Draw(im,"RGBA")
    poly(d,[(60,350),(300,150),(560,150),(740,350)],EARTH,INK,4,seed=3)
    poly(d,[(300,150),(560,150),(620,210),(240,210)],(170,134,90,255),SEPIA,3,seed=4)
    for i in range(9):
        x=130+i*62; line(d,[(x,330-i*4),(x+70,235)],WOOD_D,6,seed=60+i)
        line(d,[(x,330-i*4),(x+70,300)],SEPIA,3,seed=80+i)
    for x in range(320,560,48): line(d,[(x,150),(x,105)],WOOD_D,8,seed=x)
    line(d,[(300,112),(575,112)],WOOD,7,seed=5)
    grain(d,800,420,12,1400); return finish(im,path)
def mesin_kepung(path):
    im=canvas(800,640); d=ImageDraw.Draw(im,"RGBA")
    # rangka trebuchet: kaki segitiga, lengan, pemberat, sling+batu
    line(d,[(180,560),(400,180)],WOOD_D,20,seed=1); line(d,[(620,560),(400,180)],WOOD_D,20,seed=2)
    line(d,[(130,560),(670,560)],WOOD_D,18,seed=3)
    line(d,[(255,430),(545,430)],WOOD,12,seed=4)
    line(d,[(400,180),(640,90)],WOOD,16,seed=5)      # lengan panjang
    line(d,[(400,180),(300,300)],WOOD,16,seed=6)     # lengan pendek
    poly(d,[(255,300),(345,300),(330,405),(270,405)],SEPIA,INK,4,seed=7)  # pemberat
    line(d,[(640,90),(705,190)],INK,4,seed=8)        # sling
    ell(d,(672,182,738,248),fill=(120,108,92,255),outline=INK,width=4)
    ell(d,(372,152,428,208),fill=GOLD,outline=INK,width=4)  # poros
    for cx in (210,590):
        ell(d,(cx-52,508,cx+52,612),outline=WOOD_D,width=14)
        line(d,[(cx-52,560),(cx+52,560)],WOOD_D,8,seed=cx)
        line(d,[(cx,508),(cx,612)],WOOD_D,8,seed=cx+1)
    grain(d,800,640,13); return finish(im,path)
TOKENS={"ponton":ponton,"tanggul":tanggul,"mesin-kepung":mesin_kepung}
if __name__=="__main__":
    import sys
    out=sys.argv[sys.argv.index("--alpha-dir")+1] if "--alpha-dir" in sys.argv else "result"
    for nama,fn in TOKENS.items():
        print(fn(os.path.join(out,"20261226-umum-kepung-%s-alpha.png"%nama)))
