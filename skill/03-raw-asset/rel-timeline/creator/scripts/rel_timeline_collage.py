#!/usr/bin/env python3
"""Rel Timeline collage: rel per arc dengan still sebagai kolase bertumpuk.

Revisi Skipper 2026-12-26 08:41 ("Still collagenya seperti ini. Nanti panah
leader line dari rel ke image berada di tengah image gapapa. Deskripsi bisa
mengganti frame still"), lalu 08:48 ("bagian deskripsi stillnya ga usah pakai
border. Dan jumlah still tulis sesuai dengan blok+epilog+prolog") dan 08:49
("font dari deskripsi lebih kecil").

Revisi Skipper 2026-12-26 09:07 ("Buat negatif spacenya 5px dan juga aturan
kerapian itu lebarnya"), menggantikan acuan tinggi 150 px dan celah 3 px dari
08:57: celah antar still selalu CELAH, lebar semua still selalu LEBAR. Still
duduk di kisi kolom selebar LEBAR + CELAH; hanya tinggi yang bervariasi, lewat
rasio tegak/kotak per still.

Revisi Skipper 2026-12-26 09:15 ("geser secara keseluruhan posisi rel ini ke
atas sekitar 20%"): seluruh komposisi naik GESER px sebagai satu kesatuan.
20% dihitung dari posisi-y rel teratas v4 (662), bukan dari tinggi kanvas.
Deskripsi Blok 3 pindah ke kiri-bawah still-nya karena tempat lamanya di atas
still masuk ke judul.

Revisi Skipper 2026-12-26 09:21 ("Posisi font aja geser ke kiri memenuhi sisa
space di pojok kiri atas"): hanya layer judul yang bergeser, mendatar, sampai
huruf paling kiri tepat di JUDUL_X. Ukuran, tinggi (y) dan isi layer tetap.

Revisi Skipper 2026-12-26 09:23 ("1. Berhenti di bagian bawah image still.
Sekitar 10px dari border bawah. 2. End header nya berbentuk bulat. 3. Geser
font ke pojok kiri atas memenuhi space sisa dengan megatif space sekitar 15
px"), menggantikan garis sampai tengah still, panah segitiga, dan posisi judul
09:21: leader line berakhir di titik bulat yang pusatnya MASUK px di dalam tepi
still yang menghadap rel (atas rel: tepi bawah; bawah rel: tepi atas). Garis
still luar tetap melintasi still di dalamnya, lalu berhenti MASUK px di dalam
still tujuannya sendiri. Huruf judul mulai SELA_JUDUL px dari tepi kiri dan
atas area aman kertas.

Naik-turun berasal dari kolom satu dan dua tumpukan di atas/bawah rel serta
tinggi still yang berbeda, bukan dari lebar.
Deskripsi hanya teks langsung di parchment: tanpa bingkai, isian, atau takik.
Satu still per bagian naskah: prolog + tiap blok + epilog.

  python3 rel_timeline_collage.py [--data F | --plan F | --episode N]
      [--stills DIR] [--alpha OUT.png]
      [--gabungan OUT.png] [--bg F] [--wash F] [--judul F] [--naskah F.md]
      [--world-map F]  (default: panel world DEM Mercator UJI di atas)

Episode selain Baghdad wajib memberi --alpha --gabungan --judul --naskah
--world-map.
Env setara sama dengan rel_timeline_per_arc.py. Arc, tanggal, caption dan
fokus crop blok tetap satu sumber di rel_timeline_per_arc.py; file ini
memegang tata letak kolase dan bagian PROLOG.

Layer terkunci (background, wash, judul) hanya dibaca dan di-multiply.
Daftar bagian dan tahun dicocokkan ke naskah, tata letak dicek; bila gagal
tidak ada file ditulis dan exit code 1.

CATATAN DATA
- Label layar bahasa Inggris: PROLOGUE, PART n, EPILOGUE (keputusan
  pengguna 2026-12-31). Blok 25 berjudul "Epilog" = EPILOGUE, bukan PART 25.
- Tile PROLOG = world map, bukan still (Skipper 2026-12-27 14:19 WIB:
  "prolog better di prolog ga pakai still tapi pakai world map. Sehingga
  ketika zoom itu natural"): tile prolog memakai panel world DEM
  Mercator murni palet v4 UJI yang sama dengan P-02 (vonis Skipper
  2026-12-28 10:37 WIB: "Samakan P-R ke Mercator dulu sebelum push";
  panel UJI, belum vonis mata, bukan aset terkunci), utuh contain-fit
  di dalam tile 124 px v7 supaya urutan Rel Timeline -> world map ->
  zoom kontinu terasa natural. Sejak 2026-12-28 tile memakai panel
  DEM Mercator environment
  (base-map/20261228-...-base-map-world-mercator-uji.png, DEM
  Terrarium murni, atribusi Terrarium di environment MANIFEST/meta);
  Robinson palet-v4-world lama
  (base-map/20261227-...-base-map-palet-v4-world.png, LOCKED
  2026-12-27 15:03 §1L) superseded KHUSUS untuk tile prolog P-R —
  aset environment terkunci itu TIDAK dihapus dan tetap acuan di
  luar tile prolog. Still prolog P02 (dipasang 2026-12-27 pagi
  menggantikan placeholder Blok 5) tetap aset episode di
  result/still-card/*-prolog.png, hanya tidak lagi jadi tile prolog. Mode zoom-in Rel Timeline penuh TIDAK dibangun
  di sini (catatan 14:03 tetap catat saja).
- PLACEHOLDER Blok 22: still masih versi lama (Jerez/Mudejar), naskah Montaperti.
- Jarak antartahun TIDAK proporsional; kejadian yang hanya bertahun diurutkan
  demi tata letak, bukan klaim tanggal.
"""
import argparse, os, pathlib, re, sys
from PIL import Image, ImageChops, ImageDraw, ImageFilter
import rel_timeline_ref as ref
import rel_timeline_per_arc as arc
import episode_data
from rel_timeline_per_arc import (ARCS, INK, LABEL_X, PAPER, RAIL_GAP,
                                  RAIL_W, RAIL_X0, RAIL_X1, RASIO_MAX, SCRIM, YF, font)

