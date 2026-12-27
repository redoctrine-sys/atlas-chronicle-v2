"""Gate aturan terkunci 2026-12-27 untuk beat (lane C, 08-qc).

Satu implementasi dipakai preflight.cek_beat dan
audit_shotplan_qc supaya dua pintu QC tidak berlawanan. Aturan
kanoniknya sendiri tinggal di rumah masing-masing (environment
§1A/§1B/§1D/§1L, shot-rules prolog/inventaris); modul ini hanya
konsekuensi gate-nya di 08-qc:

- palet base v4 §1L: sea hangat (204,195,169); sea biru
  (172,199,217) / resep opsi-b DITOLAK di semua zoom.
- api dihapus semua + crossfade/dissolve = FAIL (bukan WARN).
- zoom kontinu dinyatakan frame_km; region/tactical bukan
  kategori frame dan bukan konteks zoom yang sah.
- wash hanya negara disebut VO / area event beat itu;
  non-wash (negara_vo=[] + mask=[]) adalah keadaan SAH.
- pigmen wash jauh dari land/sea palet v4 (environment §1M
  [LOCKED Skipper 2026-12-27 15:55]): wash adalah highlight
  wilayah, label power/city/river boleh tampil bukan highlight.
  Beat peta ber-wash/mask wajib deklarasi_warna.wash=
  [{negara, rgb:[r,g,b]}]; kosong/bukan rgb/ΔE CIE76 pigmen
  < 35 terhadap ramp darat/sea/inti sungai v4 FAIL. Ambang +
  konstanta acuan satu definisi di environment
  creator/scripts/wash_warna.py (dipakai gate ini dan 04
  shotplan_check; ambang 35 operasionalisasi checker bukan
  angka Skipper, pigmen deklarasi yang diukur bukan blend
  fill 0,20).
- inventaris_aset per beat menutup semua kategori raw-asset
  (diturunkan dari folder skill/03-raw-asset ber-SKILL.md).
- tile prolog Rel Timeline = world map, bukan still.
- environment <=5% layar, subtitle light (bukan fill hitam),
  tahun pop-up merah saat berganti, landmark/jangkar lokasi
  terbaca tiap zoom.
- kompas world saja; inset/legend kondisional war/micro saja
  (sementara lalu fade), bukan permanen, bukan di kontinu.

Semua temuan di sini tingkat ERROR/FAIL: aturan di atas
[LOCKED], bukan [TEST]. Fungsi murni, tanpa I/O selain membaca
daftar folder kategori sekali.
"""
import os
import re
import sys

# Satu definisi ambang/konstanta wash §1M: modul environment,
# diimpor gate ini dan 04 shotplan_check — jangan salin angka.
_WASH_DIR = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..',
    '03-raw-asset', 'environment', 'creator', 'scripts'))
if os.path.isdir(_WASH_DIR) and _WASH_DIR not in sys.path:
    sys.path.insert(0, _WASH_DIR)
try:
    from wash_warna import cek_deklarasi_wash as _cek_deklarasi_wash
except ImportError:  # salinan di luar layout repo: gagal tertutup
    def _cek_deklarasi_wash(deklarasi, negara_wash, normalisasi=None):
        if negara_wash or deklarasi is not None:
            return ['wash_warna.py (environment §1M) tidak '
                    'ditemukan; ΔE pigmen wash NOT MEASURED, '
                    'beat ber-wash tidak lolos tanpa ukur']
        return []

SEA_PALET_V4 = (204, 195, 169)
SEA_BIRU_SUPERSEDED = (172, 199, 217)
RESEP_BASE_SAH = 'palet-v4'
WORLD_FRAME_KM_MIN = 8000  # frame world penuh; di bawahnya kontinu dekat
JENIS_JANGKAR = ('laut', 'sungai', 'pegunungan', 'danau',
                 'garis-pantai', 'kota-berlabel',
                 'wilayah-berlabel', 'inset')
VISUAL_PETA = ('world', 'kontinu', 'peta', 'map', 'war', 'micro')
_KATEGORI_CADANGAN = (
    'banner-label', 'city-pin', 'coa', 'data-sheets', 'environment',
    'flag', 'footage-finder', 'kepung', 'panah-contact',
    'panah-gerak', 'pin-api', 'rel-thumbnail', 'rel-timeline',
    'shield', 'ship', 'still', 'troop', 'typography')
