import sys,json,os
sys.path.insert(0,'/home/user/kerja4'); import data
from PIL import Image,ImageDraw,ImageFont
O='/mnt/project-files/atlas-chronicle-v2-perbaikan/percepatan/blok-4/'
R='/home/user/repo/skill/03-raw-asset/'
hit,total=data.hitung()
f1=lambda x:('%.1f'%x).replace('.',',')
mm=lambda t:'%d:%02d'%(int(t)//60,int(t)%60)
bersih=lambda s:s.replace(' (baru)','').replace(' (sudah ada)','')
rows=[r for b in hit for r in b['rows']]
from collections import OrderedDict
tot=OrderedDict((k,0) for k in('Still','Data sheet','Peta perang','Peta','Kartu kecil di peta','Rel timeline'))
for r in rows: tot[{'Peta + kartu kecil':'Kartu kecil di peta','Peta + banner':'Peta'}.get(r['tampil'],r['tampil'])]+=r['detik']
bagi=', '.join('%s %s detik'%(k.lower(),f1(v)) for k,v in tot.items())
st={}
for r in rows: st[r['no']]='baru' if '(baru)' in r['lihat'] else ('ada' if '(sudah ada)' in r['lihat'] else '')
md=['# Blok 4: tiap kalimat tampil sebagai apa, dan berapa lama','',
'TERKUNCI, 29 Des 2026 16:17 WIB (Skipper: "Kunci"). Gambar dan gerak masih uji. Kata-katanya sama dengan naskah v2.11.','','Diubah saat dikunci: baris 25 memakai gambar baru, baris 28 menjadi peta denah Baghdad. Baris 29 tetap memakai angka naskah (Skipper 16:18: "Gapapa. Lanjut aja").','','Diubah sesudah klip uji (Skipper 17:07: "terlalu banyak hening di openingnya"): narator masuk di detik 0,8, tadinya 1,5. Perkamen kosong 3 detik di baris 3 dibuang dan kutipannya ditahan 5 detik, tadinya 7. Jeda tanpa narator di antara baris 2 dan 4 jadi sekitar 5,5 detik. Baris 1 sampai 3 TERKUNCI dengan bentuk ini (Skipper 17:25: "oke boleh, kunci"); nada di jeda kutipan menyusul.','','Baris 14 dipindah ke zoom peta dunia dengan banner (Skipper 17:13: "ini gak lebih baik menggunakannya pada map world zoomed?"). Contohnya menunggu penilaian Skipper.','',
'Total sekitar %s. Pembagiannya: %s.'%(mm(round(total)),bagi),'',
'**Detiknya dari rekaman suara asli blok 4** (19 rekaman, 29 Des 2026). Perkiraan sebelumnya 3:01.','',
'"(baru)" = dibuat Muse untuk blok ini. "(sudah ada)" = gambar lama yang cocok. Semua gambar masih uji.','',
'| No | Mulai | Kalimat | Tampil sebagai | Yang terlihat | Detik | Alasan |','|---|---|---|---|---|---|---|']
for r in rows: md.append('| %d | %s | %s | %s | %s | %s | %s |'%(r['no'],mm(r['mulai']),r['kalimat'],r['tampil'],r['lihat'],f1(r['detik']),r['alasan']))
beat='; '.join('%s = baris %s'%(b['kode'],'/'.join(str(r['no']) for r in b['rows'])) for b in hit)
md+=['','JN4 ("In the city, the people who were left still had to eat.") tidak dihitung di sini. Kalimat itu sudah menjadi baris 1 di blok 5.','','Adegan di shot plan: '+beat+'.','']
open(O+'TABEL-NARASI-BLOK-4.md','w').write('\n'.join(md))
# ---- gambar kecil untuk PDF
TH=(640,360)
FB='/home/user/repo/skill/03-raw-asset/typography/result/font/alegreya/Alegreya.ttf'
def ft(n): return ImageFont.truetype(FB,n)
def pas(p): return Image.open(p).convert('RGB').resize(TH)
def kotak(judul,isi,warna=(236,226,204)):
    im=Image.new('RGB',TH,warna); d=ImageDraw.Draw(im); d.rectangle([6,6,633,353],outline=(150,120,80),width=3)
    d.text((320,60),judul,font=ft(34),fill=(150,60,30),anchor='mm')
    kata=isi.split(); L=['']
    for w in kata:
        if len(L[-1]+' '+w)>34: L.append(w)
        else: L[-1]=(L[-1]+' '+w).strip()
    y=190-20*(len(L)-1)
    for l in L: d.text((320,y),l,font=ft(34),fill=(60,45,30),anchor='mm'); y+=42
    return im
def sketsa(im):
    d=ImageDraw.Draw(im); d.rectangle([8,8,118,46],fill=(250,242,222)); d.text((63,27),'SKETSA',font=ft(24),fill=(150,60,30),anchor='mm'); return im
import subprocess
SEG='/home/user/uji4/kerja2/seg/'; os.makedirs('/home/user/kerja4/th',exist_ok=True)
for b in hit:
    t=0; D=b['durasi']; semua=sum(r['detik'] for r in b['rows'])
    for r in b['rows']:
        x=min(t+r['detik']*(0.45 if b['kode']=='B4-R' and r['no']==1 else 0.75),D-0.15); t+=r['detik']
        subprocess.run(['ffmpeg','-v','0','-y','-ss','%.2f'%x,'-i',SEG+b['kode']+'.mp4','-frames:v','1','-vf','scale=640:360','-q:v','3','/home/user/kerja4/th/%d.jpg'%r['no']],check=True)
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics; from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph; from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor as H
pdfmetrics.registerFont(TTFont('A',FB))
import glob
bold=[x for x in glob.glob(os.path.dirname(FB)+'/**/*.ttf',recursive=True)]
print(bold)
c=canvas.Canvas(O+'TABEL-NARASI-BLOK-4.pdf',pagesize=(420,760)); c.setTitle('TABEL-NARASI-BLOK-4')
P=lambda t,s,col='#2b2118',l=None:Paragraph(t,ParagraphStyle('x',fontName='A',fontSize=s,leading=l or s*1.25,textColor=H(col)))
def latar(): c.setFillColor(H('#fbf6ec')); c.rect(0,0,420,760,stroke=0,fill=1)
def tulis(p,x,y,w): a,h=p.wrap(w,1000); p.drawOn(c,x,y-h); return y-h
WARNA={'Still':'#b5651d','Peta':'#1f6f54','Peta perang':'#8b2a1f','Peta + kartu kecil':'#a03060','Peta + banner':'#1f6f54','Data sheet':'#7a6a1e','Rel timeline':'#5a3fa0'}
latar(); y=735
y=tulis(P('Blok 4: kalimat, tampilan, dan detiknya',20),20,y,380)-6
y=tulis(P('Dikunci 29 Des 2026. Total sekitar %s: %s. Detiknya dari rekaman asli. Gambarnya diambil dari klip uji.'%(mm(round(total)),bagi),11.5,'#5a4a38'),20,y,380)-10
for r in rows:
    parts=[P('%d. %s'%(r['no'],r['kalimat']),13),P('%s, %s detik &nbsp; <font color="#8a7a66">mulai %s</font>'%(r['tampil'],f1(r['detik']),mm(r['mulai'])),11.5,WARNA[r['tampil']]),P(bersih(r['lihat'])+'.'+{'baru':'','ada':'','':''}[st[r['no']]],11.5),P('Alasan: '+r['alasan']+'.',10.5,'#7a6a58')]
    h=sum(p.wrap(228,1000)[1]+2 for p in parts); h=max(h,86)
    if y-h-12<20: c.showPage(); latar(); y=740
    c.setStrokeColor(H('#d8c9a8')); c.line(20,y,400,y); y-=6
    c.drawImage('/home/user/kerja4/th/%d.jpg'%r['no'],20,y-82,146,82)
    yy=y
    for p in parts: yy=tulis(p,176,yy,224)-2
    y=min(yy,y-82)-6
c.save(); print(O, mm(round(total)), bagi)