W, H = ref.W, ref.H
P = 'P'    # kunci prolog; E (epilog = blok akhir naskah) diisi pakai()

# GESERAN VERTIKAL: satu-satunya angka yang menaikkan komposisi. Semua posisi-y
# di bawah ini = posisi v4 - GESER; judul, wash dan background tidak ikut.
GESER = round(.20 * arc.RAIL_Y0)          # 20% dari y rel teratas v4: 662 -> 132 px
SELA_JUDUL = 15                           # negative space huruf judul ke tepi area aman
JUDUL_X, JUDUL_Y = PAPER[0] + SELA_JUDUL, PAPER[1] + SELA_JUDUL  # huruf paling kiri, paling atas
JARAK_JUDUL = 20                          # jarak aman minimum ke piksel huruf judul
TINTA = 240                               # judul lebih gelap dari ini = huruf/ornamen
RAIL_Y0 = arc.RAIL_Y0 - GESER             # rel teratas
TOP_ATAS = arc.TOP_ATAS - GESER           # batas ruang kosong atas, ujung garis tahun
BAWAH = PAPER[3] - GESER                  # batas bawah komposisi
DASAR_ATAS, DASAR_BAWAH = 650 - GESER, 797 - GESER  # tepi tumpukan yang menghadap rel

FS_DATE, FS_CAP, FS_BAG = 14, 13, 11      # deskripsi: tanggal, caption, label bagian
LEAD, PAD = 14, 7
FS_YEAR, FS_LABEL = 17, 14



def konteks(ep):
    """Data episode -> (kartu per blok, indeks arc per blok)."""
    data = {c['blok']: arc.kartu(c) for c in ep['cards']}
    data[P] = arc.kartu(ep['kartu_prolog'])
    idx = {b: i for i, a in enumerate(ep['arcs']) for b in a[3]}
    idx[P] = idx[ep['epilog_blok']]  # prolog dan epilog satu rel
    return data, idx


