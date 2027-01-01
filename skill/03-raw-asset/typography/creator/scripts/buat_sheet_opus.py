# Layer legend di sheet ini asetnya di environment/result/furniture/
# (pindah dari typography 2026-12-28 18:31 "Pindahkan legend ke
# environment"); script ini hanya menyusun proof dari /tmp layer.
from PIL import Image, ImageDraw, ImageFont
import os
import sys
import tempfile
OUT=sys.argv[1] if len(sys.argv)>1 else os.path.join(tempfile.gettempdir(),'typography-opus-asli-layer')
DJ='/usr/share/fonts/truetype/dejavu/'
for _f in ('DejaVuSans-Bold.ttf','DejaVuSans.ttf'):
    if not os.path.isfile(DJ+_f): sys.exit('BELUM ADA: font '+DJ+_f)
orig=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../result/contact-sheet/20261226-umum-typography-contact-sheet-opus-frame-asli.png')).convert('RGB')
gab=Image.open(f'{OUT}/gabungan.png').convert('RGB')
names=['plakat-judul-kosong-alpha','teks-judul-alpha','label-kota-alpha','plakat-legend-kosong-alpha',
       'isi-legend-alpha','plakat-subtitle-kosong-alpha','inset-border-alpha','inset-isi-alpha']
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',30)
Fs=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
def checker(w,h,s=24):
    im=Image.new('RGB',(w,h),(255,255,255)); d=ImageDraw.Draw(im)
    for y in range(0,h,s):
        for x in range(0,w,s):
            if (x//s+y//s)%2: d.rectangle([x,y,x+s-1,y+s-1],fill=(190,190,190))
    return im
SW=1920; top_h=int(SW*1152/2048)
cell_w=(SW-30)//2; cell_h=int(cell_w*1152/2048)+44
rows=4; H=70+2*(top_h+44)+rows*cell_h+20
sheet=Image.new('RGB',(SW,H),(245,238,222)); d=ImageDraw.Draw(sheet)
d.text((20,18),'Typography Opus asli — layer dari frame asli (bukan gambar ulang)',font=F,fill=(60,42,28))
y=70
for label,im in [('FRAME ASLI Opus generatif',orig),('GABUNGAN layer (tumpuk 0,0 di atas perkamen)',gab)]:
    d.text((20,y),label,font=Fs,fill=(60,42,28)); y+=40
    sheet.paste(im.resize((SW-40,top_h-20)),(20,y)); y+=top_h+4
for i,n in enumerate(names):
    cx=10+(i%2)*cell_w; cy=y+(i//2)*cell_h
    d.text((cx+6,cy+4),n,font=Fs,fill=(60,42,28))
    lay=Image.open(f'{OUT}/{n}.png')
    bg=checker(cell_w-16,cell_h-48); bg.paste(lay.resize((cell_w-16,cell_h-48)),(0,0),lay.resize((cell_w-16,cell_h-48)))
    sheet.paste(bg,(cx+6,cy+42))
sheet.save(sys.argv[2] if len(sys.argv)>2 else os.path.join(tempfile.gettempdir(),'20261226-typography-opus-asli-layer.png'))
print(sheet.size)
