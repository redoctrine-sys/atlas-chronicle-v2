#!/usr/bin/env python3
"""Rel Timeline per arc: satu rel tipis berwarna untuk tiap arc cerita.

Revisi Skipper 2026-12-26 08:22 ("Harusnya per arc relnya sendiri") dan 08:23
("proporsi rel jangan terlalu dominan ... acak naik turun ... Lebih baik turun
lagi gapapa"). Rel tipis di bawah tengah frame, label arc kecil di kiri, still
kecil di ketinggian acak, garis dan titik memakai warna arc-nya.

Revisi Skipper 2026-12-26 08:34: dirapatkan sedikit, still tegak/persegi
(RASIO_MAX), proporsi ikut rel Baghdad lama: kartu dekat rel di kedua sisi,
sepertiga atas dibiarkan kosong (TOP_ATAS).

  python3 rel_timeline_per_arc.py [--stills DIR] [--alpha OUT.png]
      [--gabungan OUT.png] [--bg F] [--wash F] [--judul F]
      [--naskah F.md] [--naskah-lama F.md] [--tanpa 7,9]

Env setara: REL_STILLS REL_ALPHA REL_OUT REL_BG REL_WASH REL_FONT REL_NASKAH
REL_NASKAH_LAMA; font: REL_FONT_DATE (tegak), REL_FONT_CAP (miring).
Fungsi umum (multiply, crop, cek tahun) dipakai dari rel_timeline_ref.py.

Layer terkunci (background, wash, judul) hanya dibaca dan di-multiply.
Tata letak dicek dulu; bila gagal tidak ada file ditulis dan exit code 1.

CATATAN DATA
- Tahun tiap blok dicocokkan ulang ke penanda [TAHUN: ...] naskah v2.9.
- Naskah tidak punya daftar arc; pembagian ARCS adalah penataan dari isi blok.
- PLACEHOLDER Blok 7 dan 9: sudah dihapus dari naskah sejak v2.3; tahun dan
  caption dari v2.2. Pakai --tanpa 7,9 untuk membuangnya.
- PLACEHOLDER Blok 22: still masih versi lama (Jerez/Mudejar), sedangkan Blok
  22 di v2.9 adalah Montaperti. Caption ikut naskah.
- Jarak antartahun TIDAK proporsional: tahun padat dilebarkan. Kejadian yang
  hanya bertahun diurutkan demi tata letak, bukan klaim tanggal.
"""
import argparse, os, pathlib, re, sys
from collections import namedtuple
from PIL import Image, ImageDraw, ImageFont
import rel_timeline_ref as ref

W, H, INK, PAPER, WS, YF = ref.W, ref.H, ref.INK, ref.PAPER, ref.WS, ref.YF

# (kunci, label, warna, blok) dari atas ke bawah
ARCS = [
 ('mongol', 'MONGOL HOUSE',         (74, 112, 48),  (1, 13, 14, 19, 20, 24)),
 ('islam',  'ISLAMIC WORLD',        (168, 44, 36),  (3, 4, 5, 15, 16, 18)),
 ('latin',  'LATIN WEST & MAGHREB', (42, 84, 146),  (6, 7, 22)),
 ('asia',   'EAST & SOUTH ASIA',    (142, 84, 4), (2, 8, 9, 10)),
 ('rus',    'RUS & THE BALTIC',     (14, 122, 124), (11, 12, 23)),
 ('byz',    'BYZANTIUM & CAUCASUS', (122, 58, 134), (17, 21)),
 ('dunia',  'THE WORLD',            (72, 66, 62),   (25,)),
]
RAIL_Y0, RAIL_GAP, RAIL_W = 662, 17, 2
RAIL_X0, RAIL_X1, LABEL_X = 284, 1962, 84
RAIL_END = RAIL_Y0 + RAIL_GAP * (len(ARCS) - 1)
YEAR_Y = RAIL_END + 12                    # tepi atas baris tahun
FS_DATE, FS_CAP, FS_YEAR, FS_LABEL, LEAD = 18, 16, 17, 14, 17
SCRIM = (247, 229, 190)
ARC = {b: i for i, a in enumerate(ARCS) for b in a[3]}

TICKS = {1251: 296, 1252: 376, 1253: 416, 1254: 484, 1255: 522, 1256: 560,
         1257: 606, 1258: 672, 1259: 1130, 1260: 1378, 1261: 1634, 1262: 1750,
         1263: 1808, 1264: 1866}