# ACUAN KERAPIAN: dua angka ini berlaku untuk semua still, tidak ada pengecualian.
LEBAR = 124                               # lebar seragam; jangan diatur per still
CELAH = 5                                 # negative space antar still, tepat 5 px
MASUK = 10                                # pusat titik ujung leader line ke border still
R_UJUNG, R_TEPI = 4.5, 5.5                # radius titik ujung: warna arc, lalu tepi terang
# 13 kolom: 13 x 124 + 12 x 5 = 1672 px, pas di rel 1678 px.
KOLOM = [RAIL_X0 + i * (LEBAR + CELAH) for i in range(13)]

# kode: (sisi, kolom, rasio lebar:tinggi, x garis, letak deskripsi[, still di dalamnya]).
# Letak: 'luar' = menjauhi rel; 'kiri'|'kanan' = di kolom kosong sebelahnya, rata
# atas still; 'kiri-bawah' = di kiri, rata bawah still.
# Still di dalamnya = still yang ditumpangi, sekolom dan lebih dekat ke rel.
# Isinya per episode: ../support/data-episode/episode-*.json.
def pakai(ep):
    """Ikat modul (dan rel_timeline_per_arc) ke data episode `ep`."""
    global ARCS, E, DATA, ARC, TATA, TICKS, FASE, RAIL_END, YEAR_Y
    arc.pakai(ep)
    ARCS, E = arc.ARCS, ep['epilog_blok']
    DATA, ARC = konteks(ep)
    TATA = ep['tata']
    TICKS = ep['tahun_x_collage']
    FASE = tuple(ep['tahun_pemisah_fase'])  # tahun bergaris pemisah vertikal
    RAIL_END = arc.RAIL_END - GESER         # rel terbawah
    YEAR_Y = arc.YEAR_Y - GESER

pakai(arc.EPISODE)

def nama(k):
    return {P: 'PROLOGUE', E: 'EPILOGUE'}.get(k, f'PART {k}')

def rail_y(k, ep=None):
    idx = ARC if ep is None else konteks(ep)[1]
    return RAIL_Y0 + RAIL_GAP * idx[k]

def susun(ep=None):
    """Kotak still dan deskripsi tiap bagian (ep = data episode lain)."""
    data = DATA if ep is None else konteks(ep)[0]
    ubin = {}
    for k, (sisi, kol, (rl, rt), stem, letak, *dalam) in \
            (TATA if ep is None else ep['tata']).items():
        atas, x, w, h = sisi == 'atas', KOLOM[kol], LEBAR, round(LEBAR * rt / rl)
        if dalam:                         # tumpukan: CELAH dari still di dalamnya
            _, sy0, _, sy1 = ubin[dalam[0]]['still']
            y = sy0 - CELAH if atas else sy1 + CELAH
        else:
            y = DASAR_ATAS if atas else DASAR_BAWAH
        y0 = y - h if atas else y
        lines = ref.wrap(data[k].caption, font('cap', FS_CAP), w - 2 * PAD)
        th = FS_BAG + 3 + FS_DATE + LEAD * len(lines) + 2 * PAD
        if letak == 'luar':
            tx, ty = x, y0 - th if atas else y0 + h
        else:
            tx = x + w if letak == 'kanan' else x - w
            ty = y0 + h - th if letak == 'kiri-bawah' else y0
        ubin[k] = dict(k=k, sisi=sisi, stem=stem, lines=lines, still=(x, y0, x + w, y0 + h),
                       desk=(tx, ty, tx + w, ty + th), dalam=dalam[0] if dalam else None,
                       kanan=letak.startswith('kiri'))
    return ubin

def ujung(u):
    """y pusat titik ujung: MASUK px dari garis border still yang menghadap rel."""
    _, y0, _, y1 = u['still']
    return y1 - 1 - MASUK if u['sisi'] == 'atas' else y0 + MASUK

def stem_box(u):
    ry, y = rail_y(u['k']), ujung(u)
    return (u['stem'] - 1, min(ry, y), u['stem'] + 1, max(ry, y))