_kategori_cache = None


def kategori_raw_asset():
    """Kategori raw-asset diturunkan dari folder nyata
    skill/03-raw-asset (folder ber-SKILL.md), bukan daftar ketik
    tangan kedua. Di luar layout repo (salinan engine) jatuh ke
    potret daftar 2026-12-27 supaya gate tetap jalan."""
    global _kategori_cache
    if _kategori_cache is not None:
        return _kategori_cache
    here = os.path.dirname(os.path.abspath(__file__))
    # scripts -> creator -> video-qa -> 08-qc -> skill/
    skill_root = os.path.normpath(os.path.join(here, '..', '..', '..', '..'))
    root = os.path.join(skill_root, '03-raw-asset')
    kategori = []
    if os.path.isdir(root):
        kategori = sorted(
            nama for nama in os.listdir(root)
            if os.path.isfile(os.path.join(root, nama, 'SKILL.md')))
    _kategori_cache = tuple(kategori) or _KATEGORI_CADANGAN
    return _kategori_cache


def _daftar(v):
    if v is None or v is False or v == '':
        return []
    return list(v) if isinstance(v, (list, tuple)) else [v]


def _nama_entri(v):
    """Nama negara/entri dari string atau dict {nama|negara|id}."""
    if isinstance(v, dict):
        v = v.get('nama') or v.get('negara') or v.get('id') or v.get('label')
    return str(v or '').strip()


def _ambil(beat, shot, *kunci):
    """Nilai pertama yang dinyatakan di beat, lalu shot induk."""
    for sumber in (beat, shot):
        if isinstance(sumber, dict):
            for k in kunci:
                if k in sumber and sumber[k] is not None:
                    return sumber[k], True
    return None, False