TOP_ATAS = 330           # di atas garis ini hanya judul dan parchment kosong
RASIO_MAX = 1.0          # still tegak atau persegi (lebar/tinggi), bukan landscape

# sisi: 'atas'/'bawah' rel; stem: x titik di rel; x,y: pojok kiri atas still;
# w,h: still; fokus: pusat crop 0..1; src: baris naskah; tahun_src: penandanya
C = namedtuple('C', 'blok sisi stem x y w h fokus tanggal caption src tahun_src')
CARDS = [
 C(1,'atas',340,296,428,116,140,(0.4,0.6),'1251','A new Great Khan is crowned','B1-01','1251'),
 C(2,'bawah',448,420,838,116,132,(0.3,0.5),'1253',"Dali's capital falls to Kublai",'B2-07','1253'),
 C(3,'atas',580,490,462,104,118,(0.36,0.4),'Nov 1256','The Nizari imam walks out','B3-08','19 Nov 1256'),
 C(11,'bawah',636,610,876,108,130,(0.5,0.6),'1257','The Mongol tax list reaches Novgorod','B11-01','1257'),
 C(8,'atas',700,610,378,112,114,(0.56,0.5),'Jan 1258','A Mongol army enters Thăng Long','B8-06','Jan 1258'),
 C(4,'atas',800,740,340,154,166,(0.62,0.5),'Feb 1258','Baghdad opens its gates, and is looted','B4-15','Feb 1258'),
 C(5,'bawah',864,770,824,108,130,(0.26,0.55),'1258',"Baghdad's markets reopen",'B5-01','1258'),
 C(10,'atas',926,910,424,96,126,(0.4,0.55),'1258','Delhi: Balban does the ruling','B10-03','1258'),
 C(6,'bawah',984,890,892,122,122,(0.3,0.6),'Jun 1258',"Oxford: barons bind England's king",'B6-06','Jun 1258'),
 C(7,'atas',1040,1024,466,106,110,(0.62,0.5),'1258',"Tunis's caliph has no rival left",'B7-02','1258'),
 C(9,'bawah',1100,1028,846,106,126,(0.38,0.5),'1258',"Pandya's army crosses to Sri Lanka",'B9-08','1258'),
 C(21,'atas',1162,1146,360,102,132,(0.8,0.65),'1259','A Georgian king flees west','B21-06','1259'),
 C(12,'bawah',1222,1150,812,104,130,(0.48,0.45),'1259',"Daniel's men pull down their own walls",'B12-09','1259'),
 C(13,'atas',1284,1264,432,114,130,(0.56,0.4),'Aug 1259','Möngke dies below Diaoyu','B13-04','11 Aug 1259'),
 C(14,'bawah',1342,1272,880,108,126,(0.25,0.6),'1259','Kublai besieges Ezhou','B14-01','1259'),
 C(15,'atas',1412,1394,348,102,136,(0.66,0.5),'Jan 1260','Aleppo fights, and is sacked','B15-06','Jan 1260'),
 C(23,'bawah',1472,1400,828,110,114,(0.52,0.6),'Jul 1260','Samogitians break the knights at Durbe','B23-06','13 Jul 1260'),
 C(16,'atas',1534,1514,456,122,124,(0.3,0.6),'3 Sep 1260','Ain Jalut: the Mongol line breaks','B16-11','3 Sep 1260'),
 C(22,'bawah',1600,1530,898,102,120,(0.66,0.5),'4 Sep 1260','Montaperti: a flag goes down','B22-05','4 Sep 1260'),
 C(18,'atas',1668,1654,390,102,130,(0.74,0.5),'Jun 1261','A refugee becomes caliph in Cairo','B18-02','13 Jun 1261'),
 C(17,'bawah',1714,1650,842,104,128,(0.52,0.55),'Jul 1261','A secret way into Constantinople','B17-09','Jul 1261'),
 C(19,'atas',1784,1768,464,102,112,(0.44,0.6),'1262',"Alghu keeps Ariq Böke's taxes",'B19-09','1262'),
 C(20,'bawah',1836,1768,894,92,122,(0.36,0.6),'Jan 1263','The ice of the Terek breaks','B20-11','Jan 1263'),
 C(24,'bawah',1898,1878,818,98,132,(0.4,0.6),'1264','Ariq Böke surrenders to Kublai','B24-01','1264'),
 C(25,'atas',1930,1884,352,92,122,(0.26,0.5),'1251–1264','The names stay on the tax lists','B25-12','1251–1264'),
]

