#!/usr/bin/env python3
"""animasi_efek — sisa katalog animasi CODE peta (skill animasi-code-peta).

Perintah Skipper 2026-12-24 23:14 WIB: "Kenapa ga sekalian?" sesudah
modul mask wilayah (animasi_wilayah.py) terpasang. Modul ini memasang
sisanya dari katalog efek 2026-12-24:

- wilayah    border_morph (poligon snapshot A -> B, resample dulu)
- rute       rute_draw_on, panah_lengkung (Bezier), jejak_memudar
- kamera     bingkai_drift (base drift pelan), momentum_handoff
             (arah keluar scene = arah masuk scene berikut),
             potong_bingkai untuk menerapkan bingkai [cx, cy, skala]
             yang sama dengan kamera_world.py
- label/pin  pin_spring (jatuh + overshoot), label_stagger,
             leader_line_tumbuh (+ fase_leader); api_berdenyut DITOLAK (api dihapus 2026-12-27)
- data sheet wadah kosong terisi, highlight satu frasa, counter
             berjalan, waterfall entry (keadaan murni + gambar)

Prinsip sama dengan animasi_wilayah: efek digerakkan data (poligon,
rute, bingkai kamera, baris data) dan fraksi 0..1 terikat kata VO
yang disebut shot plan; semua fungsi murni seek(fraksi) tanpa state
antar frame; fraksi 0 = keadaan awal persis, fraksi 1 = akhir persis.
Angka durasi/easing/overshoot usulan uji pengkodean, bukan angka
Skipper; naik jadi aturan hanya sesudah frame contoh divonis mata
Skipper lalu klip bersuara divonis mata/telinga. Render video tetap
mengikuti tahan render Skipper.

Belum di modul ini (di luar perintah 23:14): kontak overshoot, rout,
punch-in kamera (berisiko tabrakan aturan satu gerak pelan), parallax,
kadens grafis, boiling linework — tetap [BELUM ADA DI ENGINE] di skill.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

try:
    from mapstyle import animasi_wilayah as AW
except ImportError:  # dijalankan dari dalam mapstyle/
    import animasi_wilayah as AW

_clamp01 = AW._clamp01
MERAH = AW.MERAH
PARCHMENT = AW.PARCHMENT
INK = (58, 42, 26)
KREM = (246, 236, 212)
SEPIA = (122, 90, 52)
_FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                      '..', '..', '..', '..', '03-raw-asset', 'typography',
                      'result', 'font', 'alegreya')


def _font(size, sc=False, italic=False):
    if sc:
        return ImageFont.truetype(
            os.path.join(_FONTS, 'AlegreyaSC-Bold.ttf'), size)
    nama = 'Alegreya-Italic-VF.ttf' if italic else 'Alegreya-VF.ttf'
    return ImageFont.truetype(os.path.join(_FONTS, nama), size)


def ease_out_back(x, overshoot=1.70158):
    """Ease-out dengan overshoot kecil (penekanan: pin, kontak).
    0 -> 0, 1 -> 1 persis, di tengah > 1."""
    x = _clamp01(x)
    return 1.0 + (overshoot + 1.0) * (x - 1.0) ** 3 + \
        overshoot * (x - 1.0) ** 2


# ---------------------------------------------------------------- morph
def _ring_tertutup(ring):
    pts = [tuple(float(v) for v in p) for p in ring]
    if len(pts) < 3:
        raise ValueError('ring butuh >=3 titik')
    if pts[0] == pts[-1]:
        pts = pts[:-1]
    if len(pts) < 3:
        raise ValueError('ring butuh >=3 titik berbeda')
    return pts


def resample_ring(ring, n):
    """Sampel ulang ring tertutup jadi n titik berjarak busur sama.

    Titik pertama ring dipertahankan sebagai titik sampel pertama
    supaya morph tidak berputar sendiri. Syarat border morph katalog:
    jumlah titik kedua snapshot disamakan dulu (resample)."""
    if n < 3:
        raise ValueError('resample butuh n>=3')
    pts = _ring_tertutup(ring)
    tutup = pts + [pts[0]]
    seg = AW._panjang_kumulatif(tutup)
    total = seg[-1]
    if total <= 0:
        raise ValueError('ring panjang nol')
    out = []
    for i in range(n):
        out.append(AW.titik_pada(tutup, i / float(n)))
    return out


def _sejajarkan(ring_a, ring_b):
    """Putar ring_b (sudah resample, jumlah sama) supaya titik awalnya
    paling dekat titik awal ring_a — morph tidak memelintir."""
    ax, ay = ring_a[0]
    i = min(range(len(ring_b)),
            key=lambda k: (ring_b[k][0] - ax) ** 2 +
            (ring_b[k][1] - ay) ** 2)
    return ring_b[i:] + ring_b[:i]


def morph_ring(ring_a, ring_b, fraksi, n=256):
    """Poligon morph snapshot A -> B pada fraksi (ease-in-out).

    fraksi 0 = ring A (resample), fraksi 1 = ring B (resample,
    disejajarkan). Hanya dua snapshot dataset nyata ep2
    (1250-1259, 1260-1271); di luar itu mask koreksi schematic."""
    fraksi = _clamp01(fraksi)
    a = resample_ring(ring_a, n)
    b = _sejajarkan(a, resample_ring(ring_b, n))
    u = AW.ease_in_out(fraksi)
    return [(ax + (bx - ax) * u, ay + (by - ay) * u)
            for (ax, ay), (bx, by) in zip(a, b)]


def border_morph(base, ring_a, ring_b, fraksi, warna=MERAH,
                 alpha_isi=0.20, lebar=6, n=256):
    """Gambar wilayah yang bordernya morph A -> B: isi wash rata
    alpha_isi + garis batas. fraksi 0/1 = snapshot awal/akhir."""
    im = base.convert('RGB').copy()
    ring = morph_ring(ring_a, ring_b, fraksi, n=n)
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.polygon(ring, fill=warna + (int(round(255 * alpha_isi)),))
    d.line(ring + [ring[0]], fill=warna + (255,),
           width=int(round(lebar)), joint='curve')
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


# ---------------------------------------------------------------- rute
def _kepala_panah(d, ujung, arah, warna, ukuran):
    """Kepala panah segitiga di ujung, menunjuk arah (dx, dy)."""
    if ukuran <= 0:
        return
    ux, uy = arah
    norm = math.hypot(ux, uy)
    if norm == 0:
        return
    ux, uy = ux / norm, uy / norm
    px, py = -uy, ux
    belakang = (ujung[0] - ux * ukuran, ujung[1] - uy * ukuran)
    kiri = (belakang[0] + px * ukuran * 0.45,
            belakang[1] + py * ukuran * 0.45)
    kanan = (belakang[0] - px * ukuran * 0.45,
             belakang[1] - py * ukuran * 0.45)
    d.polygon([ujung, kiri, kanan], fill=warna)


def _arah_akhir(pts):
    for a, b in zip(reversed(pts[:-1]), reversed(pts[1:])):
        if a != b:
            return (b[0] - a[0], b[1] - a[1])
    return (1.0, 0.0)


def rute_draw_on(base, pts, fraksi, warna=MERAH, lebar=7,
                 kepala=True, ukuran_kepala=34):
    """Rute march digambar progresif menurut panjang busur
    (pathLength=1 katalog); kepala panah tumbuh di ujung yang sedang
    digambar, penuh di kata tujuan (fraksi 1). fraksi 0 = base persis,
    rute tidak muncul utuh sekaligus."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB').copy()
    if fraksi <= 0.0:
        return im
    u = AW.ease_in_out(fraksi)
    tumbuh = AW.garis_tumbuh(pts, u)
    if len(tumbuh) < 2:
        return im
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.line(tumbuh, fill=warna + (255,), width=int(round(lebar)),
           joint='curve')
    if kepala:
        _kepala_panah(d, tumbuh[-1], _arah_akhir(tumbuh),
                      warna + (255,), ukuran_kepala * min(1.0, u * 2.5))
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def titik_bezier(awal, kontrol, akhir, t):
    """Titik kurva Bezier kuadratik awal-kontrol-akhir pada t 0..1."""
    t = _clamp01(t)
    s = 1.0 - t
    return (s * s * awal[0] + 2 * s * t * kontrol[0] + t * t * akhir[0],
            s * s * awal[1] + 2 * s * t * kontrol[1] + t * t * akhir[1])


