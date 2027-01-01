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
  [{negara,rgb,model,tint,border,garis_temu,reveal,giliran,
  hilang_setelah_detik}] opsi C (reveal sesudah-kamera-settle,
  giliran bergantian-sesuai-vo, hilang 2-5 detik; level dunia
  tint saja tanpa border); kosong/bukan rgb/model-tint-border-
  garis_temu-reveal-giliran-hilang salah/
  biru laut/ΔE CIE76 pigmen
  < 35 terhadap ramp darat/sea/inti sungai v4 FAIL. Ambang +
  konstanta acuan satu definisi di environment
  creator/scripts/wash_warna.py (dipakai gate ini dan 04
  shotplan_check; ambang 35 operasionalisasi checker bukan
  angka Skipper, pigmen deklarasi yang diukur bukan blend
  tint 0,20).
- inventaris_aset per beat menutup semua kategori raw-asset
  (diturunkan dari folder skill/03-raw-asset ber-SKILL.md).
- flag_anakronistik: beat periode 1251-1264 mereferensi flag
  negara modern/formable pasca-periode (USA/AUS/CAN/MEX dst,
  daftar tolak eksplisit 49 tag satu definisi flag
  flag_periode.py) = FAIL [vonis Skipper 2026-12-28 18:42
  "Perbaiki"]; rentang dibaca dari header/data episode
  (flag_periode.rentang_episode), bukan khusus Baghdad; beat
  tanpa tahun tetap digate, tahun di luar rentang membebaskan.
- tile prolog Rel Timeline = world map, bukan still.
- environment <=5% layar, subtitle light (bukan fill hitam),
  chip tahun code §1O: blip merah 0,6 detik hanya saat tahun
  berganti, tahun tetap parchment (merah tetap FAIL, fill
  hitam FAIL), landmark/jangkar lokasi
  terbaca tiap zoom.
- kompas world saja; inset/legend kondisional war/micro saja
  (sementara lalu fade), bukan permanen, bukan di kontinu.
- layer_peta [LOCKED Skipper 2026-12-27 17:23, environment
  §1N]: beat peta wajib deklarasi_layer urutan kanonik
  base-map -> base-wash -> wash-area-aktif opsi C ->
  sungai-jalan -> pin-kota -> troop-banner -> label ->
  furniture -> chip-tahun -> subtitle; hilang/duplikat/
  asing/tertukar FAIL. Satu definisi environment
  creator/scripts/layer_peta.py.
- label_font [Skipper 2026-12-27 17:19]: beat peta zoom
  dekat/label tampil wajib deklarasi_label per kelas §1H
  (font Cormorant SC/Italianno + ukuran px dynamic, kota
  kecil ref daftar kota terkunci/koordinat+peran, sungai "Nama R.");
  chip sans kecil = FAIL.
- empat gate prolog cacat [LOCKED Skipper 2026-12-27 16:31
  WIB] ("Perbaiki dong. Buat aturan qc juga tentang ini.
  Jangan sampai lolos qc"): wash_bentuk (highlight lokasi
  wash wajib poligon polity Cliopatria, elips/skematik/
  lingkaran FAIL), furniture_tunggal (chip tahun tepat 1;
  subtitle satu pada satu waktu — daftar kartu detik tetap
  subtitle_kartu[] boleh berganti di dalam beat, dua tampil
  bersamaan FAIL), sfx_terpasang (cue SFX
  direncanakan wajib terpasang, atau alasan tanpa SFX
  eksplisit), transisi_timing_vo (zoom/match-zoom menyatu
  jendela VO beat; cut bersih bebas timing). Skema beat
  persisnya di creator/video-qa-rules.md.
- lima vonis terkunci Skipper 2026-12-28 07:03 WIB
  "Kunci kelimanya sesuai saranmu": (1) fps ep2+ wajib 24
  (konstanta tunggal model_30s.FPS_KANONIK), (2)
  jalur_renderer ep2+ wajib "render_frame_peta.py" (engine
  v1 riwayat/ep1 saja), (3) subtitle_dibakar_di wajib
  "07-assembly" dan segmen 05 subtitle_terbakar:false
  kecuali mode_uji:true (pratinjau UJI), (4) wash hilang
  dihitung sejak wash penuh: hilang_mulai_detik >=
  penuh_detik + durasi tampil minimum existing, (5) mask
  status_kunci:"TEST" + banner status_kunci:"UJI", keduanya
  belum dikunci, klaim terkunci FAIL. Ceknya satu definisi
  bersama model_30s.cek_lima_vonis (gate 04+08), gate di
  sini "lima_vonis"; field header kontrak 04 yang diulang
  di beat/shot dinilai, beat tanpa field lima vonis tidak
  dinilai ulang di sini (header dinilai gate 04/manifest).
- rel_prolog: urutan rel prolog wajib persis
  ["rel-thumbnail", "rel-timeline", "match-zoom-tile-prolog",
  "world-non-wash"] [LOCKED Skipper 2026-12-27 prolog: Rel
  Thumbnail -> Rel Timeline (tile prolog = world map) ->
  match-zoom -> world map non-wash]. Beat/deklarasi prolog
  atau rel (rel-thumbnail/rel-timeline/match-zoom; transisi
  rel-fullscreen antarblok bukan urutan prolog) tanpa
  urutan_prolog, urutan salah/kurang, tile_prolog bukan
  world-map (atau tidak dinyatakan), dan bukti segmen prolog
  yang deklarasinya tidak memuat fase rel-thumbnail +
  rel-timeline + match-zoom = FAIL (frame bukti tanpa rel
  FAIL). Field dibaca toleran bentuk dari beat maupun
  deklarasi render bersarang: urutan_prolog (daftar fase,
  daftar objek fase, atau string berpisah >/,/;),
  rel_prolog{fase, tile_prolog}.
- tepi_panel: tepi panel terlihat = FAIL [perintah Skipper].
  Deklarasi/info sekuens tepi_panel{maks_gradien_coverage,
  status} (disediakan lane blend) dinilai di mana pun
  dinyatakan: status bukan pass FAIL, maks_gradien_coverage
  (fraksi 0-1) di atas ambang checker
  TEPI_PANEL_MAKS_GRADIEN_COVERAGE FAIL — angka checker,
  bukan angka Skipper. Beat sekuens zoom kontinu tanpa
  deklarasi tepi_panel = FAIL NOT MEASURED (temuan gate,
  bukan lolos diam-diam): tanpa ukur lane blend, tepi panel
  tidak terbukti tidak terlihat.
- skema kanonik 04-08 (review Opus P0-5/P0-7, 2026-12-28;
  rumah tertulis manifest-contract.md 04): gate model 30s
  hanya zoom kontinu (war/micro tanpa deklarasi 30s lolos);
  environment dibaca dari environment_overlay kanonik
  (environment_persen alias deprecated), banner dari
  pasukan[].banner.layer1_ref/layer2_ref (banner[].layer1/
  layer2 deprecated). Cek deklarasi 30s, kartu subtitle,
  persen overlay, banner dua layer, dan ambang merah satu
  definisi bersama gate 04 di environment model_30s.py.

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
    from layer_peta import cek_deklarasi_layer as _cek_deklarasi_layer
    from renderer_opsi_c import cek_piksel_opsi_c as _cek_piksel_opsi_c
    from model_30s import (cek_model_30s_beat as _cek_model_30s_beat,
        cek_kartu_subtitle as _cek_kartu_subtitle,
        merah_rgb as _merah_rgb,
        persen_environment_overlay as _persen_overlay,
        ENV_OVERLAY_MAKS_PERSEN as _ENV_MAKS_PERSEN,
        cek_banner_dua_layer as _cek_banner,
        SPAN_WORLD_ROBINSON_MIN as _SPAN_WORLD_MIN,
        cek_rasio_upscale_zoom as _cek_upscale,
        cek_kontinuitas_zoom as _cek_kontinuitas,
        cek_timing_furniture as _cek_timing_furniture,
        cek_satu_proyeksi_zoom as _cek_satu_proyeksi,
        cek_rel_satu_proyeksi as _cek_rel_satu_proyeksi,
        cek_sonnet_1_9 as _cek_sonnet_1_9,
        AMBANG_GRADIEN_COVERAGE_TEPI_PANEL as _AMBANG_TEPI_PANEL)
except ImportError:  # salinan di luar layout repo: gagal tertutup
    def _cek_deklarasi_wash(deklarasi, negara_wash, normalisasi=None,
                            frame_km=None):
        if negara_wash or deklarasi is not None:
            return ['wash_warna.py (environment §1M) tidak '
                    'ditemukan; ΔE pigmen wash NOT MEASURED, '
                    'beat ber-wash tidak lolos tanpa ukur']
        return []

    def _cek_piksel_opsi_c(*a, **k):
        return ['renderer_opsi_c.py (environment §1M) tidak '
                'ditemukan; piksel wash NOT MEASURED']

    def _cek_model_30s_beat(zoom_jenis, model_acuan, deklarasi,
                            frame_km=None):
        if str(zoom_jenis or '').strip().lower() in ('war', 'micro'):
            return []
        return ['model_30s.py (environment §1O) tidak tersedia; '
                'gagal tertutup']

    def _cek_kartu_subtitle(kartu):
        return ['model_30s.py tidak tersedia; kartu subtitle '
                'satu-pada-satu-waktu NOT MEASURED']

    def _merah_rgb(rgb):
        return False

    def _persen_overlay(overlay):
        return None, ['model_30s.py tidak tersedia; '
                      'environment_overlay NOT MEASURED']

    _ENV_MAKS_PERSEN = 5.0
    _AMBANG_TEPI_PANEL = 0.08
    _SPAN_WORLD_MIN = 180.0

    def _cek_sonnet_1_9(**kw):
        return ['model_30s.py tidak tersedia; Sonnet 1-9 NOT MEASURED']

    def _cek_rel_satu_proyeksi(rel, panel_berikut=None):
        return ['model_30s.py tidak tersedia; seam '
                'proyeksi P-R NOT MEASURED']

    def _cek_upscale(panel):
        return ['model_30s.py tidak tersedia; rasio '
                'upscale zoom NOT MEASURED']

    def _cek_banner(pasukan=None, banner_lama=None,
                    banner_tampil=False):
        return ['model_30s.py tidak tersedia; banner dua '
                'layer NOT MEASURED'] if banner_tampil else []
    def _cek_deklarasi_layer(deklarasi):
        return ['layer_peta.py (environment §1N) tidak '
                'ditemukan; urutan layer NOT MEASURED, beat '
                'peta tidak lolos tanpa ukur']

