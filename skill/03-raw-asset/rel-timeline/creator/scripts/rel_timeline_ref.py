#!/usr/bin/env python3
"""Rel Timeline gaya referensi (Behance "Urban Lab. Millenium Mills").

Satu sumbu tipis berpanah, tahun di sepanjang sumbu, still beragam rasio di
atas/bawah sumbu, garis vertikal tipis ke titik tahun, caption kecil, bar
periode. Hanya Pillow. Versi lama rel_timeline_alpha.py tidak disentuh.

  python3 rel_timeline_ref.py [--stills DIR] [--alpha OUT.png]
      [--gabungan OUT.png] [--bg F] [--wash F] [--judul F]
      [--naskah F.md] [--naskah-lama F.md] [--tanpa 7,9]

Env setara: REL_STILLS REL_ALPHA REL_OUT REL_BG REL_WASH REL_FONT REL_NASKAH
REL_NASKAH_LAMA; font caption: REL_CAPTION_FONT.

Layer terkunci (background, wash, judul) hanya dibaca dan di-multiply.
Tata letak dicek dulu (tabrakan, judul, batas kertas, garis menembus kartu);
bila ada yang gagal, tidak ada file yang ditulis dan exit code 1.

CATATAN DATA
- Tahun + baris acuan tiap blok dari naskah kandidat v2.9; dicocokkan ulang ke
  penanda [TAHUN: ...] setiap kali dijalankan.
- PLACEHOLDER Blok 7 dan 9: kedua blok sudah dihapus dari naskah sejak v2.3.
  Tahun/caption diambil dari v2.2. Pakai --tanpa 7,9 untuk membuangnya.
- PLACEHOLDER Blok 22: still dibuat untuk versi lama (Jerez/Mudejar), sedangkan
  Blok 22 di v2.9 adalah Montaperti. Caption ikut naskah; still perlu diganti.
- Jarak antartahun TIDAK proporsional: tahun padat dilebarkan, tahun kosong
  dirapatkan (referensi juga begitu). Urutan di dalam satu tahun mengikuti
  tanggal bila naskah menyebutnya; selain itu hanya penataan.
"""
import argparse, os, pathlib, re, sys
from collections import namedtuple
from PIL import Image, ImageChops, ImageDraw, ImageFont

W, H = 2048, 1152
HERE = pathlib.Path(__file__).resolve()
SKILL = HERE.parents[2]
WS = HERE.parents[6]
YF = WS / 'your_files'

INK = (48, 30, 17, 255)
STEM = (70, 48, 30, 190)
BAR = (112, 100, 86, 150)
PAPER = (66, 46, 1984, 1108)      # area aman kertas (di dalam tepi sobek)
AXIS_Y, AXIS_X0, AXIS_X1 = 612, 88, 1962
BAR_Y0, BAR_Y1 = 566, 592
JUDUL_XY, JUDUL_W = (60, 40), 700  # posisi judul: pojok kiri atas
FS_DATE, FS_CAP, FS_YEAR, FS_BAR, LEAD = 19, 15, 17, 15, 17

TICKS = {1251: 104, 1252: 196, 1253: 246, 1254: 338, 1255: 390, 1256: 442,
         1257: 522, 1258: 602, 1259: 1040, 1260: 1290, 1261: 1540, 1262: 1660,
         1263: 1754, 1264: 1842}
# Nama periode = judul BABAK I-IV di naskah v2.9.
PERIODS = [(1251, 1258, 'CRACKS IN THE FAMILY'),
           (1258, 1260, 'FIRE AFTER FIRE'),
           (1260, 1262, 'WHO RISES'),
           (1262, None, 'THE EMPIRE COMES APART')]

