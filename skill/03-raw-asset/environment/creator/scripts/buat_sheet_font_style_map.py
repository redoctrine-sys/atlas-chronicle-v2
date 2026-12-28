"""Spesimen font style map; diterapkan atas persetujuan Skipper
2026-12-26 21:52 WIB "Boleh terapkan" — aturan kanonik
environment-rules.md §1H (judul sheet dibetulkan 2026-12-28 18:17 vonis Skipper "Oke hapus yang basi")."""
from PIL import Image, ImageDraw, ImageFont
import os
H=os.path.expanduser('~'); CL=f'{H}/workspace/atlas-v2-clone-bersih/skill/03-raw-asset/typography/result/font'
SC=f'{CL}/cormorant-sc/CormorantSC-SemiBold.ttf'; SCM=f'{CL}/cormorant-sc/CormorantSC-Medium.ttf'; IT=f'{CL}/italianno/Italianno-Regular.ttf'
def F(p,s): return ImageFont.truetype(p,int(s))
INK=(62,44,28); SEPIA=(120,95,60); PAPER=(246,239,222); RIVER=(70,110,140); SEA=(70,105,125); RED=(168,52,38)
W=1920; img=Image.new('RGB',(W,2380),(244,236,216)); d=ImageDraw.Draw(img,'RGBA')
d.text((40,28),'FONT STYLE MAP — dynamic size (diterapkan Skipper 2026-12-26)',font=F(SC,46),fill=INK)
d.text((40,88),'Ukuran = px layar @1080p, bukan skala geografis:  px = clamp(min, max, base@2000km × (2000/frame_km)^0,18)',font=F(SCM,30),fill=SEPIA)
prev=Image.open(f'{H}/workspace/your_files/20261226-environment-wash-world-opacity.png')
crop=prev.crop((40,205,1880,1185)).resize((1840,980))
img.paste(crop,(40,140)); d.rectangle([40,140,1880,1120],outline=SEPIA,width=3)
y=1155
d.text((40,y),'SPESIMEN + RENTANG DINAMIS',font=F(SC,38),fill=INK); y+=58
# label, specimen, font, size, color, tracking, spec
rows=[
('Negara / wilayah','ABBASID CALIPHATE',SC,40,(74,58,40),7,'Cormorant SC SemiBold · track 18% · sepia (74,58,40) alpha 235 · 34@world → 40@2000 → 44@1000km, fade <700km'),
('Kota besar','BAGHDAD',SC,44,INK,2,'Cormorant SC SemiBold · ink (62,44,28) · 40@2000 → 44@1000 → 48@350km (cap) · halo kertas 3px'),
('Kota cerita','Mosul',IT,56,INK,0,'Italianno · ink · 52@2000 → 56@1000 → 60@350km · halo kertas 3px'),
('Kota tambahan','Kermanshah',IT,48,(96,72,44),0,'Italianno · sepia lembut (96,72,44) alpha 225 · 46@2000 → 50@1000km · hilang pertama saat tabrakan'),
('Sungai (cek v1)','Tigris R.',IT,46,RIVER,1,'Italianno mengikuti alur · biru sungai v1 (70,110,140) alpha 245 · 40@2000 → 46@1000km · format “Nama R.”, tanpa garis = tanpa label'),
('Laut (cek v1)','PERSIAN GULF',SCM,36,SEA,12,'Cormorant SC Medium · track 35% · biru laut v1 region (70,105,125) alpha 255 · 32@2000 → 36@1000km · 2 garis ombak alpha 150, wajib di air'),
('Geografi','ZAGROS MTS.',SCM,30,SEPIA,8,'Cormorant SC Medium · track 25% · sepia (120,95,60) alpha 185 · 26@2000 → 30@1000km, searah sumbu bentang'),
('Event di kota besar','Baghdad 1258',SC,40,RED,1,'Nama warna event merah (168,52,38) + tahun kecil sejajar · satu label, tidak dobel (aturan v1)'),
]
for lab,spec,fp,sz,col,tr,note in rows:
    d.text((40,y+8),lab,font=F(SCM,27),fill=SEPIA)
    x=430
    for ch in spec:
        d.text((x,y),ch,font=F(fp,sz),fill=col+(255,),stroke_width=2,stroke_fill=PAPER+(200,))
        x+=d.textlength(ch,font=F(fp,sz))+tr
    d.text((430,y+62),note,font=F(SCM,24),fill=(90,72,50))
    y+=112; d.line([40,y-14,1880,y-14],fill=(190,168,128),width=1)
d.text((40,y+6),'Aturan dinamis: tracking & halo ikut faktor ^0,09 · fade in/out pita 15% batas frame.',font=F(SCM,25),fill=INK)
d.text((40,y+42),'Prioritas tabrakan: negara > kota besar > sungai/laut > kota cerita > tambahan.',font=F(SCM,25),fill=INK)
d.text((40,y+84),'Sungai/laut dari v1 label_hierarki.py (terkunci 2026-12-21/22); font diganti ke Cormorant SC + Italianno terkunci. Angka diterapkan Skipper 2026-12-26 21:52 (environment-rules §1H).',font=F(SCM,25),fill=SEPIA)
out=f'{H}/workspace/your_files/20261226-environment-font-style-map.png'; img.save(out); print(out,img.size)