try:
    from model_30s import (cek_lima_vonis as _cek_lima_vonis,
        cek_layar_beku as _cek_layar_beku,
        FPS_KANONIK as _FPS_KANONIK)
except ImportError:  # cek bersama lane B belum ada: gagal tertutup
    _FPS_KANONIK = None

    def _cek_layar_beku(detik, nama=''):
        return ['model_30s.cek_layar_beku tidak tersedia']

    def _cek_lima_vonis(deklarasi, episode=2, mask_tampil=False,
                        banner_tampil=False):
        return ['model_30s.cek_lima_vonis tidak tersedia; '
                'lima vonis terkunci 2026-12-28 NOT MEASURED, '
                'deklarasi lima vonis tidak lolos tanpa cek '
                'bersama']

# Flag anakronistik beat periode 1251-1264 (vonis Skipper
# 2026-12-28 18:42 "Perbaiki"): daftar tolak eksplisit satu
# definisi flag creator/scripts/flag_periode.py, diimpor gate
# ini dan 04 shotplan_check — jangan salin daftarnya.
_FLAG_DIR = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..',
    '03-raw-asset', 'flag', 'creator', 'scripts'))
if os.path.isdir(_FLAG_DIR) and _FLAG_DIR not in sys.path:
    sys.path.insert(0, _FLAG_DIR)
try:
    from flag_izin import cek_flag as _cek_flag_izin_mentah
except ImportError:  # gagal tertutup
    def _cek_flag_izin_mentah(obj, basis=()):
        return ['flag_izin.py tidak ditemukan; NOT MEASURED, beat '
                'tidak lolos tanpa cek bersama']
try:
    from flag_periode import BATAS_DAFTAR as _BATAS_FLAG
    from flag_periode import cek_flag_anakronistik as _cek_flag_anakronistik
    from flag_periode import rentang_episode as _rentang_episode
except ImportError:  # salinan di luar layout repo: gagal tertutup
    def _cek_flag_anakronistik(beat, header=None,
                               anggapan_periode=False):
        return ['flag_periode.py (flag anakronistik periode '
                '1251-1264) tidak ditemukan; NOT MEASURED, '
                'beat tidak lolos tanpa cek bersama']

    _BATAS_FLAG = 1264

    def _rentang_episode(beat, header=None):
        return None

# Rentang tahun episode dari profil episode (buat_blok), bukan
# anggapan episode Baghdad.
sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..',
    '04-shot-plan', 'story-and-shots', 'review-qc', 'scripts')))
from aturan_episode import profil_episode as _profil_episode  # noqa: E402
from aturan_episode import flag_tak_terukur  # noqa: E402,F401


def _flag_periode_beat(beat, shot, plan=None):
    """Temuan flag anakronistik menurut episode beat/shot/plan
    (tanpa "episode" = episode 2)."""
    nyata = {}
    for sumber in (plan, shot, beat):
        if isinstance(sumber, dict):
            nyata.update({k: sumber[k] for k in (
                'episode', 'episode_id', 'tahun_episode')
                if sumber.get(k) is not None})
    header = dict(nyata)
    th = _profil_episode(nyata).get('tahun_episode')
    if th:
        header.setdefault('tahun_episode', th)
    rentang = _rentang_episode(beat, header)
    # rentang tidak diketahui = tetap digate (gagal tertutup)
    return _cek_flag_anakronistik(
        beat, header,
        anggapan_periode=rentang is None or rentang[1] <= _BATAS_FLAG)

SEA_PALET_V4 = (204, 195, 169)
SEA_BIRU_SUPERSEDED = (172, 199, 217)
RESEP_BASE_SAH = 'palet-v4'
WORLD_FRAME_KM_MIN = 8000  # frame world penuh; di bawahnya kontinu dekat
JENIS_JANGKAR = ('laut', 'sungai', 'pegunungan', 'danau',
                 'garis-pantai', 'kota-berlabel',
                 'wilayah-berlabel', 'inset')
VISUAL_PETA = ('world', 'kontinu', 'peta', 'map', 'war', 'micro')
# [LOCKED Skipper 2026-12-27 16:31] bentuk highlight wash yang
# bukan poligon polity: FAIL walau deklarasi lain lengkap.
BENTUK_WASH_TERLARANG = ('elips', 'ellipse', 'elliptical',
                         'skematik', 'schematic', 'lingkaran',
                         'circle', 'circular', 'oval')
# [LOCKED Skipper 2026-12-27 prolog] urutan rel prolog persis;
# tile prolog = world map supaya match-zoom natural, sesudahnya
# world map non-wash.
# Penutup world-non-wash hanya bila beat berikutnya peta (rel_blok.py).
_URUTAN_PEMBUKA = ['rel-timeline', 'match-zoom-tile-blok',
                   'buka-still-landscape', 'still-layar-penuh',
                   'world-non-wash']
URUTAN_REL_PROLOG = ('rel-thumbnail', 'rel-timeline',
                     'match-zoom-tile-prolog', 'world-non-wash')
# Fase rel yang wajib termuat deklarasi bukti segmen prolog
# (frame bukti tanpa rel = FAIL).
FASE_REL_BUKTI_PROLOG = URUTAN_REL_PROLOG[:3]
# Ambang checker (BUKAN angka Skipper): maks_gradien_coverage
# tepi_panel adalah fraksi 0-1 cakupan tepi panel yang
# gradiennya terdeteksi lane blend; di atas ambang bersama
# model_30s.AMBANG_GRADIEN_COVERAGE_TEPI_PANEL (0,08, feather
# 24px lane blend; satu rumah angka, jangan salin) tepi panel
# dinilai terlihat = FAIL [perintah Skipper]. Angka checker,
# bukan angka Skipper.
TEPI_PANEL_MAKS_GRADIEN_COVERAGE = _AMBANG_TEPI_PANEL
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


def _cek_bukti_piksel(bukti, deklarasi_wash, frame_km=None):
    """Gate wash_piksel: deklarasi opsi C diikat piksel render.

    bukti_piksel beat: {frame, base, mask:{negara:path},
    sungai?, label?} path PNG relatif cwd/repo. Dinyatakan
    tapi tak terbaca = FAIL tertutup, bukan lolos diam.
    """
    if not isinstance(bukti, dict):
        return ['bukti_piksel %r bukan objek {frame, base, '
                'mask:{negara:path}} (renderer opsi C §1M)'
                % (bukti,)]
    try:
        import numpy as _np
        from PIL import Image as _Image
    except ImportError:
        return ['numpy/PIL tidak ada; piksel wash NOT MEASURED']
    akar = [os.getcwd(), os.path.normpath(os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        '..', '..', '..', '..', '..'))]

    def muat(path, mode):
        for a in akar:
            fp = path if os.path.isabs(path) else os.path.join(a, path)
            if os.path.isfile(fp):
                return _np.asarray(_Image.open(fp).convert(mode))
        raise IOError(path)

    try:
        frame = muat(str(bukti.get('frame') or ''), 'RGB')
        base = muat(str(bukti.get('base') or ''), 'RGB')
        rgb_dari = {str(e.get('negara') or '').lower(): e.get('rgb')
                    for e in (deklarasi_wash or [])
                    if isinstance(e, dict)}
        areas = []
        for negara, path in (bukti.get('mask') or {}).items():
            areas.append({'negara': negara,
                          'rgb': rgb_dari.get(str(negara).lower()),
                          'mask': muat(str(path), 'L') > 127})
        sungai = muat(str(bukti['sungai']), 'L') > 127 \
            if bukti.get('sungai') else None
        label = muat(str(bukti['label']), 'RGBA') \
            if bukti.get('label') else None
    except Exception as e:
        return ['bukti_piksel tidak terbaca (%s); piksel wash '
                'NOT MEASURED, tidak lolos diam (§1M)' % e]
    if not areas:
        return ['bukti_piksel tanpa mask negara; piksel wash '
                'NOT MEASURED (§1M)']
    return _cek_piksel_opsi_c(frame, base, areas,
                              sungai_mask=sungai,
                              label_rgba=label,
                              frame_km=frame_km)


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
        # Ambang satu konstanta bersama gate 04 (model_30s).
        return _merah_rgb(rgb)
    return str(v or '').strip().lower() in ('merah', 'red', 'pop-up-merah',
                                            'popup-merah', 'tahun-merah')


def _gelap(v):
    rgb = _warna(v)
    if rgb:
        return sum(rgb) / 3.0 < 100
    return str(v or '').strip().lower() in (
        'hitam', 'black', 'fill-hitam', 'box-hitam', 'gelap', 'dark')


def _parchment(v):
    """Chip tahun biasa §1O: fill parchment (248,235,203) /
    krem terang, atau kata parchment/krem/cream."""
    rgb = _warna(v)
    if rgb:
        return sum(rgb) / 3.0 >= 200 and min(rgb) >= 170
    return str(v or '').strip().lower() in (
        'parchment', 'krem', 'cream', 'parchment-krem')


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