# sisi : 'atas'/'bawah'; stem: x titik di sumbu; x,w,h: still;
# y    : tepi sel terdekat ke sumbu (atas = bawah tanggal, bawah = atas tanggal)
# fokus: pusat crop 0..1; src : baris naskah; tahun_src: penanda [TAHUN: ...]
C = namedtuple('C', 'blok sisi stem x w h y fokus tanggal caption src tahun_src')
CARDS = [
 C(1,'atas',150,82,262,150,532,(.42,.6),'1251','A new Great Khan is crowned','B1-01','1251'),
 C(3,'atas',482,372,190,132,532,(.28,.4),'NOV 1256','The Nizari imam walks out','B3-08','19 Nov 1256'),
 C(10,'atas',642,586,146,136,532,(.42,.55),'1258','Delhi: Balban does the ruling','B10-03','1258'),
 C(4,'atas',750,660,300,176,292,(.45,.5),'FEB 1258','Baghdad opens its gates, and is looted','B4-15','Feb 1258'),
 C(6,'atas',872,776,216,136,532,(.3,.6),'JUN 1258',"Oxford: barons bind England's king",'B6-06','Jun 1258'),
 C(9,'atas',1010,980,170,156,276,(.40,.5),'1258',"Pandya's army crosses to Sri Lanka",'B9-08','1258'),
 C(13,'atas',1104,1030,170,176,532,(.55,.4),'AUG 1259','Möngke dies below Diaoyu','B13-04','11 Aug 1259'),
 C(14,'atas',1218,1172,226,128,262,(.25,.6),'1259','Kublai besieges Ezhou','B14-01','1259'),
 C(15,'atas',1320,1236,196,150,532,(.62,.5),'JAN 1260','Aleppo fights, and is sacked','B15-06','Jan 1260'),
 C(16,'atas',1450,1420,264,164,284,(.35,.6),'3 SEP 1260','Ain Jalut: the Mongol line breaks','B16-11','3 Sep 1260'),
 C(18,'atas',1572,1504,142,152,532,(.72,.5),'JUN 1261','A refugee becomes caliph in Cairo','B18-02','13 Jun 1261'),
 C(19,'atas',1702,1696,256,146,274,(.45,.6),'1262',"Alghu keeps Ariq Böke's taxes",'B19-09','1262'),
 C(20,'atas',1790,1712,258,146,532,(.42,.6),'JAN 1263','The ice of the Terek breaks','B20-11','Jan 1263'),
 C(2,'bawah',292,82,308,206,664,(.55,.5),'1253',"Dali's capital falls to Kublai",'B2-07','1253'),
 C(11,'bawah',560,410,196,262,664,(.42,.6),'1257','The Mongol tax list reaches Novgorod','B11-01','1257'),
 C(8,'bawah',704,624,190,128,664,(.5,.5),'JAN 1258','A Mongol army enters Thăng Long','B8-06','Jan 1258'),
 C(5,'bawah',828,628,248,146,892,(.35,.55),'1258',"Baghdad's markets reopen",'B5-01','1258'),
 C(7,'bawah',930,842,226,150,664,(.6,.5),'1258',"Tunis's caliph has no rival left",'B7-02','1258'),
 C(12,'bawah',1080,888,198,148,892,(.45,.45),'1259',"Daniel's men pull down their own walls",'B12-09','1259'),
 C(21,'bawah',1180,1110,140,164,664,(.80,.65),'1259','A Georgian king flees west','B21-06','1259'),
 C(23,'bawah',1340,1136,218,138,904,(.35,.6),'JUL 1260','Samogitians break the knights at Durbe','B23-06','13 Jul 1260'),
 C(22,'bawah',1462,1392,150,146,664,(.66,.5),'4 SEP 1260','Montaperti: a flag goes down','B22-05','4 Sep 1260'),
 C(17,'bawah',1594,1376,252,146,896,(.5,.5),'JUL 1261','A secret way into Constantinople','B17-09','Jul 1261'),
 C(24,'bawah',1878,1612,284,156,664,(.36,.6),'1264','Ariq Böke surrenders to Kublai','B24-01','1264'),
 C(25,'bawah',1914,1760,184,134,908,(.42,.5),'1251–1264','The names stay on the tax lists','B25-12','1251–1264'),
]

FONT_CANDIDATES = [os.environ.get('REL_CAPTION_FONT'),
    WS / 'map-collage/fonts/elite.ttf',   # Special Elite, mirip mesin tik referensi
    '/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',
    'C:/Windows/Fonts/cour.ttf']  # Windows