FONTS = {'date': [os.environ.get('REL_FONT_DATE'), WS / 'map-collage/fonts/alegreya.ttf',
                  '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'],
         'cap': [os.environ.get('REL_FONT_CAP'), WS / 'map-collage/fonts/alegreya_i.ttf',
                 '/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf']}

def font(kind, size):
    for f in FONTS[kind]:
        if f and pathlib.Path(f).is_file():
            return ImageFont.truetype(str(f), size)
    sys.exit(f'Font {kind} tidak ditemukan; set REL_FONT_{kind.upper()}')

def rail_y(blok):
    return RAIL_Y0 + RAIL_GAP * ARC[blok]

def place(c):
    """Satu sel: still, tanggal, caption (selalu di bawah still)."""
    fc = font('cap', FS_CAP)
    lines = ref.wrap(c.caption, fc, c.w)
    tw = max([fc.getlength(l) for l in lines] + [font('date', FS_DATE).getlength(c.tanggal)])
    base = c.y + c.h + 19                 # garis dasar tanggal
    bottom = base + LEAD * len(lines) + 5
    return dict(c=c, lines=lines, tw=tw, base=base,
                img=(c.x, c.y, c.x + c.w, c.y + c.h),
                box=(c.x, c.y, c.x + max(c.w, tw), bottom))

def stem_box(p):
    c, ry = p['c'], rail_y(p['c'].blok)
    # garis menempel ke still bila lewat di kanan teks; selain itu mulai di bawah teks
    top = p['img'][3] if c.stem > c.x + p['tw'] + 5 else p['box'][3] + 2
    return ((c.stem, top, c.stem + 1, ry) if c.sisi == 'atas'
            else (c.stem, ry, c.stem + 1, c.y))

def year_box(y):
    w = font('date', FS_YEAR).getlength(str(y))
    return (TICKS[y] - w / 2, YEAR_Y, TICKS[y] + w / 2, YEAR_Y + FS_YEAR)

def check_layout(ps, judul):
    bad, ys = [], sorted(TICKS)
    if sorted(ARC) != sorted(b for a in ARCS for b in a[3]):
        bad.append('ada blok yang masuk dua arc')
    for _, label, _, _ in ARCS:
        if LABEL_X + font('date', FS_LABEL).getlength(label) > RAIL_X0 - 8:
            bad.append(f'label {label} menabrak rel')
    for i, p in enumerate(ps):
        c, b = p['c'], p['box']
        n = f'Blok {c.blok}'
        if c.blok not in ARC:
            bad.append(f'{n} tidak punya arc'); continue
        if b[0] < PAPER[0] or b[1] < PAPER[1] or b[2] > PAPER[2] or b[3] > PAPER[3]:
            bad.append(f'{n} keluar kertas {b}')
        if c.w / c.h > RASIO_MAX:
            bad.append(f'{n} still terlalu landscape ({c.w}x{c.h})')
        if c.sisi == 'atas' and b[1] < TOP_ATAS:
            bad.append(f'{n} masuk ruang kosong atas')
        if ref.hit(b, judul, 20):
            bad.append(f'{n} terlalu dekat judul')
        if c.sisi == 'atas' and b[3] > RAIL_Y0 - 16:
            bad.append(f'{n} terlalu dekat rel')
        if c.sisi == 'bawah' and b[1] < YEAR_Y + FS_YEAR + 8:
            bad.append(f'{n} terlalu dekat baris tahun')
        if p['tw'] > c.w:
            bad.append(f'{n} teks lebih lebar dari still')
        if not c.x + 8 <= c.stem <= c.x + c.w - 8:
            bad.append(f'{n} garis tidak kena stillnya')
        y = int(re.findall(r'\d{4}', c.tanggal)[-1])
        if not TICKS[y] <= c.stem < TICKS.get(y + 1, RAIL_X1):
            bad.append(f'{n} titik di luar ruas {y}')
        for q in ps[i + 1:]:
            if ref.hit(b, q['box'], 12):
                bad.append(f"{n} menabrak Blok {q['c'].blok}")
            if abs(c.stem - q['c'].stem) < 14:
                bad.append(f"garis {n} berimpit dengan Blok {q['c'].blok}")
        for q in ps:
            if q is not p and ref.hit(stem_box(p), q['box'], 7):
                bad.append(f"garis {n} menembus Blok {q['c'].blok}")
        if c.sisi == 'bawah':
            bad += [f'garis {n} menimpa tahun {y}' for y in ys
                    if ref.hit(stem_box(p), year_box(y), 3)]
    # "acak naik turun": tetangga satu sisi tidak boleh sejajar
    for sisi in ('atas', 'bawah'):
        row = sorted((p['c'] for p in ps if p['c'].sisi == sisi), key=lambda c: c.x)
        bad += [f'Blok {a.blok} dan {b.blok} sejajar' for a, b in zip(row, row[1:])
                if abs(a.y - b.y) < 16]
    return bad