def year_box(y):
    w = font('date', FS_YEAR).getlength(str(y))
    return (TICKS[y] - w / 2, YEAR_Y, TICKS[y] + w / 2, YEAR_Y + FS_YEAR)

def cek_naskah(path):
    """Bagian (prolog, blok, epilog) dan tahun harus sama dengan naskah."""
    teks = pathlib.Path(path).read_text(encoding='utf-8')
    judul = {int(n): t for n, t in re.findall(r'^### Blok (\d+) — (.*)$', teks, re.M)}
    bagian = set(judul) | ({P} if re.search(r'^## PROLOG\b', teks, re.M) else set())
    bad = []
    if bagian != set(TATA):
        bad.append(f'bagian naskah dan kolase beda: {sorted(map(str, bagian ^ set(TATA)))}')
    if [n for n, t in judul.items() if t.startswith('Epilog')] != [E]:
        bad.append(f'Blok {E} bukan satu-satunya epilog di naskah')
    tahun = dict(re.findall(r'\*\*([BP]\d+(?:-\w+)?)\*\*\s*\[TAHUN: ([^\]]+)\]', teks))
    for k in TATA:
        c = DATA[k]
        if tahun.get(c.src) != c.tahun_src:
            bad.append(f'{nama(k)}: {c.src} = {tahun.get(c.src)!r}, bukan {c.tahun_src!r}')
    return bad

def cek_rapi(us):
    """Lebar seragam, dan tiap pasangan still bertetangga berjarak tepat CELAH.

    Mengembalikan (pelanggaran, pasangan bersebelahan, pasangan bertumpuk)."""
    bad = [] if CELAH == 5 else [f'CELAH {CELAH}, bukan 5 px']
    sebelah = tumpuk = 0
    for i, u in enumerate(us):
        a = u['still']
        if a[2] - a[0] != LEBAR:
            bad.append(f"lebar {nama(u['k'])} {a[2] - a[0]}, bukan {LEBAR}")
        if a[0] not in KOLOM:
            bad.append(f"{nama(u['k'])} di luar kisi kolom (x {a[0]})")
        for v in us[i + 1:]:
            b = v['still']
            dx, dy = max(a[0] - b[2], b[0] - a[2]), max(a[1] - b[3], b[1] - a[3])
            susun2 = u['k'] == v['dalam'] or v['k'] == u['dalam']
            # sebelah = sisi sama, rentang tinggi beririsan, tanpa kolom kosong di antaranya
            samping = u['sisi'] == v['sisi'] and dy < 0 and dx < LEBAR
            if not (susun2 or samping or max(dx, dy) < 20):
                continue
            jarak = dy if susun2 else dx if samping else max(dx, dy)
            if jarak != CELAH or (susun2 and a[0] != b[0]):
                bad.append(f"celah {nama(u['k'])} dan {nama(v['k'])} {jarak} px, bukan {CELAH}")
            elif susun2:
                tumpuk += 1
            else:
                sebelah += 1
    for sisi in ('atas', 'bawah'):        # naik-turun = tumpukan + tinggi bervariasi
        s = [u for u in us if u['sisi'] == sisi]
        if not any(u['dalam'] for u in s):
            bad.append(f'sisi {sisi} rata, tidak ada tumpukan')
        if len({u['still'][3] - u['still'][1] for u in s}) < 3:
            bad.append(f'tinggi still sisi {sisi} kurang bervariasi')
    return bad, sebelah, tumpuk

def kotak_huruf(judul):
    return judul.convert('L').point(lambda v: 255 if v < TINTA else 0).getbbox()

def geser_judul(judul):
    """Layer judul digeser utuh sampai hurufnya mulai di (JUDUL_X, JUDUL_Y); tanpa skala."""
    x0, y0, _, _ = kotak_huruf(judul)
    dx, dy = JUDUL_X - x0, JUDUL_Y - y0
    out = Image.new('RGB', judul.size, 'white')
    out.paste(judul, (dx, dy))
    return out, dx, dy

