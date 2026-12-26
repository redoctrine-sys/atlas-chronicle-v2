"""Mesin dua-kolom berparameter — keluarga Klaim & banding.

Satu mesin untuk A3/D-06 (dua klaim) dan D-09 (banding dua kota);
quote-card masuk keluarga Peristiwa/Klaim dan before-after masuk
keluarga Klaim — bukan tipe baru lepas (Opus+Gemini, Skipper
2026-12-26 "Terapkan saran mereka"). Teknik Vox grammar klasik:
wadah kosong lalu terisi mengikuti kata VO, sorot satu, kolom
sesudahnya kosong tanpa nama, parchment — tolak putih steril Vox
dan gelap Fern. Density maks 2 kolom, 4 baris/kolom, ruang kosong
parchment >=30% (kerapatan()). Sumber menempel angka/klaim.
Font: Cormorant SC + Italianno utama; Alegreya opsi kedua
terdokumentasi (font_opsi="alegreya"), tidak dihapus (Skipper
2026-12-26). Font OFL di typography/result/font.
Isi: {chip, judul:[1-2], mode, vignette?, quote?, quote_sumber?,
 klaim:[{tempat,kalimat,sorot,sumber,baris:[[label,nilai,sumber?]]}]}
Keadaan kosong|terisi|redup, maks satu terisi; semua kosong sah.
"""
import os
from PIL import Image, ImageDraw, ImageFont
W, H = 1920, 1080
_SINI = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.normpath(os.path.join(_SINI, "..", "..", "..", "typography", "result", "font"))
PARCH, CREAM = (239, 227, 194), (248, 240, 216)
WASH, REDUP = (216, 198, 158), (224, 208, 172)
INK, MUTED = (52, 38, 24), (128, 108, 80)
RED, OLIVE, SEPIA = (168, 44, 38), (108, 116, 78), (122, 96, 64)
KOTAK = ((90, 495, 915, 1000), (1005, 495, 1830, 1000))
VIGNETTE = (1230, 152, 1830, 482)
INSET_XY = (614, 152)
MODE_KELUARGA = {"klaim": "Klaim & banding (A3/D-06)", "banding": "Klaim & banding (D-09)",
 "before-after": "Klaim & banding (before-after di dalam keluarga)",
 "peristiwa": "Peristiwa (P3/C3c)", "quote": "Peristiwa/Klaim (quote-card di dalam keluarga)"}
KEADAAN = ("kosong", "terisi", "redup")
MAKS_KOLOM, MAKS_BARIS = 2, 4

def font(ukuran, sc=False, script=False, font_opsi="cormorant-italianno"):
    if font_opsi == "alegreya":
        nama = "AlegreyaSC-Bold.ttf" if sc else "Alegreya.ttf"
        return ImageFont.truetype(os.path.join(FONT_DIR, "alegreya", nama), ukuran)
    if font_opsi != "cormorant-italianno":
        raise ValueError("font_opsi tak dikenal: %r (cormorant-italianno|alegreya)" % font_opsi)
    if script:
        path = os.path.join(FONT_DIR, "italianno", "Italianno-Regular.ttf")
    elif sc:
        path = os.path.join(FONT_DIR, "cormorant-sc", "CormorantSC-Bold.ttf")
    else:
        path = os.path.join(FONT_DIR, "cormorant-sc", "CormorantSC-Regular.ttf")
    if not os.path.exists(path):
        raise FileNotFoundError("font data-sheet tidak ada: %s" % path)
    return ImageFont.truetype(path, ukuran)