def font(size):
    for f in FONT_CANDIDATES:
        if f and pathlib.Path(f).is_file():
            return ImageFont.truetype(str(f), size)
    sys.exit('Font caption tidak ditemukan; set REL_CAPTION_FONT')

def fill(text, f, width):
    lines = []
    for word in text.split():
        if lines and f.getlength(lines[-1] + ' ' + word) <= width:
            lines[-1] += ' ' + word
        else:
            lines.append(word)
    return lines

def wrap(text, f, width):
    """Bungkus seimbang: lebar tersempit dengan jumlah baris yang sama."""
    best = fill(text, f, width)
    for w in range(int(width), 40, -4):
        lines = fill(text, f, w)
        if len(lines) > len(best) or any(f.getlength(l) > w for l in lines):
            break
        best = lines
    return best

def place(c):
    """Kotak-kotak satu sel: still, baris caption, tanggal, sel utuh."""
    lines = wrap(c.caption.upper(), font(FS_CAP), c.w)
    ch = len(lines) * LEAD
    if c.sisi == 'atas':                     # still, caption, tanggal, garis
        date_y = c.y - FS_DATE
        cap_y = date_y - 6 - ch
        img_y = cap_y - 7 - c.h
        box = (c.x, img_y, c.x + c.w, c.y)
    else:                                    # garis, tanggal, caption, still
        date_y = c.y
        cap_y = date_y + FS_DATE + 6
        img_y = cap_y + ch + 5
        box = (c.x, c.y, c.x + c.w, img_y + c.h)
    dw = font(FS_DATE).getlength(c.tanggal)
    date_x = min(max(c.stem - dw / 2, c.x), c.x + c.w - dw)
    return dict(c=c, lines=lines, date=(date_x, date_y, dw), cap_y=cap_y,
                img=(c.x, img_y, c.x + c.w, img_y + c.h), box=box)

def hit(a, b, pad=0):
    return (a[0] < b[2] + pad and b[0] < a[2] + pad
            and a[1] < b[3] + pad and b[1] < a[3] + pad)

def stem_box(p):
    c = p['c']
    return ((c.stem, c.y + 4, c.stem + 1, AXIS_Y) if c.sisi == 'atas'
            else (c.stem, AXIS_Y, c.stem + 1, c.y - 5))

def year_box(y):
    w = font(FS_YEAR).getlength(str(y))
    return (TICKS[y] - w / 2, AXIS_Y + 10, TICKS[y] + w / 2, AXIS_Y + 10 + FS_YEAR)

def title_layer(path):
    f = Image.open(path).convert('RGB')
    f = f.resize((JUDUL_W, round(f.height * JUDUL_W / f.width)), Image.LANCZOS)
    layer = Image.new('RGB', (W, H), 'white')
    layer.paste(f, JUDUL_XY)
    return layer

def ink_box(layer):
    return layer.convert('L').point(lambda v: 255 if v < 215 else 0).getbbox()

def check_layout(ps, judul):
    bad = []
    for i, p in enumerate(ps):
        c, b = p['c'], p['box']
        n = f'Blok {c.blok}'
        if b[0] < PAPER[0] or b[1] < PAPER[1] or b[2] > PAPER[2] or b[3] > PAPER[3]:
            bad.append(f'{n} keluar kertas {b}')
        if hit(b, judul, 20):
            bad.append(f'{n} terlalu dekat judul')
        if c.sisi == 'atas' and b[3] > BAR_Y0 - 10:
            bad.append(f'{n} menimpa bar periode')
        if any(font(FS_CAP).getlength(l) > c.w for l in p['lines']):
            bad.append(f'{n} caption lebih lebar dari still')
        if not p['date'][0] - 6 <= c.stem <= p['date'][0] + p['date'][2] + 6:
            bad.append(f'{n} garis tidak kena tanggalnya')
        ys = sorted(TICKS); y = int(re.findall(r'\d{4}', c.tanggal)[-1])
        end = TICKS.get(y + 1, AXIS_X1)
        if not TICKS[y] <= c.stem < end:
            bad.append(f'{n} titik di luar ruas {y}')
        for q in ps[i + 1:]:
            if hit(b, q['box'], 10):
                bad.append(f"{n} menabrak Blok {q['c'].blok}")
        for q in ps:
            if q is not p and hit(stem_box(p), q['box'], 4):
                bad.append(f"garis {n} menembus Blok {q['c'].blok}")
        for y in ys:
            if c.sisi == 'bawah' and hit(stem_box(p), year_box(y), 3):
                bad.append(f'garis {n} menimpa tahun {y}')
    return bad

