#!/usr/bin/env python3
"""selera_gerak — token, brief, dan katalog tells animasi Atlas.

Integrasi 2026-12-24 23:51 WIB perintah Skipper "Oke integrasikan"
empat repo animasi style (ringkasan-empat-repo-animasi-style-20261224):
- bang-motion (MIT): style brief tiga kandidat + anti-slide.
- Fluke-Motion (MIT): angka easing/durasi persis, satu sistem gerak.
- genjutsu (MIT menurut README): varian berdampingan sebelum vonis,
  katalog default AI-slop ("the tells").
- awesome-ui-motion-skills (CC0): indeks kulik, bukan skill.

Yang diambil prinsip + angka, bukan kode. Semua angka durasi token di
bawah usulan uji pengkodean (diadaptasi skala peta naratif dari token
UI Material/Fluke), bukan angka Skipper; vonis mata di klip bersuara
yang mengunci.

Integrasi dalam langkah 4 (2026-12-24, lane C ENGINE): token
expo/quint/back bernama per peran, audit satu clock/progress (satu
fraksi beat menggerakkan semua efek; smoothing bertumpuk ditolak),
push-through level sebagai jenis transisi data, gerak latar wajib
atau alasan diam tertulis, kelas tujuan efek wajib (dekorasi tanpa
alasan ditolak), fingerprint struktur antar-blok.
"""
import hashlib
import json

# ---------------------------------------------------------- Fluke: token
# Kurva cubic-bezier persis per peran (token Material yang Fluke pakai
# sebagai fondasi): masuk melambat, keluar mempercepat, pindah dua sisi.
# Skala agresivitas Fluke sine<quad<cubic<quart<quint<expo: makin
# agresif makin cepat berangkat dan makin lembut mendarat. Token
# dipilih per PERAN (PERAN_EASING), bukan angka karangan per beat.
# Alpha/opacity linear sah di dalam efek; fraksi posisi tidak pernah
# linear (tells easing-linear), jadi tidak ada token linear di sini.
# Catatan tabrakan nama: ease-out/in/in-out di sini token Material;
# dispatcher efek_beat memakai kurva warisan animasi_wilayah untuk
# tiga nama itu supaya frame lama tidak berubah diam-diam. Token
# expo/quint/back/sine di bawah hanya hidup di sini.
BEZIER = {
    'ease-out': (0.0, 0.0, 0.2, 1.0),      # decelerate: entrance
    'ease-in': (0.4, 0.0, 1.0, 1.0),       # accelerate: exit
    'ease-in-out': (0.4, 0.0, 0.2, 1.0),   # standard: pindah
    'expo-out': (0.16, 1.0, 0.3, 1.0),     # Fluke persis: zoom level
    'quint-out': (0.22, 1.0, 0.36, 1.0),   # garis tumbuh, mendarat
    'quint-in-out': (0.83, 0.0, 0.17, 1.0),  # pindah dua sisi tegas
    'back-out': (0.34, 1.56, 0.64, 1.0),   # overshoot ~10%: pin
    # aproksimasi bezier sine in-out untuk specimen; kurva otoritatif
    # kamera-drift adalah kosinus persis di animasi_efek.bingkai_drift
    'sine-in-out': (0.37, 0.0, 0.63, 1.0),
}

# Peran gerak -> token. Satu peran satu kurva di seluruh episode:
# penonton belajar bahasa geraknya sekali.
PERAN_EASING = {
    'masuk': 'ease-out',            # elemen masuk frame
    'keluar': 'ease-in',            # elemen keluar frame
    'pindah': 'ease-in-out',        # keadaan A -> B di tempat sama
    'zoom-level': 'expo-out',       # push-through menembus level
    'tumbuh-garis': 'quint-out',    # rute/leader/border digambar
    'pin-mendarat': 'back-out',     # pin jatuh + overshoot kecil
    'kamera-drift': 'sine-in-out',  # drift latar, nyaris tak terasa
    'kamera-serah': 'ease-out',     # momentum handoff masuk scene
    'wilayah-berubah': 'ease-in-out',  # belah/gabung/morph/wash
}

