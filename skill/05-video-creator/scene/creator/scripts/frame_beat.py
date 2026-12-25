#!/usr/bin/env python3
"""Frame diam per beat (lane L8, tahap 2 plan Opus 2026-12-24).

Shot ber-`beats` dialihkan block_engine ke sini: visual beat dipilih dari
data (world/still/data-sheet/pohon/peta), hard cut di batas beat, dan frame
diam di-cache menurut sidik keadaan (beat + aset + config + kode).
Beat world ber-kamera bergerak DI DALAM beat-nya (ambil_bergerak:
bingkai_dari -> bingkai_ke selama durasi_usulan_detik data, lalu tahan
bingkai akhir); frame gerak tidak masuk cache diam. Shot tanpa beats
tidak menyentuh modul ini sama sekali (import lazy di block_engine).

Efek animasi code peta (beat['efek'], integrasi 2026-12-24 23:38 WIB):
tiap efek menyebut jenis + kata_pemicu + durasi_detik + data penggerak;
mapstyle/efek_beat menerapkannya di atas visual beat pada fraksi yang
berjalan mulai kata pemicu itu (animasi_wilayah + animasi_efek).
Visual 'peta' = base peta aset (region/tactical) dipotong proyeksi
data, tempat efek wilayah menempel.

Aset/data yang belum ada = AsetBeatBelumAda eksplisit; tidak pernah ada
gambar karangan/placeholder diam-diam. Kata VO tidak masuk modul ini:
beat hanya membawa nomor kata [awal, akhir].

Konteks (dict, semua opsional kecuali yang dibutuhkan jenis visual):
  assets_root  root aset episode (aset.berkas relatif ke sini)
  config       config blok (masuk sidik keadaan)
  base_world   path/PIL base world polos 1920x1080 (bawaan: OUT_POLOS
               renderer world ep2 lewat api_world)
  render_world/render_still/render_data_sheet/render_pohon
               provider suntikan (beat, konteks) -> PIL, untuk tes mock
  inset        fungsi (lat, lon, nama, base) -> RGBA 272x154 suntikan
  berkas_kode  daftar file kode tambahan yang masuk sidik
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PETA_EP2 = os.path.normpath(os.path.join(
    HERE, '..', '..', 'atlas-chronicle-1258', 'peta'))
W, H = 1920, 1080
INSET_W, INSET_H = 272, 154
# id pin di data beat -> id api_world.TEMPAT (hanya yang beda nama)
ALIAS_PIN = {'stepa-barat': 'stepa', 'india-selatan': 'india'}
JENIS = ('world', 'still', 'data_sheet', 'pohon', 'peta')


class AsetBeatBelumAda(RuntimeError):
    """Visual beat belum bisa digambar dari aset/data yang ada."""


def ada_beats(shot):
    return bool((shot or {}).get('beats'))


def nama_log_qc(blok):
    return 'qc-pixel-blok%02d.json' % int(blok)


def pilih_visual(beat):
    """Jenis visual ternormalisasi dari beat; tak dikenal = galat."""
    if beat.get('pohon'):
        return 'pohon'
    jenis = ((beat.get('visual') or {}).get('jenis') or '').replace('-', '_')
    if jenis in ('region', 'tactical'):
        jenis = 'peta'
    if jenis == 'data_sheet' or beat.get('panel') or beat.get('data_sheet'):
        return 'data_sheet'
    if jenis in JENIS:
        return jenis
    raise AsetBeatBelumAda('beat %s: visual.jenis tak dikenal %r'
                           % (beat.get('id', '?'), jenis or None))


def beat_aktif(beats, fraksi):
    """Beat pada fraksi durasi shot (proporsi kata, PERKIRAAN).

    Hard cut: posisi kata = fraksi * total kata; beat pertama yang
    rentang katanya memuat posisi itu yang tampil.
    """
    if not beats:
        raise AsetBeatBelumAda('shot ber-beats tapi daftar beats kosong')
    total = max(int(t['kata'][1]) for t in beats) + 1
    pos = min(max(float(fraksi), 0.0), 1.0) * total
    for t in beats:
        if pos < int(t['kata'][1]) + 1:
            return t
    return beats[-1]


def posisi_beat(beats, fraksi, durasi_shot_dtk):
    """(beat aktif, detik di dalam beat, durasi beat dtk) PERKIRAAN.

    Posisi kata proporsional terhadap durasi shot (timing per kata
    final belum ada), sama seperti beat_aktif.
    """
    beat = beat_aktif(beats, fraksi)
    total = max(int(t['kata'][1]) for t in beats) + 1
    durasi = max(float(durasi_shot_dtk), 0.0)
    pos_kata = min(max(float(fraksi), 0.0), 1.0) * total
    awal, akhir = int(beat['kata'][0]), int(beat['kata'][1]) + 1
    detik = (min(max(pos_kata, awal), akhir) - awal) / total * durasi
    return beat, detik, (akhir - awal) / total * durasi


def fraksi_gerak(beat, detik_dalam_beat, durasi_beat_dtk=None):
    """Fraksi gerak kamera 0..1 pada detik itu di dalam beat.

    Gerak mulai di awal beat (kata tempat), berjalan selama
    durasi_usulan_detik data, lalu tahan di bingkai akhir. Tanpa
    bingkai_dari/diam = 1.0 (keadaan akhir). Durasi data hilang =
    gerak sepanjang beat; keduanya hilang = keadaan akhir.
    """
    kam = beat.get('kamera') or {}
    dari, ke = kam.get('bingkai_dari'), kam.get('bingkai_ke')
    if not dari or not ke or list(dari) == list(ke):
        return 1.0
    durasi = kam.get('durasi_usulan_detik') or durasi_beat_dtk
    if not durasi or float(durasi) <= 0:
        return 1.0
    return min(max(float(detik_dalam_beat) / float(durasi), 0.0), 1.0)


def _impor_peta_ep2():
    if PETA_EP2 not in sys.path:
        sys.path.insert(0, PETA_EP2)
    import api_world
    import inset_anchor
    return api_world, inset_anchor


def _tempat(pin):
    """(id, nama, lat, lon) api_world untuk pin data beat."""
    api_world, _ = _impor_peta_ep2()
    pid = ALIAS_PIN.get(pin, pin)
    for t in api_world.TEMPAT:
        if t[0] == pid:
            return t
    raise AsetBeatBelumAda('pin inset tak dikenal: %r (id api_world: %s)'
                           % (pin, ', '.join(api_world.IDS)))


def _fit_cover(im, fokus=(0.5, 0.5)):
    skala = max(W / im.width, H / im.height)
    nw, nh = round(im.width * skala), round(im.height * skala)
    im = im.resize((nw, nh))
    x = round((nw - W) * min(max(fokus[0], 0.0), 1.0))
    y = round((nh - H) * min(max(fokus[1], 0.0), 1.0))
    return im.crop((x, y, x + W, y + H))


def _tempel_inset_beat(frame, beat, konteks):
    inset = beat.get('inset')
    if not inset:
        return frame
    pin = inset.get('pin')
    if not pin:
        raise AsetBeatBelumAda('beat %s: inset tanpa pin' % beat.get('id'))
    _, nama, lat, lon = _tempat(pin)
    buat = konteks.get('inset')
    if buat is None:
        _, modul = _impor_peta_ep2()
        buat = lambda la, lo, nm, base=None: modul.inset_anchor(la, lo, nm, base)
        tempel = modul.tempel_inset
    else:
        tempel = lambda fr, im: fr.paste(im, (1560, 80), im)
    im = buat(lat, lon, nama, konteks.get('base_inset'))
    if im.size != (INSET_W, INSET_H):
        raise AsetBeatBelumAda('inset beat %s ukuran %s, wajib %dx%d'
                               % (beat.get('id'), im.size, INSET_W, INSET_H))
    tempel(frame, im)
    return frame


def _prolog_ep2(konteks):
    """(data beat, {id: entri api}); bawaan data prolog episode 2."""
    if 'data_prolog' not in konteks:
        ep = os.path.dirname(PETA_EP2)
        baca = lambda *p: json.load(open(os.path.join(ep, *p),
                                         encoding='utf-8'))
        konteks['data_prolog'] = baca('data-shot', 'prolog.json')
        konteks['api_prolog'] = {
            a['id']: a for a in baca('data', 'api-prolog.json')['api']}
    return konteks['data_prolog'], konteks['api_prolog']


def _status_api(beat, konteks):
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    from mapstyle.beat import status_api
    return status_api(_prolog_ep2(konteks)[0])[beat['id']]


def _ber_kamera(beat):
    return bool((beat.get('kamera') or {}).get('bingkai_ke'))


def _lembar_klaim(beat):
    return (beat.get('data_sheet') or {}).get('model') == 'vox-klasik-dua-klaim'


_CACHE_BASE_ZOOM = {}


def _base_zoom(path):
    """Base zoom 3840 ter-cache (render gerak menyampel tiap frame);
    kamera_world tidak mengubah base, hanya memotongnya."""
    from PIL import Image
    st = os.stat(path)
    kunci = (os.path.abspath(path), st.st_mtime_ns, st.st_size)
    if kunci not in _CACHE_BASE_ZOOM:
        _CACHE_BASE_ZOOM.clear()
        im = Image.open(path)
        im.load()
        _CACHE_BASE_ZOOM[kunci] = im
    return _CACHE_BASE_ZOOM[kunci]


def _render_world(beat, konteks):
    from PIL import Image
    api_world, _ = _impor_peta_ep2()
    if _ber_kamera(beat):       # aturan uji prolog: kamera dari data beat
        import kamera_world
        base = konteks.get('base_zoom') or kamera_world.BASE_ZOOM
        if isinstance(base, (str, os.PathLike)):
            if not os.path.exists(base):
                raise AsetBeatBelumAda('beat %s: base zoom belum ada: %s '
                                       '(base_zoom_1258.py dulu)'
                                       % (beat.get('id'), base))
            base = _base_zoom(base)
        return kamera_world.frame_beat_world(
            beat, _status_api(beat, konteks), _prolog_ep2(konteks)[1],
            base, fraksi=konteks.get('fraksi_gerak'))
    base = konteks.get('base_world')
    if base is None:
        base = api_world.world.OUT_POLOS
    if isinstance(base, (str, os.PathLike)):
        if not os.path.exists(base):
            raise AsetBeatBelumAda(
                'beat %s: base world polos belum ada: %s '
                '(render_peta_dunia_1258.py --polos dulu)'
                % (beat.get('id'), base))
        base = Image.open(base)
    frame = api_world.gambar_api(base, beat['id'])
    kam = beat.get('kamera') or {}
    if kam.get('target') and str(kam.get('gerak','')).startswith(('zoom-in','zoom-out')):
        # frame diam = keadaan akhir gerak lambat (aturan uji 12:01)
        skala = 2.2 if kam['gerak'].startswith('zoom-in') else (1.6 if beat['id']=='P11a' else 1.25)
        tid, nama, lat, lon = _tempat(kam['target'])
        cx, cy = api_world.posisi(tid)
        w, h = W/skala, H/skala
        x0 = min(max(cx-w/2, 0), W-w); y0 = min(max(cy-h/2, 0), H-h)
        frame = frame.crop((round(x0), round(y0), round(x0+w), round(y0+h))).resize((W,H))
    return frame


_CACHE_BASE = {}


def _base_tercache(path, fokus=None, proy=None, konteks=None):
    """Base visual beat ter-cache: PNG base tidak didecode + di-resize
    ulang tiap frame render (biaya terbesar P1-12 review Opus:
    decode+resize base ~separuh ms/frame beat bergerak). Kunci =
    path+mtime+ukuran+fokus/proyeksi; pemanggil menyalin hasilnya
    sebelum menggambar di atasnya. Maks 4 entri (1920x1080 RGB
    ~6,2 MB per entri)."""
    from PIL import Image
    st = os.stat(path)
    kunci = (os.path.abspath(path), st.st_mtime_ns, st.st_size,
             tuple(fokus) if fokus else None,
             proy.kunci() if proy else None)
    if kunci not in _CACHE_BASE:
        if len(_CACHE_BASE) >= 4:
            _CACHE_BASE.pop(next(iter(_CACHE_BASE)))
        base = Image.open(path).convert('RGB')
        _CACHE_BASE[kunci] = (proy.potong_base(base) if proy
                              else _fit_cover(base, fokus or (0.5, 0.5)))
    return _CACHE_BASE[kunci]


def _render_still(beat, konteks):
    from PIL import Image
    aset = beat.get('aset') or {}
    berkas = aset.get('berkas')
    if not berkas:
        raise AsetBeatBelumAda(
            'beat %s: still status %r tanpa berkas; tidak dikarang'
            % (beat.get('id'), aset.get('status', 'belum-ada')))
    path = berkas if os.path.isabs(berkas) else os.path.join(
        konteks.get('assets_root') or '', berkas)
    if not os.path.exists(path):
        raise AsetBeatBelumAda('beat %s: berkas still tidak ada: %s'
                               % (beat.get('id'), path))
    fokus = tuple(beat.get('still_focus') or aset.get('focus') or (0.5, 0.5))
    frame = _base_tercache(path, fokus).copy()
    return _tempel_inset_beat(frame, beat, konteks)


def _render_data_sheet(beat, konteks):
    from PIL import Image
    if _lembar_klaim(beat):
        _impor_peta_ep2()
        import kamera_world
        from mapstyle import lembar_klaim
        akar = konteks.get('assets_root') or ''
        path = os.path.join(akar, beat['data_sheet']['berkas'])
        if not os.path.exists(path):
            raise AsetBeatBelumAda('beat %s: isi data sheet tidak ada: %s'
                                   % (beat.get('id'), path))
        with open(path, encoding='utf-8') as f:
            isi = json.load(f)
        inset = kamera_world.inset_wilayah(
            beat['inset'], _status_api(beat, konteks),
            _prolog_ep2(konteks)[1]) if beat.get('inset') else None
        return lembar_klaim.gambar(isi, beat['kolom'], akar, inset)
    data = beat.get('panel') or beat.get('data_sheet')
    if not data:
        raise AsetBeatBelumAda(
            'beat %s: data-sheet tanpa data panel (isi klaim belum ada); '
            'wadah/kolom saja tidak cukup untuk digambar' % beat.get('id'))
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    from mapstyle.panel_datasheet import draw_panel_data_sheet
    frame = Image.new('RGB', (W, H), (246, 236, 212))
    _, galat = draw_panel_data_sheet(
        frame, data, konteks.get('assets_root') or '')
    if galat:
        raise AsetBeatBelumAda('beat %s: panel data-sheet galat: %s'
                               % (beat.get('id'), '; '.join(galat)))
    return _tempel_inset_beat(frame, beat, konteks)


def _render_pohon(beat, konteks):
    pohon = beat.get('pohon') or {}
    keadaan = pohon.get('keadaan') or (beat.get('visual') or {}).get('keadaan')
    if not keadaan:
        raise AsetBeatBelumAda('beat %s: pohon tanpa nama keadaan'
                               % beat.get('id'))
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    from mapstyle.pohon_keluarga import render_pohon
    gambar, galat = render_pohon(keadaan, pohon.get('berkas'))
    if galat:
        raise AsetBeatBelumAda('beat %s: pohon galat tata letak: %s'
                               % (beat.get('id'), '; '.join(galat)))
    return gambar.convert('RGB')


def _render_peta(beat, konteks):
    """Base peta aset (region/tactical) dipotong proyeksi data beat.

    aset.berkas = PNG base terkunci; visual.proyeksi {meta_berkas,
    fokus, zoom} menentukan jendela 1920x1080 yang sama dengan tempat
    mask efek wilayah diproyeksikan. Tanpa proyeksi: fit-cover.
    """
    from PIL import Image
    aset = beat.get('aset') or {}
    berkas = aset.get('berkas')
    if not berkas:
        raise AsetBeatBelumAda(
            'beat %s: peta status %r tanpa berkas base; tidak dikarang'
            % (beat.get('id'), aset.get('status', 'belum-ada')))
    path = berkas if os.path.isabs(berkas) else os.path.join(
        konteks.get('assets_root') or '', berkas)
    if not os.path.exists(path):
        raise AsetBeatBelumAda('beat %s: berkas base peta tidak ada: %s'
                               % (beat.get('id'), path))
    if HERE not in sys.path:
        sys.path.insert(0, HERE)
    from mapstyle import efek_beat
    proy = efek_beat.proyeksi_dari(beat.get('visual') or {}, konteks)
    frame = _base_tercache(path, proy=proy, konteks=konteks).copy()
    chip = (beat.get('visual') or {}).get('chip')
    if chip:
        frame = efek_beat.gambar_chip(frame, chip, konteks,
                                      dy=konteks.get('chip_dy', 0))
    return _tempel_inset_beat(frame, beat, konteks)


_BAWAAN = {'world': _render_world, 'still': _render_still,
           'data_sheet': _render_data_sheet, 'pohon': _render_pohon,
           'peta': _render_peta}


def render_beat_diam(beat, konteks=None):
    """Gambar diam 1920x1080 untuk satu beat (tanpa cache).

    Efek beat diterapkan di atas visual pada konteks['fraksi_efek']
    (daftar sejajar beat['efek']); tanpa konteks itu keadaan akhir
    fraksi 1, sama seperti kamera diam = bingkai akhir.
    """
    konteks = konteks or {}
    jenis = pilih_visual(beat)
    provider = konteks.get('render_' + jenis) or _BAWAAN[jenis]
    frame = provider(beat, konteks)
    if frame.size != (W, H):
        raise AsetBeatBelumAda('beat %s: frame %s ukuran %s, wajib %dx%d'
                               % (beat.get('id'), jenis, frame.size, W, H))
    frame = frame.convert('RGB')
    if beat.get('efek'):
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        from mapstyle import efek_beat
        fraksi = konteks.get('fraksi_efek')
        if fraksi is None:
            fraksi = [1.0] * len(beat['efek'])
        try:
            frame = efek_beat.terapkan(
                frame, beat, fraksi, konteks,
                detik_dalam_beat=konteks.get('detik_efek'))
        except efek_beat.GalatEfek as e:
            raise AsetBeatBelumAda('beat %s: %s' % (beat.get('id'), e))
    return frame


# --- sidik keadaan -------------------------------------------------------
_hash_berkas = {}
_hash_config = {}


def _hash_file(path):
    st = os.stat(path)
    kunci = (os.path.abspath(path), st.st_mtime_ns, st.st_size)
    if kunci not in _hash_berkas:
        h = hashlib.sha256()
        with open(path, 'rb') as f:
            for potong in iter(lambda: f.read(1 << 20), b''):
                h.update(potong)
        _hash_berkas[kunci] = h.hexdigest()
    return _hash_berkas[kunci]


def _hash_objek(obj):
    return hashlib.sha256(json.dumps(
        obj, sort_keys=True, ensure_ascii=False, default=str
    ).encode('utf-8')).hexdigest()


def sidik_keadaan(beat, konteks=None):
    """Hash beat + aset + config + kode; berubah bila salah satu berubah."""
    konteks = konteks or {}
    aset = beat.get('aset') or {}
    aset_hash = konteks.get('aset_hash')
    if aset_hash is None and aset.get('berkas'):
        path = aset['berkas']
        if not os.path.isabs(path):
            path = os.path.join(konteks.get('assets_root') or '', path)
        aset_hash = _hash_file(path) if os.path.exists(path) else 'hilang'
    config = konteks.get('config')
    if config is None:
        config_hash = None
    elif id(config) in _hash_config:
        config_hash = _hash_config[id(config)]
    else:
        config_hash = _hash_objek(config)
        _hash_config.clear()
        _hash_config[id(config)] = config_hash
    kode = [os.path.join(HERE, 'frame_beat.py')]
    jenis = pilih_visual(beat)
    kode += {'world': [os.path.join(PETA_EP2, 'api_world.py')],
             'still': [os.path.join(PETA_EP2, 'inset_anchor.py')],
             'data_sheet': [os.path.join(HERE, 'mapstyle',
                                         'panel_datasheet.py')],
             'pohon': [os.path.join(HERE, 'mapstyle',
                                    'pohon_keluarga.py')],
             'peta': [os.path.join(HERE, 'mapstyle',
                                   'efek_beat.py')]}[jenis]
    if beat.get('efek'):
        # kode dispatcher + dua modul animasi + dataset wilayah ikut
        # menentukan gambar; berubah salah satu = sidik berubah
        kode += [os.path.join(HERE, 'mapstyle', n) for n in
                 ('efek_beat.py', 'animasi_wilayah.py',
                  'animasi_efek.py')]
        for e in beat['efek']:
            ds = e.get('dataset') or {}
            berkas_ds = ds.get('berkas') if isinstance(ds, dict) else ds
            for spec in (e.get('wilayah'), e.get('wilayah_a'),
                         e.get('wilayah_b')):
                if isinstance(spec, dict):
                    d2 = spec.get('dataset') or {}
                    berkas_ds = berkas_ds or (
                        d2.get('berkas') if isinstance(d2, dict) else d2)
            if berkas_ds:
                path_ds = berkas_ds if os.path.isabs(berkas_ds) \
                    else os.path.join(konteks.get('assets_root') or '',
                                      berkas_ds)
                kode.append(path_ds)
            proy = e.get('proyeksi') or {}
            if proy.get('meta_berkas'):
                kode.append(os.path.join(
                    konteks.get('assets_root') or '',
                    proy['meta_berkas']))
    status = None
    if (jenis == 'world' and _ber_kamera(beat)) or (
            jenis == 'data_sheet' and _lembar_klaim(beat)):
        # base zoom, titik api, dan status api ikut menentukan gambar
        status = _status_api(beat, konteks)
        peta = os.path.join(os.path.expanduser('~'), 'workspace',
                            'produksi-1258', 'assets-ep2-20261223', 'peta')
        kode += [os.path.join(PETA_EP2, 'kamera_world.py'),
                 os.path.join(PETA_EP2, '..', 'data', 'api-prolog.json')]
        if jenis == 'world':
            base_zoom = konteks.get('base_zoom')
            if base_zoom is None or isinstance(
                    base_zoom, (str, os.PathLike)):
                kode.append(base_zoom or os.path.join(
                    peta, 'world-1258-polos-3840.png'))
            else:   # suntikan PIL (tes): identitas objek + ukuran
                status = {'api': status, 'base_zoom_pil':
                          [id(base_zoom), base_zoom.size,
                           base_zoom.mode]}
        else:
            kode += [os.path.join(HERE, 'mapstyle', 'lembar_klaim.py'),
                     os.path.join(peta, 'world-1258-polos-dasar-3840.png')]
    kode += list(konteks.get('berkas_kode') or [])
    kode_hash = {os.path.basename(p): (_hash_file(p)
                                       if os.path.exists(p) else 'hilang')
                 for p in kode}
    return _hash_objek({'beat': beat, 'aset_hash': aset_hash,
                        'config_hash': config_hash, 'kode': kode_hash,
                        **({'status_api': status} if status else {})})


_CACHE_DIAM = {}
_CACHE_DIAM_MAKS = 8   # ~6,2 MB/frame 1080p; tanpa batas = P1-12 RAM


def _simpan_diam(sidik, frame):
    if sidik in _CACHE_DIAM:
        del _CACHE_DIAM[sidik]
    _CACHE_DIAM[sidik] = frame
    while len(_CACHE_DIAM) > _CACHE_DIAM_MAKS:
        _CACHE_DIAM.pop(next(iter(_CACHE_DIAM)))


def ambil_diam(beat, konteks=None):
    """(frame, sidik, cache_hit): frame diam beat, render sekali per sidik."""
    sidik = sidik_keadaan(beat, konteks)
    if sidik in _CACHE_DIAM:
        frame = _CACHE_DIAM.pop(sidik)   # LRU: sentuh = paling baru
        _CACHE_DIAM[sidik] = frame
        return frame, sidik, True
    frame = render_beat_diam(beat, konteks)
    _simpan_diam(sidik, frame)
    return frame, sidik, False


def ambil_bergerak(beat, konteks, detik_dalam_beat, durasi_beat_dtk=None):
    """(frame, sidik, cache_hit) pada detik itu di dalam beat.

    Beat ber-kamera world dan/atau ber-efek animasi digambar pada
    fraksi geraknya (kamera: bingkai_dari->ke; efek: berjalan mulai
    kata_pemicu selama durasi_detik) dan TIDAK masuk cache diam
    sebelum semua gerak selesai; selebihnya persis ambil_diam. Api
    berdenyut yang disebut terus berdenyut selama beat, jadi frame-nya
    tidak pernah diam. Sidik frame gerak = sidik keadaan + fraksi,
    jadi frame berbeda tidak tertukar.
    """
    kamera_gerak = (pilih_visual(beat) == 'world' and _ber_kamera(beat)
                    and (beat.get('kamera') or {}).get('bingkai_dari'))
    if not kamera_gerak and not beat.get('efek'):
        return ambil_diam(beat, konteks)
    fraksi = fraksi_gerak(beat, detik_dalam_beat, durasi_beat_dtk)
    konteks = dict(konteks or {}, fraksi_gerak=fraksi)
    fraksi_efek = []
    denyut = False
    if beat.get('efek'):
        if HERE not in sys.path:
            sys.path.insert(0, HERE)
        from mapstyle import efek_beat
        try:
            fraksi_efek = efek_beat.fraksi_semua(
                beat, detik_dalam_beat, durasi_beat_dtk)
        except efek_beat.GalatEfek as e:
            raise AsetBeatBelumAda('beat %s: %s' % (beat.get('id'), e))
        denyut = efek_beat.ada_api_berdenyut(beat) and any(
            f > 0.0 for f, e in zip(fraksi_efek, beat['efek'])
            if e['jenis'] == 'api-berdenyut')
        konteks['fraksi_efek'] = fraksi_efek
        konteks['detik_efek'] = detik_dalam_beat
    # Beat bergerak selalu lewat lintasan gerak, termasuk tahan di
    # akhir: bingkai_contoh sampel sheet tidak boleh muncul di render.
    selesai = (fraksi >= 1.0 and all(f >= 1.0 for f in fraksi_efek)
               and not denyut)
    # sebelum kata pemicu semua fraksi 0 = keadaan diam yang sama;
    # dulu digambar ulang tiap frame (378-430 ms, P1-12)
    belum_mulai = (not kamera_gerak and bool(fraksi_efek)
                   and all(f <= 0.0 for f in fraksi_efek) and not denyut)
    sidik = _hash_objek({
        'keadaan': sidik_keadaan(beat, konteks),
        'fraksi_gerak': round(fraksi, 4),
        'fraksi_efek': [round(f, 4) for f in fraksi_efek],
        **({'detik_denyut': round(float(detik_dalam_beat), 3)}
           if denyut else {})})
    if (selesai or belum_mulai) and sidik in _CACHE_DIAM:
        frame = _CACHE_DIAM.pop(sidik)
        _CACHE_DIAM[sidik] = frame
        return frame, sidik, True
    frame = render_beat_diam(beat, konteks)
    if selesai or belum_mulai:
        _simpan_diam(sidik, frame)
    return frame, sidik, False