def cek_ujung(ubin, garis):
    """Titik ujung diukur dari piksel layer leader line (tanpa still di bawahnya).

    Di dalam still tujuan, garis harus berhenti di titik yang pusatnya MASUK px
    dari border; titik itu harus simetris atas-bawah dan terlebar di pusatnya (bulat)."""
    isi = garis.getchannel('A').point(lambda v: 255 if v >= 128 else 0)
    bad, r = [], int(R_TEPI)
    for u in ubin.values():
        n, x, (_, y0, _, y1) = nama(u['k']), u['stem'], u['still']
        atas = u['sisi'] == 'atas'
        tepi = y1 - 1 if atas else y0
        b = isi.crop((x - 7, y0, x + 8, y1)).getbbox()
        if not b:
            bad.append(f'garis {n} tidak sampai ke still')
            continue
        jauh = tepi - (y0 + b[1]) if atas else y0 + b[3] - 1 - tepi
        if abs(jauh - (MASUK + r)) > 1:
            bad.append(f'ujung garis {n} {jauh} px dari border, bukan {MASUK + r}')
        baris = [isi.crop((x - 7, ujung(u) + j, x + 8, ujung(u) + j + 1)).getbbox() for j in (-4, 0, 4)]
        a, t, c = [q[2] - q[0] if q else 0 for q in baris]
        if abs(t - (2 * r + 1)) > 1 or abs(a - c) > 2 or not 4 < min(a, c) <= max(a, c) < t:
            bad.append(f'titik ujung {n} tidak bulat (lebar baris {a}/{t}/{c} px)')
    return bad

def jarak_judul(alpha, judul, maks=200):
    """Celah kosong (px) antara piksel huruf judul dan piksel alpha terdekat; -1 = menimpa."""
    x0, y0, x1, y1 = ref.ink_box(judul)
    area = (x0 - maks, y0 - maks, x1 + maks, y1 + maks)
    huruf = judul.convert('L').point(lambda v: 0 if v < TINTA else 255)
    huruf = ImageChops.invert(huruf).crop(area)
    isi = alpha.getchannel('A').crop(area).point(lambda v: 255 if v else 0)
    for n in range(maks):
        if ImageChops.multiply(huruf, isi).getbbox():
            return n - 1
        huruf = huruf.filter(ImageFilter.MaxFilter(3))
    return maks

def check_layout(ubin):
    us = list(ubin.values())
    bad = cek_rapi(us)[0]
    kotak = [(u['k'], j, u[j]) for u in us for j in ('still', 'desk')]
    for i, (k, j, b) in enumerate(kotak):
        n = f'{j} {nama(k)}'
        if b[0] < RAIL_X0 or b[2] > RAIL_X1 or b[3] > BAWAH:
            bad.append(f'{n} keluar bidang {b}')
        if b[1] < TOP_ATAS:
            bad.append(f'{n} masuk ruang kosong atas ({b[1]})')
        bad += [f'{n} menimpa {j2} {nama(k2)}' for k2, j2, b2 in kotak[i + 1:] if ref.hit(b, b2)]
        bad += [f'garis tahun {y} memotong {n}' for y in FASE if b[0] < TICKS[y] < b[2]]
    for u in us:
        k, n, (x0, y0, x1, y1) = u['k'], nama(u['k']), u['still']
        if (x1 - x0) / (y1 - y0) > RASIO_MAX:
            bad.append(f'{n} landscape')
        t = u['desk']
        lebar = max(font('date', FS_DATE).getlength(DATA[k].tanggal),
                    *(font('cap', FS_CAP).getlength(l) for l in u['lines']))
        if lebar > t[2] - t[0] - 2 * PAD:
            bad.append(f'teks {n} terlalu lebar ({lebar:.0f})')
        if not x0 + (x1 - x0) / 3 <= u['stem'] <= x1 - (x1 - x0) / 3:
            bad.append(f'garis {n} tidak di sepertiga tengah lebar still')
        th = [int(y) for y in re.findall(r'\d{4}', DATA[k].tanggal)]
        th = th[0] if k == P else th[-1]  # prolog di awal rentang, epilog di akhir
        if not TICKS[th] <= u['stem'] < TICKS.get(th + 1, RAIL_X1):
            bad.append(f'titik {n} di luar ruas {th}')
        for v in us:
            if ref.hit(stem_box(u), v['desk']):
                bad.append(f"garis {n} menembus teks {nama(v['k'])}")
            if v is not u and v['k'] != u['dalam'] and ref.hit(stem_box(u), v['still']):
                bad.append(f"garis {n} melewati still {nama(v['k'])}")
            if us.index(v) > us.index(u) and abs(v['stem'] - u['stem']) < 14:
                bad.append(f"garis {n} berimpit dengan {nama(v['k'])}")
        if u['sisi'] == 'bawah':
            bad += [f'garis {n} menimpa tahun {y}' for y in TICKS
                    if ref.hit(stem_box(u), year_box(y), 2)]
    return bad