def _kumpul_field(sumber, kunci_dicari, _dalam=0, _sudah=None):
    """[(kunci, nilai)] semua kemunculan kunci_dicari di dict/
    list bersarang (beat, shot, deklarasi_render, info_sekuens,
    bukti, ...), toleran bentuk wadah. Kedalaman dibatasi dan
    siklus dict dijaga supaya deklarasi karangan tidak
    menggantung gate."""
    if _sudah is None:
        _sudah = set()
    out = []
    if _dalam > 6 or id(sumber) in _sudah:
        return out
    if isinstance(sumber, dict):
        _sudah.add(id(sumber))
        for k, v in sumber.items():
            if k in kunci_dicari and v is not None:
                out.append((k, v))
            out += _kumpul_field(v, kunci_dicari, _dalam + 1,
                                 _sudah)
    elif isinstance(sumber, (list, tuple)):
        _sudah.add(id(sumber))
        for v in sumber:
            out += _kumpul_field(v, kunci_dicari, _dalam + 1,
                                 _sudah)
    return out


def _teks_nilai(v, _dalam=0):
    """Semua string di nilai bersarang, digabung spasi."""
    if _dalam > 6:
        return ''
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        return ' '.join(_teks_nilai(x, _dalam + 1)
                        for x in v.values())
    if isinstance(v, (list, tuple)):
        return ' '.join(_teks_nilai(x, _dalam + 1) for x in v)
    return ''


def _norm_token(v):
    return re.sub(r'-+', '-', str(v or '').strip().lower()
                  .replace('_', '-').replace(' ', '-'))


_ALIAS_FASE_REL = {
    'match-zoom': 'match-zoom-tile-prolog',
    'matchzoom': 'match-zoom-tile-prolog',
    'match-zoom-tile': 'match-zoom-tile-prolog',
    'world-nonwash': 'world-non-wash',
    'non-wash-world': 'world-non-wash',
    'world-tanpa-wash': 'world-non-wash',
}


def _fase_rel(v):
    """Nama fase rel ternormalisasi dari string/objek fase."""
    if isinstance(v, dict):
        v = (v.get('fase') or v.get('nama') or v.get('jenis')
             or v.get('id') or v.get('peran'))
    nama = _norm_token(v)
    return _ALIAS_FASE_REL.get(nama, nama)


def _urutan_fase_rel(v):
    """Daftar fase ternormalisasi dari deklarasi urutan toleran
    bentuk: daftar string/objek, string berpisah > -> , ;,
    atau objek {fase|urutan|urutan_prolog: ...}. None bila
    bentuknya bukan urutan yang bisa dibaca."""
    if isinstance(v, dict):
        for k in ('urutan_prolog', 'urutan', 'fase_urutan',
                  'fase'):
            if k in v:
                return _urutan_fase_rel(v[k])
        return None
    if isinstance(v, str):
        bagian = [b for b in re.split(r'>|->|→|,|;', v)
                  if b.strip()]
        return [_fase_rel(b) for b in bagian] or None
    if isinstance(v, (list, tuple)):
        return [_fase_rel(b) for b in v] or None
    return None


def _tile_norm(v):
    if isinstance(v, dict):
        v = (v.get('jenis') or v.get('nama') or v.get('id')
             or v.get('tile_prolog') or v.get('tile'))
    return _norm_token(v)


