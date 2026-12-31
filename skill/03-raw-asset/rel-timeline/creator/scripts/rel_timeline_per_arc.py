#!/usr/bin/env python3
"""Rel Timeline per arc: satu rel tipis berwarna untuk tiap arc cerita.

Revisi Skipper 2026-12-26 08:22 ("Harusnya per arc relnya sendiri") dan 08:23
("proporsi rel jangan terlalu dominan ... acak naik turun ... Lebih baik turun
lagi gapapa"). Rel tipis di bawah tengah frame, label arc kecil di kiri, still
kecil di ketinggian acak, garis dan titik memakai warna arc-nya.

Revisi Skipper 2026-12-26 08:34: dirapatkan sedikit, still tegak/persegi
(RASIO_MAX), proporsi ikut rel Baghdad lama: kartu dekat rel di kedua sisi,
sepertiga atas dibiarkan kosong (TOP_ATAS).

  python3 rel_timeline_per_arc.py [--data F | --plan F | --episode N]
      [--stills DIR] [--alpha OUT.png]
      [--gabungan OUT.png] [--bg F] [--wash F] [--judul F]
      [--naskah F.md] [--naskah-lama F.md] [--tanpa 7,9]

Env setara: REL_STILLS REL_ALPHA REL_OUT REL_BG REL_WASH REL_FONT REL_NASKAH
REL_NASKAH_LAMA; font: REL_FONT_DATE (tegak), REL_FONT_CAP (miring).
Episode selain Baghdad wajib memberi --alpha --gabungan --judul --naskah.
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
import episode_data

W, H, INK, PAPER, WS, YF = ref.W, ref.H, ref.INK, ref.PAPER, ref.WS, ref.YF

# Isi episode (arc, kartu, tahun) tinggal di ../support/data-episode/episode-*.json
# (episode_data.py); modul ini hanya model tata letak.
EPISODE = episode_data.aktif()
# Nilai per episode di bawah ini diisi pakai(); saat impor memakai bawaan.
RAIL_Y0, RAIL_GAP, RAIL_W = 662, 17, 2
RAIL_X0, RAIL_X1, LABEL_X = 284, 1962, 84
FS_DATE, FS_CAP, FS_YEAR, FS_LABEL, LEAD = 18, 16, 17, 14, 17
SCRIM = (247, 229, 190)
TOP_ATAS = 330           # di atas garis ini hanya judul dan parchment kosong
RASIO_MAX = 1.0          # still tegak atau persegi (lebar/tinggi), bukan landscape

# sisi: 'atas'/'bawah' rel; stem: x titik di rel; x,y: pojok kiri atas still;
# w,h: still; fokus: pusat crop 0..1; src: baris naskah; tahun_src: penandanya
C = namedtuple('C', 'blok sisi stem x y w h fokus tanggal caption src tahun_src')


def kartu(d):
    """Dict kartu data episode -> C."""
    return C(**{**d, 'fokus': tuple(d['fokus'])})

def pakai(ep):
    """Ikat modul ke data episode `ep`."""
    global EPISODE, ARCS, ARC, TICKS, CARDS, RAIL_END, YEAR_Y
    EPISODE = ep
    ARCS = ep['arcs']   # (kunci, label, warna, blok) dari atas ke bawah
    ARC = {b: i for i, a in enumerate(ARCS) for b in a[3]}
    TICKS = ep['tahun_x_per_arc']
    CARDS = [kartu(d) for d in ep['cards']]
    RAIL_END = RAIL_Y0 + RAIL_GAP * (len(ARCS) - 1)
    YEAR_Y = RAIL_END + 12                # tepi atas baris tahun

pakai(EPISODE)

def pola_still(blok):
    """Glob still card; episode lain wajib memuat penanda episodenya."""
    awal = '' if episode_data.bawaan(EPISODE) else f"*{EPISODE['still_card_mengandung']}"
    return f'{awal}*blok{blok:02d}.png'

# Font repo (Alegreya) lebih dulu: gate 04 menghitung tata lewat
# susun(), jadi tidak boleh bergantung font sistem/luar repo.
FONT_REPO = (pathlib.Path(__file__).resolve().parents[3]
             / 'typography/result/font/alegreya')
FONTS = {'date': [os.environ.get('REL_FONT_DATE'), FONT_REPO / 'Alegreya.ttf'],
         'cap': [os.environ.get('REL_FONT_CAP'),
                 FONT_REPO / 'Alegreya-Italic-VF.ttf']}

def font(kind, size):
    for f in FONTS[kind]:
        # pointer LFS (< 1 KB) bukan font
        if f and pathlib.Path(f).is_file() and pathlib.Path(f).stat().st_size > 1024:
            return ImageFont.truetype(str(f), size)
    sys.exit(f'Font {kind} tidak ditemukan (git lfs pull typography/result/font/alegreya) '
             f'atau set REL_FONT_{kind.upper()}')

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
        hits = sorted(pathlib.Path(stills).glob(pola_still(c.blok)))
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
    a.add_argument('--alpha', default=e('REL_ALPHA'))
    a.add_argument('--gabungan', default=e('REL_OUT'))
    a.add_argument('--bg', default=e('REL_BG', YF / '20261226-umum-textures-frames-rel-background-parchment-polos.webp'))
    a.add_argument('--wash', default=e('REL_WASH', YF / '20261226-umum-textures-frames-wash-rel-thumbnail-map-kuas-kabur-v2.webp'))
    a.add_argument('--judul', default=e('REL_FONT'))
    a.add_argument('--naskah', default=e('REL_NASKAH'))
    a.add_argument('--naskah-lama', default=e('REL_NASKAH_LAMA'))
    a.add_argument('--tanpa', default='', help='nomor blok yang tidak ditampilkan, mis. 7,9')
    episode_data.argumen(a)
    a = a.parse_args()
    try:
        ep = episode_data.pilih(a.data, a.plan, a.episode)
        if not episode_data.bawaan(ep):
            # naskah lama hanya ada pada riwayat Baghdad (Blok 7 dan 9)
            a.naskah_lama = a.naskah_lama or a.naskah
        episode_data.isi_bawaan(a, ep, {
            'alpha': YF / '20261226-baghdad-rel-timeline-alpha-per-arc-rapat.png',
            'gabungan': YF / '20261226-baghdad-rel-timeline-gabungan-per-arc-rapat.png',
            'judul': YF / '20261226-umum-typography-title-font-rel-thumbnail-terkunci.webp',
            'naskah': YF / 'naskah-kandidat-v2.9-baghdad-20261225.md',
            'naskah_lama': YF / 'naskah-kandidat-v2.2-baghdad-20261224.md'})
    except (ValueError, OSError) as x:
        sys.exit(f'GAGAL: {x}')
    pakai(ep)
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
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