def gambar_halus(out, box, fn, k=4):
    """Gambar bentuk kecil lewat supersample; fn(draw, skala) di koordinat lokal."""
    x0, y0, x1, y1 = box
    im = Image.new('RGBA', ((x1 - x0) * k, (y1 - y0) * k), (0, 0, 0, 0))
    fn(ImageDraw.Draw(im), k)
    # premultiplied supaya tepi tidak menggelap
    im = im.convert('RGBa').resize((x1 - x0, y1 - y0), Image.LANCZOS).convert('RGBA')
    out.alpha_composite(im, (x0, y0))

def bulat(out, x, y, rgb):
    """Titik bulat penuh di ujung leader line; tepi terang supaya terbaca di still gelap."""
    def fn(d, k):
        for r, warna in ((R_TEPI, SCRIM), (R_UJUNG, rgb)):
            d.ellipse([(8.5 - r) * k, (8.5 - r) * k, (8.5 + r) * k - 1, (8.5 + r) * k - 1],
                      fill=(*warna, 255))
    gambar_halus(out, (x - 8, y - 8, x + 9, y + 9), fn)

# Tile prolog = panel world DEM Mercator murni palet v4 UJI yang sama
# dengan P-02 (Skipper 2026-12-28 10:37 "Samakan P-R ke Mercator dulu
# sebelum push"; UJI, belum vonis mata). Robinson palet-v4-world lama
# (20261227-...-palet-v4-world.png, LOCKED environment §1L) superseded
# khusus tile prolog P-R; aset environment terkunci itu tidak dihapus.
WORLD_MAP = (pathlib.Path(__file__).resolve().parents[3] / 'environment'
             / 'result/base-map'
             / '20261228-baghdad-environment-base-map-world-mercator-uji.png')