def _angka(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def _warna(v):
    """(r,g,b) dari list/tuple 3 angka atau hex #rrggbb, else None."""
    if isinstance(v, (list, tuple)) and len(v) == 3 and all(
            _angka(c) for c in v):
        return tuple(int(c) for c in v)
    if isinstance(v, str):
        m = re.fullmatch(r'#?([0-9a-fA-F]{6})', v.strip())
        if m:
            h = m.group(1)
            return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    return None


def _merah(v):
    rgb = _warna(v)
    if rgb:
        return rgb[0] >= 120 and rgb[0] - rgb[1] >= 50 \
            and rgb[0] - rgb[2] >= 50
    return str(v or '').strip().lower() in ('merah', 'red', 'pop-up-merah',
                                            'popup-merah', 'tahun-merah')


def _gelap(v):
    rgb = _warna(v)
    if rgb:
        return sum(rgb) / 3.0 < 100
    return str(v or '').strip().lower() in (
        'hitam', 'black', 'fill-hitam', 'box-hitam', 'gelap', 'dark')


def _visual(beat, shot):
    v = beat.get('visual') or beat.get('jenis_visual') or beat.get('peran')
    if isinstance(v, dict):
        v = v.get('jenis') or v.get('type')
    if not v and isinstance(beat.get('jenis'), str):
        j = beat['jenis'].upper()
        v = ('still' if j.startswith('STILL') else
             'peta' if j.startswith('PETA') else
             'rel' if 'REL' in j else
             'data_sheet' if 'DATA' in j else None)
    if not v and shot:
        v = shot.get('visual') or shot.get('peran')
        if isinstance(v, dict):
            v = v.get('jenis')
    return str(v or '').strip().lower().replace('-', '_')


def _frame_km(beat, shot):
    for sumber in (beat, shot):
        if not isinstance(sumber, dict):
            continue
        for kunci in ('frame_km',):
            if _angka(sumber.get(kunci)):
                return float(sumber[kunci])
        for wadah in ('zoom', 'kamera', 'kanvas', 'camera'):
            d = sumber.get(wadah)
            if isinstance(d, dict) and _angka(d.get('frame_km')):
                return float(d['frame_km'])
    return None


def _level(beat, shot, visual, frame_km):
    for sumber in (beat, shot):
        if not isinstance(sumber, dict):
            continue
        if sumber.get('level'):
            return str(sumber['level']).strip().lower()
        zoom = sumber.get('zoom')
        if isinstance(zoom, dict) and zoom.get('jenis'):
            return str(zoom['jenis']).strip().lower()
    if visual in ('world', 'war', 'micro', 'kontinu'):
        return visual
    if frame_km == 350:
        return 'war'
    if frame_km == 20:
        return 'micro'
    return 'kontinu' if visual in VISUAL_PETA else visual


def _furniture(beat, shot):
    """[(jenis, sifat)] dari furniture[] + field lepas
    kompas/inset/legend/scale_bar yang dinyatakan ada."""
    out = []
    daftar, _ = _ambil(beat, shot, 'furniture')
    for item in _daftar(daftar):
        if isinstance(item, dict):
            jenis = str(item.get('jenis') or item.get('nama') or '').lower()
            sifat = str(item.get('sifat') or '').lower()
        else:
            jenis, sifat = str(item).lower(), ''
        if jenis:
            out.append((jenis.replace('_', '-'), sifat))
    for kunci in ('kompas', 'compass', 'inset', 'legend', 'scale_bar',
                  'scale-bar'):
        nilai, ada = _ambil(beat, shot, kunci)
        if ada and nilai:
            sifat = ''
            if isinstance(nilai, dict):
                sifat = str(nilai.get('sifat') or '').lower()
            elif isinstance(nilai, str):
                sifat = nilai.lower()
            jenis = 'kompas' if kunci == 'compass' else kunci.replace('_', '-')
            if jenis not in [j for j, _ in out]:
                out.append((jenis, sifat))
    # inset_keymap war/micro (bentuk data-shot lama): string sifat
    nilai, ada = _ambil(beat, shot, 'inset_keymap')
    if ada and nilai and 'inset' not in [j for j, _ in out]:
        out.append(('inset', str(nilai).lower()))
    return out


def cek_beat_aturan(beat, shot=None):
    """[(gate, pesan)] temuan FAIL aturan 2026-12-27 untuk satu
    beat. shot = shot induk bila beat bersarang (field shot
    menjadi cadangan deklarasi beat)."""
    if not isinstance(beat, dict):
        return [('inventaris_aset', 'beat bukan objek: %r' % (beat,))]
    shot = shot if isinstance(shot, dict) else {}
    out = []

    def add(gate, msg):
        out.append((gate, msg))

    bid = str(beat.get('id') or beat.get('kode')
              or shot.get('kode') or '?')
    visual = _visual(beat, shot)
    frame_km = _frame_km(beat, shot)
    level = _level(beat, shot, visual, frame_km)
    peta = visual in VISUAL_PETA or level in ('world', 'kontinu',
                                              'war', 'micro')
    war_micro = level in ('war', 'micro')
    world = level == 'world' or (frame_km is not None
                                 and frame_km >= WORLD_FRAME_KM_MIN
                                 and not war_micro)

    # --- palet v4 / sea biru / opsi B -------------------------------
    resep, ada_resep = _ambil(beat, shot, 'resep_base', 'base_resep')
    if ada_resep and str(resep).strip().lower() != RESEP_BASE_SAH:
        add('palet_v4',
            '%s: resep_base %r ditolak; satu-satunya resep base '
            'palet-v4 (environment §1L [LOCKED 2026-12-27]), '
            'opsi-b/sea biru superseded dan map lamanya dihapus'
            % (bid, resep))
    for kunci in ('warna_sea', 'sea', 'sea_rgb', 'warna_sea_kontinu',
                  'warna_sea_world', 'warna_sea_region'):
        nilai, ada = _ambil(beat, shot, kunci)
        if ada and _warna(nilai) == SEA_BIRU_SUPERSEDED:
            add('palet_v4',
                '%s: %s %s sea biru superseded; sea hangat palet '
                'v4 (204,195,169) §1L di semua zoom'
                % (bid, kunci, list(SEA_BIRU_SUPERSEDED)))
        elif ada and _warna(nilai) and _warna(nilai) != SEA_PALET_V4:
            add('palet_v4',
                '%s: %s %r bukan sea palet v4 (204,195,169) §1L'
                % (bid, kunci, nilai))

    # --- api dihapus semua ------------------------------------------
    nyala = []
    api = beat.get('api') if isinstance(beat.get('api'), dict) else {}
    nyala += _daftar(beat.get('api_nyala') or api.get('nyala'))
    if beat.get('api') is True or beat.get('pin_api') \
            or beat.get('fire'):
        nyala.append(beat.get('pin_api') or 'api')
    for e in _daftar(beat.get('efek')):
        if isinstance(e, dict) and re.search(
                r'\b(api|fire|flame)\b', str(e.get('jenis') or ''), re.I):
            nyala.append(e.get('jenis'))
    if nyala:
        add('beat_api',
            '%s: api %s dilarang; api dihapus semua termasuk '
            'Baghdad [LOCKED Skipper 2026-12-27], bukan WARN'
            % (bid, nyala))

    # --- transisi: crossfade/dissolve FAIL, zoom frame_km -----------
    # Kedua field dicek: transisi_masuk crossfade tidak boleh
    # bersembunyi di balik transisi=cut.
    tr_list = []
    for _kunci_tr in ('transisi', 'transisi_masuk'):
        _tr = beat.get(_kunci_tr)
        if _tr:
            tr_list.append(_tr if isinstance(_tr, dict)
                           else {'jenis': _tr})
    tr = tr_list[0] if tr_list else {}
    jenis_tr = str(tr.get('jenis') or '').strip().lower() \
        .replace('0,8', '0.8')
    konteks_tr = ('%s %s %s' % (tr.get('alasan'), tr.get('dari'),
                                tr.get('ke'))).lower()
    for _tr in tr_list:
        _jenis = str(_tr.get('jenis') or '').strip().lower()
        if _jenis in ('crossfade', 'dissolve', 'fade-through',
                      'fade_through'):
            add('beat_transisi',
                '%s: transisi %s dilarang (FAIL, bukan WARN); '
                'zoom kontinu dynamic / cut bersih, bukan '
                'crossfade/dissolve' % (bid, _jenis))
    if level in ('region', 'tactical') or jenis_tr in ('region',
                                                       'tactical'):
        add('zoom_kontinu',
            '%s: level %s superseded; region/tactical dihapus '
            'sebagai kategori frame, nyatakan zoom kontinu '
            'frame_km [LOCKED 2026-12-25]' % (bid, level))
    if jenis_tr == 'zoom-0.8':
        dari_km = tr.get('dari_km') or tr.get('frame_km_dari')
        ke_km = tr.get('ke_km') or tr.get('frame_km_ke')
        if 'region' in konteks_tr or 'tactical' in konteks_tr:
            add('zoom_kontinu',
                '%s: zoom-0.8 konteks region->tactical superseded; '
                'zoom kontinu dinyatakan dari_km/ke_km (frame_km), '
                'bukan kategori region/tactical' % bid)
        elif not (_angka(dari_km) and _angka(ke_km)):
            add('zoom_kontinu',
                '%s: zoom-0.8 tanpa dari_km/ke_km numerik; zoom '
                'kontinu wajib frame_km dari/ke terukur' % bid)
    if peta:
        if frame_km is None or frame_km <= 0:
            add('zoom_kontinu',
                '%s: beat peta tanpa frame_km numerik; zoom '
                'kontinu dinyatakan frame_km, bukan level '
                'region/tactical' % bid)
        elif level == 'war' and frame_km != 350:
            add('zoom_kontinu',
                '%s: war frame_km %g, terkunci 350' % (bid, frame_km))
        elif level == 'micro' and frame_km != 20:
            add('zoom_kontinu',
                '%s: micro frame_km %g, terkunci 20' % (bid, frame_km))

    # --- wash hanya negara VO / area event; non-wash sah ------------
    if peta:
        negara_vo, ada_vo = _ambil(beat, shot, 'negara_vo')
        mask, ada_mask = _ambil(beat, shot, 'mask')
        if not ada_vo or not ada_mask:
            add('wash_event',
                '%s: beat peta tanpa deklarasi negara_vo[]/mask[]; '
                'non-wash dinyatakan eksplisit negara_vo=[] + '
                'mask=[] (sah), wash hanya negara disebut VO/area '
                'event (environment §1D)' % bid)
        diizinkan = {_nama_entri(v).lower()
                     for v in _daftar(negara_vo)}
        for kunci in ('event_negara', 'area_event', 'event_area',
                      'negara_event'):
            nilai, _ = _ambil(beat, shot, kunci)
            diizinkan |= {_nama_entri(v).lower()
                          for v in _daftar(nilai)}
        wash = []
        for kunci in ('wash', 'wash_negara', 'mask'):
            nilai, _ = _ambil(beat, shot, kunci)
            if isinstance(nilai, str) and nilai.strip().lower() in (
                    'tidak-ada', 'non-wash', 'none', ''):
                continue
            wash += [_nama_entri(v) for v in _daftar(nilai)]
        wash = [w for w in wash if w]
        for w in wash:
            if w.lower() not in diizinkan:
                add('wash_event',
                    '%s: wash/mask %r di luar negara disebut VO/'
                    'area event %s; area tanpa event tetap '
                    'non-wash (shot-rules prolog, §1D)'
                    % (bid, w, sorted(diizinkan) or '[]'))
        keadaan, _ = _ambil(beat, shot, 'wash_state', 'keadaan_wash')
        if str(keadaan or '').strip().lower() == 'wash' and not wash:
            add('wash_event',
                '%s: wash_state=wash tanpa wash negara VO/event '
                'yang dinyatakan' % bid)
        # --- pigmen wash vs land/sea v4 (§1M) -------------------
        dw, ada_dw = _ambil(beat, shot, 'deklarasi_warna')
        if ada_dw and not isinstance(dw, dict):
            add('wash_warna',
                '%s: deklarasi_warna %r bukan objek; wash wajib '
                'deklarasi_warna.wash=[{negara, rgb:[r,g,b]}] '
                '(environment §1M)' % (bid, dw))
            deklarasi_wash = None
        else:
            deklarasi_wash = dw.get('wash') if isinstance(dw, dict) \
                else None
        for pesan in _cek_deklarasi_wash(deklarasi_wash, wash):
            add('wash_warna', '%s: %s' % (bid, pesan))

    # --- inventaris raw asset per beat ------------------------------
    inventaris, ada_inv = _ambil(beat, shot, 'inventaris_aset')
    if not ada_inv or not isinstance(inventaris, dict) or not inventaris:
        add('inventaris_aset',
            '%s: tanpa inventaris_aset per beat; tiap kategori '
            'raw-asset dipakai+ref atau tidak-dipakai+alasan '
            '[LOCKED Skipper 2026-12-27 14:19]' % bid)
        inventaris = {}
    else:
        kategori = kategori_raw_asset()
        for nama in kategori:
            if nama not in inventaris:
                add('inventaris_aset',
                    '%s: inventaris_aset kategori %r hilang; '
                    'kategori tidak boleh lenyap diam-diam '
                    '(dipakai+ref / tidak-dipakai+alasan)'
                    % (bid, nama))
        for nama, entri in inventaris.items():
            if nama not in kategori:
                add('inventaris_aset',
                    '%s: inventaris_aset kategori %r tidak ada di '
                    'skill/03-raw-asset (basi/karangan)' % (bid, nama))
                continue
            if not isinstance(entri, dict):
                add('inventaris_aset',
                    '%s: inventaris_aset[%r] bukan objek '
                    '{status, ref|alasan}' % (bid, nama))
                continue
            status = str(entri.get('status') or '').strip().lower()
            if status == 'dipakai':
                if not str(entri.get('ref') or '').strip():
                    add('inventaris_aset',
                        '%s: inventaris_aset[%r] dipakai tanpa ref '
                        'spesifik' % (bid, nama))
                if nama == 'pin-api':
                    add('beat_api',
                        '%s: inventaris pin-api dipakai; api '
                        'dihapus semua [LOCKED 2026-12-27], entri '
                        'jujurnya tidak-dipakai' % bid)
            elif status == 'tidak-dipakai':
                if not str(entri.get('alasan') or '').strip():
                    add('inventaris_aset',
                        '%s: inventaris_aset[%r] tidak-dipakai '
                        'tanpa alasan' % (bid, nama))
            else:
                add('inventaris_aset',
                    '%s: inventaris_aset[%r] status %r bukan '
                    'dipakai|tidak-dipakai' % (bid, nama, status))
        if peta:
            env = inventaris.get('environment') or {}
            if isinstance(env, dict) \
                    and str(env.get('status') or '').lower() != 'dipakai':
                add('inventaris_aset',
                    '%s: beat peta tetapi environment tidak-dipakai; '
                    'base peta palet v4 wajib dinyatakan' % bid)
            sub = env.get('sublayer') if isinstance(env, dict) else None
            if not isinstance(sub, dict):
                add('inventaris_aset',
                    '%s: environment beat peta tanpa '
                    'sublayer{kota,label,jalan}; tiap sublayer '
                    'dipakai+ref / tidak-dipakai+alasan' % bid)
            else:
                for nama in ('kota', 'label', 'jalan'):
                    entri = sub.get(nama)
                    if not isinstance(entri, dict):
                        add('inventaris_aset',
                            '%s: sublayer environment %r hilang'
                            % (bid, nama))
                        continue
                    status = str(entri.get('status') or '').lower()
                    if status == 'dipakai' and not str(
                            entri.get('ref') or '').strip():
                        add('inventaris_aset',
                            '%s: sublayer %r dipakai tanpa ref'
                            % (bid, nama))
                    elif status == 'tidak-dipakai' and not str(
                            entri.get('alasan') or '').strip():
                        add('inventaris_aset',
                            '%s: sublayer %r tidak-dipakai tanpa '
                            'alasan' % (bid, nama))
                    elif status not in ('dipakai', 'tidak-dipakai'):
                        add('inventaris_aset',
                            '%s: sublayer %r status %r tidak sah'
                            % (bid, nama, status))

    # --- tile prolog = world map ------------------------------------
    tile, ada_tile = _ambil(beat, shot, 'tile_prolog', 'rel_tile',
                            'tile')
    kode = str(beat.get('kode') or beat.get('id') or '')
    peran = str(beat.get('peran') or visual or '').lower()
    prolog_rel = (re.match(r'^P\d', kode) or 'prolog' in peran) \
        and ('rel' in peran or visual in ('rel', 'rel_timeline',
                                          'rel_thumbnail'))
    if ada_tile:
        jenis_tile = tile.get('jenis') if isinstance(tile, dict) else tile
        teks_tile = str(jenis_tile or '').lower()
        if 'still' in teks_tile or 'p02' in teks_tile:
            add('tile_prolog',
                '%s: tile prolog %r adalah still; tile prolog Rel '
                'Timeline = world map palet v4, bukan still P02 '
                '[Skipper 2026-12-27 14:19]' % (bid, tile))
        elif prolog_rel and teks_tile not in ('world-map', 'world_map',
                                              'world map', 'peta-dunia'):
            add('tile_prolog',
                '%s: tile_prolog %r bukan world-map; tile prolog '
                '= world map supaya zoom-in natural' % (bid, tile))
    elif prolog_rel:
        add('tile_prolog',
            '%s: beat Rel prolog tanpa tile_prolog; tile prolog '
            'wajib dinyatakan world-map (bukan still)' % bid)

    # --- environment <=5% -------------------------------------------
    if peta:
        persen, ada_persen = _ambil(
            beat, shot, 'environment_persen', 'environment_pct',
            'persen_environment', 'environment_screen_pct')
        if not ada_persen and isinstance(inventaris.get('environment'),
                                         dict):
            persen = inventaris['environment'].get('persen')
            ada_persen = persen is not None
        if not ada_persen or not _angka(persen):
            add('environment_persen',
                '%s: beat peta tanpa environment_persen terukur; '
                'environment <=5%% layar wajib dinyatakan angka '
                '(shot-rules prolog)' % bid)
        elif float(persen) > 5.0:
            add('environment_persen',
                '%s: environment %.2f%% layar > 5%%; environment '
                'furniture/dressing maks 5%% frame' % (bid, persen))

    # --- subtitle light ---------------------------------------------
    for kunci in ('subtitle_fill', 'subtitle_box_color',
                  'plaque_color', 'fill_subtitle', 'subtitle_style'):
        nilai, ada = _ambil(beat, shot, kunci)
        if ada and (_gelap(nilai)
                    or 'hitam' in str(nilai).lower()
                    or 'black' in str(nilai).lower()):
            add('subtitle_light',
                '%s: %s %r fill subtitle hitam dilarang; box '
                'subtitle light/subtle, subtitle tetap wajib '
                '(shot-rules prolog)' % (bid, kunci, nilai))

    # --- tahun merah saat berganti ----------------------------------
    tahun, _ = _ambil(beat, shot, 'tahun', 'tahun_layar', 'year')
    sebelum, _ = _ambil(beat, shot, 'tahun_sebelum', 'tahun_prev',
                        'year_prev')
    berganti, _ = _ambil(beat, shot, 'tahun_berganti', 'year_changed')
    warna_tahun, ada_warna = _ambil(
        beat, shot, 'warna_tahun', 'tahun_warna', 'chip_tahun_warna',
        'tahun_fill', 'year_color')
    if ada_warna and warna_tahun and not _merah(warna_tahun):
        add('tahun_merah',
            '%s: warna tahun %r bukan merah; tahun pop-up merah, '
            'bukan fill hitam (shot-rules prolog)'
            % (bid, warna_tahun))
    elif (berganti is True or (tahun is not None and sebelum is not None
                               and str(tahun) != str(sebelum))) \
            and not _merah(warna_tahun):
        add('tahun_merah',
            '%s: tahun berganti %r -> %r tanpa pop-up merah '
            'dinyatakan (warna_tahun=merah wajib saat berganti)'
            % (bid, sebelum, tahun))

    # --- landmark / jangkar lokasi ----------------------------------
    if peta:
        jangkar, ada_jangkar = _ambil(beat, shot, 'jangkar_lokasi',
                                      'landmark')
        if not ada_jangkar or not isinstance(jangkar, dict) \
                or not str(jangkar.get('nama') or '').strip() \
                or str(jangkar.get('jenis') or '').strip().lower() \
                not in JENIS_JANGKAR:
            add('landmark',
                '%s: beat peta tanpa jangkar_lokasi{nama, jenis '
                '%s} terbaca; zoom tidak berhenti di lahan kosong '
                'tanpa landmark (environment §1B)'
                % (bid, '|'.join(JENIS_JANGKAR)))
        elif jangkar.get('cara_baca') and str(
                jangkar['cara_baca']).strip().lower() not in (
                'berlabel', 'bentuk'):
            add('landmark',
                '%s: jangkar_lokasi.cara_baca %r bukan '
                'berlabel|bentuk' % (bid, jangkar.get('cara_baca')))

    # --- furniture per zoom: kompas/inset/legend/scale --------------
    for jenis, sifat in _furniture(beat, shot):
        if jenis in ('scale-bar', 'scale_bar'):
            add('furniture_zoom',
                '%s: scale bar dicabut [LOCKED Skipper 2026-12-26]'
                % bid)
        elif jenis == 'kompas' and not world:
            add('furniture_zoom',
                '%s: kompas di frame_km %s level %s; kompas world '
                'saja lalu fade saat zoom mendekat (environment '
                '§1A)' % (bid, frame_km, level))
        elif jenis in ('inset', 'legend'):
            if visual == 'data_sheet' and jenis == 'inset':
                continue  # inset anchor data sheet, permukaan lain
            if not war_micro:
                add('furniture_zoom',
                    '%s: %s di level %s frame_km %s; inset/legend '
                    'kondisional war/micro saja sebentar sesudah '
                    'cut lalu fade, bukan di zoom kontinu/world '
                    '(environment §1A)' % (bid, jenis, level, frame_km))
            elif 'permanen' in sifat and not any(
                    w in sifat for w in ('bukan permanen',
                                         'tidak permanen',
                                         'non-permanen')):
                add('furniture_zoom',
                    '%s: %s war/micro permanen; inset/legend '
                    'kondisional sebentar sesudah cut lalu fade '
                    '(§1A)' % (bid, jenis))
            elif not any(w in sifat for w in ('sementara', 'fade',
                                              'sebentar')):
                add('furniture_zoom',
                    '%s: %s war/micro tanpa sifat sementara/fade '
                    'dinyatakan; inset/legend kondisional bukan '
                    'permanen (§1A)' % (bid, jenis))
    legend_rows, ada_legend = _ambil(beat, shot, 'legend')
    if ada_legend and _daftar(legend_rows) and not war_micro \
            and visual != 'data_sheet':
        # field legend[] baris legenda; furniture legend sudah di atas
        if 'legend' not in [j for j, _ in _furniture(beat, shot)]:
            add('furniture_zoom',
                '%s: baris legend di level %s; legend kondisional '
                'war/micro saja, world/kontinu tanpa legend (§1A)'
                % (bid, level))
    return out