def panah_lengkung(base, awal, kontrol, akhir, fraksi, warna=MERAH,
                   lebar=7, ukuran_kepala=38, sampel=120):
    """Panah lengkung Bezier digambar progresif; kepala panah hanya
    muncul di akhir kurva (fraksi >= 0,8, tumbuh sampai penuh),
    bukan di awal. fraksi 0 = base persis."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB').copy()
    if fraksi <= 0.0:
        return im
    u = AW.ease_in_out(fraksi)
    kurva = [titik_bezier(awal, kontrol, akhir, i / float(sampel))
             for i in range(sampel + 1)]
    tumbuh = AW.garis_tumbuh(kurva, u)
    if len(tumbuh) < 2:
        return im
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.line(tumbuh, fill=warna + (255,), width=int(round(lebar)),
           joint='curve')
    if fraksi >= 0.8:
        skala = (fraksi - 0.8) / 0.2
        _kepala_panah(d, tumbuh[-1], _arah_akhir(tumbuh),
                      warna + (255,), ukuran_kepala * skala)
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def jejak_memudar(base, pts, fraksi, warna=MERAH, lebar=7,
                  alpha_ekor=0.18, segmen=48):
    """Jejak rute yang sudah dilewati turun opacity ke ekor, ujung
    aktif tetap pekat; bagian rute di depan fraksi belum digambar.
    Jejak tidak dihapus mendadak. fraksi 0 = base persis."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB').copy()
    if fraksi <= 0.0:
        return im
    u = AW.ease_in_out(fraksi)
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for i in range(segmen):
        f0, f1 = u * i / segmen, u * (i + 1) / segmen
        if f1 <= 0:
            continue
        sub = [AW.titik_pada(pts, f0 + (f1 - f0) * k / 4.0)
               for k in range(5)]
        # ekor (i kecil, sudah lama dilewati) paling memudar
        a = alpha_ekor + (1.0 - alpha_ekor) * (i + 1) / float(segmen)
        d.line(sub, fill=warna + (int(round(255 * a)),),
               width=int(round(lebar)), joint='curve')
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