def render_alpha(ps, stills):
    out = Image.new('RGBA', (W, H), (*INK[:3], 0))
    d = ImageDraw.Draw(out)
    fd, fc = font('date', FS_DATE), font('cap', FS_CAP)
    fy, fl = font('date', FS_YEAR), font('date', FS_LABEL)
    for i, (_, label, rgb, _) in enumerate(ARCS):
        y = RAIL_Y0 + RAIL_GAP * i
        d.rectangle([RAIL_X0, y - RAIL_W // 2, RAIL_X1, y - RAIL_W // 2 + RAIL_W - 1], fill=(*rgb, 225))
        d.text((LABEL_X, y), label, font=fl, fill=(*rgb, 255), anchor='lm')
    for y, x in TICKS.items():
        d.line([(x, RAIL_END + 4), (x, RAIL_END + 9)], fill=INK, width=1)
        d.text((x, YEAR_Y + 14), str(y), font=fy, fill=INK, anchor='ms')
    for p in ps:
        x, y0, _, y1 = stem_box(p)
        d.line([(x, y0), (x, y1)], fill=(*ARCS[ARC[p['c'].blok]][2], 235), width=1)
    k = 4                                    # titik dihaluskan lewat supersample
    for p in ps:
        c, rgb = p['c'], ARCS[ARC[p['c'].blok]][2]
        dot = Image.new('RGBA', (13 * k, 13 * k), (*rgb, 0))
        dd = ImageDraw.Draw(dot)
        dd.ellipse([2 * k, 2 * k, 11 * k, 11 * k], fill=(*rgb, 255))
        dd.ellipse([4.5 * k, 4.5 * k, 8.5 * k, 8.5 * k], fill=(*SCRIM, 255))
        out.alpha_composite(dot.resize((13, 13), Image.LANCZOS), (c.stem - 6, rail_y(c.blok) - 6))
        hits = sorted(pathlib.Path(stills).glob(f'*blok{c.blok:02d}.png'))
        if len(hits) != 1:
            sys.exit(f'Still Blok {c.blok}: ketemu {len(hits)} file di {stills}')
        with Image.open(hits[0]) as im:
            out.paste(ref.crop(im.convert('RGB'), c.w, c.h, c.fokus), p['img'][:2])
        x0, y0, x1, y1 = p['img']
        d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=INK, width=1)
        d.text((c.x, p['base']), c.tanggal, font=fd, fill=INK, anchor='ls')
        for i, line in enumerate(p['lines']):
            d.text((c.x, p['base'] + LEAD * (i + 1)), line, font=fc, fill=INK, anchor='ls')
    return out

def main():
    e = os.environ.get
    a = argparse.ArgumentParser(description='Rel Timeline per arc')
    a.add_argument('--stills', default=e('REL_STILLS', ref.SKILL / 'result/still-card'))
    a.add_argument('--alpha', default=e('REL_ALPHA', YF / '20261226-baghdad-rel-timeline-alpha-per-arc-rapat.png'))
    a.add_argument('--gabungan', default=e('REL_OUT', YF / '20261226-baghdad-rel-timeline-gabungan-per-arc-rapat.png'))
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
    judul = ref.title_layer(a.judul)
    bad = check_layout(ps, ref.ink_box(judul)) + ref.check_years(cards, a.naskah, a.naskah_lama)
    if bad:
        sys.exit('GAGAL:\n- ' + '\n- '.join(bad))
    alpha = render_alpha(ps, a.stills)
    gabungan = ref.composite(alpha, a.bg, a.wash, judul)
    alpha.save(a.alpha)
    gabungan.save(a.gabungan)
    for _, label, rgb, bloks in ARCS:
        print(f"{label:21} #{'%02X%02X%02X' % rgb}  blok {', '.join(str(b) for b in bloks if b not in skip)}")
    print(f'OK {len(ps)} kartu\n{a.alpha}\n{a.gabungan}')

if __name__ == '__main__':
    main()
