#!/usr/bin/env python3
"""efek_beat — dispatcher efek animasi code peta dari data beat.

Integrasi 2026-12-24 23:38 WIB perintah Skipper "Lanjut dong":
animasi_wilayah + animasi_efek tidak lagi hanya dipanggil script
contoh; beat data menyebut efek + kata VO pemicu, dan jalur render
block_engine -> frame_beat memanggil modul ini tiap frame.

Skema data (beat['efek'] = daftar, urutan = urutan gambar):

  {"jenis": "belah-wilayah",
   "kata_pemicu": 2,          # indeks kata baris (sama koordinat
                              # beat.kata), wajib di dalam rentang beat
   "durasi_detik": 3.0,       # usulan uji, bukan angka Skipper
   "kelas_tujuan": "demonstrasi",  # wajib: kelas tujuan Fluke
                              # (selera_gerak.KELAS_TUJUAN); dekorasi
                              # wajib alasan_dekorasi tertulis.
                              # Alias lama tujuan/alasan_tujuan dan
                              # alasan_diam diterima (normalisasi
                              # selera_gerak.kelas_tujuan_efek dkk)
   "easing": "quint-out",     # opsional: token bernama selera_gerak
                              # per peran; kosong = default per jenis.
                              # Jenis smoothing-internal (kamera-drift,
                              # momentum-handoff, pin-spring) wajib
                              # kosong: kurvanya di dalam efek
   "schematic": true,         # batas/rute belum terverifikasi
   ... data penggerak per jenis ...}

Beat ber-efek juga wajib menyebut gerak_latar atau
alasan_latar_diam
tertulis (selera_gerak.cek_gerak_latar). Transisi push-through level
disebut di transisi_masuk beat (jenis transisi data, bukan efek):
{"jenis": "push-through", "level_dari": "world",
 "level_ke": "zoom-kontinu", "frame_km_dari": 4000,
 "frame_km_ke": 900, "bingkai_dari": [cx, cy, skala],
 "bingkai_ke": [cx, cy, skala], "durasi_detik": 0.8, "alasan": "..."}

Satu clock/progress (Fluke): detik_dalam_beat yang sama menggerakkan
semua efek + transisi beat itu. Fraksi efek berjalan mulai di kata
pemicu: detik mulai = (kata_pemicu - kata_awal_beat) / n_kata_beat *
durasi_beat (proporsi kata, PERKIRAAN sama seperti posisi_beat;
timing per kata final belum ada), lalu progress mentah selama
durasi_detik dan easing token diterapkan tepat sekali — oleh
dispatcher, kecuali jenis smoothing-internal yang menerima progress
mentah karena kurvanya sudah di dalam fungsi gambarnya (dua kurva
menumpuk = smoothing bertumpuk, ditolak). Sebelum kata pemicu
fraksi 0 persis, sesudah durasi fraksi 1 persis.

Titik data: [lon, lat] bila efek membawa "proyeksi", atau kunci
"*_px" [x, y] piksel frame. Wilayah: nama poligon di berkas dataset
snapshot (format daftar clio {name, geometry} atau GeoJSON
FeatureCollection properties.Name/FromYear/ToYear + "tahun").
Proyeksi: {"meta": {n, asal, k} | "meta_berkas": path relatif
assets_root, "fokus": [lon, lat], "zoom": 1.05} — Mercator yang sama
dengan render panel produksi (Proj), supaya mask menempel persis di
base peta aset.

Api dihapus semua termasuk Baghdad [LOCKED Skipper 2026-12-27,
review Opus P1-10]: jenis api-berdenyut ditolak validasi dan
dispatcher, bukan digambar. Efek tak dikenal / kata pemicu di luar
beat / data penggerak hilang =
GalatEfek eksplisit. Tidak ada efek karangan: caption tidak boleh
mengklaim gerak yang datanya tidak ada (skill animasi-code-peta §8).
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.append(os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),
    '..', '..', '..', 'scene', 'creator', 'scripts')))  # rumah paket mapstyle

from mapstyle import animasi_efek as AE
from mapstyle import animasi_wilayah as AW
from mapstyle import selera_gerak as SG

W, H = 1920, 1080
INK, MERAH, KREM = (52, 36, 22), (158, 40, 32), (247, 232, 194)

JENIS = (
    'belah-wilayah', 'gabung-wilayah', 'wash-menyebar', 'arsir-tumbuh',
    'dim-wilayah', 'border-chase', 'border-morph',
    'rute-draw-on', 'panah-lengkung', 'jejak-memudar',
    'pin-spring', 'label-stagger', 'leader-line',
    'kamera-drift', 'momentum-handoff', 'data-sheet',
)

# field data penggerak wajib per jenis (selain jenis/kata_pemicu/durasi)
WAJIB = {
    'belah-wilayah': ('wilayah_a', 'wilayah_b'),
    'gabung-wilayah': ('wilayah_a', 'wilayah_b'),
    'wash-menyebar': ('wilayah', 'asal'),
    'arsir-tumbuh': ('wilayah', 'asal'),
    'dim-wilayah': ('wilayah',),
    'border-chase': ('wilayah',),
    'border-morph': ('wilayah_a', 'wilayah_b'),
    'rute-draw-on': ('titik',),
    'panah-lengkung': ('awal', 'kontrol', 'akhir'),
    'jejak-memudar': ('titik',),
    'pin-spring': ('titik',),
    'label-stagger': ('label',),
    'leader-line': ('dari', 'ke'),
    'kamera-drift': ('bingkai',),
    'momentum-handoff': ('bingkai_tujuan',),
    'data-sheet': ('judul', 'baris'),
}


class GalatEfek(RuntimeError):
    """Data efek beat tidak sah / penggeraknya tidak ada."""


# ------------------------------------------------------------- validasi
def validasi_efek(beat):
    """Daftar kesalahan skema efek beat; kosong = sah.

    Termasuk gerbang selera_gerak: tells (kelas tujuan wajib,
    dekorasi beralasan, smoothing bertumpuk) + gerak latar wajib
    atau alasan diam tertulis. Beat tanpa efek tidak lewat sini di
    jalur render; validasi_beat memeriksa beat apa pun.
    """
    err = list(SG.cek_tells(beat))
    if beat.get('efek'):
        err += SG.cek_gerak_latar(beat)
    kata = beat.get('kata') or [0, -1]
    for i, e in enumerate(beat.get('efek') or []):
        nama = 'beat %s efek[%d]' % (beat.get('id', '?'), i)
        jenis = e.get('jenis')
        if jenis == 'api-berdenyut':
            err.append('%s: api-berdenyut ditolak — api dihapus semua '
                       'termasuk Baghdad [LOCKED Skipper 2026-12-27]'
                       % nama)
            continue
        if jenis not in JENIS:
            err.append('%s: jenis tak dikenal %r (dikenal: %s)'
                       % (nama, jenis, ', '.join(JENIS)))
            continue
        pemicu = e.get('kata_pemicu')
        if not isinstance(pemicu, int) or isinstance(pemicu, bool):
            err.append('%s %s: kata_pemicu wajib indeks kata int, ada %r'
                       % (nama, jenis, pemicu))
        elif not kata[0] <= pemicu <= kata[1]:
            err.append('%s %s: kata_pemicu %d di luar rentang kata beat '
                       '%s' % (nama, jenis, pemicu, kata))
        durasi = e.get('durasi_detik')
        if not isinstance(durasi, (int, float)) or durasi <= 0:
            err.append('%s %s: durasi_detik wajib angka > 0, ada %r'
                       % (nama, jenis, durasi))
        if e.get('easing') and e['easing'] not in SG.BEZIER \
                and e['easing'] not in AW.EASING:
            err.append('%s %s: easing tak dikenal %r (token bernama: %s)'
                       % (nama, jenis, e['easing'],
                          ', '.join(sorted(SG.BEZIER))))
        for f in WAJIB[jenis]:
            if e.get(f) is None and e.get(f + '_px') is None:
                err.append('%s %s: data penggerak %r hilang'
                           % (nama, jenis, f))
        # titik lon/lat tanpa proyeksi = galat (P1-9); piksel *_px sah
        if not e.get('proyeksi'):
            for f in ('titik', 'asal', 'awal', 'kontrol', 'akhir',
                      'dari', 'ke', 'garis'):
                if e.get(f) is not None and e.get(f + '_px') is None:
                    err.append('%s %s: %r lon/lat tanpa proyeksi; '
                               'pakai %r untuk piksel'
                               % (nama, jenis, f, f + '_px'))
        # bingkai skala 1 = jendela penuh frame; geser kamera tidak
        # akan terlihat (potong_bingkai clamp) = efek tempelan
        if jenis == 'momentum-handoff' and e.get('bingkai_tujuan'):
            if float(e['bingkai_tujuan'][2]) <= 1.0:
                err.append('%s momentum-handoff: skala bingkai_tujuan '
                           'harus > 1 supaya geser terlihat' % nama)
        if jenis == 'kamera-drift' and e.get('bingkai'):
            if float(e['bingkai'][2]) <= 1.0 and float(
                    e.get('zoom_akhir', 1.07)) <= 1.0:
                err.append('%s kamera-drift: skala/zoom_akhir harus '
                           '> 1 supaya drift terlihat' % nama)
    return err


def _mulai_detik(beat, efek, durasi_beat_dtk):
    awal, akhir = int(beat['kata'][0]), int(beat['kata'][1])
    n_kata = akhir - awal + 1
    return (int(efek['kata_pemicu']) - awal) / n_kata \
        * float(durasi_beat_dtk or 0.0)


def progress_mentah(beat, efek, detik_dalam_beat, durasi_beat_dtk):
    """Progress linear 0..1 dari clock beat, sebelum easing apa pun."""
    mulai = _mulai_detik(beat, efek, durasi_beat_dtk)
    p = (float(detik_dalam_beat) - mulai) / float(efek['durasi_detik'])
    return 0.0 if p < 0.0 else 1.0 if p > 1.0 else p


def easing_efek(efek):
    """Token easing yang berlaku: data, atau default per jenis."""
    return efek.get('easing') or SG.EASING_PER_JENIS.get(
        efek.get('jenis'), 'ease-in-out')


def fraksi_satu(beat, efek, detik_dalam_beat, durasi_beat_dtk):
    """Fraksi 0..1 satu efek pada detik itu di dalam beat.

    Satu clock: progress mentah dari detik_dalam_beat yang sama
    untuk semua efek. Easing diterapkan tepat sekali: jenis
    smoothing-internal menerima progress mentah (kurva di dalam
    fungsi gambarnya), jenis lain di-ease token bernama di sini.
    """
    p = progress_mentah(beat, efek, detik_dalam_beat, durasi_beat_dtk)
    if efek.get('jenis') in SG.SMOOTHING_INTERNAL:
        return p
    nama = easing_efek(efek)
    # Nama warisan (ease-out/in/in-out, smootherstep) tetap kurva
    # animasi_wilayah yang selama ini menggambar frame; token SG
    # bernama sama adalah token Material specimen/peran dan tidak
    # diam-diam mengubah frame lama. Token baru lane C
    # (expo/quint/back/sine) hanya ada di SG.BEZIER.
    if nama in AW.EASING:
        return AW.EASING[nama](p)
    return SG.easing_token(nama)(p)


def fraksi_semua(beat, detik_dalam_beat, durasi_beat_dtk):
    err = validasi_efek(beat)
    if err:
        raise GalatEfek('; '.join(err))
    return [fraksi_satu(beat, e, detik_dalam_beat, durasi_beat_dtk)
            for e in beat.get('efek') or []]


def audit_satu_clock(beat, detik_dalam_beat, durasi_beat_dtk):
    """Bukti audit satu clock/progress beat pada satu detik.

    Mengembalikan dict terbaca: clock tunggal yang dipakai, dan per
    efek mulai/progress mentah/fraksi + di mana easing diterapkan
    (dispatcher sekali, atau internal efek). Galat data (smoothing
    bertumpuk dll) tetap di validasi_efek; audit ini alat baca.
    """
    baris = []
    for e in beat.get('efek') or []:
        internal = e.get('jenis') in SG.SMOOTHING_INTERNAL
        baris.append({
            'jenis': e.get('jenis'),
            'mulai_detik': round(_mulai_detik(beat, e,
                                              durasi_beat_dtk), 4),
            'progress_mentah': round(progress_mentah(
                beat, e, detik_dalam_beat, durasi_beat_dtk), 4),
            'fraksi': round(fraksi_satu(beat, e, detik_dalam_beat,
                                        durasi_beat_dtk), 4),
            'easing': (SG.SMOOTHING_INTERNAL[e['jenis']] if internal
                       else easing_efek(e)),
            'easing_diterapkan_di': 'internal-efek' if internal
            else 'dispatcher',
        })
    return {'clock': 'detik_dalam_beat', 'detik': detik_dalam_beat,
            'efek': baris,
            'galat': SG.cek_satu_clock(beat)}


# ------------------------------------------- transisi push-through level
def validasi_transisi(beat):
    """Validasi transisi_masuk push-through; jenis transisi lain
    milik beat.py (TRANSISI), di sini tidak divonis ulang."""
    tr = beat.get('transisi_masuk') or {}
    if tr.get('jenis') != 'push-through':
        return []
    err = []
    nama = 'beat %s transisi push-through' % beat.get('id', '?')
    dari, ke = tr.get('level_dari'), tr.get('level_ke')
    for label, level in (('level_dari', dari), ('level_ke', ke)):
        if level not in SG.LEVEL_PETA:
            err.append('%s: %s wajib salah satu %s, ada %r'
                       % (nama, label, '/'.join(SG.LEVEL_PETA), level))
    if dari in ('region', 'tactical') or ke in ('region', 'tactical'):
        err.append('%s: region/tactical bukan kategori frame; '
                   'push-through zoom kontinu frame_km' % nama)
    fk_dari, fk_ke = tr.get('frame_km_dari'), tr.get('frame_km_ke')
    if not (isinstance(fk_dari, (int, float))
            and isinstance(fk_ke, (int, float))
            and fk_dari > fk_ke > 0):
        err.append('%s: push-through wajib frame_km_dari > '
                   'frame_km_ke > 0 (zoom kontinu, bukan crossfade '
                   'antar skala)' % nama)
    for f in ('bingkai_dari', 'bingkai_ke'):
        b = tr.get(f)
        if not (isinstance(b, (list, tuple)) and len(b) == 3
                and all(isinstance(v, (int, float)) for v in b)
                and b[2] > 0):
            err.append('%s: %s wajib [cx, cy, skala>0], ada %r'
                       % (nama, f, b))
    if not err and float(tr['bingkai_ke'][2]) <= float(
            tr['bingkai_dari'][2]):
        err.append('%s: skala bingkai_ke harus > bingkai_dari supaya '
                   'zoom menembus terlihat' % nama)
    durasi = tr.get('durasi_detik', SG.DURASI_PUSH_THROUGH)
    if not isinstance(durasi, (int, float)) or durasi <= 0:
        err.append('%s: durasi_detik wajib angka > 0, ada %r'
                   % (nama, durasi))
    if not str(tr.get('alasan') or '').strip():
        err.append('%s: alasan transisi wajib tertulis' % nama)
    # push-through adalah gerak kamera beat ini; drift/momentum di
    # beat yang sama = smoothing kamera bertumpuk
    kamera = [e.get('jenis') for e in beat.get('efek') or []
              if e.get('jenis') in ('kamera-drift', 'momentum-handoff')]
    if kamera:
        err.append('smoothing-bertumpuk: push-through + %s satu beat; '
                   'satu gerak kamera per beat' % ', '.join(kamera))
    return err


def validasi_beat(beat):
    """Validasi beat apa pun (ber-efek atau tidak): efek + gerak
    latar/alasan diam + transisi push-through. Jalur render hanya
    memanggil validasi_efek untuk beat ber-efek; shot plan/QC
    memanggil ini supaya beat tanpa efek pun tergerbang."""
    err = validasi_efek(beat)
    if not beat.get('efek'):
        err += SG.cek_gerak_latar(beat)
    return err + validasi_transisi(beat)


def preflight_beats(beats):
    """Validasi SEMUA beat sebelum render dimulai (P1-2 review Opus
    engine): kumpulkan semua galat validasi_beat + anti-slide,
    beralamat id beat, supaya beat rusak di menit ke-50 gagal di
    awal, bukan meninggalkan mp4 parsial. Kosong = boleh render.
    Pemanggil render wajib berhenti non-zero bila daftar ini tidak
    kosong; fungsi ini sendiri tidak menggambar apa pun."""
    beats = list(beats or [])
    if not beats:
        return ['preflight: 0 beat diperiksa; render tanpa beat '
                'bukan lolos']
    err = []
    for i, beat in enumerate(beats):
        bid = beat.get('id') or beat.get('kode') or i
        for e in validasi_beat(beat):
            err.append('beat %s: %s' % (bid, e))
    for e in SG.cek_anti_slide(beats):
        err.append('anti-slide: %s' % e)
    return err


def fraksi_transisi(transisi, detik_dalam_beat):
    """Progress mentah push-through dari clock beat yang sama;
    easing expo-out diterapkan sekali di bingkai_push_through."""
    durasi = float(transisi.get('durasi_detik')
                   or SG.DURASI_PUSH_THROUGH)
    p = float(detik_dalam_beat) / durasi
    return 0.0 if p < 0.0 else 1.0 if p > 1.0 else p


def bingkai_push_through(bingkai_dari, bingkai_ke, fraksi):
    """Bingkai kamera menembus level: pusat lerp, skala log-lerp,
    easing token peran zoom-level (expo-out) tepat sekali.
    fraksi 0 = bingkai_dari persis, 1 = bingkai_ke persis."""
    p = 0.0 if fraksi < 0.0 else 1.0 if fraksi > 1.0 else float(fraksi)
    if p <= 0.0:
        return [float(v) for v in bingkai_dari]
    if p >= 1.0:
        return [float(v) for v in bingkai_ke]
    u = SG.easing_token(SG.PERAN_EASING['zoom-level'])(p)
    skala = math.exp(math.log(float(bingkai_dari[2]))
                     + (math.log(float(bingkai_ke[2]))
                        - math.log(float(bingkai_dari[2]))) * u)
    return [float(bingkai_dari[0])
            + (float(bingkai_ke[0]) - float(bingkai_dari[0])) * u,
            float(bingkai_dari[1])
            + (float(bingkai_ke[1]) - float(bingkai_dari[1])) * u,
            skala]


def terapkan_push_through(frame, transisi, fraksi):
    """Gambar push-through di atas base level tujuan: jendela lebar
    bingkai_dari menembus ke bingkai_ke, tanpa blend/pan (terkunci
    zoom kontinu frame_km). Base asal tidak dicampur/crossfade."""
    bingkai = bingkai_push_through(transisi['bingkai_dari'],
                                   transisi['bingkai_ke'], fraksi)
    return AE.potong_bingkai(frame, bingkai, frame.size)


def ada_api_berdenyut(beat):
    # Api dihapus semua [LOCKED Skipper 2026-12-27]: tidak pernah ada
    # denyut api yang digambar; validasi_efek menolak jenisnya.
    return False


# ------------------------------------------------------------- proyeksi
class Proyeksi:
    """Mercator meta peta produksi {n, asal, k} + fokus/zoom frame.

    Sama persis dengan Proj di render panel produksi: dasar(lonlat)
    piksel base, lalu jendela fokus/zoom dipotong ke 1920x1080.
    """

    def __init__(self, meta, fokus=None, zoom=1.0):
        self.meta, self.zoom = meta, float(zoom or 1.0)
        cx, cy = self.dasar(fokus) if fokus else (W / 2, H / 2)
        w, h = W / self.zoom, H / self.zoom
        self.x0 = min(max(cx - w / 2, 0), W - w)
        self.y0 = min(max(cy - h / 2, 0), H - h)

    def dasar(self, ll):
        lon, lat = ll
        n = self.meta['n']
        mx = (lon + 180) / 360 * n
        my = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
        return ((mx - self.meta['asal'][0]) * self.meta['k'],
                (my - self.meta['asal'][1]) * self.meta['k'])

    def __call__(self, ll):
        x, y = self.dasar(ll)
        return ((x - self.x0) * self.zoom, (y - self.y0) * self.zoom)

    def potong_base(self, im):
        return im.convert('RGB').resize(
            (W, H), Image.LANCZOS,
            box=(self.x0, self.y0, self.x0 + W / self.zoom,
                 self.y0 + H / self.zoom))

    def kunci(self):
        return json.dumps([self.meta, self.x0, self.y0, self.zoom],
                          sort_keys=True)


def _path(berkas, konteks):
    if os.path.isabs(berkas):
        return berkas
    return os.path.join(konteks.get('assets_root') or '', berkas)


def proyeksi_dari(data, konteks):
    """Proyeksi dari dict data['proyeksi'] atau None bila tidak ada."""
    p = (data or {}).get('proyeksi')
    if not p:
        return None
    meta = p.get('meta')
    if meta is None:
        berkas = p.get('meta_berkas')
        if not berkas:
            raise GalatEfek('proyeksi tanpa meta/meta_berkas')
        path = _path(berkas, konteks)
        if not os.path.exists(path):
            raise GalatEfek('meta proyeksi tidak ada: %s' % path)
        with open(path, encoding='utf-8') as f:
            meta = json.load(f)
    return Proyeksi(meta, p.get('fokus'), p.get('zoom', 1.0))


# ------------------------------------------------------------- dataset
_CACHE_DATASET = {}
_CACHE_MASK = {}


def _muat_dataset(berkas, konteks):
    path = _path(berkas, konteks)
    if not os.path.exists(path):
        raise GalatEfek('dataset wilayah tidak ada: %s' % path)
    st = os.stat(path)
    kunci = (os.path.abspath(path), st.st_mtime_ns, st.st_size)
    if kunci not in _CACHE_DATASET:
        with open(path, encoding='utf-8') as f:
            _CACHE_DATASET.clear()
            _CACHE_DATASET[kunci] = json.load(f)
    return _CACHE_DATASET[kunci]


def poligon_wilayah(efek, spec, konteks):
    """Poligon lonlat wilayah: spec {nama, dataset?, tahun?} atau
    {poligon: [[[lon,lat],...]]}. Dataset bawaan efek['dataset']."""
    if spec.get('poligon'):
        return [[[(float(c[0]), float(c[1])) for c in ring]
                 for ring in poly] for poly in spec['poligon']]
    nama = spec.get('nama')
    if not nama:
        raise GalatEfek('wilayah tanpa nama/poligon: %r' % (spec,))
    ds = spec.get('dataset') or efek.get('dataset') or {}
    berkas = ds.get('berkas') if isinstance(ds, dict) else ds
    if not berkas:
        raise GalatEfek('wilayah %r tanpa dataset.berkas' % nama)
    tahun = spec.get('tahun', ds.get('tahun') if isinstance(ds, dict)
                     else None)
    data = _muat_dataset(berkas, konteks)
    cocok = []
    if isinstance(data, dict) and data.get('type') == 'FeatureCollection':
        for f in data['features']:
            p = f.get('properties') or {}
            if p.get('Name') != nama:
                continue
            if tahun is not None and not (
                    p.get('FromYear', -10**9) <= tahun
                    <= p.get('ToYear', 10**9)):
                continue
            cocok.append(f['geometry'])
    else:
        for f in data:
            if f.get('name') == nama:
                cocok.append(f['geometry'])
    if not cocok:
        raise GalatEfek('wilayah %r tidak ada di dataset %s%s'
                        % (nama, berkas,
                           ' tahun %s' % tahun if tahun else ''))
    if len(cocok) > 1:
        raise GalatEfek('wilayah %r ambigu di %s (%d cocok); sebut tahun'
                        % (nama, berkas, len(cocok)))
    g = cocok[0]
    polys = (g['coordinates'] if g['type'] == 'MultiPolygon'
             else [g['coordinates']])
    return [[[(float(c[0]), float(c[1])) for c in ring]
             for ring in poly] for poly in polys]


def _ke_px(proy, polys):
    if proy is None:
        raise GalatEfek('efek wilayah wajib proyeksi (lonlat -> piksel)')
    return [[[proy(c) for c in ring] for ring in poly] for poly in polys]


def mask_wilayah(efek, spec, proy, konteks, ukuran=(W, H)):
    polys = poligon_wilayah(efek, spec, konteks)
    kunci = (json.dumps(spec, sort_keys=True, default=str),
             json.dumps(efek.get('dataset'), sort_keys=True, default=str),
             proy.kunci() if proy else None, ukuran)
    if kunci not in _CACHE_MASK:
        if len(_CACHE_MASK) > 24:
            _CACHE_MASK.clear()
        _CACHE_MASK[kunci] = AW.mask_poligon(ukuran, _ke_px(proy, polys))
    return _CACHE_MASK[kunci]


_CACHE_GARIS = {}
_CACHE_DARAT = {}


def garis_batas_bersama(mask_a, mask_b):
    # garis sama tiap frame render; dilatasi scipy per frame mahal
    # (P1-12). Mask berasal dari _CACHE_MASK (objek hidup), kunci id
    # + luas cukup.
    import numpy as _np
    kunci = (id(mask_a), id(mask_b),
             int((_np.asarray(mask_a) > 127).sum()),
             int((_np.asarray(mask_b) > 127).sum()))
    if kunci in _CACHE_GARIS:
        return _CACHE_GARIS[kunci]
    hasil = _garis_batas_bersama_mentah(mask_a, mask_b)
    if len(_CACHE_GARIS) > 16:
        _CACHE_GARIS.clear()
    _CACHE_GARIS[kunci] = hasil
    return hasil


def _garis_batas_bersama_mentah(mask_a, mask_b):
    """Garis belah dari batas bersama dua mask, utara -> selatan.

    Dilatasi mask_a bertemu mask_b membentuk pita batas; titik garis =
    centroid pita per baris. Batas schematic ditandai data, bukan
    diklaim persis oleh engine.
    """
    import numpy as np
    from scipy import ndimage as _ndi
    a = np.asarray(mask_a) > 127
    b = np.asarray(mask_b) > 127
    pita = _ndi.binary_dilation(a, iterations=3) & b
    pts = []
    for y in range(0, pita.shape[0], 6):
        xs = np.nonzero(pita[y])[0]
        if len(xs):
            pts.append((float(xs.mean()), float(y)))
    if len(pts) < 2:
        raise GalatEfek('mask wilayah_a/b tidak berbatasan; '
                        'sebut garis eksplisit di data efek')
    # rapatkan supaya garis bisa tumbuh mulus
    rapat = []
    for p, q in zip(pts, pts[1:]):
        for i in range(20):
            t = i / 20
            rapat.append((p[0] + (q[0] - p[0]) * t,
                          p[1] + (q[1] - p[1]) * t))
    rapat.append(pts[-1])
    return rapat


def _darat_dari_base(base):
    """Mask darat kasar dari base: laut kebiruan (B>R) bukan darat.

    Di-cache per sidik thumbnail base: base beat sama tiap frame,
    hitung ulang se-frame per frame adalah biaya P1-12. Catatan
    P2-6 tetap: ini tebakan warna, bukan mask darat asli.
    """
    import hashlib
    kunci = (base.size, hashlib.sha256(
        base.convert('RGB').resize((96, 54)).tobytes()).hexdigest())
    if kunci in _CACHE_DARAT:
        return _CACHE_DARAT[kunci]
    import numpy as np
    arr = np.asarray(base.convert('RGB')).astype(int)
    hasil = Image.fromarray(
        np.where(arr[..., 2] > arr[..., 0] + 8, 0, 255).astype('uint8'))
    if len(_CACHE_DARAT) > 8:
        _CACHE_DARAT.clear()
    _CACHE_DARAT[kunci] = hasil
    return hasil


# ------------------------------------------------------------- titik/label
def _titik(efek, kunci, proy):
    if efek.get(kunci + '_px') is not None:
        v = efek[kunci + '_px']
        return (float(v[0]), float(v[1]))
    v = efek.get(kunci)
    if v is None:
        raise GalatEfek('efek %s: titik %r hilang' % (efek['jenis'], kunci))
    if proy is None:
        # P1-9 review Opus: lon/lat tanpa proyeksi dulu diam-diam
        # dibaca piksel (pin Baghdad tergambar di pojok kiri atas).
        # Piksel wajib kunci *_px; selain itu galat eksplisit.
        raise GalatEfek(
            'efek %s: titik %r %r tanpa proyeksi; lon/lat wajib '
            '"proyeksi", piksel wajib kunci %r'
            % (efek.get('jenis'), kunci, v, kunci + '_px'))
    return proy(v)


def _titik_list(efek, kunci, proy):
    if efek.get(kunci + '_px') is not None:
        return [(float(v[0]), float(v[1])) for v in efek[kunci + '_px']]
    return [_titik({'jenis': efek['jenis'], kunci: v}, kunci, proy)
            for v in efek[kunci]]


def _warna(v, bawaan):
    return tuple(int(c) for c in v) if v else bawaan


_FONT = {}


def _font(ukuran, konteks, sc=False):
    kunci = (ukuran, sc, konteks.get('assets_root'))
    if kunci not in _FONT:
        kandidat = []
        akar = konteks.get('assets_root') or ''
        if akar:
            kandidat += [os.path.join(akar, 'peta', 'fonts',
                                      'Alegreya.ttf')]
        kandidat.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     'fonts', 'Alegreya-VF.ttf'))
        for path in kandidat:
            if os.path.exists(path):
                f = ImageFont.truetype(path, int(ukuran))
                try:
                    f.set_variation_by_name('Bold')
                except Exception:
                    pass
                _FONT[kunci] = f
                break
        else:
            _FONT[kunci] = ImageFont.load_default()
    return _FONT[kunci]


def gambar_label(frame, label, proy, konteks, alpha=255):
    """Label [{teks, titik|titik_px, warna, ukuran, posisi}] di frame.

    posisi 'cap-bawah' = plakat tengah bawah; selain itu nama tengah
    di titiknya. Alpha < 255 untuk fase kartu leader-line.
    """
    if not label:
        return frame
    ov = Image.new('RGBA', frame.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for lab in label:
        teks = lab['teks']
        warna = _warna(lab.get('warna'), MERAH) + (alpha,)
        if lab.get('posisi') == 'cap-bawah':
            f = _font(lab.get('ukuran', 42), konteks, sc=True)
            w = d.textlength(teks, font=f) + 44
            # di atas plakat subtitle ep2 (dasar y1029), bukan menimpanya
            x, y = (frame.width - w) / 2, frame.height - 240
            d.rectangle([x, y, x + w, y + 74],
                        fill=(250, 238, 205, alpha),
                        outline=warna, width=6)
            d.text((x + 22, y + 8), teks, font=f, fill=warna)
        else:
            xy = _titik(lab, 'titik', proy)
            f = _font(lab.get('ukuran', 64), konteks)
            w = d.textlength(teks, font=f)
            d.text((xy[0] - w / 2, xy[1] - lab.get('ukuran', 64) / 2),
                   teks, font=f, fill=warna, stroke_width=6,
                   stroke_fill=(250, 238, 205, alpha))
    return Image.alpha_composite(frame.convert('RGBA'), ov).convert('RGB')


def gambar_chip(frame, teks, konteks, dy=0):
    """Chip tahun merah kiri atas (gaya panel produksi).

    dy>0 menggeser chip ke bawah tahun pojok furniture ep2 supaya
    tidak tumpang tindih (cacat terlihat Lane D 2026-12-25:
    '1258 1258'). Tanpa furniture dy=0, posisi panel lama identik.
    """
    d = ImageDraw.Draw(frame)
    f = _font(44, konteks, sc=True)
    w = d.textlength(teks, font=f) + 40
    d.rectangle([40, 40 + dy, 40 + w, 40 + dy + 72], fill=MERAH)
    d.text((60, 52 + dy), teks, font=f, fill=(250, 238, 205))
    return frame


# ------------------------------------------------------------- terapkan
def _terapkan_satu(frame, efek, fraksi, konteks, detik_dalam_beat):
    jenis = efek['jenis']
    proy = proyeksi_dari(efek, konteks)
    warna = _warna(efek.get('warna'), MERAH)

    if jenis in ('belah-wilayah', 'gabung-wilayah'):
        ma = mask_wilayah(efek, efek['wilayah_a'], proy, konteks,
                          frame.size)
        mb = mask_wilayah(efek, efek['wilayah_b'], proy, konteks,
                          frame.size)
        if efek.get('garis_px') or efek.get('garis'):
            garis = _titik_list(efek, 'garis', proy)
        else:
            garis = garis_batas_bersama(ma, mb)
        fn = (AW.belah_wilayah if jenis == 'belah-wilayah'
              else AW.gabung_wilayah)
        out = fn(frame, ma, mb, garis, fraksi,
                 warna_utuh=_warna(efek.get('warna_utuh'),
                                   _warna(efek['wilayah_b'].get('warna'),
                                          MERAH)),
                 warna_a=_warna(efek['wilayah_a'].get('warna'), MERAH),
                 warna_b=_warna(efek['wilayah_b'].get('warna'), MERAH),
                 darat=_darat_dari_base(frame)
                 if efek.get('klip_darat', True) else None)
        # label sebelum belah hanya di fraksi 0; sesudah hanya fraksi 1
        # (fase_belah.label_boleh) — di tengah tidak ada label tempelan.
        if fraksi <= 0.0:
            out = gambar_label(out, efek.get('label_sebelum'), proy,
                               konteks)
        elif AW.fase_belah(fraksi)['label_boleh']:
            out = gambar_label(out, efek.get('label_sesudah'), proy,
                               konteks)
        return out

    if jenis in ('wash-menyebar', 'arsir-tumbuh', 'dim-wilayah',
                 'border-chase'):
        mask = mask_wilayah(efek, efek['wilayah'], proy, konteks,
                            frame.size)
        darat = (_darat_dari_base(frame)
                 if efek.get('klip_darat', True) else None)
        if jenis == 'wash-menyebar':
            return AW.wash_menyebar(frame, mask,
                                    _titik(efek, 'asal', proy), fraksi,
                                    warna, darat=darat)
        if jenis == 'arsir-tumbuh':
            return AW.arsir_tumbuh(frame, mask,
                                   _titik(efek, 'asal', proy), fraksi,
                                   warna, darat=darat)
        if jenis == 'dim-wilayah':
            return AW.dim_wilayah(frame, mask, fraksi,
                                  kuat=float(efek.get('kuat', 0.55)))
        ring = _ke_px(proy, poligon_wilayah(efek, efek['wilayah'],
                                            konteks))[0][0]
        if ring[0] != ring[-1]:
            ring = ring + [ring[0]]
        return AW.border_chase(frame, ring, fraksi, warna=warna,
                               lebar=int(efek.get('lebar', 7)))

    if jenis == 'border-morph':
        ring_a = _ke_px(proy, poligon_wilayah(efek, efek['wilayah_a'],
                                              konteks))[0][0]
        ring_b = _ke_px(proy, poligon_wilayah(efek, efek['wilayah_b'],
                                              konteks))[0][0]
        return AE.border_morph(frame, ring_a, ring_b, fraksi, warna=warna)

    if jenis == 'rute-draw-on':
        return AE.rute_draw_on(frame, _titik_list(efek, 'titik', proy),
                               fraksi, warna=warna,
                               lebar=int(efek.get('lebar', 7)))
    if jenis == 'jejak-memudar':
        return AE.jejak_memudar(frame, _titik_list(efek, 'titik', proy),
                                fraksi, warna=warna,
                                lebar=int(efek.get('lebar', 7)))
    if jenis == 'panah-lengkung':
        return AE.panah_lengkung(frame, _titik(efek, 'awal', proy),
                                 _titik(efek, 'kontrol', proy),
                                 _titik(efek, 'akhir', proy), fraksi,
                                 warna=warna,
                                 lebar=int(efek.get('lebar', 7)))
    if jenis == 'pin-spring':
        return AE.pin_spring(frame, _titik(efek, 'titik', proy), fraksi,
                             warna=warna,
                             r=int(efek.get('r', 16)),
                             jatuh=int(efek.get('jatuh', 110)))
    if jenis == 'label-stagger':
        label = [(_titik(lab, 'titik', proy), lab['teks'])
                 for lab in efek['label']]
        return AE.label_stagger(frame, label, fraksi,
                                warna=_warna(efek.get('warna'), INK),
                                ukuran=int(efek.get('ukuran', 44)))
    if jenis == 'leader-line':
        out = AE.leader_line_tumbuh(frame, _titik(efek, 'dari', proy),
                                    _titik(efek, 'ke', proy), fraksi,
                                    warna=warna,
                                    lebar=int(efek.get('lebar', 5)))
        kartu = efek.get('kartu')
        if kartu:
            alpha = int(round(255 * AE.fase_leader(fraksi)['kartu_alpha']))
            if alpha > 0:
                out = gambar_label(
                    out, [dict(kartu,
                               titik_px=_titik(efek, 'dari', proy))],
                    proy, konteks, alpha=alpha)
        return out
    if jenis == 'api-berdenyut':
        raise GalatEfek('api-berdenyut ditolak — api dihapus semua '
                        'termasuk Baghdad [LOCKED Skipper 2026-12-27]')
    if jenis == 'kamera-drift':
        bingkai = AE.bingkai_drift(
            efek['bingkai'], fraksi,
            zoom_akhir=float(efek.get('zoom_akhir', 1.07)),
            geser=tuple(efek.get('geser') or (24.0, 14.0)))
        return AE.potong_bingkai(frame, bingkai, frame.size)
    if jenis == 'momentum-handoff':
        arah = efek.get('arah')
        if arah is None:
            arah = AE.arah_momentum(efek['bingkai_dari'],
                                    efek['bingkai_tujuan'])
        bingkai = AE.momentum_handoff(
            efek['bingkai_tujuan'], tuple(arah), fraksi,
            jarak=float(efek.get('jarak', 60.0)))
        return AE.potong_bingkai(frame, bingkai, frame.size)
    if jenis == 'data-sheet':
        return AE.gambar_data_sheet(
            frame.size, efek['judul'], list(efek['baris']), fraksi,
            counter=efek.get('counter'),
            label_counter=efek.get('label_counter'))
    raise GalatEfek('jenis efek tak dikenal: %r' % jenis)


def terapkan(frame, beat, fraksi_list, konteks=None, detik_dalam_beat=None):
    """Terapkan semua efek beat berurutan pada frame 1920x1080."""
    konteks = konteks or {}
    err = validasi_efek(beat)
    if err:
        raise GalatEfek('; '.join(err))
    efek_list = beat.get('efek') or []
    if len(fraksi_list) != len(efek_list):
        raise GalatEfek('fraksi efek %d != jumlah efek %d'
                        % (len(fraksi_list), len(efek_list)))
    out = frame.convert('RGB')
    for efek, fraksi in zip(efek_list, fraksi_list):
        out = _terapkan_satu(out, efek, float(fraksi), konteks,
                             detik_dalam_beat)
    return out