# Default token per jenis efek dispatcher (data boleh menimpa dengan
# token bernama lain, kecuali jenis smoothing-internal di bawah).
EASING_PER_JENIS = {
    'belah-wilayah': 'ease-in-out', 'gabung-wilayah': 'ease-in-out',
    'wash-menyebar': 'ease-in-out', 'arsir-tumbuh': 'ease-in-out',
    'dim-wilayah': 'ease-out', 'border-chase': 'quint-out',
    'border-morph': 'ease-in-out', 'rute-draw-on': 'quint-out',
    'panah-lengkung': 'quint-out', 'jejak-memudar': 'ease-out',
    'pin-spring': 'back-out', 'label-stagger': 'expo-out',
    'leader-line': 'quint-out', 'api-berdenyut': 'ease-out',
    'kamera-drift': 'sine-in-out', 'momentum-handoff': 'ease-out',
    'data-sheet': 'expo-out',
}

# ------------------------------------------- Fluke: satu clock/progress
# Satu fraksi beat (detik_dalam_beat dari clock beat yang sama)
# menggerakkan semua efek beat itu. Tiga jenis di bawah membawa
# smoothing-nya sendiri di dalam fungsi gambar (animasi_efek):
# dispatcher wajib mengirim progress MENTAH ke mereka, easing token
# di data untuk mereka = smoothing bertumpuk (dua kurva menumpuk di
# dimensi yang sama) dan ditolak tells. Efek lain: easing token
# diterapkan dispatcher tepat sekali; sub-fase internal mereka
# (fase_belah, stagger label) diturunkan dari fraksi yang sama,
# bukan jam kedua. Pengecualian bernama: denyut api-berdenyut adalah
# osilasi fase dari detik clock yang sama, bukan progress kedua.
SMOOTHING_INTERNAL = {
    'kamera-drift': 'sine-in-out (bingkai_drift)',
    'momentum-handoff': 'ease-out (momentum_handoff)',
    'pin-spring': 'back-out (skala_pin)',
}
# Pasangan kamera yang bersamaan = dua smoothing kamera bertumpuk.
PASANGAN_SMOOTHING_TERLARANG = (('kamera-drift', 'momentum-handoff'),)

# ------------------------------------------------- Fluke: kelas tujuan
# Taksonomi tujuan Fluke: tiap efek beat wajib menyebut kelasnya.
# Dekorasi risiko tertinggi: tanpa alasan tertulis ditolak.
KELAS_TUJUAN = ('transisi', 'suplemen', 'feedback', 'demonstrasi',
                'dekorasi')


# Satu nama kanonik per konsep (P1-1 review Opus engine): skill +
# audit memakai kelas_tujuan/alasan_dekorasi/alasan_latar_diam,
# engine lama memakai tujuan/alasan_tujuan/alasan_diam. Kanonik =
# nama skill; alias lama diterima lewat normalisasi ini saja, dan
# engine + audit sama-sama membacanya dari sini/aturan yang sama.
def kelas_tujuan_efek(efek):
    return efek.get('kelas_tujuan') or efek.get('tujuan')


def alasan_dekorasi_efek(efek):
    return str(efek.get('alasan_dekorasi')
               or efek.get('alasan_tujuan')
               or efek.get('alasan') or '').strip()


def alasan_diam_beat(beat):
    return str(beat.get('alasan_latar_diam')
               or beat.get('alasan_peta_diam')
               or beat.get('alasan_diam') or '').strip()
# Usulan kelas per jenis untuk penulis data; data tetap wajib
# menyebutnya eksplisit, usulan bukan default diam-diam.
TUJUAN_USULAN = {
    'belah-wilayah': 'demonstrasi', 'gabung-wilayah': 'demonstrasi',
    'wash-menyebar': 'feedback', 'arsir-tumbuh': 'demonstrasi',
    'dim-wilayah': 'suplemen', 'border-chase': 'feedback',
    'border-morph': 'demonstrasi', 'rute-draw-on': 'demonstrasi',
    'panah-lengkung': 'demonstrasi', 'jejak-memudar': 'suplemen',
    'pin-spring': 'feedback', 'label-stagger': 'suplemen',
    'leader-line': 'suplemen', 'api-berdenyut': 'feedback',
    'kamera-drift': 'suplemen', 'momentum-handoff': 'transisi',
    'data-sheet': 'suplemen',
}

