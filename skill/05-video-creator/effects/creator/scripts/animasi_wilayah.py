#!/usr/bin/env python3
"""animasi_wilayah — engine animasi CODE wilayah dari mask (skill animasi-code-peta).

Perintah Skipper 2026-12-24 23:04 WIB: "Kok skill doang? Script? Engine?"
Modul ini yang menggerakkan efek wilayah; skill hanya aturannya.

Prinsip (skill §0): efek digerakkan data (mask poligon dataset, garis
belah data, titik asal naratif) dan fraksi 0..1 terikat kata VO yang
disebut shot plan. Label di atas terrain polos BUKAN efek. Semua fungsi
murni seek(fraksi): tanpa state antar frame, fraksi 0 = keadaan awal
persis, fraksi 1 = keadaan akhir persis.

Efek terpasang di modul ini:
- belah_wilayah   mask utuh -> garis belah tumbuh -> wash dua sisi
                  berpisah warna + celah parchment melebar; label
                  kedua sisi HANYA sesudah belah selesai (fase_belah)
- gabung_wilayah  kebalikan belah
- wash_menyebar   wash tumbuh dari titik asal mengikuti mask, tepi
                  penyebaran bergradasi (reveal fill)
- arsir_tumbuh    arsir sengketa tumbuh dari sisi pengklaim mengikuti mask
- dim_wilayah     wilayah fokus pekat, sisanya turun saturasi (staging)
- border_chase    garis batas berlari satu putaran mengelilingi wilayah

Wash area aktif opsi C terkunci (environment §1M [LOCKED
Skipper 2026-12-27 18:24]): tint rata 0,20 + border tebal
tinta warna area (border digambar lapisan border/garis temu
satu border bersama). Dosis +1/gradasi 16px/peak 0,80/fill
0,24 SUPERSEDED — alpha_wash kini tint rata opsi C.
Durasi/easing apa pun usulan uji sampai frame contoh divonis Skipper
lalu klip bersuara divonis mata/telinga.

Belum di modul ini: border morph antar snapshot, rute draw-on terikat
kata (movement.py sudah menggerakkan blok pasukan), pin spring,
leader line tumbuh.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
try:
    from scipy import ndimage as _ndi
except ImportError:
    sys.path.append(os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
        "03-raw-asset", "environment", "creator", "scripts"))
    import ndimage_np as _ndi

# wash opsi C §1M: tint rata 0,20 (peak/fill lama superseded)
GRADASI_PX = 16  # hanya lebar front reveal, bukan gaya akhir
FILL_TENGAH = 0.20
PEAK_ACT = 0.20
PEAK_BG = 0.20
PARCHMENT = (247, 232, 194)
MERAH = (158, 40, 32)


# ---------------------------------------------------------------- easing
def _clamp01(x):
    return 0.0 if x < 0.0 else 1.0 if x > 1.0 else float(x)


def ease_out(x):
    x = _clamp01(x)
    return 1.0 - (1.0 - x) ** 3


def ease_in(x):
    x = _clamp01(x)
    return x ** 3


def ease_in_out(x):
    x = _clamp01(x)
    return x * x * (3.0 - 2.0 * x)


def smootherstep(x):
    x = _clamp01(x)
    return x ** 3 * (x * (x * 6.0 - 15.0) + 10.0)


EASING = {'ease-out': ease_out, 'ease-in': ease_in,
          'ease-in-out': ease_in_out, 'smootherstep': smootherstep,
          'linear': _clamp01}


def fraksi_pada(t, mulai, selesai, easing='ease-in-out'):
    """Fraksi efek pada waktu t (detik sejak awal shot).

    mulai/selesai dari data shot (kata VO pemicu diterjemahkan pemanggil
    ke detik, sama prinsip movement.py). Di luar rentang: 0 / 1 persis.
    """
    if selesai <= mulai:
        raise ValueError('selesai harus > mulai: %r..%r' % (mulai, selesai))
    fn = EASING[easing] if isinstance(easing, str) else easing
    return fn((t - mulai) / (selesai - mulai))


def _fase(fraksi, awal, akhir):
    """Sub-fraksi 0..1 dari fase [awal, akhir] di dalam fraksi total."""
    if akhir <= awal:
        raise ValueError('fase kosong: %r..%r' % (awal, akhir))
    return _clamp01((fraksi - awal) / (akhir - awal))


# ---------------------------------------------------------------- mask
def mask_poligon(ukuran, poligon_px):
    """Mask L (0/255) dari poligon piksel.

    poligon_px: daftar poligon; tiap poligon daftar ring; ring pertama
    luar, ring berikut lubang. Koordinat sudah diproyeksikan pemanggil
    (dataset Cliopatria -> piksel frame), modul tidak memproyeksi.
    """
    m = Image.new('L', ukuran, 0)
    d = ImageDraw.Draw(m)
    for poly in poligon_px:
        if not poly or len(poly[0]) < 3:
            continue
        d.polygon([tuple(p) for p in poly[0]], fill=255)
        for lubang in poly[1:]:
            if len(lubang) >= 3:
                d.polygon([tuple(p) for p in lubang], fill=0)
    return m


def _bin(mask):
    return np.asarray(mask) > 127


_CACHE_JARAK = {}


def _kunci_mask(mask):
    arr = np.asarray(mask)
    return (arr.shape, hash(arr[::37, ::37].tobytes()),
            int((arr > 127).sum()))


def jarak_dalam(mask):
    """Jarak piksel tiap titik di dalam mask ke tepi mask (0 di luar).

    EDT di-cache per mask (mask wilayah sama dipakai tiap frame
    render; hitung ulang EDT 1920x1080 per frame = biaya P1-12
    review Opus engine). Kunci memuat sidik sampel + luas mask
    supaya id objek yang dipakai ulang tidak menabrak mask lain.
    """
    kunci = _kunci_mask(mask)
    if kunci not in _CACHE_JARAK:
        if len(_CACHE_JARAK) > 16:
            _CACHE_JARAK.clear()
        b = _bin(mask)
        _CACHE_JARAK[kunci] = (np.zeros(b.shape, dtype=np.float32)
                               if not b.any() else
                               _ndi.distance_transform_edt(b)
                               .astype(np.float32))
    return _CACHE_JARAK[kunci]


def alpha_wash(mask, peak=PEAK_ACT, fill=FILL_TENGAH, gradasi_px=GRADASI_PX):
    """Alpha tint wash opsi C §1M: rata 0,20 di dalam mask,
    0 di luar. Border tebal/garis temu lapisan terpisah."""
    d = jarak_dalam(mask)
    t = np.clip(d / float(gradasi_px), 0.0, 1.0)
    a = np.where(d > 0, peak + (fill - peak) * t, 0.0)
    return a.astype(np.float32)


def tint_alpha(im, warna, alpha):
    """Composite warna rata dengan alpha float 0..1 per piksel.

    Hanya kotak pembatas alpha>0 yang dihitung (mask wilayah jarang
    menutup seluruh frame); hasil piksel identik dengan hitung penuh.
    """
    alpha = np.clip(alpha, 0.0, 1.0).astype(np.float32)
    ys, xs = np.nonzero(alpha > 0.0)
    out = im.convert('RGB')
    if not len(xs):
        return out.copy()
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    a = alpha[y0:y1, x0:x1][..., None]
    dasar = np.asarray(out.crop((x0, y0, x1, y1)), dtype=np.float32)
    lapis = np.empty_like(dasar)
    lapis[:] = warna
    out.paste(Image.fromarray(
        (lapis * a + dasar * (1.0 - a)).astype(np.uint8)), (x0, y0))
    return out


def tint_mask(im, mask, warna, alpha_rata):
    a = (np.asarray(mask, dtype=np.float32) / 255.0) * alpha_rata
    return tint_alpha(im, warna, a)


def _klip_darat(alpha, darat):
    if darat is None:
        return alpha
    return alpha * (np.asarray(darat, dtype=np.float32) / 255.0)


# ---------------------------------------------------------------- garis
def _panjang_kumulatif(pts):
    seg = [0.0]
    for a, b in zip(pts, pts[1:]):
        seg.append(seg[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return seg


def titik_pada(pts, fraksi):
    """Titik pada fraksi panjang busur poligon terbuka pts."""
    if len(pts) < 2:
        raise ValueError('poligon garis butuh >=2 titik')
    seg = _panjang_kumulatif(pts)
    target = _clamp01(fraksi) * seg[-1]
    for i in range(1, len(seg)):
        if seg[i] >= target:
            sisa = seg[i] - seg[i - 1]
            t = 0.0 if sisa == 0 else (target - seg[i - 1]) / sisa
            a, b = pts[i - 1], pts[i]
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
    return pts[-1]


def garis_tumbuh(pts, fraksi):
    """Awalan poligon pts sepanjang fraksi panjang busurnya."""
    if len(pts) < 2:
        raise ValueError('poligon garis butuh >=2 titik')
    fraksi = _clamp01(fraksi)
    if fraksi <= 0.0:
        return []
    if fraksi >= 1.0:
        return [tuple(p) for p in pts]
    seg = _panjang_kumulatif(pts)
    target = fraksi * seg[-1]
    out = [tuple(pts[0])]
    for i in range(1, len(pts)):
        if seg[i] < target:
            out.append(tuple(pts[i]))
        else:
            out.append(titik_pada(pts, fraksi))
            break
    return out


def _gambar_garis(im, pts, warna, lebar, halo=None, halo_lebar=0):
    if len(pts) < 2:
        return im
    # overlay hanya kotak pembatas garis (+ margin lebar): composite
    # RGBA se-frame penuh per frame mahal, hasil piksel sama
    m = int(max(lebar, halo_lebar)) + 2
    x0 = max(0, int(min(p[0] for p in pts)) - m)
    y0 = max(0, int(min(p[1] for p in pts)) - m)
    x1 = min(im.width, int(max(p[0] for p in pts)) + m + 1)
    y1 = min(im.height, int(max(p[1] for p in pts)) + m + 1)
    if x1 <= x0 or y1 <= y0:
        return im.convert('RGB')
    geser = [(p[0] - x0, p[1] - y0) for p in pts]
    ov = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    if halo is not None and halo_lebar > lebar:
        d.line(geser, fill=halo, width=int(round(halo_lebar)),
               joint='curve')
    d.line(geser, fill=warna, width=int(round(lebar)), joint='curve')
    out = im.convert('RGB')
    out.paste(Image.alpha_composite(
        out.crop((x0, y0, x1, y1)).convert('RGBA'), ov).convert('RGB'),
        (x0, y0))
    return out


# ---------------------------------------------------------------- belah
def fase_belah(fraksi):
    """Fase belah: garis tumbuh dulu, warna berpisah, label terakhir.

    label_boleh hanya True sesudah belah selesai — label sebelum belah
    adalah tempelan (kegagalan B21-02).
    """
    fraksi = _clamp01(fraksi)
    return dict(
        garis=ease_out(_fase(fraksi, 0.0, 0.40)),
        pisah=ease_in_out(_fase(fraksi, 0.30, 1.0)),
        label_boleh=fraksi >= 1.0,
    )


def belah_wilayah(base, mask_a, mask_b, garis_px, fraksi,
                  warna_utuh, warna_a, warna_b,
                  alpha_utuh=0.22, alpha_a=0.28, alpha_b=0.26,
                  warna_garis=MERAH, darat=None):
    """Belah satu wilayah jadi dua dari mask + garis belah data.

    fraksi 0: wash utuh satu warna di mask_a+mask_b, tanpa garis.
    0..0,4: garis belah tumbuh mengikuti garis_px (urutan titik =
    arah tumbuh, mis. utara->selatan), ujung garis berpenanda.
    0,3..1: tint dua sisi berdivergensi dari warna_utuh ke
    warna_a/warna_b, celah parchment di garis melebar.
    fraksi 1: dua wilayah berpisah penuh; label boleh muncul sesudah ini.
    Batas belah belum terverifikasi ditandai schematic oleh pemanggil.
    """
    fraksi = _clamp01(fraksi)
    f = fase_belah(fraksi)
    im = base.convert('RGB').copy()
    # tint: interpolasi warna+alpha per sisi mengikuti fase pisah
    for mask, warna_akhir, alpha_akhir in ((mask_a, warna_a, alpha_a),
                                           (mask_b, warna_b, alpha_b)):
        warna = tuple(int(round(warna_utuh[i] +
                                (warna_akhir[i] - warna_utuh[i]) * f['pisah']))
                      for i in range(3))
        alpha = alpha_utuh + (alpha_akhir - alpha_utuh) * f['pisah']
        a = _klip_darat(np.asarray(mask, dtype=np.float32) / 255.0 * alpha,
                        darat)
        im = tint_alpha(im, warna, a)
    if f['garis'] > 0.0:
        pts = garis_tumbuh(garis_px, f['garis'])
        celah = 10.0 + 28.0 * f['pisah']          # lebar celah parchment
        im = _gambar_garis(im, pts, warna_garis + (255,), 9,
                           halo=PARCHMENT + (int(200 + 55 * f['pisah']),),
                           halo_lebar=celah)
        if f['garis'] < 1.0 and len(pts) >= 2:
            x, y = pts[-1]                        # penanda ujung tumbuh
            # blur hanya kotak penanda, bukan se-frame (P1-12)
            x0, y0 = max(0, int(x) - 28), max(0, int(y) - 28)
            x1 = min(im.width, int(x) + 29)
            y1 = min(im.height, int(y) + 29)
            ov = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            d.ellipse([x - x0 - 20, y - y0 - 20, x - x0 + 20, y - y0 + 20],
                      fill=(255, 214, 90, 255),
                      outline=warna_garis + (255,), width=5)
            im.paste(Image.alpha_composite(
                im.crop((x0, y0, x1, y1)).convert('RGBA'),
                ov.filter(ImageFilter.GaussianBlur(1))).convert('RGB'),
                (x0, y0))
    return im


def gabung_wilayah(base, mask_a, mask_b, garis_px, fraksi, **kw):
    """Gabung dua wilayah: belah dijalankan terbalik (garis tengah
    memudar terakhir karena fase garis selesai paling akhir)."""
    return belah_wilayah(base, mask_a, mask_b, garis_px,
                         1.0 - _clamp01(fraksi), **kw)


# ---------------------------------------------------------------- wash menyebar
_CACHE_JARAK_ASAL = {}


def _jarak_tak_beraturan(bentuk, asal_px, tak_beraturan=0.22, seed=7):
    kunci = (bentuk, round(float(asal_px[0]), 2),
             round(float(asal_px[1]), 2), tak_beraturan, seed)
    if kunci in _CACHE_JARAK_ASAL:
        return _CACHE_JARAK_ASAL[kunci]
    hasil = _jarak_tak_beraturan_mentah(bentuk, asal_px, tak_beraturan,
                                        seed)
    if len(_CACHE_JARAK_ASAL) > 16:
        _CACHE_JARAK_ASAL.clear()
    _CACHE_JARAK_ASAL[kunci] = hasil
    return hasil


def _jarak_tak_beraturan_mentah(bentuk, asal_px, tak_beraturan=0.22,
                                seed=7):
    """Jarak dari asal dimodulasi noise halus deterministik: garis depan
    penyebaran tidak terbaca lingkaran geometris (pelajaran banjir
    B4-09: lingkaran = bukan air/wash, vonis Skipper 2026-12-24)."""
    yy, xx = np.mgrid[0:bentuk[0], 0:bentuk[1]]
    jarak = np.hypot(xx - asal_px[0], yy - asal_px[1]).astype(np.float32)
    if tak_beraturan > 0:
        rng = np.random.default_rng(seed)
        kasar = rng.random((bentuk[0] // 48 + 2, bentuk[1] // 48 + 2))
        noise = np.asarray(
            Image.fromarray((kasar * 255).astype('uint8')).resize(
                (bentuk[1], bentuk[0]), Image.BICUBIC),
            dtype=np.float32) / 255.0
        jarak = jarak * (1.0 + tak_beraturan * (noise - 0.5) * 2.0)
    return jarak


def _depan_alpha(mask_bin, jarak, fraksi, gradasi_px):
    maks = float(jarak[mask_bin].max())
    depan = ease_in_out(fraksi) * (maks + gradasi_px)
    return np.clip((depan - jarak) / float(gradasi_px), 0.0, 1.0)


def wash_menyebar(base, mask, asal_px, fraksi, warna,
                  peak=PEAK_ACT, fill=FILL_TENGAH,
                  gradasi_px=GRADASI_PX, darat=None, tak_beraturan=0.22):
    """Wash tumbuh dari titik asal mengikuti mask (reveal fill).

    Tepi penyebaran bergradasi gradasi_px dan tak beraturan, bukan
    lingkaran; alpha di dalam mengikuti wash terkunci (peak di batas
    wilayah, fill tengah). fraksi 0: base persis. fraksi 1: penuh.
    """
    fraksi = _clamp01(fraksi)
    if fraksi <= 0.0:
        return base.convert('RGB').copy()
    b = _bin(mask)
    if not b.any():
        return base.convert('RGB').copy()
    jarak = _jarak_tak_beraturan(b.shape, asal_px, tak_beraturan)
    a = (alpha_wash(mask, peak, fill, gradasi_px) *
         _depan_alpha(b, jarak, fraksi, gradasi_px))
    return tint_alpha(base, warna, _klip_darat(a, darat))


# ---------------------------------------------------------------- arsir
def arsir_tumbuh(base, mask, asal_px, fraksi, warna,
                 jarak_px=18, lebar_px=4, sudut_deg=45.0, alpha=0.55,
                 gradasi_px=GRADASI_PX, darat=None):
    """Arsir sengketa tumbuh dari sisi pengklaim (titik asal) mengikuti
    mask; pola penuh terbaca, bukan fade rata seluruh wilayah."""
    fraksi = _clamp01(fraksi)
    if fraksi <= 0.0:
        return base.convert('RGB').copy()
    b = _bin(mask)
    if not b.any():
        return base.convert('RGB').copy()
    h, w = b.shape
    yy, xx = np.mgrid[0:h, 0:w]
    th = math.radians(sudut_deg)
    u = (xx * math.cos(th) + yy * math.sin(th)) % float(jarak_px)
    pola = (u < lebar_px).astype(np.float32)
    jarak = _jarak_tak_beraturan(b.shape, asal_px)
    a = pola * b * _depan_alpha(b, jarak, fraksi, gradasi_px) * alpha
    return tint_alpha(base, warna, _klip_darat(a, darat))


# ---------------------------------------------------------------- dim
def dim_wilayah(base, mask_fokus, fraksi, kuat=0.55, gradasi_px=48):
    """Staging satu titik menyala: di luar mask_fokus turun saturasi dan
    naik terang sebanding fraksi*kuat; tepi dim bergradasi supaya tidak
    jadi potongan keras. fraksi 0: base persis (warna terkunci utuh)."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB')
    if fraksi <= 0.0:
        return im.copy()
    arr = np.asarray(im, dtype=np.float32)
    abu = (0.299 * arr[..., 0] + 0.587 * arr[..., 1] +
           0.114 * arr[..., 2])[..., None]
    redup = abu + (arr - abu) * (1.0 - kuat)      # desaturasi
    redup = redup + (255.0 - redup) * 0.18 * kuat  # naik terang sedikit
    d = jarak_dalam(mask_fokus)
    # 1 jauh di luar fokus, 0 di dalam; gradasi melintasi tepi mask
    kunci_luar = ('luar',) + _kunci_mask(mask_fokus)
    if kunci_luar not in _CACHE_JARAK:
        if len(_CACHE_JARAK) > 16:
            _CACHE_JARAK.clear()
        _CACHE_JARAK[kunci_luar] = _ndi.distance_transform_edt(
            ~_bin(mask_fokus)).astype(np.float32)
    luar = _CACHE_JARAK[kunci_luar]
    bobot = np.clip(luar / float(gradasi_px), 0.0, 1.0) * fraksi
    bobot = np.where(d > 0, 0.0, bobot)[..., None]
    out = arr * (1.0 - bobot) + redup * bobot
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- chase
def border_chase(base, ring_px, fraksi, warna=MERAH, lebar=7,
                 ekor=0.35):
    """Garis batas berlari satu putaran mengelilingi wilayah lalu berhenti
    jadi border biasa. ring_px tertutup (titik akhir = titik awal).
    fraksi 0: base persis. fraksi 1: border penuh tanpa ekor terang."""
    fraksi = _clamp01(fraksi)
    im = base.convert('RGB').copy()
    if fraksi <= 0.0 or len(ring_px) < 3:
        return im
    if fraksi >= 1.0:
        return _gambar_garis(im, [tuple(p) for p in ring_px],
                             warna + (255,), lebar)
    # fraksi sudah di-ease dispatcher (easing tepat sekali); jangan
    # ease lagi di sini (P1-7/P1-8 review Opus engine)
    kepala = fraksi
    # jejak 0..kepala = border tetap yang sudah terlewati, supaya
    # frame terakhir tidak melompat dari ekor 35% ke border penuh
    jejak = [titik_pada(ring_px, kepala * i / 240)
             for i in range(241)]
    if len(jejak) >= 2:
        im = _gambar_garis(im, jejak, warna + (255,), lebar)
    # segmen ekor terang di atas jejak: kepala-ekor sampai kepala
    pts = []
    n = 240
    for i in range(n + 1):
        f = kepala - ekor + ekor * i / n
        if f < 0.0:
            continue
        pts.append(titik_pada(ring_px, f))
    if len(pts) >= 2:
        # ekor memudar: gambar bertahap alpha naik ke kepala
        langkah = 12
        for s in range(langkah):
            a = int(255 * (s + 1) / langkah)
            sub = pts[int(len(pts) * s / langkah):
                      int(len(pts) * (s + 1) / langkah) + 1]
            im = _gambar_garis(im, sub, warna + (a,), lebar)
    return im