def cek_beat_aturan(beat, shot=None, plan=None):
    """[(gate, pesan)] temuan FAIL aturan 2026-12-27 untuk satu
    beat. shot = shot induk bila beat bersarang (field shot
    menjadi cadangan deklarasi beat). plan = header plan, hanya untuk
    episode cek flag."""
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

    # --- urutan layer peta §1N --------------------------------------
    if peta:
        dl_layer, _ada_layer = _ambil(beat, shot, 'deklarasi_layer')
        for pesan in _cek_deklarasi_layer(
                dl_layer if _ada_layer else None):
            add('layer_peta', '%s: %s' % (bid, pesan))

    # --- model acuan prolog 30s manual §1O --------------------------
    # P0-5: hanya zoom kontinu yang kena gate model 30s;
    # war/micro tanpa deklarasi 30s lolos (cek bersama gate
    # 04 di model_30s.cek_model_30s_beat; level world = ujung
    # zoom kontinu). Kontinu tanpa deklarasi lengkap FAIL.
    if peta:
        _ma, _ada_ma = _ambil(beat, shot, 'model_acuan')
        _dm, _ada_dm = _ambil(beat, shot, 'deklarasi_model_30s')
        for pesan in _cek_model_30s_beat(
                level, _ma if _ada_ma else None,
                _dm if _ada_dm else None, frame_km):
            add('model_30s', '%s: %s' % (bid, pesan))
        _cek_sonnet, _ada_sonnet = _ambil(beat, shot, 'cek_sonnet_1_9')
        if _ada_sonnet and _cek_sonnet:
            def _v(kunci):
                v, ada = _ambil(beat, shot, kunci)
                return v if ada else None
            for pesan in _cek_sonnet_1_9(
                    labels=_v('labels'), pins=_v('pin'),
                    panel=_v('panel'),
                    wash=(_v('deklarasi_warna') or {}).get('wash'),
                    subtitle_kartu=_v('subtitle_kartu'),
                    chip=_v('chip_tengah') or _v('chip'),
                    world_furniture=_v('world_furniture'),
                    artefak=_v('artefak_sambungan'),
                    wajib_tanggal=bool(_v('chip_tanggal_wajib')),
                    data_blok=_v('data_blok')):
                add('sonnet_1_9', '%s: %s' % (bid, pesan))
        # Banner dua layer skema kanonik 04:
        # pasukan[].banner.layer1_ref/layer2_ref; field atas
        # banner[].layer1/layer2 alias deprecated. Deklarasi
        # wajib bila banner tampil (furniture/wujud banner).
        _pasukan, _ada_pasukan = _ambil(beat, shot, 'pasukan')
        _bn, _ada_bn = _ambil(beat, shot, 'banner')
        _furn_nama = {j for j, _s in _furniture(beat, shot)}
        _banner_tampil = 'banner' in _furn_nama or bool(_bn) or (
            isinstance(_pasukan, list) and any(
                isinstance(p, dict) and p.get('wujud') == 'banner'
                for p in _pasukan))
        for pesan in _cek_banner(
                pasukan=_pasukan if _ada_pasukan else None,
                banner_lama=_bn if _ada_bn else None,
                banner_tampil=_banner_tampil):
            add('banner_layer', '%s: %s' % (bid, pesan))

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
        for pesan in _cek_deklarasi_wash(deklarasi_wash, wash,
                                        frame_km=frame_km):
            add('wash_warna', '%s: %s' % (bid, pesan))
        # --- deklarasi terikat piksel render (renderer opsi C) --
        bukti, ada_bukti = _ambil(beat, shot, 'bukti_piksel')
        if ada_bukti:
            for pesan in _cek_bukti_piksel(bukti, deklarasi_wash,
                                          frame_km):
                add('wash_piksel', '%s: %s' % (bid, pesan))
        # --- label/font/kota kecil §1H [Skipper 17:19] -------
        _LABEL = {
            'negara': ('cormorant sc', 34, 44),
            'kota-penting': ('cormorant sc', 40, 48),
            'kota-cerita': ('italianno', 52, 60),
            'kota-tambahan': ('italianno', 46, 50),
            'geografi': ('cormorant sc', 26, 30),
            'pegunungan': ('cormorant sc', 26, 30),
            'sungai': ('italianno', 40, 46),
            'laut': ('cormorant sc', 32, 36),
            'danau': ('cormorant sc', 26, 36)}
        dl, ada_dl = _ambil(beat, shot, 'deklarasi_label')
        furn_nama = {j for j, _s in _furniture(beat, shot)}
        perlu_label = bool(furn_nama & {'label-wilayah',
            'label-kota', 'label-sungai', 'label-negara'}) or (
            visual in ('world', 'kontinu', 'peta', 'map')
            and frame_km and frame_km < 3000)
        if perlu_label and not ada_dl:
            add('label_font', '%s: deklarasi_label tidak '
                'dinyatakan; label/font/kota kecil wajib '
                'dideklarasikan per kelas environment §1H '
                '(Cormorant SC+Italianno, ukuran dynamic, '
                'kota ref daftar kota terkunci) [Skipper 2026-12-27 '
                '17:19]' % bid)
        elif ada_dl:
            if not isinstance(dl, list) or not dl:
                add('label_font', '%s: deklarasi_label %r '
                    'bukan daftar entri label §1H' % (bid, dl))
            else:
                for e in dl:
                    if not isinstance(e, dict):
                        add('label_font', '%s: entri label %r '
                            'bukan objek {kelas,teks,font,'
                            'ukuran_px}' % (bid, e)); continue
                    kelas = str(e.get('kelas') or '').lower()
                    teks = str(e.get('teks') or '')
                    font = str(e.get('font') or '').lower()
                    uk = e.get('ukuran_px') if _angka(e.get('ukuran_px')) else None
                    if str(e.get('bentuk') or '').lower() in (
                            'chip', 'kotak', 'boxed'):
                        add('label_font', '%s: label %r bentuk '
                            'chip/kotak dilarang; label map §1H '
                            'teks di atas parchment, bukan chip '
                            'sans kecil' % (bid, teks))
                    if kelas not in _LABEL:
                        add('label_font', '%s: kelas label %r '
                            'tidak dikenal §1H %s'
                            % (bid, kelas, sorted(_LABEL)))
                        continue
                    f_wajib, uk_min, uk_max = _LABEL[kelas]
                    if f_wajib not in font:
                        add('label_font', '%s: label %s %r font '
                            '%r, wajib %s (§1H terkunci '
                            'Cormorant SC+Italianno)'
                            % (bid, kelas, teks, e.get('font'),
                               f_wajib.title()))
                    if uk is None or not (uk_min <= uk <= uk_max):
                        add('label_font', '%s: label %s %r '
                            'ukuran_px %r di luar %d-%d px '
                            'dynamic §1H @1080p'
                            % (bid, kelas, teks,
                               e.get('ukuran_px'), uk_min, uk_max))
                    if kelas.startswith('kota-') and not (
                            e.get('ref_daftar87') is True or
                            (isinstance(e.get('koordinat'), list)
                             and len(e['koordinat']) == 2
                             and e.get('peran'))):
                        add('label_font', '%s: kota kecil %r '
                            'tanpa ref_daftar87 atau '
                            'koordinat+peran; kota tampil dari '
                            'daftar kota terkunci terkunci (§1G/§1H)'
                            % (bid, teks))
                    if kelas == 'sungai' and not teks.endswith(' R.'):
                        add('label_font', '%s: label sungai %r '
                            'wajib format "Nama R." (§1H)'
                            % (bid, teks))
        # --- bentuk wash: poligon polity, bukan elips skematik --
        # [LOCKED Skipper 2026-12-27 16:31] kilasan prolog
        # P08-P17 wash elips skematik belum zoom per lokasi.
        hl, ada_hl = _ambil(beat, shot, 'highlight_lokasi')
        if ada_hl and not isinstance(hl, dict):
            add('wash_bentuk',
                '%s: highlight_lokasi %r bukan objek '
                '{jenis, bentuk_wash, sumber, polity} '
                '[LOCKED Skipper 2026-12-27 16:31]' % (bid, hl))
            hl = {}
        hl = hl if isinstance(hl, dict) else {}
        jenis_hl = str(hl.get('jenis') or '').strip().lower() \
            .replace('_', '-').replace(' ', '-')
        bentuk_hl = str(hl.get('bentuk_wash') or hl.get('bentuk')
                        or '').strip().lower() \
            .replace('_', '-').replace(' ', '-')
        if bentuk_hl in BENTUK_WASH_TERLARANG:
            add('wash_bentuk',
                '%s: bentuk_wash %r dilarang; highlight lokasi '
                'wash wajib poligon polity dari Cliopatria, '
                'bukan elips/skematik/lingkaran '
                '[LOCKED Skipper 2026-12-27 16:31]'
                % (bid, bentuk_hl))
        if wash:
            if not ada_hl:
                add('wash_bentuk',
                    '%s: beat peta ber-wash %s tanpa '
                    'highlight_lokasi; wajib '
                    'highlight_lokasi{jenis:"poligon-polity", '
                    'bentuk_wash:"poligon", sumber:"Cliopatria '
                    '...", polity} [LOCKED 2026-12-27 16:31]'
                    % (bid, wash))
            elif jenis_hl != 'poligon-polity':
                add('wash_bentuk',
                    '%s: ber-wash %s tetapi highlight_lokasi.jenis '
                    '%r bukan "poligon-polity" (tanpa-wash hanya '
                    'sah bila memang tanpa wash)'
                    % (bid, wash, jenis_hl or None))
            else:
                if bentuk_hl != 'poligon' \
                        and bentuk_hl not in BENTUK_WASH_TERLARANG:
                    add('wash_bentuk',
                        '%s: highlight_lokasi.bentuk_wash %r bukan '
                        '"poligon"' % (bid, bentuk_hl or None))
                sumber_hl = str(hl.get('sumber') or '').strip()
                if not sumber_hl:
                    add('wash_bentuk',
                        '%s: highlight_lokasi poligon tanpa sumber; '
                        'sumber poligon polity wajib dinyatakan '
                        '(Cliopatria)' % bid)
                elif 'cliopatria' not in sumber_hl.lower():
                    add('wash_bentuk',
                        '%s: highlight_lokasi.sumber %r bukan '
                        'Cliopatria; poligon polity wash dari '
                        'Cliopatria [LOCKED 2026-12-27 16:31]'
                        % (bid, sumber_hl))
                polity = hl.get('polity')
                if isinstance(polity, (list, tuple)):
                    polity_ada = any(str(p).strip() for p in polity)
                else:
                    polity_ada = bool(
                        polity is not None
                        and str(polity).strip())
                if not polity_ada:
                    add('wash_bentuk',
                        '%s: highlight_lokasi poligon tanpa polity; '
                        'polity pemilik poligon wajib dinyatakan'
                        % bid)
        elif ada_hl:
            if jenis_hl == 'tanpa-wash-poligon-tidak-ada':
                if not str(hl.get('alasan') or '').strip():
                    add('wash_bentuk',
                        '%s: tanpa wash karena poligon tidak ada '
                        'tanpa alasan; sah hanya '
                        'jenis="tanpa-wash-poligon-tidak-ada" + '
                        'alasan eksplisit' % bid)
            elif jenis_hl == 'poligon-polity':
                add('wash_bentuk',
                    '%s: highlight_lokasi poligon-polity dinyatakan '
                    'tetapi wash/mask kosong; deklarasi highlight '
                    'dan wash harus sama (isi mask negara VO/event '
                    'atau jenis tanpa-wash-poligon-tidak-ada+alasan)'
                    % bid)
            else:
                add('wash_bentuk',
                    '%s: highlight_lokasi.jenis %r tidak sah; '
                    '"poligon-polity" (ber-wash) atau '
                    '"tanpa-wash-poligon-tidak-ada"+alasan '
                    '(tanpa wash)' % (bid, jenis_hl or None))
        else:
            # Klaim tanpa wash karena poligon tidak ada lewat
            # field lepas tetap wajib bentuk deklarasi di atas.
            for kunci in ('tanpa_wash_alasan', 'alasan_tanpa_wash',
                          'wash_tidak_ada_alasan'):
                nilai, ada = _ambil(beat, shot, kunci)
                if ada and str(nilai or '').strip():
                    add('wash_bentuk',
                        '%s: %s dinyatakan tanpa highlight_lokasi '
                        '{jenis:"tanpa-wash-poligon-tidak-ada", '
                        'alasan}; tanpa wash karena poligon tidak '
                        'ada sah hanya deklarasi itu' % (bid, kunci))

    # Bentuk wash terlarang juga bila dinyatakan di field lepas
    # beat/shot atau highlight beat non-peta: elips tidak boleh
    # bersembunyi di luar highlight_lokasi beat peta.
    for kunci in ('bentuk_wash', 'wash_bentuk'):
        nilai, ada = _ambil(beat, shot, kunci)
        if ada and str(nilai or '').strip().lower() \
                .replace('_', '-').replace(' ', '-') \
                in BENTUK_WASH_TERLARANG:
            add('wash_bentuk',
                '%s: %s %r dilarang; highlight lokasi wash wajib '
                'poligon polity Cliopatria, bukan elips/'
                'skematik/lingkaran [LOCKED Skipper 2026-12-27 '
                '16:31]' % (bid, kunci, nilai))
    if not peta:
        hl_np, ada_hl_np = _ambil(beat, shot, 'highlight_lokasi')
        if ada_hl_np and isinstance(hl_np, dict):
            bentuk_np = str(hl_np.get('bentuk_wash')
                            or hl_np.get('bentuk') or '') \
                .strip().lower().replace('_', '-') \
                .replace(' ', '-')
            if bentuk_np in BENTUK_WASH_TERLARANG:
                add('wash_bentuk',
                    '%s: highlight_lokasi.bentuk_wash %r dilarang; '
                    'wash wajib poligon polity Cliopatria '
                    '[LOCKED Skipper 2026-12-27 16:31]'
                    % (bid, bentuk_np))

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

    # --- flag anakronistik beat periode ---------------------------
    for _pesan in _flag_periode_beat(beat, shot, plan):
        add('flag_anakronistik', '%s: %s' % (bid, _pesan))

    # --- daftar izin flag + flag mentah (vonis 2026-12-28 20:23) ----
    for _pesan in _cek_flag_izin_mentah([beat, shot]):
        add('flag_izin', '%s: %s' % (bid, _pesan))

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
    # Skema kanonik 04: environment_overlay{frame_px,
    # bbox_terburuk[]} dihitung checker (satu definisi
    # model_30s.persen_environment_overlay, sama dengan gate
    # 04). environment_persen angka jadi = alias deprecated,
    # diterima hanya sebagai cadangan; keduanya dinyatakan
    # tetapi beda = FAIL (bukan dua skema diam-diam).
    if peta:
        overlay, ada_overlay = _ambil(beat, shot,
                                      'environment_overlay')
        persen, ada_persen = _ambil(
            beat, shot, 'environment_persen', 'environment_pct',
            'persen_environment', 'environment_screen_pct')
        if not ada_persen and isinstance(inventaris.get('environment'),
                                         dict):
            persen = inventaris['environment'].get('persen')
            ada_persen = persen is not None
        persen_terukur = None
        if ada_overlay:
            persen_terukur, pesan_overlay = _persen_overlay(overlay)
            for pesan in pesan_overlay:
                add('environment_persen', '%s: %s' % (bid, pesan))
        if persen_terukur is not None:
            if ada_persen and _angka(persen) and abs(
                    float(persen) - persen_terukur) > 0.1:
                add('environment_persen',
                    '%s: environment_persen %g (deprecated) beda '
                    'dari environment_overlay terukur %.2f%%; '
                    'satu skema kanonik environment_overlay '
                    '(manifest-contract 04)'
                    % (bid, persen, persen_terukur))
            persen, ada_persen = persen_terukur, True
        if not ada_persen or not _angka(persen):
            add('environment_persen',
                '%s: beat peta tanpa environment_overlay '
                'terukur; environment <=5%% layar wajib '
                'dinyatakan environment_overlay{frame_px, '
                'bbox_terburuk[]} (skema kanonik 04; '
                'environment_persen deprecated)' % bid)
        elif float(persen) > _ENV_MAKS_PERSEN:
            add('environment_persen',
                '%s: environment %.2f%% layar > 5%%; environment '
                'furniture/dressing maks 5%% frame' % (bid, persen))

    # --- subtitle light ---------------------------------------------
    # Bentuk kanonik 04 bersarang deklarasi_warna.subtitle_fill
    # dibaca juga; field lepas subtitle_fill dkk alias lama.
    _fill_subtitle = []
    for kunci in ('subtitle_fill', 'subtitle_box_color',
                  'plaque_color', 'fill_subtitle', 'subtitle_style'):
        nilai, ada = _ambil(beat, shot, kunci)
        if ada:
            _fill_subtitle.append((kunci, nilai))
    for sumber in (beat, shot):
        dw = sumber.get('deklarasi_warna') if isinstance(
            sumber, dict) else None
        if isinstance(dw, dict) and dw.get('subtitle_fill') is not None:
            _fill_subtitle.append(
                ('deklarasi_warna.subtitle_fill',
                 dw['subtitle_fill']))
            break
    for kunci, nilai in _fill_subtitle:
        if _gelap(nilai) or 'hitam' in str(nilai).lower() \
                or 'black' in str(nilai).lower():
            add('subtitle_light',
                '%s: %s %r fill subtitle hitam dilarang; box '
                'subtitle light/subtle, subtitle tetap wajib '
                '(shot-rules prolog)' % (bid, kunci, nilai))

    # --- chip tahun code §1O: blip merah saat berganti, -------
    # --- parchment saat tahun tetap ----------------------------
    tahun, _ = _ambil(beat, shot, 'tahun', 'tahun_layar', 'year')
    sebelum, _ = _ambil(beat, shot, 'tahun_sebelum', 'tahun_prev',
                        'year_prev')
    berganti, _ = _ambil(beat, shot, 'tahun_berganti', 'year_changed')
    warna_tahun, ada_warna = _ambil(
        beat, shot, 'warna_tahun', 'tahun_warna', 'chip_tahun_warna',
        'tahun_fill', 'year_color')
    # Bentuk deklarasi kanonik bersarang deklarasi_warna{
    # tahun_berubah, tahun_fill} (manifest-contract 04).
    for sumber in (beat, shot):
        dw = sumber.get('deklarasi_warna') if isinstance(
            sumber, dict) else None
        if isinstance(dw, dict):
            if berganti is None and isinstance(
                    dw.get('tahun_berubah'), bool):
                berganti = dw['tahun_berubah']
            if not ada_warna and dw.get('tahun_fill') is not None:
                warna_tahun, ada_warna = dw['tahun_fill'], True
    if berganti is True or (tahun is not None
                            and sebelum is not None
                            and str(tahun) != str(sebelum)):
        if not _merah(warna_tahun):
            add('tahun_merah',
                '%s: tahun berganti %r -> %r tanpa blip merah '
                'dinyatakan (chip tahun code §1O: merah 0,6 '
                'detik hanya saat tahun berganti)'
                % (bid, sebelum, tahun))
    elif ada_warna and warna_tahun:
        # Tahun tetap: parchment/null sah; merah menetap dan
        # fill hitam/gelap FAIL.
        if _merah(warna_tahun):
            add('tahun_merah',
                '%s: warna tahun %r merah padahal tahun tetap; '
                'merah hanya blip 0,6 detik saat tahun berganti, '
                'tahun tetap parchment (chip tahun code §1O)'
                % (bid, warna_tahun))
        elif _gelap(warna_tahun) or not _parchment(warna_tahun):
            add('tahun_merah',
                '%s: warna tahun %r bukan parchment; tahun tetap '
                'chip parchment, bukan fill hitam/gelap '
                '(chip tahun code §1O)' % (bid, warna_tahun))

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

    # --- furniture tunggal: chip tahun tepat 1, subtitle -------
    # --- satu pada satu waktu -----------------------------------
    # [LOCKED Skipper 2026-12-27 16:31] chip/subtitle prolog
    # P03-P04 dobel. P0-7: yang dilarang dua subtitle tampil
    # bersamaan; daftar kartu detik tetap subtitle_kartu[]
    # berganti di dalam beat sah (cek bersama model_30s).
    # Pemilik burn-in subtitle = assembly 07 (paket 1 Lane C:
    # executor assemble_ep2.py burn-in sesudah concat, kartu
    # detik tetap verbatim; gate ini hanya jadwal tampil)
    # [LOCKED Skipper
    # 2026-12-28 07:03 vonis 3]; jadwal tampil dicek di sini,
    # pemilik/segmen bersih dicek gate lima_vonis di bawah.
    furn_mentah, _ = _ambil(beat, shot, 'furniture')
    jenis_furn = []
    for item in _daftar(furn_mentah):
        j = item.get('jenis') or item.get('nama') \
            if isinstance(item, dict) else item
        jenis_furn.append(str(j or '').strip().lower()
                          .replace('_', '-').replace(' ', '-'))
    n_sub_furn = sum(1 for j in jenis_furn
                     if j == 'subtitle' or j.startswith('subtitle-'))
    n_chip_furn = sum(1 for j in jenis_furn if j in (
        'chip-tahun', 'tahun', 'year-chip', 'chip-year'))
    if n_sub_furn > 1:
        add('furniture_tunggal',
            '%s: furniture subtitle %d entri (dobel); subtitle '
            'satu pada satu waktu per beat [LOCKED Skipper '
            '2026-12-27 16:31]' % (bid, n_sub_furn))
    if n_chip_furn > 1:
        add('furniture_tunggal',
            '%s: furniture chip tahun %d entri (dobel); chip '
            'tahun tepat 1 per beat [LOCKED Skipper 2026-12-27 '
            '16:31]' % (bid, n_chip_furn))
    ber_subtitle = n_sub_furn > 0
    for kunci in ('subtitle_kartu', 'subtitle', 'subtitle_teks',
                  'teks_subtitle', 'subtitle_fill',
                  'subtitle_box_color', 'fill_subtitle',
                  'subtitle_style'):
        nilai, ada = _ambil(beat, shot, kunci)
        if ada and nilai:
            ber_subtitle = True
            if kunci in ('subtitle_kartu', 'subtitle',
                         'subtitle_teks', 'teks_subtitle') \
                    and isinstance(nilai, (list, tuple)):
                # Daftar kartu detik tetap boleh banyak asal
                # tidak tumpang tindih; daftar string dobel
                # tanpa waktu tetap FAIL (cek bersama 04/08).
                for pesan in _cek_kartu_subtitle(list(nilai)):
                    add('furniture_tunggal',
                        '%s: %s: %s' % (bid, kunci, pesan))
    ber_chip = n_chip_furn > 0
    for kunci in ('tahun', 'tahun_layar', 'year', 'chip_tahun'):
        nilai, ada = _ambil(beat, shot, kunci)
        if ada and nilai is not None and nilai != '':
            ber_chip = True
            if kunci == 'chip_tahun' \
                    and isinstance(nilai, (list, tuple)) \
                    and len(nilai) > 1:
                add('furniture_tunggal',
                    '%s: chip_tahun %d entri (dobel); chip tahun '
                    'tepat 1 per beat' % (bid, len(nilai)))
    ft, ada_ft = _ambil(beat, shot, 'furniture_tunggal')
    if ada_ft and not isinstance(ft, dict):
        add('furniture_tunggal',
            '%s: furniture_tunggal %r bukan objek '
            '{chip_tahun:1, subtitle:1}' % (bid, ft))
        ft = {}
    ft = ft if isinstance(ft, dict) else {}

    def _jumlah_furniture(nama, kunci_ft, kunci_jumlah):
        if kunci_ft in ft:
            return ft[kunci_ft], True
        if kunci_jumlah in ft:
            return ft[kunci_jumlah], True
        return _ambil(beat, shot, kunci_jumlah)

    for nama, ber, kunci_ft, kunci_jumlah in (
            ('chip tahun', ber_chip, 'chip_tahun',
             'chip_tahun_jumlah'),
            ('subtitle', ber_subtitle, 'subtitle',
             'subtitle_jumlah')):
        jumlah, ada_jumlah = _jumlah_furniture(
            nama, kunci_ft, kunci_jumlah)
        if ber and not ada_jumlah:
            add('furniture_tunggal',
                '%s: beat ber-%s tanpa deklarasi jumlah; wajib '
                'furniture_tunggal{chip_tahun:1, subtitle:1} '
                '(atau %s) [LOCKED Skipper 2026-12-27 16:31]'
                % (bid, nama, kunci_jumlah))
        elif ada_jumlah and not (_angka(jumlah) and jumlah == 1):
            # subtitle:1 = satu tampil pada satu waktu (kartu
            # detik tetap boleh berganti); chip tahun:1 tepat
            # satu chip. Keduanya dobel/nol FAIL.
            add('furniture_tunggal',
                '%s: jumlah %s %r, wajib 1 (%s) per beat '
                '(dobel/nol FAIL) [LOCKED Skipper 2026-12-27 '
                '16:31]' % (bid, nama, jumlah,
                            'satu pada satu waktu'
                            if nama == 'subtitle'
                            else 'tepat satu'))

    # --- SFX terpasang -------------------------------------------
    # [LOCKED Skipper 2026-12-27 16:31] SFX prolog belum dipasang.
    sfx, ada_sfx = _ambil(beat, shot, 'sfx')
    alasan_sfx, ada_alasan_sfx = _ambil(beat, shot,
                                        'sfx_alasan_tanpa')
    alasan_sfx = str(alasan_sfx or '').strip() \
        if ada_alasan_sfx else ''
    if not ada_sfx and not alasan_sfx:
        add('sfx_terpasang',
            '%s: beat tanpa sfx dan tanpa sfx_alasan_tanpa; '
            'wajib sfx{direncanakan:[{cue,detik,file}], '
            'terpasang:true} atau alasan tanpa SFX eksplisit '
            '[LOCKED Skipper 2026-12-27 16:31]' % bid)
    elif ada_sfx:
        if not isinstance(sfx, dict):
            add('sfx_terpasang',
                '%s: sfx %r bukan objek {direncanakan:[{cue,'
                'detik,file}], terpasang:true}' % (bid, sfx))
        else:
            direncanakan = sfx.get('direncanakan')
            if not isinstance(direncanakan, (list, tuple)):
                add('sfx_terpasang',
                    '%s: sfx.direncanakan %r bukan daftar cue '
                    '[{cue,detik,file}]' % (bid, direncanakan))
            elif not direncanakan:
                if not alasan_sfx:
                    add('sfx_terpasang',
                        '%s: sfx.direncanakan kosong tanpa '
                        'sfx_alasan_tanpa; SFX kosong diam-diam '
                        'FAIL [LOCKED Skipper 2026-12-27 16:31]'
                        % bid)
            else:
                if sfx.get('terpasang') is not True:
                    add('sfx_terpasang',
                        '%s: sfx direncanakan %d cue tetapi '
                        'terpasang %r bukan true; SFX rencana '
                        'wajib terpasang [LOCKED Skipper '
                        '2026-12-27 16:31]'
                        % (bid, len(direncanakan),
                           sfx.get('terpasang')))
                for i, cue in enumerate(direncanakan):
                    if not isinstance(cue, dict):
                        add('sfx_terpasang',
                            '%s: sfx.direncanakan[%d] %r bukan '
                            'objek {cue,detik,file}'
                            % (bid, i, cue))
                        continue
                    if not str(cue.get('cue') or '').strip():
                        add('sfx_terpasang',
                            '%s: sfx.direncanakan[%d] tanpa nama '
                            'cue' % (bid, i))
                    if not _angka(cue.get('detik')) \
                            or float(cue['detik']) < 0:
                        add('sfx_terpasang',
                            '%s: sfx cue %r tanpa detik numerik '
                            '>=0 (%r); cue SFX wajib berwaktu'
                            % (bid, cue.get('cue'),
                               cue.get('detik')))
                    if not str(cue.get('file') or '').strip():
                        add('sfx_terpasang',
                            '%s: sfx cue %r tanpa file; cue SFX '
                            'wajib menunjuk file terpasang'
                            % (bid, cue.get('cue')))

    # --- timing transisi zoom menyatu jendela VO -----------------
    # [LOCKED Skipper 2026-12-27 16:31] match-zoom prolog belum
    # menyatu timing VO. Cut bersih bebas timing.
    for _tr in tr_list:
        _jenis = str(_tr.get('jenis') or '').strip().lower() \
            .replace('_', '-').replace(' ', '-')
        if 'zoom' not in _jenis:
            continue
        kunci_timing = ('mulai_detik', 'selesai_detik',
                        'vo_mulai_detik', 'vo_selesai_detik')
        nilai_timing = {k: _tr.get(k) for k in kunci_timing}
        if not all(_angka(v) for v in nilai_timing.values()):
            add('transisi_timing_vo',
                '%s: transisi %s tanpa timing VO lengkap '
                'transisi{mulai_detik,selesai_detik,'
                'vo_mulai_detik,vo_selesai_detik} numerik '
                '(dinyatakan %s); zoom/match-zoom wajib menyatu '
                'timing VO beat [LOCKED Skipper 2026-12-27 '
                '16:31]' % (bid, _jenis, nilai_timing))
            continue
        mulai = float(nilai_timing['mulai_detik'])
        selesai = float(nilai_timing['selesai_detik'])
        vo_mulai = float(nilai_timing['vo_mulai_detik'])
        vo_selesai = float(nilai_timing['vo_selesai_detik'])
        eps = 1e-9
        masalah = []
        if not mulai < selesai:
            masalah.append('mulai_detik %g tidak < selesai_detik '
                           '%g' % (mulai, selesai))
        if not vo_mulai < vo_selesai:
            masalah.append('jendela VO %g-%g tidak sah'
                           % (vo_mulai, vo_selesai))
        if not (mulai < vo_selesai - eps
                and selesai > vo_mulai + eps):
            masalah.append('jendela transisi %g-%g tidak tumpang '
                           'tindih jendela VO %g-%g'
                           % (mulai, selesai, vo_mulai, vo_selesai))
        if mulai < vo_mulai - 0.5 - eps or mulai > vo_selesai + eps:
            masalah.append('mulai_detik %g di luar '
                           '[vo_mulai-0,5, vo_selesai] = [%g, %g]'
                           % (mulai, vo_mulai - 0.5, vo_selesai))
        if selesai > vo_selesai + 0.5 + eps:
            masalah.append('selesai_detik %g > vo_selesai+0,5 '
                           '= %g' % (selesai, vo_selesai + 0.5))
        for m in masalah:
            add('transisi_timing_vo',
                '%s: transisi %s %s; zoom/match-zoom wajib '
                'menyatu timing VO beat [LOCKED Skipper '
                '2026-12-27 16:31]' % (bid, _jenis, m))
    # --- lima vonis terkunci 2026-12-28 07:03 -------------------
    # Satu definisi cek bersama model_30s.cek_lima_vonis
    # (gate 04+08); di sini hanya merakit deklarasi kontrak
    # dari beat/shot. Field header 04 (fps, jalur_renderer,
    # subtitle_dibakar_di, subtitle_terbakar+mode_uji,
    # status_kunci{mask,banner}) boleh diulang di beat;
    # beat/shot tanpa satu pun field lima vonis tidak dinilai
    # di sini (header-nya rumah gate 04/manifest 07).
    _dek = {}
    _ada_lima = False
    for _k in ('fps', 'jalur_renderer', 'subtitle_dibakar_di',
               'subtitle_terbakar', 'mode_uji',
               'mask_status_kunci', 'banner_status_kunci'):
        _v, _ada = _ambil(beat, shot, _k)
        if _ada:
            _dek[_k] = _v
            _ada_lima = True
    _sk, _ada_sk = _ambil(beat, shot, 'status_kunci')
    if _ada_sk:
        _ada_lima = True
        if isinstance(_sk, dict):
            if 'mask' in _sk:
                _dek['mask_status_kunci'] = _sk['mask']
            if 'banner' in _sk:
                _dek['banner_status_kunci'] = _sk['banner']
        else:
            _dek['mask_status_kunci'] = _sk
            _dek['banner_status_kunci'] = _sk
    _pasukan_lv, _ = _ambil(beat, shot, 'pasukan')
    _status_banner = [
        p['banner']['status_kunci'] for p in
        (_pasukan_lv if isinstance(_pasukan_lv, list) else [])
        if isinstance(p, dict) and isinstance(p.get('banner'), dict)
        and 'status_kunci' in p['banner']]
    if _status_banner:
        _ada_lima = True
        _dek.setdefault('banner_status_kunci', _status_banner)
    _mask_lv, _ada_mask_lv = _ambil(beat, shot, 'mask')
    if isinstance(_mask_lv, dict) and 'status_kunci' in _mask_lv:
        _ada_lima = True
        _dek.setdefault('mask_status_kunci',
                        _mask_lv['status_kunci'])
    _dw_lv, _ada_dw_lv = _ambil(beat, shot, 'deklarasi_warna')
    _wash_lv = _dw_lv.get('wash') if isinstance(_dw_lv, dict) else None
    if isinstance(_wash_lv, list) and any(
            isinstance(e, dict) and ('penuh_detik' in e
                                     or 'hilang_mulai_detik' in e)
            for e in _wash_lv):
        _ada_lima = True
        _dek['wash'] = _wash_lv
    _ep_lv, _ada_ep_lv = _ambil(beat, shot, 'episode')
    if _ada_ep_lv and _angka(_ep_lv) and _ep_lv >= 2:
        _ada_lima = True
    if _ada_lima:
        _furn_lv = {j for j, _s in _furniture(beat, shot)}
        _bn_lv, _ada_bn_lv = _ambil(beat, shot, 'banner')
        _banner_tampil_lv = 'banner' in _furn_lv or bool(_bn_lv) or (
            isinstance(_pasukan_lv, list) and any(
                isinstance(p, dict) and p.get('wujud') == 'banner'
                for p in _pasukan_lv))
        _mask_tampil_lv = bool(_mask_lv) and not (
            isinstance(_mask_lv, str) and _mask_lv.strip().lower()
            in ('tidak-ada', 'non-wash', 'none', ''))
        for pesan in _cek_lima_vonis(
                _dek,
                episode=_ep_lv if _ada_ep_lv and _angka(_ep_lv) else 2,
                mask_tampil=_mask_tampil_lv,
                banner_tampil=_banner_tampil_lv):
            add('lima_vonis', '%s: %s' % (bid, pesan))

    _beku, _ada_beku = _ambil(beat, shot, 'layar_beku_detik')
    for pesan in _cek_layar_beku(_beku, bid) if _ada_beku else ():
        add('layar_beku', pesan)

    # --- urutan rel prolog persis --------------------------------
    # [LOCKED Skipper 2026-12-27 prolog] Rel Thumbnail ->
    # Rel Timeline (tile prolog = world map) -> match-zoom ->
    # world map non-wash. Beat/deklarasi prolog atau rel tanpa
    # urutan_prolog, urutan salah, tile_prolog bukan world-map,
    # atau bukti segmen prolog tanpa fase rel lengkap = FAIL
    # (frame bukti tanpa rel FAIL). Field dibaca toleran bentuk
    # dari beat maupun deklarasi render bersarang.
    _sumber = [s for s in (beat, shot) if isinstance(s, dict)]
    _dek_rel = []
    for _s in _sumber:
        _dek_rel += _kumpul_field(_s, ('urutan_prolog',
                                       'rel_prolog'))
    _urutan_dinyatakan = []   # daftar fase dari urutan_prolog
    _fase_daftar = []         # rel_prolog.fase berbentuk daftar
    _fase_tunggal = []        # rel_prolog.fase fase berjalan
    _tile_dinyatakan = []     # tile dari rel_prolog bersarang
    for _k, _v in _dek_rel:
        if _k == 'urutan_prolog':
            _u = _urutan_fase_rel(_v)
            _urutan_dinyatakan.append(_u if _u is not None
                                      else [_fase_rel(_v)])
        elif isinstance(_v, dict):
            for _k2 in ('urutan_prolog', 'urutan', 'fase_urutan'):
                if _k2 in _v:
                    _u = _urutan_fase_rel(_v[_k2])
                    _urutan_dinyatakan.append(
                        _u if _u is not None
                        else [_fase_rel(_v[_k2])])
            if 'fase' in _v:
                _f = _v['fase']
                if isinstance(_f, (list, tuple)) or (
                        isinstance(_f, str) and re.search(
                            r'>|->|→|,|;', _f)):
                    _u = _urutan_fase_rel(_f)
                    _fase_daftar.append(_u if _u is not None
                                        else [_fase_rel(_f)])
                else:
                    _fase_tunggal.append(_fase_rel(_f))
            for _k2 in ('tile_prolog', 'tile', 'rel_tile'):
                if _k2 in _v and _v[_k2] is not None:
                    _tile_dinyatakan.append(_v[_k2])
        elif isinstance(_v, (list, tuple, str)):
            _u = _urutan_fase_rel(_v)
            _fase_daftar.append(_u if _u is not None
                                else [_fase_rel(_v)])
        else:
            _fase_tunggal.append(_fase_rel(_v))
    # Pemicu: kode prolog P<angka>, babak/bagian/segmen prolog,
    # blok 0, peran/visual rel prolog (rel-fullscreen antarblok
    # bukan urutan prolog, tidak memicu sendiri), bukti segmen
    # prolog, atau deklarasi rel prolog dinyatakan di mana pun.
    _kode_rel = [str(s.get(k) or '') for s in _sumber
                 for k in ('kode', 'id')]
    _teks_peran = ' '.join(_norm_token(s.get(k))
                           for s in _sumber
                           for k in ('peran', 'jenis', 'visual',
                                     'babak', 'bagian', 'segmen',
                                     'blok_nama', 'nama_segmen'))
    _blok0 = any(s.get(k) == 0 or str(s.get(k)).strip() == '0'
                 for s in _sumber
                 for k in ('blok', 'blok_nomor')
                 if k in s)
    _bukti = []
    for _s in _sumber:
        _bukti += _kumpul_field(
            _s, ('bukti_segmen', 'segmen_bukti', 'bukti_frame',
                 'frame_bukti', 'bukti_prolog', 'bukti'))
    _bukti_prolog = any(
        'prolog' in _teks_nilai(_v).lower()
        or (_k == 'bukti_prolog' and bool(_v))
        for _k, _v in _bukti) or (
        'prolog' in _teks_peran and bool(_bukti))
    _teks_rel = ' '.join(_norm_token(s.get(k)) for s in _sumber
                         for k in ('peran', 'jenis'))
    _rel_fullscreen_saja = 'rel-fullscreen' in _teks_rel and not any(
        t in _teks_peran for t in ('prolog', 'match-zoom',
                                   'rel-thumbnail',
                                   'rel-timeline'))
    _pemicu_rel = bool(
        _dek_rel or _bukti_prolog or _blok0
        or any(re.match(r'^P\d', k) for k in _kode_rel)
        or 'prolog' in _teks_peran
        or 'match-zoom' in _teks_peran
        or visual in ('rel_timeline', 'rel_thumbnail')
        or (visual == 'rel' and not _rel_fullscreen_saja)
        or re.search(r'\brel\b|rel-',
                     _teks_rel.replace('rel-fullscreen', ' ')))
    # Pembuka blok bukan prolog [vonis Skipper 2026-12-28 20:27]:
    # urutan_blok persis = bukan rel prolog, kecuali ada penanda
    # prolog apa pun (rect/urutan-nya diperiksa rel_blok.py).
    _pembuka_blok = any(
        s.get('urutan_blok') in (
            _URUTAN_PEMBUKA, _URUTAN_PEMBUKA[:-1])  # tanpa/dengan world
        for s in _sumber) and not (
        _dek_rel or _bukti_prolog or _blok0
        or any(re.match(r'^P\d', k) for k in _kode_rel)
        or 'prolog' in _teks_peran)
    if _pemicu_rel and not _pembuka_blok:
        _persis = list(URUTAN_REL_PROLOG)
        _semua_urutan = _urutan_dinyatakan + _fase_daftar
        _ada_persis = _persis in _semua_urutan
        if not _semua_urutan:
            add('rel_prolog',
                '%s: beat/deklarasi prolog atau rel tanpa '
                'urutan_prolog; urutan rel prolog wajib persis '
                '%s (rel_prolog{fase, tile_prolog} toleran '
                'bentuk) [LOCKED Skipper 2026-12-27 prolog]%s'
                % (bid, _persis,
                   '; frame bukti segmen prolog tanpa rel FAIL'
                   if _bukti_prolog else ''))
        elif not _ada_persis:
            add('rel_prolog',
                '%s: urutan rel prolog dinyatakan %s, wajib '
                'persis %s (tanpa kurang/tertukar/fase asing) '
                '[LOCKED Skipper 2026-12-27 prolog]%s'
                % (bid, _semua_urutan, _persis,
                   '; bukti segmen prolog wajib memuat fase %s, '
                   'frame bukti tanpa rel lengkap FAIL'
                   % (list(FASE_REL_BUKTI_PROLOG),)
                   if _bukti_prolog else ''))
        else:
            for _u in _urutan_dinyatakan:
                if _u != _persis:
                    add('rel_prolog',
                        '%s: deklarasi urutan_prolog bertentangan '
                        '%s; satu-satunya urutan sah persis %s'
                        % (bid, _u, _persis))
            for _u in _fase_daftar:
                # rel_prolog.fase daftar >=2 = deklarasi fase
                # segmen: wajib memuat tiga fase rel berurutan,
                # world-non-wash hanya boleh penutup.
                if len(_u) >= 2 and _u != _persis and _u != \
                        list(FASE_REL_BUKTI_PROLOG):
                    add('rel_prolog',
                        '%s: rel_prolog.fase %s tidak memuat fase '
                        '%s berurutan (world-non-wash hanya '
                        'penutup); bukti segmen prolog tanpa fase '
                        'rel lengkap FAIL (frame bukti tanpa rel)'
                        % (bid, _u, list(FASE_REL_BUKTI_PROLOG)))
        for _f in _fase_tunggal:
            if _f not in URUTAN_REL_PROLOG:
                add('rel_prolog',
                    '%s: rel_prolog.fase %r bukan fase urutan '
                    'rel prolog %s' % (bid, _f, _persis))
        # tile_prolog wajib world-map: dari field atas beat/shot
        # maupun rel_prolog bersarang; tidak dinyatakan = FAIL.
        _tile_atas, _ada_tile_atas = _ambil(
            beat, shot, 'tile_prolog', 'rel_tile', 'tile')
        _semua_tile = ([_tile_atas] if _ada_tile_atas else []) \
            + _tile_dinyatakan
        if not _semua_tile:
            add('rel_prolog',
                '%s: beat/deklarasi prolog atau rel tanpa '
                'tile_prolog; tile prolog Rel Timeline wajib '
                'dinyatakan "world-map" supaya match-zoom '
                'natural [LOCKED Skipper 2026-12-27 prolog]'
                % bid)
        for _t in _semua_tile:
            if _tile_norm(_t) not in ('world-map', 'peta-dunia'):
                add('rel_prolog',
                    '%s: tile_prolog %r bukan world-map; tile '
                    'prolog = world map, bukan still '
                    '[LOCKED Skipper 2026-12-27 prolog]'
                    % (bid, _t))

    # Seam proyeksi P-R -> zoom (Skipper 2026-12-28 10:37):
    # deklarasi rel wajib world DEM Mercator + tile = world
    # yang sama; panel beat ini bila panel awal zoom dunia
    # wajib Mercator (base_ref lintas beat dicek gate 04/
    # adapter; di sini deklarasi per beat).
    if _pemicu_rel:
        _rel_dicts = [_v for _k, _v in _dek_rel
                      if isinstance(_v, dict)]
        for _s in _sumber:
            if any(_s.get(_f) is not None for _f in
                   ('world_proyeksi', 'tile_world_ref')):
                _rel_dicts.append(_s)
        _panel_beat = beat.get('panel') if isinstance(beat, dict) else None
        _panel0 = (_panel_beat[0] if isinstance(_panel_beat, list)
                   and _panel_beat
                   and isinstance(_panel_beat[0], dict) else None)
        for _rd in _rel_dicts:
            _rel_norm = {
                'world_ref': _rd.get('world_ref'),
                'tile_world_ref': _rd.get('tile_world_ref'),
                'world_proyeksi': _rd.get('world_proyeksi'),
                'world_resep': _rd.get('world_resep')}
            for _g in _cek_rel_satu_proyeksi(_rel_norm, _panel0):
                add('rel_prolog', '%s: %s' % (bid, _g))

    # --- tepi panel terlihat = FAIL ------------------------------
    # [perintah Skipper] Deklarasi/info sekuens tepi_panel
    # {maks_gradien_coverage, status} dari lane blend dinilai
    # di mana pun dinyatakan; beat sekuens zoom kontinu tanpa
    # deklarasi itu FAIL NOT MEASURED, bukan lolos diam-diam:
    # tanpa ukur lane blend tepi panel tidak terbukti tidak
    # terlihat, dan tepi terlihat adalah FAIL.
    _dek_tepi = []
    for _s in _sumber:
        _dek_tepi += [v for _k, v in _kumpul_field(
            _s, ('tepi_panel',))]
    _kontinu = bool(
        (peta and level in ('world', 'kontinu')
         and visual not in ('rel', 'rel_timeline',
                            'rel_thumbnail', 'still',
                            'data_sheet'))
        or level == 'kontinu'
        or any(s.get(k) is True for s in _sumber
               for k in ('sekuens_zoom_kontinu',
                         'zoom_kontinu'))
        or 'zoom-kontinu' in _teks_peran
        or 'match-zoom' in _teks_peran
        or (not war_micro and any(
            'zoom' in str(t.get('jenis') or '').lower()
            for t in tr_list)))
    if _kontinu and not _dek_tepi:
        add('tepi_panel',
            '%s: beat sekuens zoom kontinu tanpa deklarasi '
            'tepi_panel{maks_gradien_coverage, status} dari '
            'lane blend; tepi panel NOT MEASURED = FAIL '
            '(bukan lolos diam-diam) karena tepi panel '
            'terlihat = FAIL [perintah Skipper] dan tanpa ukur '
            'tidak terbukti tidak terlihat' % bid)
    for _tp in _dek_tepi:
        if not isinstance(_tp, dict):
            add('tepi_panel',
                '%s: tepi_panel %r bukan objek '
                '{maks_gradien_coverage, status} dari lane blend'
                % (bid, _tp))
            continue
        _status = str(_tp.get('status') or '').strip().lower()
        if _status not in ('pass', 'passed', 'lolos'):
            add('tepi_panel',
                '%s: tepi_panel.status %r bukan pass; tepi '
                'panel terlihat = FAIL [perintah Skipper]'
                % (bid, _tp.get('status')))
        _cov = _tp.get('maks_gradien_coverage')
        if isinstance(_cov, str):
            try:
                _cov = float(_cov.strip().replace(',', '.'))
            except ValueError:
                _cov = None
        if not _angka(_cov) or _cov != _cov \
                or _cov in (float('inf'), float('-inf')):
            add('tepi_panel',
                '%s: tepi_panel.maks_gradien_coverage %r bukan '
                'angka fraksi 0-1; tepi panel NOT MEASURED = '
                'FAIL, bukan lolos diam-diam'
                % (bid, _tp.get('maks_gradien_coverage')))
        elif _cov < 0 or _cov > 1:
            add('tepi_panel',
                '%s: tepi_panel.maks_gradien_coverage %g di '
                'luar fraksi 0-1 (persen wajib dibagi 100 oleh '
                'lane blend); deklarasi tidak sah = FAIL'
                % (bid, _cov))
        elif _cov > TEPI_PANEL_MAKS_GRADIEN_COVERAGE:
            add('tepi_panel',
                '%s: tepi_panel.maks_gradien_coverage %.4f di '
                'atas ambang checker %.4f (angka checker, '
                'bukan angka Skipper); tepi panel terlihat = '
                'FAIL [perintah Skipper]'
                % (bid, _cov,
                   TEPI_PANEL_MAKS_GRADIEN_COVERAGE))
        # --- jalur kamera anchor monoton ---------------------
    # Anchor salah proyeksi menggeser Baghdad ke
    # Madagaskar: zoom detour (cacat Skipper 2026-12-28).
    # Panel terdeklarasi dinilai: hanya 'mercator' sah
    # (world DEM Mercator vonis Skipper 2026-12-28;
    # Robinson superseded, panel robinson1920 FAIL apa
    # pun — 2026-12-28 19:41), anchor_xy cocok
    # proyeksi anchor_lonlat <=12px (checker), posisi
    # layar anchor monoton mendekati anchor panel akhir.
    for _s in _sumber:
        _panel = (_s.get('panel')
                  or (_s.get('sekuens') or {}).get('panel')) \
            if isinstance(_s, dict) else None
        if not (isinstance(_panel, list) and len(_panel) >= 2
                and all(isinstance(x, dict) for x in _panel)):
            # Panel tunggal pun: robinson1920 tetap FAIL.
            if isinstance(_panel, list) and _panel and all(
                    isinstance(x, dict) for x in _panel):
                for _g in _cek_satu_proyeksi(_panel):
                    add('satu_proyeksi_zoom',
                        '%s: %s' % (bid, _g))
            continue
        for _i, _p in enumerate(_panel):
            _proy = _p.get('proyeksi', 'mercator')
            if _proy != 'mercator':
                add('jalur_kamera',
                    '%s: panel[%d] proyeksi %r ditolak; '
                    'jalur panel hanya mercator '
                    '(Robinson superseded)'
                    % (bid, _i, _proy))
                continue
            _ll, _xy = _p.get('anchor_lonlat'), _p.get('anchor_xy')
            if not (isinstance(_ll, (list, tuple)) and len(_ll) == 2
                    and isinstance(_xy, (list, tuple))
                    and len(_xy) == 2):
                add('jalur_kamera',
                    '%s: panel[%d] tanpa anchor_lonlat/anchor_xy: '
                    'jalur kamera zoom wajib anchor tujuan '
                    'terdeklarasi' % (bid, _i))
                continue
            _ex, _ey = _xy_proyeksi_panel(_ll[0], _ll[1], _p)
            if _ex is not None:
                _geser = ((_xy[0] - _ex) ** 2
                          + (_xy[1] - _ey) ** 2) ** 0.5
                if _geser > 12:
                    add('jalur_kamera',
                        '%s: panel[%d] anchor_xy %r kegeser '
                        '%.0fpx dari proyeksi %s anchor_lonlat '
                        '%r (%.0f,%.0f); zoom berlabuh titik '
                        'salah (detour Madagaskar, cacat '
                        'Skipper 2026-12-28)'
                        % (bid, _i, list(_xy), _geser, _proy,
                           list(_ll), _ex, _ey))
        for _g in _cek_upscale(_panel):
            add('rasio_upscale', '%s: %s' % (bid, _g))
        # Smoothness + timing furniture 30s (Skipper
        # 2026-12-28 08:59): pemetaan_span wajib log-utuh
        # pada zoom >2 panel; deklarasi lama/hilang FAIL.
        _pemetaan = _s.get('pemetaan_span') or (
            _s.get('sekuens') or {}).get('pemetaan_span')
        for _g in _cek_kontinuitas(_panel, _pemetaan):
            add('kontinuitas_zoom', '%s: %s' % (bid, _g))
        _zdur = ((_s.get('sekuens') or {}).get('zoom') or {}).get('durasi_detik') or (_s.get('zoom') or {}).get('durasi_detik')
        for _g in _cek_satu_proyeksi(_panel):
            add('satu_proyeksi_zoom', '%s: %s' % (bid, _g))
        for _g in _cek_timing_furniture(_panel, _pemetaan, _zdur):
            add('timing_furniture', '%s: %s' % (bid, _g))
        # jalur kamera antar-frame diukur dari render: gate_beat_gabungan
        # jalur_kamera_terukur. Interpolasi buatan sendiri di sini dulu
        # selalu monoton, jadi tidak pernah bisa gagal.
    return out