# -------------------------------------- bang-motion: push-through level
# Kamera menembus ke level peta berikut (region->tactical 0,8 dtk
# terkunci, tanpa blend/pan). Jenis TRANSISI data, bukan jenis efek:
# disebut di transisi_masuk beat, digambar efek_beat.
LEVEL_PETA = ('world', 'region', 'tactical', 'war', 'micro')
DURASI_PUSH_THROUGH = 0.8   # detik, terkunci region->tactical
TRANSISI_DATA = ('push-through',)

# Durasi token per jenis efek (detik). Satu clock, satu sistem: semua
# efek menyebut token ini, bukan angka karangan per beat. Exit = 70%
# entrance (keluar lebih cepat dari masuk).
TOKEN_DURASI = {
    'label-stagger': 0.25, 'pin-spring': 0.45, 'leader-line': 0.6,
    'api-berdenyut': 1.2, 'border-chase': 1.2, 'dim-wilayah': 0.8,
    'arsir-tumbuh': 1.2, 'wash-menyebar': 1.6, 'belah-wilayah': 2.0,
    'gabung-wilayah': 2.0, 'border-morph': 2.0, 'rute-draw-on': 1.6,
    'panah-lengkung': 1.2, 'jejak-memudar': 1.0, 'kamera-drift': 3.5,
    'momentum-handoff': 1.4, 'data-sheet': 1.0,
}
RASIO_EXIT = 0.7
# Stagger label antar item (detik), urutan VO.
STAGGER_LABEL = 0.12


def cubic_bezier(x, kurva):
    """Nilai y kurva cubic-bezier CSS pada x 0..1 (Newton + bisection)."""
    x = 0.0 if x < 0.0 else 1.0 if x > 1.0 else float(x)
    x1, y1, x2, y2 = kurva
    if x in (0.0, 1.0):
        return x

    def bx(t):
        return 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t ** 2 * x2 + t ** 3

    def by(t):
        return 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t ** 2 * y2 + t ** 3

    lo, hi, t = 0.0, 1.0, x
    for _ in range(32):
        v = bx(t) - x
        if abs(v) < 1e-6:
            break
        if v > 0:
            hi = t
        else:
            lo = t
        t = (lo + hi) / 2
    return by(t)


def easing_token(nama):
    """Fungsi easing dari token bezier; nama tak dikenal = galat."""
    if nama not in BEZIER:
        raise ValueError('easing token tak dikenal %r' % (nama,))
    kurva = BEZIER[nama]
    return lambda x: cubic_bezier(x, kurva)


def durasi_usulan(jenis, jarak_frac=0.0, exit_=False):
    """Durasi token jenis efek, diskala jarak tempuh (0..1 frame).

    Durasi menurut jarak: gerak jauh lebih lama, maks +50%.
    """
    if jenis not in TOKEN_DURASI:
        raise ValueError('jenis tak ada token durasi %r' % (jenis,))
    d = TOKEN_DURASI[jenis] * (1.0 + 0.5 * min(1.0, max(0.0, jarak_frac)))
    return d * RASIO_EXIT if exit_ else d