def check_years(cards, naskah, lama):
    """Cocokkan tahun_src tiap kartu ke [TAHUN: ...] di naskah."""
    def marks(path):
        if not pathlib.Path(path).is_file():
            print(f'PERINGATAN: naskah tidak ada, tahun tidak dicek: {path}')
            return None
        return dict(re.findall(r'\*\*(B\d+-\w+)\*\*\s*\[TAHUN: ([^\]]+)\]',
                               pathlib.Path(path).read_text(encoding='utf-8')))
    new, old, bad = marks(naskah), marks(lama), []
    for c in cards:
        src = old if c.blok in (7, 9) else new
        if src is not None and src.get(c.src) != c.tahun_src:
            bad.append(f'Blok {c.blok}: {c.src} = {src.get(c.src)!r}, bukan {c.tahun_src!r}')
    return bad

def kotak_crop(ukuran, w, h, fokus):
    """Kotak sumber (x0, y0, x1, y1) crop rasio w:h di sekitar fokus."""
    iw, ih = ukuran
    s = min(iw / w, ih / h)
    cw, ch = w * s, h * s
    x = min(max(iw * fokus[0] - cw / 2, 0), iw - cw)
    y = min(max(ih * fokus[1] - ch / 2, 0), ih - ch)
    # Pembulatan float bisa -1e-13 / lewat tepi: Pillow menolak box itu.
    x, y = max(x, 0), max(y, 0)
    return x, y, min(x + cw, iw), min(y + ch, ih)


def crop(im, w, h, fokus):
    """Crop ke rasio w:h di sekitar titik fokus, tanpa distorsi."""
    return im.resize((w, h), Image.LANCZOS,
                     box=kotak_crop(im.size, w, h, fokus))

def render_alpha(ps, stills):
    out = Image.new('RGBA', (W, H), (*INK[:3], 0))
    d = ImageDraw.Draw(out)
    fd, fc, fy, fb = font(FS_DATE), font(FS_CAP), font(FS_YEAR), font(FS_BAR)
    for p in ps:                              # garis; putus di balik bar periode
        x, y0, _, y1 = stem_box(p)
        parts = [(y0, BAR_Y0 - 1), (BAR_Y1 + 1, y1)] if p['c'].sisi == 'atas' else [(y0, y1)]
        for a, b in parts:
            d.line([(x, a), (x, b)], fill=STEM, width=1)
    for a, b, label in PERIODS:               # bar periode
        x0, x1 = TICKS[a], (TICKS[b] - 10 if b else AXIS_X1 - 30)
        d.rectangle([x0, BAR_Y0, x1, BAR_Y1], fill=BAR)
        if fb.getlength(label) > x1 - x0 - 12:
            sys.exit(f'Label periode tidak muat: {label}')
        d.text(((x0 + x1) / 2, (BAR_Y0 + BAR_Y1) / 2 + 1), label, font=fb, fill=INK, anchor='mm')
    d.line([(AXIS_X0, AXIS_Y), (AXIS_X1, AXIS_Y)], fill=INK, width=2)
    k = 4                                     # kepala panah terbuka, dihaluskan
    head = Image.new('L', (34 * k, 28 * k), 0)
    ImageDraw.Draw(head).line([(3 * k, 3 * k), (31 * k, 14 * k), (3 * k, 25 * k)], fill=255, width=2 * k, joint='curve')
    head = head.resize((34, 28), Image.LANCZOS)
    out.paste(INK, (AXIS_X1 - 30, AXIS_Y - 14), head)
    for y, x in TICKS.items():
        d.line([(x, AXIS_Y - 6), (x, AXIS_Y + 6)], fill=INK, width=2)
        d.text((x, AXIS_Y + 10), str(y), font=fy, fill=INK, anchor='mt')
    for p in ps:
        c = p['c']
        d.ellipse([c.stem - 3, AXIS_Y - 3, c.stem + 3, AXIS_Y + 3], fill=INK)
        hits = sorted(pathlib.Path(stills).glob(f'*blok{c.blok:02d}.png'))
        if len(hits) != 1:
            sys.exit(f'Still Blok {c.blok}: ketemu {len(hits)} file di {stills}')
        with Image.open(hits[0]) as im:
            out.paste(crop(im.convert('RGB'), c.w, c.h, c.fokus), p['img'][:2])
        x0, y0, x1, y1 = p['img']
        d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=INK, width=1)
        for i, line in enumerate(p['lines']):
            # 'ls' = garis dasar, supaya huruf beraksen (Ö, Ă) tidak turun
            d.text((c.x, p['cap_y'] + i * LEAD + 12), line, font=fc, fill=INK, anchor='ls')
        x, y = round(p['date'][0]), p['date'][1] + 15
        for dx in (0, 1):                     # tebal semu: font hanya satu bobot
            d.text((x + dx, y), c.tanggal, font=fd, fill=INK, anchor='ls')
    return out