# ---------------------------------------------------------------- kamera
def _cek_bingkai(bingkai, nama='bingkai'):
    if (not isinstance(bingkai, (list, tuple)) or len(bingkai) != 3
            or not all(isinstance(v, (int, float)) for v in bingkai)
            or bingkai[2] <= 0):
        raise ValueError('bingkai %s tidak valid: %r' % (nama, bingkai))
    return [float(v) for v in bingkai]


def bingkai_drift(bingkai, fraksi, zoom_akhir=1.07, geser=(24.0, 14.0)):
    """Base drift pelan selama beat peta panjang: zoom 1,0 -> 1,07 +
    pan diagonal, sine in-out (katalog gsap-motion). Bingkai format
    kamera_world [cx, cy, skala]; fraksi 0 = bingkai persis, fraksi 1
    = skala*zoom_akhir dan pusat bergeser geser. Drift yang terasa
    sebagai gerak = terlalu cepat; angka usulan uji."""
    b = _cek_bingkai(bingkai)
    u = 0.5 - 0.5 * math.cos(math.pi * _clamp01(fraksi))
    if u <= 0.0:
        return b
    skala = math.exp(math.log(b[2]) + math.log(zoom_akhir) * u)
    return [b[0] + geser[0] * u, b[1] + geser[1] * u, skala]


def arah_momentum(bingkai_dari, bingkai_ke):
    """Vektor satuan arah gerak kamera dari -> ke (pusat saja).
    Gerak nol = (0, 0)."""
    a = _cek_bingkai(bingkai_dari, 'dari')
    b = _cek_bingkai(bingkai_ke, 'ke')
    dx, dy = b[0] - a[0], b[1] - a[1]
    norm = math.hypot(dx, dy)
    if norm == 0:
        return (0.0, 0.0)
    return (dx / norm, dy / norm)


def momentum_handoff(bingkai_tujuan, arah, fraksi, jarak=60.0):
    """Bingkai masuk scene berikut meneruskan arah gerak keluar scene
    sebelumnya (vector law seam): mulai di belakang tujuan sejauh
    jarak berlawanan arah, meluncur masuk ease-out ke tujuan.
    fraksi 1 = bingkai_tujuan persis; arah (0,0) = diam di tujuan.
    Kamera tidak berbalik arah tanpa alasan naratif."""
    b = _cek_bingkai(bingkai_tujuan, 'tujuan')
    u = AW.ease_out(fraksi)
    sisa = jarak * (1.0 - u)
    return [b[0] - arah[0] * sisa, b[1] - arah[1] * sisa, b[2]]