# --------------------------------------------------- bang-motion: brief
def cek_style_brief(brief):
    """Style brief wajib sebelum kode efek/gaya baru (bang-motion).

    brief: {kandidat: [3 konsep], rekomendasi: indeks/nama,
    fingerprint: struktur, palet: [{warna, sumber}]}.
    Kosong = sah; vonis Skipper tetap sesudahnya.
    """
    err = []
    kandidat = brief.get('kandidat') or []
    if len(kandidat) != 3:
        err.append('style brief wajib tiga kandidat konsep, ada %d'
                   % len(kandidat))
    rek = brief.get('rekomendasi')
    if rek is None or (isinstance(rek, int) and not 0 <= rek < len(kandidat)) \
            or (isinstance(rek, str) and rek not in kandidat):
        err.append('style brief wajib satu rekomendasi dari kandidat')
    if not brief.get('fingerprint'):
        err.append('style brief wajib fingerprint struktur')
    for i, p in enumerate(brief.get('palet') or []):
        if not p.get('warna') or not p.get('sumber'):
            err.append('palet[%d] wajib warna + sumber warna' % i)
    if not brief.get('palet'):
        err.append('style brief wajib palet bersumber')
    return err


# Efek besar: dua bersamaan dalam satu beat = penonton bingung.
EFEK_BESAR = ('belah-wilayah', 'gabung-wilayah', 'border-morph',
              'wash-menyebar', 'kamera-drift', 'momentum-handoff')


def cek_anti_slide(beats):
    """Anti-slide struktural (bang-motion) atas daftar beat berurutan.

    Beat: {visual, efek: [{jenis, kata_pemicu, easing}]}. Peta sama
    dua beat berurutan tanpa efek/gerak = slide. Background diam
    sepanjang blok = slide.
    """
    err = []
    for i in range(1, len(beats)):
        a, b = beats[i - 1], beats[i]
        if _jenis_visual(a) in ('peta', 'region', 'tactical') \
                and _jenis_visual(b) in ('peta', 'region', 'tactical') \
                and not b.get('efek'):
            err.append('beat %d: peta sama dua beat berurutan tanpa '
                       'efek/gerak (slide)' % i)
    return err


# ----------------------------------------------------- genjutsu: tells
# Katalog default AI-slop versi Atlas: cacat berulang yang sudah
# tertangkap mata Skipper/gerbang. Satu kena = GAGAL sebelum vonis.
TELLS = (
    'label-tempelan',        # label klaim efek tanpa data penggerak
    'easing-linear',         # linear = mati, kecuali loop mekanis
    'dua-efek-besar',        # dua efek besar satu beat
    'efek-tanpa-kata',       # efek tanpa kata VO pemicu
    'inset-di-atas-still',   # inset hanya data sheet
    'wash-lingkaran',        # wash/banjir model radius lingkaran
    'pin-berdenyut-terus',   # pin/chase berdenyut tanpa henti
    'durasi-karangan',       # durasi jauh dari token tanpa alasan
    'efek-tanpa-tujuan',     # kelas tujuan efek tidak disebut
    'dekorasi-tanpa-alasan',  # dekorasi tanpa alasan tertulis
    'smoothing-bertumpuk',   # dua kurva smoothing satu dimensi/beat
    'latar-diam-tanpa-alasan',  # gerak latar tak disebut, diam tak
                             # beralasan tertulis
)


def cek_gerak_latar(beat):
    """Gerak latar wajib disebut, atau diam beralasan tertulis.

    Beat menyebut tepat satu: gerak_latar (nama gerak latar, mis.
    'kamera-drift'/'api-redup'/'rel-geser', atau dict {jenis}) atau
    alasan_diam (kalimat tertulis kenapa latar diam beat ini).
    gerak_latar yang menamai jenis efek wajib benar-benar ada di
    daftar efek beat, kalau tidak itu label tempelan.
    """
    err = []
    gerak = beat.get('gerak_latar')
    if isinstance(gerak, dict):
        gerak = gerak.get('jenis')
    gerak = str(gerak).strip() if gerak else ''
    alasan = alasan_diam_beat(beat)
    if gerak and alasan:
        err.append('latar-diam-tanpa-alasan: gerak_latar %r dan '
                   'alasan diam sama-sama disebut; pilih satu' % gerak)
    elif not gerak and not alasan:
        err.append('latar-diam-tanpa-alasan: beat wajib gerak_latar '
                   'atau alasan_latar_diam tertulis')
    elif gerak in EASING_PER_JENIS and gerak not in [
            e.get('jenis') for e in beat.get('efek') or []]:
        err.append('label-tempelan: gerak_latar %r disebut tapi efek '
                   'itu tidak ada di beat' % gerak)
    return err