_ROBINSON_RX = (1.0000, 0.9986, 0.9954, 0.9900, 0.9822,
                0.9730, 0.9600, 0.9427, 0.9216, 0.8962,
                0.8679, 0.8350, 0.7986, 0.7597, 0.7186,
                0.6732, 0.6213, 0.5722, 0.5322)
_ROBINSON_RY = (0.0000, 0.0620, 0.1240, 0.1860, 0.2480,
                0.3100, 0.3720, 0.4340, 0.4958, 0.5571,
                0.6176, 0.6769, 0.7346, 0.7903, 0.8435,
                0.8936, 0.9394, 0.9761, 1.0)


def _xy_proyeksi_panel(lon, lat, panel):
    """Lonlat -> xy frame 1920x1080 panel Mercator
    (salinan checker grammar_temporal_30s). Panel
    robinson1920 ditolak gate di atas; tabel Robinson
    di bawah legacy aset lama, bukan jalur panel."""
    import math as _math
    if panel.get('proyeksi', 'mercator') != 'mercator':
        return None, None
    if False:  # legacy Robinson, tidak dipakai jalur panel
        _a = abs(lat)
        _i = min(int(_a // 5), 17)
        _f = (_a - _i * 5) / 5
        _rx = _ROBINSON_RX[_i] * (1 - _f) + _ROBINSON_RX[_i + 1] * _f
        _ry = _ROBINSON_RY[_i] * (1 - _f) + _ROBINSON_RY[_i + 1] * _f
        _skala = 2440 * 1.5 / (2 * 0.8487 * _math.pi) * 2
        return ((7680 / 2 + 0.8487 * _math.radians(lon)
                 * _rx * _skala) / 4,
                (4320 / 2 - 1.3523 * _ry
                 * (1 if lat >= 0 else -1) * _skala) / 4)
    _bbox = panel.get('bbox')
    if not (isinstance(_bbox, (list, tuple)) and len(_bbox) == 4):
        return None, None
    def _merc(v):
        return _math.log(_math.tan(
            _math.pi / 4 + _math.radians(v) / 2))
    return ((lon - _bbox[0]) / (_bbox[2] - _bbox[0]) * 1920,
            (_merc(_bbox[3]) - _merc(lat))
            / (_merc(_bbox[3]) - _merc(_bbox[1])) * 1080)