def potong_bingkai(base, bingkai, ukuran=(1920, 1080)):
    """Terapkan bingkai [cx, cy, skala] ke base: potong jendela
    base/skala berpusat (cx, cy) dalam koordinat base, resize ke
    ukuran. Sama prinsip Kamera.ambil kamera_world, ukuran bebas."""
    b = _cek_bingkai(bingkai)
    w, h = base.width / b[2], base.height / b[2]
    x = min(max(b[0] - w / 2.0, 0.0), base.width - w)
    y = min(max(b[1] - h / 2.0, 0.0), base.height - h)
    return base.convert('RGB').resize(ukuran, Image.LANCZOS,
                                      (x, y, x + w, y + h))


# ---------------------------------------------------------------- label/pin
def skala_pin(fraksi, overshoot=0.06):
    """Skala pin spring: 0 di fraksi 0, melewati 1 sebesar overshoot
    (usulan uji 2-8% katalog), berhenti persis 1 di fraksi 1."""
    fraksi = _clamp01(fraksi)
    if fraksi <= 0.0:
        return 0.0
    # ease_out_back dengan c dipilih supaya puncak ~1+overshoot
    c = overshoot * 10.0
    return ease_out_back(fraksi, overshoot=c)


def pin_spring(base, xy, fraksi, warna=MERAH, r=16, jatuh=110):
    """Pin jatuh ke lokasi xy dengan overshoot kecil lalu diam.
    fraksi 0 = base persis (pin belum masuk), fraksi 1 = pin diam
    ujungnya persis di xy. Pin berdenyut terus = GAGAL, tidak ada
    denyut di sini."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB').copy()
    if fraksi <= 0.0:
        return im
    skala = skala_pin(fraksi)
    y_ujung = xy[1] - jatuh * (1.0 - AW.ease_out(fraksi))
    rr = r * skala
    alpha = int(round(255 * min(1.0, fraksi * 3.0)))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    cx, cy = xy[0], y_ujung - rr * 1.9
    d.polygon([(cx - rr * 0.72, cy + rr * 0.55),
               (cx + rr * 0.72, cy + rr * 0.55),
               (cx, y_ujung)], fill=warna + (alpha,))
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
              fill=warna + (alpha,), outline=KREM + (alpha,),
              width=max(2, int(round(rr * 0.22))))
    d.ellipse([cx - rr * 0.38, cy - rr * 0.38,
               cx + rr * 0.38, cy + rr * 0.38], fill=KREM + (alpha,))
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def _fraksi_stagger(fraksi, indeks, jumlah, jeda=0.12):
    """Fraksi lokal item ke-indeks dari jumlah item: mulai bergiliran
    jeda (usulan uji 100-150 ms pada beat ~1 dtk), semua selesai di
    fraksi 1."""
    if jumlah <= 1:
        return _clamp01(fraksi)
    mulai = indeks * jeda
    selesai = 1.0 - (jumlah - 1 - indeks) * jeda
    if selesai <= mulai:
        selesai = mulai + 0.01
    return AW.fraksi_pada(fraksi, mulai, min(selesai, 1.0),
                          easing='ease-out')


def label_stagger(base, label, fraksi, warna=INK, ukuran=44, jeda=0.12):
    """Label [(xy, teks), ...] muncul bergiliran mengikuti urutan VO
    menyebutnya: naik 14 px + fade, bukan semua sekaligus.
    fraksi 0 = base persis, fraksi 1 = semua label penuh."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB').copy()
    if fraksi <= 0.0 or not label:
        return im
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    f = _font(ukuran, sc=True)
    for i, (xy, teks) in enumerate(label):
        u = _fraksi_stagger(fraksi, i, len(label), jeda)
        if u <= 0.0:
            continue
        w = d.textlength(teks, font=f)
        y = xy[1] + 14.0 * (1.0 - u)
        d.text((xy[0] - w / 2.0, y), teks, font=f,
               fill=warna + (int(round(255 * u)),),
               stroke_width=5,
               stroke_fill=(250, 238, 205, int(round(255 * u))))
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def fase_leader(fraksi):
    """Fase leader line: garis tumbuh dulu (0..0,7), kartu fade
    sesudahnya (0,7..1). Kartu sebelum garis = tempelan."""
    fraksi = _clamp01(fraksi)
    return dict(
        garis=AW.ease_out(AW._fase(fraksi, 0.0, 0.7)),
        kartu_alpha=AW.ease_out(AW._fase(fraksi, 0.7, 1.0)),
    )