def cek_satu_clock(beat):
    """Audit satu clock/progress atas data beat (tanpa render).

    Menolak: easing token di data untuk jenis smoothing-internal
    (kurva kedua menumpuk kurva internalnya) dan pasangan kamera
    drift+momentum dalam satu beat. Sumber waktu lain di data efek
    (field detik/jam sendiri) juga jam kedua.
    """
    err = []
    efek = beat.get('efek') or []
    jenis_list = [e.get('jenis') for e in efek]
    for a, b in PASANGAN_SMOOTHING_TERLARANG:
        if a in jenis_list and b in jenis_list:
            err.append('smoothing-bertumpuk: %s + %s satu beat = dua '
                       'smoothing kamera; pilih satu' % (a, b))
    for e in efek:
        jenis = e.get('jenis')
        if jenis in SMOOTHING_INTERNAL and e.get('easing'):
            err.append('smoothing-bertumpuk: %s sudah %s di dalam '
                       'efek; easing %r di data menumpuk kurva kedua, '
                       'kosongkan' % (jenis, SMOOTHING_INTERNAL[jenis],
                                      e['easing']))
        for jam in ('detik_mulai', 'jam', 'clock', 'offset_detik'):
            if e.get(jam) is not None:
                err.append('smoothing-bertumpuk: %s membawa %s '
                           'sendiri; satu clock beat saja (kata_pemicu '
                           '+ durasi_detik)' % (jenis, jam))
    return err


def cek_tells(beat):
    """Periksa satu beat terhadap katalog tells; kosong = bersih."""
    err = []
    efek = beat.get('efek') or []
    besar = [e for e in efek if e.get('jenis') in EFEK_BESAR]
    if len(besar) > 1:
        err.append('dua-efek-besar: %s dalam satu beat'
                   % ', '.join(e['jenis'] for e in besar))
    if _jenis_visual(beat) == 'still' and beat.get('inset'):
        err.append('inset-di-atas-still: inset hanya di data sheet')
    err += cek_satu_clock(beat)
    for e in efek:
        jenis = e.get('jenis')
        tujuan = kelas_tujuan_efek(e)
        if tujuan not in KELAS_TUJUAN:
            err.append('efek-tanpa-tujuan: %s wajib kelas_tujuan '
                       'salah satu %s, ada %r'
                       % (jenis, '/'.join(KELAS_TUJUAN), tujuan))
        elif tujuan == 'dekorasi' and not alasan_dekorasi_efek(e):
            err.append('dekorasi-tanpa-alasan: %s kelas dekorasi '
                       'wajib alasan_dekorasi tertulis' % jenis)
        if e.get('easing') == 'linear':
            err.append('easing-linear: %s' % jenis)
        if e.get('kata_pemicu') is None:
            err.append('efek-tanpa-kata: %s' % jenis)
        if e.get('model') == 'lingkaran':
            err.append('wash-lingkaran: %s' % jenis)
        if e.get('berdenyut_terus'):
            err.append('pin-berdenyut-terus: %s' % jenis)
        durasi = e.get('durasi_detik')
        if jenis in TOKEN_DURASI and isinstance(durasi, (int, float)) \
                and not e.get('alasan_durasi'):
            token = TOKEN_DURASI[jenis]
            if durasi < token * 0.4 or durasi > token * 2.5:
                err.append('durasi-karangan: %s %.2f dtk vs token %.2f '
                           'tanpa alasan_durasi' % (jenis, durasi, token))
    return err


# --------------------------------- bang-motion: fingerprint antar-blok
def _jenis_visual(beat):
    v = beat.get('visual')
    return v.get('jenis') if isinstance(v, dict) else v