def composite(alpha, bg, wash, judul):
    out = Image.open(bg).convert('RGB')
    if out.size != (W, H):
        sys.exit(f'Background harus {W}x{H}, bukan {out.size}')
    out = ImageChops.multiply(out, Image.open(wash).convert('RGB').resize((W, H)))
    out = ImageChops.multiply(out, judul).convert('RGBA')
    out.alpha_composite(alpha)
    return out.convert('RGB')

def main():
    e = os.environ.get
    a = argparse.ArgumentParser(description='Rel Timeline gaya referensi')
    a.add_argument('--stills', default=e('REL_STILLS', SKILL / 'result/still-card'))
    a.add_argument('--alpha', default=e('REL_ALPHA', YF / '20261226-baghdad-rel-timeline-alpha-referensi.png'))
    a.add_argument('--gabungan', default=e('REL_OUT', YF / '20261226-baghdad-rel-timeline-gabungan-referensi.png'))
    a.add_argument('--bg', default=e('REL_BG', YF / '20261226-umum-textures-frames-rel-background-parchment-polos.webp'))
    a.add_argument('--wash', default=e('REL_WASH', YF / '20261226-umum-textures-frames-wash-rel-thumbnail-map-kuas-kabur-v2.webp'))
    a.add_argument('--judul', default=e('REL_FONT', YF / '20261226-umum-typography-title-font-rel-thumbnail-terkunci.webp'))
    a.add_argument('--naskah', default=e('REL_NASKAH', YF / 'naskah-kandidat-v2.9-baghdad-20261225.md'))
    a.add_argument('--naskah-lama', default=e('REL_NASKAH_LAMA', YF / 'naskah-kandidat-v2.2-baghdad-20261224.md'))
    a.add_argument('--tanpa', default='', help='nomor blok yang tidak ditampilkan, mis. 7,9')
    a = a.parse_args()
    skip = {int(x) for x in a.tanpa.split(',') if x.strip()}
    cards = [c for c in CARDS if c.blok not in skip]
    ps = [place(c) for c in cards]
    judul = title_layer(a.judul)
    bad = check_layout(ps, ink_box(judul)) + check_years(cards, a.naskah, a.naskah_lama)
    if bad:
        sys.exit('GAGAL:\n- ' + '\n- '.join(bad))
    alpha = render_alpha(ps, a.stills)
    alpha.save(a.alpha)
    composite(alpha, a.bg, a.wash, judul).save(a.gabungan)
    print(f'OK {len(ps)} kartu, judul {ink_box(judul)}\n{a.alpha}\n{a.gabungan}')

if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