def tile_world_map(path, w, h):
    """World map utuh contain-fit di tile prolog v7 (124 px, tegak):
    peta tidak di-crop/distorsi, sisa tile parchment dari tepi peta."""
    with Image.open(path) as im:
        im = im.convert('RGB')
        skala = min(w / im.width, h / im.height)
        kecil = im.resize((round(im.width * skala),
                           round(im.height * skala)), Image.LANCZOS)
        # latar tile = peta yang sama cover-crop + blur (tone peta
        # sendiri, bukan warna karangan/putih); peta utuh di tengah.
        latar = ref.crop(im, w, h, (.5, .5)).filter(
            ImageFilter.GaussianBlur(6))
    latar.paste(kecil, ((w - kecil.width) // 2, (h - kecil.height) // 2))
    return latar

def render_alpha(ubin, stills, world_map=WORLD_MAP):
    """(alpha jadi, layer leader line saja); yang kedua untuk cek_ujung."""
    out = Image.new('RGBA', (W, H), (*INK[:3], 0))
    d = ImageDraw.Draw(out)
    fd, fc, fb = font('date', FS_DATE), font('cap', FS_CAP), font('date', FS_BAG)
    fy, fl = font('date', FS_YEAR), font('date', FS_LABEL)
    for y in FASE:                            # pemisah fase; tidak masuk ke celah still
        x = TICKS[y]
        dekat = [u for u in ubin.values() if u['still'][0] - CELAH <= x < u['still'][2] + CELAH]
        a = min([u['still'][1] - 4 for u in dekat if u['sisi'] == 'atas'], default=YEAR_Y - 3)
        b = max([u['still'][3] + 3 for u in dekat if u['sisi'] == 'bawah'], default=DASAR_BAWAH)
        for p, q in ((TOP_ATAS, a), (b, BAWAH - 6)):
            if q - p >= 12:                   # sisa lebih pendek hanya jadi puntung
                d.line([(x, p), (x, q)], fill=(*INK[:3], 120), width=1)
    for i, (_, label, rgb, _) in enumerate(ARCS):
        y = RAIL_Y0 + RAIL_GAP * i
        d.rectangle([RAIL_X0, y - RAIL_W // 2, RAIL_X1, y - RAIL_W // 2 + RAIL_W - 1], fill=(*rgb, 225))
        d.text((LABEL_X, y), label, font=fl, fill=(*rgb, 255), anchor='lm')
    for y, x in TICKS.items():
        d.line([(x, RAIL_END + 4), (x, RAIL_END + 9)], fill=INK, width=1)
        d.text((x, YEAR_Y + 14), str(y), font=fy, fill=INK, anchor='ms')
    for k, u in ubin.items():
        c, rgb, (x0, y0, x1, y1) = DATA[k], ARCS[ARC[k]][2], u['still']
        if k == P:
            # tile prolog = panel world DEM Mercator murni palet v4
            # UJI sama dengan P-02 (Skipper 2026-12-27 14:19 +
            # 2026-12-28 10:37 samakan P-R ke Mercator), bukan still P02.
            if not pathlib.Path(world_map).is_file():
                sys.exit(f'Tile PROLOG world map tidak ada: {world_map}')
            out.paste(tile_world_map(world_map, x1 - x0, y1 - y0), (x0, y0))
        else:
            hits = sorted(pathlib.Path(stills).glob(arc.pola_still(k)))
            if len(hits) != 1:
                sys.exit(f'Still {nama(k)}: ketemu {len(hits)} file di {stills}')
            with Image.open(hits[0]) as im:
                out.paste(ref.crop(im.convert('RGB'), x1 - x0, y1 - y0, c.fokus), (x0, y0))
        d.rectangle([x0, y0, x1 - 1, y1 - 1], outline=INK, width=1)
        # deskripsi: teks saja, rata ke sisi yang menempel stillnya
        x0, y0, x1, _ = u['desk']
        x, a = (x1 - PAD, 'rs') if u['kanan'] else (x0 + PAD, 'ls')
        y = y0 + PAD + FS_BAG - 2
        d.text((x, y), nama(k), font=fb, fill=INK, anchor=a)
        y += 3 + FS_DATE
        d.text((x, y), c.tanggal, font=fd, fill=(*rgb, 255), anchor=a)
        for i, line in enumerate(u['lines']):
            d.text((x, y + LEAD * (i + 1)), line, font=fc, fill=INK, anchor=a)
    lapis = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(lapis)                 # tepi terang hanya di atas still
    for u in ubin.values():
        y = ujung(u)
        a, b = (y, DASAR_ATAS - 1) if u['sisi'] == 'atas' else (DASAR_BAWAH, y)
        g.rectangle([u['stem'] - 1, a, u['stem'] + 1, b], fill=(*SCRIM, 150))
    d = g
    for k, u in ubin.items():
        x, y0, _, y1 = stem_box(u)
        d.line([(x + 1, y0), (x + 1, y1)], fill=(*ARCS[ARC[k]][2], 255), width=1)
    for k, u in ubin.items():
        rgb, x, y = ARCS[ARC[k]][2], u['stem'], rail_y(k)
        def titik(g, k, rgb=rgb):
            g.ellipse([2 * k, 2 * k, 11 * k, 11 * k], fill=(*rgb, 255))
            g.ellipse([4.5 * k, 4.5 * k, 8.5 * k, 8.5 * k], fill=(*SCRIM, 255))
        gambar_halus(lapis, (x - 6, y - 6, x + 7, y + 7), titik)
        bulat(lapis, x, ujung(u), rgb)
    out.alpha_composite(lapis)
    return out, lapis

def main():
    e = os.environ.get
    a = argparse.ArgumentParser(description='Rel Timeline collage')
    a.add_argument('--stills', default=e('REL_STILLS', ref.SKILL / 'result/still-card'))
    a.add_argument('--alpha', default=e('REL_ALPHA'))
    a.add_argument('--gabungan', default=e('REL_OUT'))
    a.add_argument('--bg', default=e('REL_BG', YF / '20261226-umum-textures-frames-rel-background-parchment-polos.webp'))
    a.add_argument('--wash', default=e('REL_WASH', YF / '20261226-umum-textures-frames-wash-rel-thumbnail-map-kuas-kabur-v2.webp'))
    a.add_argument('--judul', default=e('REL_FONT'))
    a.add_argument('--world-map', default=e('REL_WORLD_MAP'))
    a.add_argument('--naskah', default=e('REL_NASKAH'))
    episode_data.argumen(a)
    a = a.parse_args()
    try:
        ep = episode_data.pilih(a.data, a.plan, a.episode)
        episode_data.isi_bawaan(a, ep, {
            'alpha': YF / '20261226-baghdad-rel-timeline-alpha-collage-v7.png',
            'gabungan': YF / '20261226-baghdad-rel-timeline-gabungan-collage-v7.png',
            'judul': YF / '20261226-umum-typography-title-font-rel-thumbnail-terkunci.webp',
            'naskah': YF / 'naskah-kandidat-v2.9-baghdad-20261225.md',
            'world_map': WORLD_MAP})
    except (ValueError, OSError) as x:
        sys.exit(f'GAGAL: {x}')
    pakai(ep)
    ubin = susun()
    asal = ref.title_layer(a.judul)
    judul, dx, dy = geser_judul(asal)
    bad = cek_naskah(a.naskah) + check_layout(ubin)
    h0, h1 = kotak_huruf(asal), kotak_huruf(judul)
    if h1 != (h0[0] + dx, h0[1] + dy, h0[2] + dx, h0[3] + dy) or h1[:2] != (JUDUL_X, JUDUL_Y):
        bad.append(f'huruf judul terpotong atau tidak di ({JUDUL_X}, {JUDUL_Y}): {h0} menjadi {h1}')
    if bad:
        sys.exit('GAGAL:\n- ' + '\n- '.join(bad))
    alpha, garis = render_alpha(ubin, a.stills, a.world_map)
    bad = cek_ujung(ubin, garis)
    if bad:
        sys.exit('GAGAL:\n- ' + '\n- '.join(bad))
    jarak = jarak_judul(alpha, judul)
    if jarak < JARAK_JUDUL:
        sys.exit(f'GAGAL:\n- kolase {jarak} px dari huruf judul, minimum {JARAK_JUDUL} px')
    gabungan = ref.composite(alpha, a.bg, a.wash, judul)
    alpha.save(a.alpha)
    gabungan.save(a.gabungan)
    us = list(ubin.values())
    tinggi = [u['still'][3] - u['still'][1] for u in us]
    _, sebelah, tumpuk = cek_rapi(us)
    print(f'OK 1 prolog (tile world map, bukan still) + {len(us) - 2} blok + 1 epilog = {len(us)} entri; lebar {LEBAR} px, '
          f'tinggi {min(tinggi)}-{max(tinggi)} px, celah {CELAH} px di {sebelah + tumpuk} pasangan '
          f'({sebelah} bersebelahan, {tumpuk} bertumpuk)\n'
          f'geser naik {GESER} px = {GESER / arc.RAIL_Y0:.1%} dari y rel teratas v4, '
          f'{GESER / H:.1%} tinggi kanvas; rel y {arc.RAIL_Y0}-{arc.RAIL_END} menjadi '
          f'{RAIL_Y0}-{RAIL_END}; jarak ke huruf judul {jarak} px\n'
          f'leader line berhenti di titik bulat, pusat {MASUK} px dari border still\n'
          f'judul geser ({dx}, {dy}) px dari posisi asal, ukuran tetap; kotak huruf {h0} menjadi {h1}, '
          f'{SELA_JUDUL} px dari tepi kiri dan atas area aman\n{a.alpha}\n{a.gabungan}')

if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