def fingerprint_blok(blok):
    """Fingerprint struktur satu blok dari data beat-nya.

    blok: {konsep?, beats: [beat]} atau daftar beat langsung.
    Komponen terbaca + sidik sha256 kanonis: jumlah beat, urutan
    visual, urutan jenis efek, kelas tujuan, jenis transisi masuk,
    buka/tutup. Dibandingkan antar-blok supaya blok tidak seragam
    (bang-motion); bukan skor, vonis tetap mata Skipper.
    """
    beats = blok.get('beats') if isinstance(blok, dict) else blok
    beats = list(beats or [])
    visual = [_jenis_visual(b) for b in beats]
    efek = [e.get('jenis') for b in beats for e in b.get('efek') or []]
    tujuan = [kelas_tujuan_efek(e) for b in beats
              for e in b.get('efek') or []]
    transisi = [(b.get('transisi_masuk') or {}).get('jenis')
                for b in beats]
    komponen = {
        'konsep': blok.get('konsep') if isinstance(blok, dict) else None,
        'n_beat': len(beats),
        'visual': visual,
        'efek': efek,
        'tujuan': tujuan,
        'transisi': transisi,
        'buka': visual[0] if visual else None,
        'tutup': visual[-1] if visual else None,
    }
    kanonis = json.dumps(komponen, sort_keys=True, ensure_ascii=False)
    komponen['sidik'] = hashlib.sha256(
        kanonis.encode('utf-8')).hexdigest()[:16]
    return komponen


def banding_fingerprint(a, b):
    """Bandingkan fingerprint dua blok: sama persis + rasio urutan
    visual yang sama posisi (alat baca, bukan ambang gerbang)."""
    va, vb = a.get('visual') or [], b.get('visual') or []
    n = max(len(va), len(vb))
    sama = sum(1 for x, y in zip(va, vb) if x == y)
    return {
        'sama_persis': a.get('sidik') == b.get('sidik'),
        'rasio_visual_sama': (sama / n) if n else 1.0,
        'konsep_sama': bool(a.get('konsep'))
        and a.get('konsep') == b.get('konsep'),
    }


def cek_fingerprint_antar_blok(blok_list):
    """Peringatan keseragaman antar-blok berurutan.

    Blok berurutan ber-fingerprint sama persis atau ber-konsep sama
    = peringatan tertulis (menu konsep bang-motion: konsep sama dua
    blok berurutan ditandai). Kosong = tidak ada yang seragam.
    """
    fps = [fingerprint_blok(b) for b in blok_list]
    peringatan = []
    for i in range(1, len(fps)):
        banding = banding_fingerprint(fps[i - 1], fps[i])
        if banding['sama_persis']:
            peringatan.append(
                'blok %d-%d: fingerprint struktur sama persis (%s); '
                'blok berurutan seragam' % (i - 1, i, fps[i]['sidik']))
        elif banding['konsep_sama']:
            peringatan.append(
                'blok %d-%d: konsep sama %r dua blok berurutan'
                % (i - 1, i, fps[i]['konsep']))
    return peringatan


def rencana_varian(efek_jenis, kandidat):
    """Varian berdampingan sebelum vonis (genjutsu the room).

    Mengembalikan spesifikasi panel sheet: tiap kandidat satu baris
    fraksi 0/0.5/1, divonis Skipper sebelum masuk blok. Kandidat
    default yang semua agent akan berikan dicoret dulu oleh pemanggil.
    """
    if len(kandidat) < 2:
        raise ValueError('varian berdampingan wajib >=2 kandidat')
    return [{'jenis': efek_jenis, 'kandidat': k, 'fraksi': [0.0, 0.5, 1.0]}
            for k in kandidat]


# ------------------------------------------- awesome: indeks kulik
# Peta belanja, bukan skill: kulik berikutnya dari indeks ini, lisensi
# tiap proyek dicek sebelum pakai kode.
INDEKS_KULIK = (
    ('reanimate', 'bedah referensi gerak frame-by-frame + verifikasi'),
    ('papercraft', 'rasa pop-up kertas'),
    ('design-motion-principles', 'prinsip gerak'),
    ('gsap-skills', 'GSAP resmi untuk agent'),
)