def kerapatan(isi):
    klaim = isi.get("klaim", []); galat = []
    if len(klaim) > MAKS_KOLOM: galat.append("%d kolom > maks %d" % (len(klaim), MAKS_KOLOM))
    if not klaim: galat.append("klaim kosong")
    for i, k in enumerate(klaim):
        if len(k.get("baris", [])) > MAKS_BARIS:
            galat.append("kolom %d: %d baris > maks %d" % (i+1, len(k["baris"]), MAKS_BARIS))
    luas = sum((x1-x0)*(y1-y0) for x0,y0,x1,y1 in KOTAK[:len(klaim)])
    tinta = sum(825*(90+66*max(1, len(str(k.get("kalimat","")))//28)+56*len(k.get("baris",[]))) for k in klaim)
    kosong = 1.0 - min(tinta, luas)/float(W*H)
    if kosong < 0.30: galat.append("ruang kosong parchment %.0f%% < 30%%" % (kosong*100))
    return {"kolom": len(klaim), "baris_per_kolom": [len(k.get("baris",[])) for k in klaim],
            "ruang_kosong": round(kosong,3), "galat": galat}

def _chip(d,x,y,teks,isi,rata_kanan=False,font_opsi="cormorant-italianno"):
    f = font(34, sc=True, font_opsi=font_opsi); w = d.textlength(teks, font=f)+36
    x = x-w if rata_kanan else x
    d.rectangle([x,y,x+w,y+54], fill=isi); d.text((x+18,y+7), teks, font=f, fill=CREAM)

def _bungkus(d, teks, f, maks):
    baris=['']
    for kata in str(teks).split():
        coba=(baris[-1]+' '+kata).strip()
        if d.textlength(coba, font=f) <= maks: baris[-1]=coba
        else:
            if d.textlength(kata, font=f) > maks: raise ValueError("kata melewati kolom: %r"%kata)
            baris.append(kata)
    return baris

def _sumber_font(font_opsi, ukuran=30):
    return font(28 if font_opsi=="alegreya" else ukuran, script=True, font_opsi=font_opsi)

def _kolom(d, kotak, klaim, keadaan, font_opsi="cormorant-italianno"):
    x0,y0,x1,y1 = kotak
    if keadaan=='kosong':
        d.rectangle(kotak, fill=WASH, outline=SEPIA, width=2); return
    aktif = keadaan=='terisi'
    d.rectangle(kotak, fill=CREAM if aktif else REDUP, outline=RED if aktif else SEPIA, width=3 if aktif else 2)
    cx, kanan = x0+44, x1-44
    ft, fk = font(60,sc=True,font_opsi=font_opsi), font(46,font_opsi=font_opsi)
    if d.textlength(klaim['tempat'],font=ft) > kanan-cx:
        raise ValueError("%s: nama tempat melewati kolom"%klaim['tempat'])
    if aktif: d.rectangle([cx-6,y0+36,cx+18+d.textlength(klaim['tempat'],font=ft),y0+122], fill=RED)
    d.text((cx+6*aktif,y0+44), klaim['tempat'], font=ft, fill=CREAM if aktif else MUTED)
    y, sorot = y0+130, klaim.get('sorot','')
    baris=_bungkus(d,klaim['kalimat'],fk,kanan-cx)
    if sorot and not any(sorot in b for b in baris):
        raise ValueError('frasa sorot terpotong baris: %r'%sorot)
    for b in baris:
        warna=INK if aktif else MUTED
        if aktif and sorot and sorot in b:
            pra,pasca=b.split(sorot,1); hx=cx+d.textlength(pra,font=fk); hw=d.textlength(sorot,font=fk)
            d.rectangle([hx-4,y+2,hx+hw+8,y+58],fill=RED)
            d.text((cx,y),pra,font=fk,fill=warna); d.text((hx+2,y),sorot,font=fk,fill=CREAM)
            d.text((hx+hw+8,y),pasca,font=fk,fill=warna)
        else: d.text((cx,y),b,font=fk,fill=warna)
        y+=58
    if klaim.get('sumber'):
        fs=_sumber_font(font_opsi); t="— "+str(klaim['sumber'])
        if d.textlength(t,font=fs)>kanan-cx: raise ValueError("%s: sumber melewati kolom"%klaim['tempat'])
        d.text((cx,y-8),t,font=fs,fill=RED if aktif else MUTED); y+=40
    d.line([cx,y+12,kanan,y+12],fill=SEPIA,width=1); y+=34
    fl,fv=font(32,sc=True,font_opsi=font_opsi),font(44,font_opsi=font_opsi)
    for bd in klaim.get('baris',[]):
        label,nilai=bd[0],bd[1]; sumber=bd[2] if len(bd)>2 else None
        if d.textlength(str(label),font=fl)>180 or cx+190+d.textlength(str(nilai),font=fv)>kanan:
            raise ValueError("%s: baris %r melewati kolom"%(klaim['tempat'],label))
        d.text((cx,y+8),str(label),font=fl,fill=RED if aktif else MUTED)
        d.text((cx+190,y),str(nilai),font=fv,fill=INK if aktif else MUTED); y+=50
        if sumber:
            d.text((cx+190,y-14),"— "+str(sumber),font=_sumber_font(font_opsi),fill=MUTED); y+=30
    if y>y1-20: raise ValueError('%s: isi melewati kolom'%klaim['tempat'])

def gambar(isi, kolom, akar_aset=None, inset=None, font_opsi="cormorant-italianno"):
    mode=isi.get("mode","klaim")
    if mode not in MODE_KELUARGA:
        raise ValueError("mode tak dikenal %r; keluarga sah: %s"%(mode,sorted(MODE_KELUARGA)))
    klaim=isi.get("klaim",[])
    if len(kolom)!=len(klaim): raise ValueError("keadaan kolom %d != klaim %d"%(len(kolom),len(klaim)))
    if any(k not in KEADAAN for k in kolom): raise ValueError("keadaan tak dikenal: %r"%(kolom,))
    if kolom.count('terisi')>1: raise ValueError("sorot satu: maks satu kolom terisi, dapat %r"%(kolom,))
    dens=kerapatan(isi)
    if dens["galat"]: raise ValueError("density: "+"; ".join(dens["galat"]))
    im=Image.new('RGB',(W,H),PARCH); d=ImageDraw.Draw(im)
    aktif=kolom.index('terisi') if 'terisi' in kolom else None
    d.rectangle([26,26,W-26,H-26],outline=SEPIA,width=2)
    d.rectangle([38,38,W-38,H-38],outline=(170,138,92),width=1)
    _chip(d,90,70,isi.get('chip',''),RED,font_opsi=font_opsi)
    _chip(d,W-90,70,'%d / %d'%((aktif+1) if aktif is not None else 0,len(kolom)),OLIVE,True,font_opsi=font_opsi)
    judul=isi.get('judul',[])
    if isinstance(judul,str): judul=[judul]
    if len(judul)>2: raise ValueError("judul maks 2 baris, dapat %d"%len(judul))
    for y,t in zip((152,258),judul):
        f=font(92,font_opsi=font_opsi)
        if d.textlength(str(t),font=f)>1100: raise ValueError("judul melewati ruang: %r"%t)
        d.text((90,y),str(t),font=f,fill=INK)
    for i in range(len(kolom)):
        x=94+i*210
        d.rectangle([x,392,x+186,408],outline=SEPIA,width=2,
                    fill=RED if i==aktif else MUTED if aktif is not None and i<aktif else None)
    if isi.get('vignette') and akar_aset:
        vig=Image.open(os.path.join(akar_aset,isi['vignette'])).convert('RGB')
        x0,y0,x1,y1=VIGNETTE; s=max((x1-x0)/vig.width,(y1-y0)/vig.height)
        vig=vig.resize((round(vig.width*s),round(vig.height*s)),Image.LANCZOS)
        a,b=(vig.width-x1+x0)//2,(vig.height-y1+y0)//2
        im.paste(vig.crop((a,b,a+x1-x0,b+y1-y0)),(x0,y0)); d=ImageDraw.Draw(im)
        d.rectangle(VIGNETTE,outline=SEPIA,width=2)
    elif isi.get('quote'):
        if not isi.get('quote_sumber'): raise ValueError("quote_sumber wajib menempel quote")
        fq=font(64,script=True,font_opsi=font_opsi); y=180
        for b in _bungkus(d,isi['quote'],fq,560):
            d.text((1260,y),b,font=fq,fill=INK); y+=72
        d.text((1260,y+6),"— "+str(isi['quote_sumber']),font=font(36,script=True,font_opsi=font_opsi),fill=RED)
    if inset is not None:
        im.paste(inset,INSET_XY,inset); d=ImageDraw.Draw(im)
    for kotak,k,keadaan in zip(KOTAK,klaim,kolom):
        _kolom(d,kotak,k,keadaan,font_opsi=font_opsi)
    return im

def gambar_rantai(isi, aktif=0, font_opsi="cormorant-italianno"):
    """Keluarga Rantai (D-08): simpul sebab-akibat/utang berurutan,
    ungkap bertahap (simpul sesudah aktif kosong), sorot satu.
    Nominal tak terverifikasi tidak ditampilkan: simpul berlabel
    nilai wajib sumber menempel, tanpa sumber = galat."""
    simpul = isi.get("simpul", [])
    if not 2 <= len(simpul) <= 5:
        raise ValueError("rantai: 2-5 simpul, dapat %d" % len(simpul))
    if not 0 <= aktif < len(simpul):
        raise ValueError("rantai: aktif %r di luar simpul" % aktif)
    for s in simpul:
        if s.get("nilai") and not s.get("sumber"):
            raise ValueError("rantai: nilai %r tanpa sumber menempel" % s["nilai"])
    im = Image.new('RGB', (W, H), PARCH); d = ImageDraw.Draw(im)
    d.rectangle([26, 26, W-26, H-26], outline=SEPIA, width=2)
    _chip(d, 90, 70, isi.get('chip', ''), RED, font_opsi=font_opsi)
    judul = isi.get('judul', [])
    if isinstance(judul, str): judul = [judul]
    for y, t in zip((152, 258), judul[:2]):
        d.text((90, y), str(t), font=font(92, font_opsi=font_opsi), fill=INK)
    n = len(simpul); bw = (W - 180 - (n-1)*70) // n; y0, y1 = 470, 900
    for i, s in enumerate(simpul):
        x0 = 90 + i*(bw+70); x1 = x0+bw
        if i > aktif:
            d.rectangle([x0, y0, x1, y1], fill=WASH, outline=SEPIA, width=2)
        else:
            kini = i == aktif
            d.rectangle([x0, y0, x1, y1], fill=CREAM if kini else REDUP,
                        outline=RED if kini else SEPIA, width=3 if kini else 2)
            y = y0 + 36
            for b in _bungkus(d, s["judul"], font(44, sc=True, font_opsi=font_opsi), bw-56):
                d.text((x0+28, y), b, font=font(44, sc=True, font_opsi=font_opsi),
                       fill=RED if kini else MUTED); y += 54
            for b in _bungkus(d, s.get("teks", ""), font(38, font_opsi=font_opsi), bw-56):
                d.text((x0+28, y+10), b, font=font(38, font_opsi=font_opsi),
                       fill=INK if kini else MUTED); y += 48
            if s.get("nilai"):
                d.text((x0+28, y+16), str(s["nilai"]),
                       font=font(44, sc=True, font_opsi=font_opsi), fill=RED if kini else MUTED); y += 56
            if s.get("sumber"):
                d.text((x0+28, y1-64), "— " + str(s["sumber"]),
                       font=_sumber_font(font_opsi), fill=MUTED)
            if y > y1 - 80:
                raise ValueError("rantai: simpul %r melewati kotak" % s["judul"])
        if i < n-1:
            ay = (y0+y1)//2
            d.line([x1+8, ay, x1+62, ay], fill=RED if i < aktif else SEPIA, width=5)
            d.polygon([(x1+62, ay), (x1+44, ay-13), (x1+44, ay+13)],
                      fill=RED if i < aktif else SEPIA)
    return im
