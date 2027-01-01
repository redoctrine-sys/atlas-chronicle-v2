import sys,json,time
sys.path.insert(0,"/home/user/atlas-chronicle-v2/skill/05-video-creator/motion/creator/scripts")
import grammar_temporal_30s as G
from PIL import Image
f,kode,out,akar=sys.argv[1:5]; t=float(sys.argv[5]) if len(sys.argv)>5 else -1
b=[x for x in json.load(open(f))["beats"] if x["kode"]==kode][0]
s=b["sekuens"]; 
if t<0: t=s["durasi_detik"]-.3
import inspect
a=time.time()
r=None
for tt,fr,info in G.render_sekuens(s,akar,mode_uji=True,hanya_frame={int(t*24)}): r=fr
im=Image.fromarray(r).convert('RGB')
from PIL import ImageDraw,ImageFont
import glob
d=ImageDraw.Draw(im); f=ImageFont.truetype(glob.glob('/home/user/atlas-chronicle-v2/skill/03-raw-asset/typography/result/font/alegreya/Alegreya.ttf')[0],27)
x='UJI - BUKAN FINAL'; w=d.textlength(x,font=f); d.rectangle([1912-w-16,8,1912,45],fill=(250,246,236)); d.text((1904-w,26),x,font=f,fill=(214,30,30),anchor='lm')
im.save(out,quality=92); print(out,time.time()-a)