def leader_line_tumbuh(base, dari, ke, fraksi, warna=MERAH, lebar=5):
    """Garis leader dari kartu (dari) ke node (ke) digambar tumbuh,
    titik node muncul di ujung garis. Alpha kartu pemanggil ambil
    dari fase_leader(fraksi)['kartu_alpha']. fraksi 0 = base persis."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB').copy()
    f = fase_leader(fraksi)
    if f['garis'] <= 0.0:
        return im
    pts = AW.garis_tumbuh([tuple(dari), tuple(ke)], f['garis'])
    if len(pts) < 2:
        return im
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    d.line(pts, fill=warna + (255,), width=int(round(lebar)))
    x, y = pts[-1]
    r = 9
    d.ellipse([x - r, y - r, x + r, y + r], fill=warna + (255,),
              outline=KREM + (255,), width=3)
    return Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')


def radius_api(t_detik, disebut=True, r_nyala=26, r_redup=10,
               periode=1.6, amplitudo=0.18):
    """Radius titik api pada waktu t: yang disebut berdenyut pelan
    di sekitar r_nyala, yang lain redup diam r_redup (aturan uji
    prolog: api disebut besar berlabel, lain redup)."""
    if not disebut:
        return float(r_redup)
    return r_nyala * (1.0 + amplitudo *
                      math.sin(2.0 * math.pi * t_detik / periode))


def api_berdenyut(base, xy, t_detik, disebut=True, label=None,
                  ukuran_label=40):
    """Titik api: cahaya lembut + pin api; denyut hanya pada api yang
    sedang disebut, label nama VO hanya untuk api disebut."""
    raise ValueError('api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27]; api_berdenyut superseded')
    im = base.convert('RGB').copy()
    r = radius_api(t_detik, disebut)
    if disebut:
        g = Image.new('L', im.size, 0)
        ImageDraw.Draw(g).ellipse(
            [xy[0] - 2 * r, xy[1] - 2 * r, xy[0] + 2 * r, xy[1] + 2 * r],
            fill=150)
        im.paste((255, 196, 70), (0, 0) + im.size,
                 g.filter(ImageFilter.GaussianBlur(r * 0.55)))
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    inti = (255, 214, 90, 255) if disebut else (190, 120, 70, 200)
    d.ellipse([xy[0] - r, xy[1] - r, xy[0] + r, xy[1] + r],
              fill=(214, 84, 32, 255) if disebut else (160, 90, 60, 200),
              outline=KREM + (255,), width=4)
    d.ellipse([xy[0] - r * 0.45, xy[1] - r * 0.45,
               xy[0] + r * 0.45, xy[1] + r * 0.45], fill=inti)
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    if disebut and label:
        d = ImageDraw.Draw(im)
        f = _font(ukuran_label, sc=True)
        w = d.textlength(label, font=f)
        d.text((xy[0] - w / 2.0, xy[1] + r + 10), label, font=f,
               fill=MERAH, stroke_width=5, stroke_fill=(250, 238, 205))
    return im


# ---------------------------------------------------------------- data sheet
def alpha_wadah(jumlah_baris, fraksi, jeda=0.12):
    """Wadah kosong terisi: alpha isi tiap baris; baris kosong tampil
    dulu (digambar pemanggil), isi masuk bergiliran di kata VO.
    fraksi 0 = semua 0 (wadah kosong), fraksi 1 = semua 1."""
    return [_fraksi_stagger(fraksi, i, jumlah_baris, jeda)
            for i in range(jumlah_baris)]


def bobot_sorot(jumlah_baris, fraksi):
    """Highlight satu frasa berpindah mengikuti klaim: bobot sorot
    tiap baris, jumlah bobot 1, berpindah mulus antar baris seiring
    fraksi. Satu frasa tersorot pada satu waktu."""
    if jumlah_baris <= 0:
        return []
    if jumlah_baris == 1:
        return [1.0]
    posisi = _clamp01(fraksi) * (jumlah_baris - 1)
    bawah = int(math.floor(posisi))
    sisa = posisi - bawah
    bobot = [0.0] * jumlah_baris
    bobot[bawah] += 1.0 - sisa
    if bawah + 1 < jumlah_baris:
        bobot[bawah + 1] += sisa
    # pertajam transisi: satu frasa dominan, bukan dua baris sama pink
    tajam = [b ** 3 for b in bobot]
    total = sum(tajam)
    return [b / total for b in tajam] if total else bobot


def nilai_counter(akhir, fraksi, awal=0.0):
    """Counter berjalan naik ease-out ke nilai akhir, dibayar penuh
    di fraksi 1 persis. Angka belum terverifikasi tidak di-counter
    sebagai fakta persis (hedge A3 tetap, tanggung jawab pemanggil)."""
    u = AW.ease_out(fraksi)
    if u >= 1.0:
        return float(akhir)
    return awal + (akhir - awal) * u


def keadaan_waterfall(jumlah_baris, fraksi, jeda=0.12, geser_px=26):
    """Waterfall entry: (alpha, offset_y) tiap baris masuk berurutan
    dari atas mengikuti urutan VO, bukan fade serempak."""
    out = []
    for i in range(jumlah_baris):
        u = _fraksi_stagger(fraksi, i, jumlah_baris, jeda)
        out.append((u, geser_px * (1.0 - u)))
    return out


def gambar_data_sheet(ukuran, judul, baris, fraksi, counter=None,
                      label_counter=None, rect=None):
    """Data sheet Vox versi klasik (uji) dengan empat efek sekaligus:
    wadah baris kosong tampil sejak fraksi 0, isi terisi bergiliran
    (waterfall + alpha wadah), highlight merah satu frasa berpindah,
    counter chip berjalan bila counter diberikan. Garis tepi sepia
    tipis tanpa robek, Alegreya, parchment — gaya terpilih uji
    2026-12-24, bukan mengganti scroll sepia/kartu tokoh
    terkunci (panel T3/P3/A3 mati, dihapus Skipper 2026-12-28
    18:08)."""
    fraksi = _clamp01(fraksi)
    im = Image.new('RGB', ukuran, PARCHMENT)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = rect or (70, 60, ukuran[0] - 70, ukuran[1] - 60)
    d.rectangle([x0, y0, x1, y1], fill=KREM, outline=SEPIA, width=3)
    f_judul = _font(56, sc=True)
    d.text((x0 + 44, y0 + 34), judul, font=f_judul, fill=INK)
    d.line([x0 + 44, y0 + 118, x0 + 44 + 220, y0 + 118],
           fill=MERAH, width=6)
    n = len(baris)
    atas = y0 + 160
    bawah = y1 - (150 if counter is not None else 60)
    tinggi = (bawah - atas) / max(n, 1)
    alphas = alpha_wadah(n, fraksi)
    bobot = bobot_sorot(n, fraksi)
    air = keadaan_waterfall(n, fraksi)
    f_baris = _font(42)
    ov = Image.new('RGBA', ukuran, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for i, teks in enumerate(baris):
        by0 = atas + i * tinggi
        by1 = by0 + tinggi - 14
        # wadah kosong: kotak baris selalu tampil
        d.rectangle([x0 + 44, by0, x1 - 44, by1], outline=SEPIA, width=2)
        if bobot[i] > 0 and alphas[i] > 0:
            od.rectangle([x0 + 44, by0, x1 - 44, by1],
                         fill=MERAH + (int(round(70 * bobot[i])),))
        if alphas[i] > 0:
            od.text((x0 + 68, by0 + (tinggi - 14 - 52) / 2.0 + air[i][1]),
                    teks, font=f_baris,
                    fill=INK + (int(round(255 * alphas[i])),))
    im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    d = ImageDraw.Draw(im)
    if counter is not None:
        nilai = nilai_counter(counter, fraksi)
        teks = '%s %d' % (label_counter or '', int(round(nilai)))
        f_chip = _font(44, sc=True)
        w = d.textlength(teks.strip(), font=f_chip) + 56
        cx1, cy1 = x1 - 44, y1 - 44
        d.rectangle([cx1 - w, cy1 - 76, cx1, cy1], fill=(96, 104, 52))
        d.text((cx1 - w + 28, cy1 - 62), teks.strip(), font=f_chip,
               fill=(250, 244, 220))
    return im
