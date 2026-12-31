#!/usr/bin/env python3
"""Rel Timeline gaya referensi (Behance "Urban Lab. Millenium Mills").

Satu sumbu tipis berpanah, tahun di sepanjang sumbu, still beragam rasio di
atas/bawah sumbu, garis vertikal tipis ke titik tahun, caption kecil, bar
periode. Hanya Pillow. Versi lama rel_timeline_alpha.py tidak disentuh.

  python3 rel_timeline_ref.py [--data F | --plan F | --episode N]
      [--stills DIR] [--alpha OUT.png]
      [--gabungan OUT.png] [--bg F] [--wash F] [--judul F]
      [--naskah F.md] [--naskah-lama F.md] [--tanpa 7,9]

Env setara: REL_STILLS REL_ALPHA REL_OUT REL_BG REL_WASH REL_FONT REL_NASKAH
REL_NASKAH_LAMA; font caption: REL_CAPTION_FONT.
Tahun, periode, dan kartu tinggal di kunci "referensi" data episode
(../support/data-episode/episode-*.json). Episode selain Baghdad wajib
memberi --alpha --gabungan --judul --naskah.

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
import episode_data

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

# sisi : 'atas'/'bawah'; stem: x titik di sumbu; x,w,h: still;
# y    : tepi sel terdekat ke sumbu (atas = bawah tanggal, bawah = atas tanggal)
# fokus: pusat crop 0..1; src : baris naskah; tahun_src: penanda [TAHUN: ...]
C = namedtuple('C', 'blok sisi stem x w h y fokus tanggal caption src tahun_src')

def pakai(ep):
    """Ikat modul ke bagian "referensi" data episode `ep` (tahun_x, periode,
    cards). Episode tanpa bagian itu: kosong, dan main() menolak."""
    global EPISODE, TICKS, PERIODS, CARDS
    EPISODE = ep
    r = ep.get('referensi') or {}
    TICKS = {int(k): v for k, v in r.get('tahun_x', {}).items()}
    PERIODS = [tuple(p) for p in r.get('periode', [])]
    CARDS = [C(**{**c, 'fokus': tuple(c['fokus'])}) for c in r.get('cards', [])]

pakai(episode_data.aktif())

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
        awal = ('' if episode_data.bawaan(EPISODE)
                else f"*{EPISODE['still_card_mengandung']}")
        hits = sorted(pathlib.Path(stills).glob(f'{awal}*blok{c.blok:02d}.png'))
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
        if not ep.get('referensi'):
            raise ValueError('episode %s: data episode tanpa kunci "referensi" '
                             '(tahun_x, periode, cards)' % ep['episode_id'])
        if not episode_data.bawaan(ep):
            # naskah lama hanya ada pada riwayat Baghdad (Blok 7 dan 9)
            a.naskah_lama = a.naskah_lama or a.naskah
        episode_data.isi_bawaan(a, ep, {
            'alpha': YF / '20261226-baghdad-rel-timeline-alpha-referensi.png',
            'gabungan': YF / '20261226-baghdad-rel-timeline-gabungan-referensi.png',
            'judul': YF / '20261226-umum-typography-title-font-rel-thumbnail-terkunci.webp',
            'naskah': YF / 'naskah-kandidat-v2.9-baghdad-20261225.md',
            'naskah_lama': YF / 'naskah-kandidat-v2.2-baghdad-20261224.md'})
    except (ValueError, OSError) as x:
        sys.exit(f'GAGAL: {x}')
    pakai(ep)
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
