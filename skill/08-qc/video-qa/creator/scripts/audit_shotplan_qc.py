#!/usr/bin/env python3
"""Audit satu script shot plan + QC Atlas (lane B, 2026-12-24).

Satu pintu untuk cek mekanis langkah 2-3 peruntukan empat repo animasi
style: tesis gerak per blok, kelas tujuan efek, menu konsep blok,
through-line, pohon keputusan transisi, fingerprint antar-blok, coret
kandidat generik, anggaran gerak babak (SHOTPLAN, story-and-shots) dan
anti-PPT mekanis + tells cacat nyata Atlas (QC, review_kontinuitas).

Prinsip (bang-motion anti-PPT, Fluke-Motion taksonomi tujuan,
genjutsu tells + design-audit): audit jalan script, laporan beralamat
persis `panel:beat`, tiap temuan membawa BUKTI terukur + PERTANYAAN
balik ke tesis blok. Yang diambil prinsip, bukan kode repo luar.

Status: ATURAN UJI 2026-12-24, belum kunci final — angka ambang di
sini (60% through-line, zoom 1,08, teks ponsel 30 px, >2 level teks)
adalah ambang operasional audit dari peruntukan repo, bukan angka
Skipper; vonis mata Skipper pada sheet/klip yang mengunci. Butir yang
sudah terkunci di tempat lain tetap ERROR, termasuk aturan
2026-12-27 (gate_aturan.py, sama dengan preflight): palet v4
sea hangat (204,195,169) tolak sea biru/opsi B, api/crossfade
FAIL, zoom kontinu frame_km bukan region->tactical, wash hanya
negara VO/area event (non-wash sah, panel tanpa wash bukan
cacat), pigmen wash ΔE>=35 dari land/sea v4 + deklarasi_warna.wash
wajib (environment §1M [LOCKED 2026-12-27 15:55]), label
power/city/river boleh tampil, inventaris_aset per beat, tile prolog world map,
environment <=5%, subtitle light, tahun merah saat berganti,
landmark, kompas world saja, inset/legend kondisional
war/micro; empat gate prolog cacat [LOCKED Skipper
2026-12-27 16:31]: wash_bentuk poligon polity Cliopatria
(elips/skematik/lingkaran FAIL), furniture_tunggal
chip/subtitle tepat 1, sfx_terpasang, transisi_timing_vo
zoom/match-zoom menyatu jendela VO (skema di
video-qa-rules.md).

Masukan: JSON plan. Bentuk yang diterima (field opsional kecuali yang
dicek; nama field mengikuti skill story-and-shots §"Tesis gerak,
konsep blok, dan kelas tujuan efek"):

  {"blok": [{"id": "B4", "babak": "II", "tesis_gerak": "...",
              "konsep_blok": "perjalanan-rute",
              "through_line": {"subjek": "blok pasukan Mongol",
                               "fraksi_durasi": 0.8},
              "fingerprint": {"objek_utama": "sungai", "buka": "zoom",
                              "tutup": "still", "visual_dominan": "war"},
              "kandidat_penataan": [{"nama": "...", "dicoret": true,
                                     "alasan_coret": "generik: ..."},
                                    {"nama": "..."}, {"nama": "..."}],
              "rekomendasi_penataan": 1,
              "anggaran_gerak": {"kelas": "spektakel",
                                 "alasan": "klimaks babak"},
              "beats": [{"id": "B4-09", "visual": "peta",
                         "durasi_detik": 6.0,
                         "efek": [{"jenis": "wash-menyebar",
                                   "kelas_tujuan": "demonstrasi",
                                   "kata_pemicu": 3,
                                   "kaitan_tesis": "banjir menutup jalan"}],
                         "transisi_masuk": {"jenis": "shared-axis",
                                            "hubungan": "ruang",
                                            "alasan": "zoom kontinu frame_km"}}]}],
   "panel": [{"id": "P03", "beat": "B4-09", "isi_jenis": "peta",
              "label_jenis": "peta", "lebar_px": 640}]}

Juga diterima: satu blok telanjang {"beats": [...]}, atau
{"sheet": {"panel": [...]}}. Panel boleh bersarang di blok/beat.
Bentuk data beat nyata ep2 juga diterima: kunci `beat` (alias
`beats`), `blok` angka, `panel` angka (jumlah panel, bukan daftar),
elemen `el[]` (t: blok/panah/kontak), `jenis`/`peran`/`chip`.
Plan dengan 0 beat diperiksa = ERROR `tidak-ada-beat` (SP-1);
crash audit atas satu blok/beat/panel menjadi temuan ERROR
`audit-crash`, bukan traceback; field panel kosong
(lebar_px/label_jenis/isi_jenis,
jumlah_panel_manifest bila ada panel) = ERROR.

Keluaran: satu baris per temuan
  ERROR|WARN <panel:beat> [<kode>] bukti: ... | tanya tesis: ...
Exit 1 bila ada ERROR (atau WARN dengan --ketat), 0 bila bersih.
--json mengeluarkan daftar temuan sebagai JSON.
--spesimen jenis1,jenis2 mengeluarkan spesifikasi specimen efek
(panel fraksi 0/0,5/1 per efek) sebagai JSON untuk sheet vonis.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate_aturan import cek_beat_aturan as _cek_beat_aturan
sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..',
    '04-shot-plan', 'story-and-shots', 'review-qc', 'scripts')))
from aturan_episode import aturan_episode  # noqa: E402

# ------------------------------------------------------------ kosakata
# Menu konsep blok (bang-motion 19 konsep opener dipadatkan ke yang
# relevan untuk blok Atlas; contoh = prinsip, bukan script).
KONSEP_BLOK = (
    'satu-dunia-kontinu',   # satu panggung tidak pernah pergi
    'sebelum-sesudah',      # keadaan A berubah jadi B di depan mata
    'perjalanan-rute',      # subjek bergerak menyusuri rute
    'objek-metafora',       # satu objek mewakili taruhan blok
    'angka-hidup',          # angka/tanggal berubah di dalam dunia
    'klaim-cara-hasil',     # klaim -> mekanisme -> akibat terbayar
)
# Kelas tujuan efek (Fluke-Motion fundamentals). Dekorasi risiko
# tertinggi: tanpa alasan tertulis = tells.
KELAS_TUJUAN = ('transisi', 'suplemen', 'feedback', 'demonstrasi',
                'dekorasi')
# Anggaran gerak per babak/blok (Fluke orkestrasi: spektakel di momen
# klimaks, restraint di momen penjelasan).
ANGGARAN_GERAK = ('spektakel', 'standar', 'restraint')
# Pohon keputusan transisi: hubungan antar-shot -> keluarga transisi
# yang sah. Tidak menggantikan Rel Fullscreen / zoom level 0,8 dtk /
# hardcut bawaan yang sudah terkunci/diuji; pohon ini alasan memilih
# di antara yang sah, bukan izin transisi baru.
POHON_TRANSISI = {
    'wadah-sama': ('container-transform', 'rel-still-ke-peta'),
    'ruang': ('shared-axis', 'zoom-level', 'push-through'),
    'tanpa-hubungan': ('rel-fullscreen', 'hardcut'),  # crossfade/dissolve FAIL
    'di-tempat': ('fade', 'hardcut', 'cut-ke-gerak'),
    'awal': ('awal',),
}
TRANSISI_SAH = tuple(sorted({t for v in POHON_TRANSISI.values()
                             for t in v}))
# Ambang operasional audit (usulan uji, bukan angka Skipper).
AMBANG_THROUGH_LINE = 0.60     # subjek persisten <60% durasi blok
AMBANG_KEN_BURNS = 1.08        # zoom <1,08 sebagai satu-satunya gerak
AMBANG_LEVEL_TEKS = 2          # >2 level teks satu panel/beat
AMBANG_TEKS_PONSEL_PX = 30     # teks <30 px pada stage 1080
AMBANG_PANEL_SHEET_PX = 480    # panel sheet <480 px (gerbang sheet)
# Warna nyaris hitam: semua kanal di bawah ini terbaca hitam di layar
# (kasus titik Abbasid biru lama; biru terbaca terkunci 45,105,185).
AMBANG_NYARIS_HITAM = 40


def _temuan(daftar, level, kode, panel, beat, bukti, pertanyaan,
            terkunci=False):
    status = 'LOCKED' if terkunci or kode in KODE_LOCKED else 'TEST'
    if level == 'ERROR' and status == 'TEST':
        level = 'WARN'  # [TEST pending Skipper] tidak menahan
    daftar.append({
        'level': level, 'status': status, 'kode': kode,
        'lokasi': '%s:%s' % (panel or '-', beat or '-'),
        'panel': panel, 'beat': beat,
        'bukti': bukti, 'pertanyaan_tesis': pertanyaan,
    })


def _daftar_dict(nilai):
    """Hanya list berisi dict yang sah; bentuk lain (angka jumlah,
    dict tunggal, string) diabaikan, bukan crash."""
    if not isinstance(nilai, list):
        return []
    return [x for x in nilai if isinstance(x, dict)]


def _beat_daftar(sumber):
    """Beat dari beats|beat|shots + baris[].beats|beat (data nyata)."""
    beats = []
    for kunci in ('beats', 'beat', 'shots'):
        beats += _daftar_dict(sumber.get(kunci))
    for baris in _daftar_dict(sumber.get('baris')):
        for kunci in ('beats', 'beat'):
            beats += _daftar_dict(baris.get(kunci))
    return beats


def _blok_daftar(plan):
    if isinstance(plan, list):
        blok = _daftar_dict(plan)
        for b in blok:
            b.setdefault('beats', _beat_daftar(b))
        return blok
    if not isinstance(plan, dict):
        return []
    blok = plan.get('blok')
    if isinstance(blok, list) and blok and isinstance(blok[0], dict):
        hasil = []
        for b in _daftar_dict(blok):
            b = dict(b)
            b['beats'] = _beat_daftar(b)
            hasil.append(b)
        return hasil
    # Bentuk data beat nyata ep2: satu blok telanjang, `blok` angka
    # atau nama string, beat di `beat`/`beats`/baris[].beats.
    beats = _beat_daftar(plan)
    if beats or isinstance(blok, (str, int)):
        satu = dict(plan)
        satu['id'] = plan.get('id') or plan.get('kode') or (
            'B%s' % blok if isinstance(blok, int) else blok) or '-'
        satu['beats'] = beats
        return [satu]
    return []


def _panel_daftar(plan, blok):
    panel = []
    if isinstance(plan, dict):
        panel += _daftar_dict(plan.get('panel'))
        panel += _daftar_dict(plan.get('panels'))
        sheet = plan.get('sheet')
        if isinstance(sheet, dict):
            panel += _daftar_dict(sheet.get('panel'))
            panel += _daftar_dict(sheet.get('panels'))
    for b in blok:
        panel += _daftar_dict(b.get('panel'))
        panel += _daftar_dict(b.get('panels'))
        for beat in b.get('beats') or []:
            # beat.panel dict (bentuk frame_beat) / angka diabaikan
            panel += _daftar_dict(beat.get('panel'))
            panel += _daftar_dict(beat.get('panels'))
    return panel


def _fingerprint_kunci(fp):
    if not fp:
        return None
    if isinstance(fp, str):
        return fp.strip().lower() or None
    return tuple(str(fp.get(k, '')).strip().lower() for k in
                 ('objek_utama', 'buka', 'tutup', 'visual_dominan'))


# ------------------------------------------------------- cek per blok
def _cek_blok(b, temuan):
    bid = b.get('id') or b.get('kode') or '-'
    tesis = (b.get('tesis_gerak') or '').strip()
    if not tesis:
        _temuan(temuan, 'ERROR', 'tesis-hilang', None, bid,
                'blok tanpa tesis_gerak satu kalimat',
                'Perilaku gerak apa yang blok ini janjikan, dalam '
                'satu kalimat?')
    elif tesis.count('.') > 1 or len(tesis) > 240:
        _temuan(temuan, 'WARN', 'tesis-panjang', None, bid,
                'tesis_gerak %d karakter / %d kalimat; tesis wajib '
                'satu kalimat' % (len(tesis), tesis.count('.')),
                'Kalimat tunggal apa yang membenarkan semua efek blok?')
    konsep = b.get('konsep_blok')
    if not konsep:
        _temuan(temuan, 'ERROR', 'konsep-hilang', None, bid,
                'blok tanpa konsep_blok dari menu %s'
                % '/'.join(KONSEP_BLOK),
                'Struktur apa yang membuat blok ini beda dari blok '
                'sebelumnya?')
    elif konsep not in KONSEP_BLOK:
        _temuan(temuan, 'ERROR', 'konsep-tak-dikenal', None, bid,
                'konsep_blok %r di luar menu' % konsep,
                'Konsep menu mana yang sebenarnya dipakai blok ini?')
    tl = b.get('through_line') or {}
    if not tl.get('subjek'):
        _temuan(temuan, 'ERROR', 'through-line-hilang', None, bid,
                'blok tanpa through_line.subjek (subjek/objek '
                'persisten)',
                'Siapa/apa yang tidak pernah pergi selama blok ini?')
    else:
        fraksi = tl.get('fraksi_durasi')
        if fraksi is None and tl.get('durasi_tampil_detik') \
                and b.get('durasi_detik'):
            fraksi = tl['durasi_tampil_detik'] / b['durasi_detik']
        if isinstance(fraksi, (int, float)) \
                and fraksi < AMBANG_THROUGH_LINE:
            _temuan(temuan, 'WARN', 'through-line-tipis', None, bid,
                    'subjek persisten %r tampil %.0f%% durasi blok '
                    '(<%.0f%%)' % (tl['subjek'], fraksi * 100,
                                   AMBANG_THROUGH_LINE * 100),
                    'Bila subjek pergi separuh blok, apa yang '
                    'mengikat beat-beatnya?')
    if not _fingerprint_kunci(b.get('fingerprint')):
        _temuan(temuan, 'WARN', 'fingerprint-hilang', None, bid,
                'blok tanpa fingerprint struktur (objek utama, '
                'buka, tutup, visual dominan)',
                'Struktur blok ini sama atau beda dari tetangganya?')
    kandidat = b.get('kandidat_penataan') or []
    if b.get('blok_besar') and len(kandidat) < 3:
        _temuan(temuan, 'WARN', 'kandidat-kurang', None, bid,
                'blok besar wajib 3 kandidat penataan, ada %d'
                % len(kandidat),
                'Tiga penataan apa yang dipertimbangkan sebelum '
                'memilih?')
    if kandidat:
        dicoret = [k for k in kandidat if k.get('dicoret')]
        if not dicoret:
            _temuan(temuan, 'WARN', 'kandidat-generik-belum-dicoret',
                    None, bid,
                    '%d kandidat, tidak ada yang dicoret sebagai '
                    'paling generik' % len(kandidat),
                    'Kandidat mana yang semua agent akan berikan, dan '
                    'kenapa ia dicoret?')
        for k in dicoret:
            if not (k.get('alasan_coret') or '').strip():
                _temuan(temuan, 'WARN', 'coret-tanpa-alasan', None, bid,
                        'kandidat %r dicoret tanpa alasan_coret tertulis'
                        % k.get('nama'),
                        'Apa persisnya yang generik dari kandidat itu?')
        rek = b.get('rekomendasi_penataan')
        if isinstance(rek, int) and 0 <= rek < len(kandidat) \
                and kandidat[rek].get('dicoret'):
            _temuan(temuan, 'ERROR', 'rekomendasi-dicoret', None, bid,
                    'rekomendasi_penataan menunjuk kandidat yang '
                    'dicoret (%r)' % kandidat[rek].get('nama'),
                    'Kenapa yang dicoret justru yang direkomendasikan?')
    anggaran = b.get('anggaran_gerak') or {}
    kelas_anggaran = anggaran.get('kelas') if isinstance(anggaran, dict) \
        else anggaran
    if not kelas_anggaran:
        _temuan(temuan, 'WARN', 'anggaran-gerak-hilang', None, bid,
                'blok tanpa anggaran_gerak (spektakel/standar/'
                'restraint warisan babak)',
                'Blok ini momen klimaks atau momen penjelasan?')
    elif kelas_anggaran not in ANGGARAN_GERAK:
        _temuan(temuan, 'ERROR', 'anggaran-gerak-tak-dikenal', None, bid,
                'anggaran_gerak %r di luar %s'
                % (kelas_anggaran, '/'.join(ANGGARAN_GERAK)),
                'Kelas anggaran mana yang berlaku untuk blok ini?')
    elif isinstance(anggaran, dict) and anggaran.get('menyimpang_dari_babak') \
            and not (anggaran.get('alasan') or '').strip():
        _temuan(temuan, 'WARN', 'anggaran-menyimpang-tanpa-alasan',
                None, bid,
                'anggaran %s menyimpang dari babak tanpa alasan'
                % kelas_anggaran,
                'Apa yang membenarkan blok ini lebih ramai/sepi dari '
                'babaknya?')
    return kelas_anggaran


def _cek_antar_blok(blok, temuan):
    for i in range(1, len(blok)):
        a, b = blok[i - 1], blok[i]
        bid = b.get('id') or b.get('kode') or '-'
        if a.get('konsep_blok') and a.get('konsep_blok') \
                == b.get('konsep_blok'):
            _temuan(temuan, 'WARN', 'konsep-sama-berurutan', None, bid,
                    'konsep %r sama dengan blok sebelumnya (%s)'
                    % (b['konsep_blok'], a.get('id') or a.get('kode')),
                    'Apa yang berubah di mata penonton bila struktur '
                    'blok ini sama dengan sebelumnya?')
        fa = _fingerprint_kunci(a.get('fingerprint'))
        fb = _fingerprint_kunci(b.get('fingerprint'))
        if fa and fb and fa == fb:
            _temuan(temuan, 'WARN', 'fingerprint-sama-berurutan',
                    None, bid,
                    'fingerprint struktur identik dengan blok '
                    'sebelumnya: %r' % (fb,),
                    'Blok ini terasa blok yang sama diganti label, '
                    'atau memang kelanjutan yang disengaja?')
        if a.get('babak') and a.get('babak') == b.get('babak'):
            aa = a.get('anggaran_gerak') or {}
            ab = b.get('anggaran_gerak') or {}
            ka = aa.get('kelas') if isinstance(aa, dict) else aa
            kb = ab.get('kelas') if isinstance(ab, dict) else ab
            if ka == kb == 'spektakel':
                _temuan(temuan, 'WARN', 'spektakel-berurutan', None, bid,
                        'dua blok spektakel berurutan dalam babak %s'
                        % b['babak'],
                        'Bila semua blok klimaks, mana yang benar-benar '
                        'puncak babak ini?')


# ------------------------------------------------------- cek per beat
# Teks internal produksi tidak boleh tampil di layar (SP-3):
# kode panel, status verifikasi, janji tanam/bayar, status fallback.
POLA_TEKS_INTERNAL = re.compile(
    r'BELUM VERIFIED|JANJI|DITANAM|DIBAYAR|PLANTED|PAID\s*·|'
    r'\bB\d+-\d+[a-z]?\b|fallback|bukan panel final', re.I)
LEVEL_KM = {'war': 350, 'micro': 20}  # region/tactical superseded [LOCKED 2026-12-25]
# Temuan LOCKED menahan (ERROR); sisanya [TEST pending Skipper] WARN
# saja, tidak menahan gerbang (kecuali --ketat eksplisit).
KODE_LOCKED = {'garnisun-diam-digambar', 'inset-di-atas-still',
               'wash-lingkaran', 'panel-kosong', 'sheet-basi-label',
               'sheet-basi-aset', 'sheet-basi-hash', 'tidak-ada-beat',
               'audit-crash', 'level-superseded', 'jn-bukan-rel',
               'warna-pihak',
               # aturan terkunci 2026-12-27 (gate_aturan)
               'beat_api', 'beat_transisi', 'zoom_kontinu',
               'wash_event', 'inventaris_aset', 'tile_prolog',
               # urutan rel prolog persis + tepi panel terlihat
               # FAIL (gate_aturan rel_prolog/tepi_panel)
               'rel_prolog', 'tepi_panel',
               'environment_persen', 'subtitle_light',
               'tahun_merah', 'landmark', 'furniture_zoom',
               'palet_v4', 'panel-region-superseded',
               'wash-tidak-terbaca', 'sonnet_1_9',
               # [LOCKED 2026-12-27] video-qa-rules; sebelumnya turun jadi WARN
               'wash_bentuk', 'furniture_tunggal', 'sfx_terpasang',
               'transisi_timing_vo', 'wash_warna'}
# warna pihak terkunci per episode: "cek".warna_pihak di profil episode


def _teks_tampil_beat(beat):
    """(medan, teks) yang benar-benar digambar ke layar beat ini.
    Medan catatan/ringkas/beat_info/peran adalah catatan produksi,
    sengaja tidak dipindai."""
    hasil = []
    for kunci in ('chip', 'teks_layar', 'judul', 'caption',
                  'route_label', 'kaki'):
        v = beat.get(kunci)
        if isinstance(v, str):
            hasil.append((kunci, v))
    for kunci in ('mata', 'baris', 'titik'):
        for baris in beat.get(kunci) or []:
            if isinstance(baris, (list, tuple)):
                for v in baris:
                    if isinstance(v, str):
                        hasil.append((kunci, v))
    for kunci in ('el', 'label', 'legend'):
        for e in beat.get(kunci) or []:
            if isinstance(e, dict) and isinstance(e.get('teks'), str):
                hasil.append(('%s[].teks' % kunci, e['teks']))
            elif isinstance(e, (list, tuple)):
                for v in e:
                    if isinstance(v, str):
                        hasil.append((kunci, v))
    inset = beat.get('inset')
    if isinstance(inset, dict):
        for e in inset.get('el') or []:
            if isinstance(e, dict) and isinstance(e.get('teks'), str):
                hasil.append(('inset.el[].teks', e['teks']))
    for e in beat.get('efek') or []:
        if isinstance(e, dict):
            for kunci in ('label', 'label_sebelum', 'label_sesudah',
                          'kartu', 'chip'):
                if isinstance(e.get(kunci), str):
                    hasil.append(('efek[].%s' % kunci, e[kunci]))
    return hasil


def _cek_beat(beat, blok_id, temuan, warna_pihak, plan=None):
    bid = beat.get('id') or beat.get('kode') or blok_id
    # Gate aturan terkunci 2026-12-27: ERROR, bukan WARN [TEST].
    _beat_gate = dict(beat)
    _beat_gate.setdefault('kode', bid)
    if str(blok_id or '').upper().startswith('PROLOG'):
        _beat_gate.setdefault('peran', 'rel-prolog')
    for _gate, _msg in _cek_beat_aturan(_beat_gate, plan=plan):
        _temuan(temuan, 'ERROR', _gate, None, bid, _msg,
                'Aturan terkunci mana yang dilanggar beat ini?',
                terkunci=True)  # semua temuan gate_aturan [LOCKED]
    visual = beat.get('visual') or beat.get('jenis_visual')
    if isinstance(visual, dict):
        visual = visual.get('jenis') or visual.get('type')
    if not visual and isinstance(beat.get('jenis'), str):
        j = beat['jenis'].upper()
        visual = ('still' if j.startswith('STILL') else
                  'peta' if j.startswith('PETA') else
                  'data' if 'DATA SHEET' in j else
                  'rel' if 'REL' in j else None)
    efek = beat.get('efek') or []
    for e in efek:
        jenis = e.get('jenis') or '?'
        kelas = e.get('kelas_tujuan') or e.get('tujuan')
        if not kelas:
            _temuan(temuan, 'ERROR', 'efek-tanpa-kelas-tujuan', None, bid,
                    'efek %s tanpa kelas_tujuan (%s)'
                    % (jenis, '/'.join(KELAS_TUJUAN)),
                    'Efek ini memindahkan, menjelaskan, memberi '
                    'umpan balik, atau sekadar menghias?')
        elif kelas not in KELAS_TUJUAN:
            _temuan(temuan, 'ERROR', 'kelas-tujuan-tak-dikenal', None, bid,
                    'efek %s kelas_tujuan %r di luar taksonomi'
                    % (jenis, kelas),
                    'Kelas tujuan mana yang jujur untuk efek ini?')
        elif kelas == 'dekorasi' and not (
                e.get('alasan_dekorasi') or e.get('alasan_tujuan')
                or e.get('alasan') or '').strip():
            _temuan(temuan, 'ERROR', 'dekorasi-tanpa-alasan', None, bid,
                    'efek %s kelas dekorasi tanpa alasan tertulis '
                    '(tells)' % jenis,
                    'Bila efek ini dicabut, informasi apa yang hilang?')
        if not (e.get('kaitan_tesis') or '').strip():
            _temuan(temuan, 'WARN', 'efek-tanpa-kaitan-tesis', None, bid,
                    'efek %s tanpa kaitan_tesis ke tesis blok' % jenis,
                    'Bagian tesis blok mana yang dibenarkan efek ini?')
        if e.get('kata_pemicu') is None:
            _temuan(temuan, 'ERROR', 'efek-tanpa-kata', None, bid,
                    'efek %s tanpa kata_pemicu VO' % jenis,
                    'Kata VO apa yang menyalakan efek ini?')
        elif isinstance(e.get('kata_pemicu'), str) and beat.get('vo') \
                and e['kata_pemicu'].lower() not in beat['vo'].lower():
            _temuan(temuan, 'ERROR', 'pemicu-di-luar-vo', None, bid,
                    'kata_pemicu %r bukan potongan persis VO beat ini'
                    % e['kata_pemicu'],
                    'Kata apa di VO ini yang menyalakan efeknya?')
        if e.get('model') == 'lingkaran':
            _temuan(temuan, 'ERROR', 'wash-lingkaran', None, bid,
                    'efek %s model radius lingkaran, bukan poligon/'
                    'tanggul wilayah' % jenis,
                    'Batas nyata apa yang dilanggar lingkaran ini?')
        if e.get('easing') == 'linear' and kelas != 'feedback':
            _temuan(temuan, 'WARN', 'easing-linear', None, bid,
                    'efek %s easing linear (hanya sah untuk cahaya/'
                    'rotasi mekanis)' % jenis,
                    'Gerak ini benda bermassa atau cahaya?')
    # anti-PPT mekanis per beat
    level_teks = beat.get('level_teks') or beat.get('teks_level')
    if isinstance(level_teks, (int, float)) \
            and level_teks > AMBANG_LEVEL_TEKS:
        _temuan(temuan, 'WARN', 'teks-lebih-dua-level', None, bid,
                '%s level teks dalam satu beat (>%d = slide)'
                % (level_teks, AMBANG_LEVEL_TEKS),
                'Level teks mana yang sebenarnya dibaca penonton?')
    kamera = beat.get('kamera') or {}
    zoom = kamera.get('zoom_akhir') or kamera.get('zoom') \
        or beat.get('zoom_akhir')
    gerak_lain = bool(efek) or beat.get('aksi_peta') \
        or beat.get('aksi_cerita')
    if isinstance(zoom, (int, float)) and 1.0 < zoom < AMBANG_KEN_BURNS \
            and not gerak_lain:
        _temuan(temuan, 'WARN', 'ken-burns-saja', None, bid,
                'zoom %.2f sebagai satu-satunya gerak beat '
                '(<%.2f = Ken Burns saja)' % (zoom, AMBANG_KEN_BURNS),
                'Apa yang berubah di beat ini selain kamera merayap?')
    teks_px = beat.get('teks_px') or beat.get('ukuran_teks_px')
    if isinstance(teks_px, (int, float)) \
            and teks_px < AMBANG_TEKS_PONSEL_PX:
        _temuan(temuan, 'WARN', 'teks-ponsel-kecil', None, bid,
                'teks %s px pada stage 1080 (<%d px tak terbaca di '
                'ponsel)' % (teks_px, AMBANG_TEKS_PONSEL_PX),
                'Teks ini untuk dibaca, atau hiasan yang menyamar?')
    highlight = beat.get('highlight') or {}
    if highlight and not (highlight.get('klaim_vo') or '').strip():
        _temuan(temuan, 'WARN', 'highlight-tanpa-klaim', None, bid,
                'highlight %r tanpa klaim VO yang ditegaskannya'
                % highlight.get('teks'),
                'Klaim VO apa yang sedang ditegaskan highlight ini?')
    if visual == 'still' and beat.get('inset'):
        _temuan(temuan, 'ERROR', 'inset-di-atas-still', None, bid,
                'inset di atas still; inset anchor hanya di data '
                'sheet, still bersih',
                'Kenapa still ini butuh inset, bukan zoom lokasi '
                'sebelumnya?')
    if visual == 'peta' and not efek and not beat.get('aksi_peta') \
            and not (beat.get('alasan_latar_diam') or '').strip() \
            and not (beat.get('alasan_peta_diam') or '').strip() \
            and not (beat.get('alasan_diam') or '').strip():
        _temuan(temuan, 'WARN', 'latar-diam-tanpa-alasan', None, bid,
                'beat peta tanpa efek/aksi dan tanpa alasan diam '
                'tertulis',
                'Background ini diam karena napas, atau karena '
                'tidak direncanakan?')
    # tells cacat nyata: garnisun diam + titik hitam
    for p in beat.get('pasukan') or []:
        digambar = p.get('digambar', True)
        if digambar and not p.get('bergerak') and not p.get('beraksi') \
                and not p.get('kontak'):
            _temuan(temuan, 'ERROR', 'garnisun-diam-digambar', None, bid,
                    'blok pasukan %r digambar padahal diam dan tidak '
                    'melakukan kontak (aturan terkunci: garnisun '
                    'diam dan tidak melakukan kontak tidak digambar)'
                    % (p.get('nama') or p.get('pihak')),
                    'Aksi apa yang dilakukan blok ini di beat ini?')
        warna = p.get('warna_rgb') or p.get('warna')
        if isinstance(warna, (list, tuple)) and len(warna) >= 3 \
                and all(isinstance(c, (int, float))
                        and c < AMBANG_NYARIS_HITAM for c in warna[:3]):
            _temuan(temuan, 'ERROR', 'titik-hitam', None, bid,
                    'blok pasukan %r warna %s nyaris hitam, tak '
                    'terbaca sebagai pihak' % (p.get('nama')
                                               or p.get('pihak'),
                                               list(warna[:3])),
                    'Pihak apa yang dibaca penonton dari titik hitam '
                    'ini?')
    for lab in beat.get('label') or []:
        if isinstance(lab, dict) and not lab.get('objek') \
                and not lab.get('data_penggerak'):
            _temuan(temuan, 'WARN', 'label-tempelan', None, bid,
                    'label %r tanpa objek/data penggerak yang '
                    'ditempelinya' % lab.get('teks'),
                    'Label ini menempel pada apa, dan apa yang '
                    'menggerakkannya?')
    # teks internal tampil di layar (SP-3, P0-3 review Opus)
    for medan, teks in _teks_tampil_beat(beat):
        if POLA_TEKS_INTERNAL.search(teks):
            _temuan(temuan, 'ERROR', 'teks-internal-di-layar', None, bid,
                    'medan tampil %s memuat teks internal %r; kode/'
                    'status/catatan hanya di medan catatan'
                    % (medan, teks),
                    'Apa yang harus dibaca penonton di sini?')
    # JN wajib Rel, bukan peta/data sheet (SP-4)
    if str(bid).startswith('JN'):
        jenis_jn = str(beat.get('jenis') or visual or '').upper()
        if 'REL' not in jenis_jn:
            _temuan(temuan, 'ERROR', 'jn-bukan-rel', None, bid,
                    'JN berjenis %r; JN diucapkan di atas gerak Rel '
                    'Fullscreen' % (beat.get('jenis') or visual),
                    'Kenapa jeda napas ini bukan segmen Rel?')
    # level vs km (SP-5)
    level = str(beat.get('level') or '').lower()
    if level in ('region', 'tactical'):
        _temuan(temuan, 'ERROR', 'level-superseded', None, bid,
                'level %s superseded: zoom kontinu [LOCKED 2026-12-25]'
                % level, 'Zoom kontinu berapa km beat ini?')
    km = beat.get('km') or beat.get('frame_km')
    if level in LEVEL_KM and isinstance(km, (int, float)) \
            and km != LEVEL_KM[level]:
        _temuan(temuan, 'ERROR', 'level-km-tidak-cocok', None, bid,
                'level %s tetapi km %s (terkunci %d)'
                % (level, km, LEVEL_KM[level]),
                'Level mana yang sebenarnya digambar beat ini?')
    # el[] data nyata: blok pasukan tanpa panah/kontak = diam digambar
    el = [e for e in beat.get('el') or [] if isinstance(e, dict)]
    if el:
        jenis_el = [e.get('t') for e in el]
        if 'blok' in jenis_el and not any(
                t in jenis_el for t in ('panah', 'kontak', 'rute',
                                        'kapal', 'cincin')):  # cincin kepung = aksi pengepungan (B8-13/B13-02)
            _temuan(temuan, 'ERROR', 'garnisun-diam-digambar', None, bid,
                    'el blok pasukan tanpa elemen panah/kontak di beat '
                    'ini (pasukan hanya tampil bila beraksi/bergerak)',
                    'Aksi apa yang dilakukan blok ini di beat ini?')
        for e in el:
            if e.get('t') != 'blok':
                continue
            nama = str(e.get('teks') or e.get('nama') or '').lower()
            warna = e.get('warna') or e.get('warna_rgb')
            for pihak, wajib in warna_pihak.items():
                if pihak in nama and isinstance(warna, (list, tuple)) \
                        and tuple(warna[:3]) != tuple(wajib):
                    _temuan(temuan, 'ERROR', 'warna-pihak', None, bid,
                            'blok %r warna %s, terkunci %s'
                            % (e.get('teks'), list(warna[:3]),
                               list(wajib)),
                            'Pihak lawan mana yang dibedakan warna ini?')
    # pohon keputusan transisi
    transisi = beat.get('transisi_masuk') or beat.get('transisi') or {}
    if isinstance(transisi, str):
        transisi = {'jenis': transisi}
    jenis_t = transisi.get('jenis')
    # 'tanpa' = tanpa transisi. Crossfade/dissolve BUKAN alias
    # fade: keduanya FAIL gate_aturan (beat_transisi).
    jenis_t = {'tanpa': 'awal'}.get(jenis_t, jenis_t)
    if jenis_t:
        hubungan = transisi.get('hubungan')
        if jenis_t not in TRANSISI_SAH:
            _temuan(temuan, 'WARN', 'transisi-tak-dikenal', None, bid,
                    'transisi %r di luar pohon keputusan %s'
                    % (jenis_t, '/'.join(TRANSISI_SAH)),
                    'Hubungan apa antara shot ini dan sebelumnya?')
        elif hubungan in POHON_TRANSISI \
                and jenis_t not in POHON_TRANSISI[hubungan]:
            _temuan(temuan, 'WARN', 'transisi-melawan-pohon', None, bid,
                    'hubungan %r memakai %r; pohon menyarankan %s'
                    % (hubungan, jenis_t,
                       '/'.join(POHON_TRANSISI[hubungan])),
                    'Kenapa hubungan %s dijawab transisi %s?'
                    % (hubungan, jenis_t))
        if jenis_t == 'fade' \
                and not (transisi.get('alasan') or '').strip():
            _temuan(temuan, 'WARN', 'section-fade-tanpa-alasan', None,
                    bid,
                    'transisi %s tanpa alasan (section fade = slide)'
                    % jenis_t,
                    'Apa yang putus di sini sampai harus memudar?')
    return jenis_t


def _cek_antar_beat(beats, blok_id, transisi_list, temuan):
    for i in range(1, len(beats)):
        a, b = beats[i - 1], beats[i]
        bid = b.get('id') or b.get('kode') or blok_id
        va = a.get('visual') or a.get('jenis_visual')
        vb = b.get('visual') or b.get('jenis_visual')
        if isinstance(va, dict):
            va = va.get('jenis')
        if isinstance(vb, dict):
            vb = vb.get('jenis')
        if va == vb == 'peta' and not b.get('efek') \
                and not b.get('aksi_peta'):
            _temuan(temuan, 'WARN', 'peta-sama-dua-beat', None, bid,
                    'peta sama dua beat berurutan tanpa efek/aksi '
                    '(slide)',
                    'Informasi baru apa yang dibawa beat kedua?')
    jenis = [t for t in transisi_list if t and t != 'awal']
    if len(jenis) >= 4 and len(set(jenis)) == 1:
        _temuan(temuan, 'WARN', 'transisi-template', None, blok_id,
                'semua %d transisi blok berjenis %r (transisi '
                'template)' % (len(jenis), jenis[0]),
                'Semua sambungan blok ini benar-benar berhubungan '
                'dengan cara yang sama?')


# ------------------------------------------------------ cek per panel
def _cek_panel(panel, temuan):
    for p in panel:
        pid = p.get('id') or p.get('kode') or '-'
        bid = p.get('beat') or p.get('beat_id')
        isi = p.get('isi_jenis') or p.get('jenis_isi')
        label = p.get('label_jenis') or p.get('jenis_label')
        # field kosong = gagal, bukan lolos diam-diam (P1-6 review
        # Opus engine): tanpa field ini panel tidak bisa dinilai
        for medan, nilai in (('lebar_px', p.get('lebar_px')),
                             ('label_jenis', label),
                             ('isi_jenis', isi)):
            if nilai is None or nilai == '':
                _temuan(temuan, 'ERROR', 'panel-field-kosong', pid, bid,
                        'panel tanpa %s; field kosong tidak bisa '
                        'dinilai audit' % medan,
                        'Panel ini sebenarnya berisi apa, selebar apa?')
        kosong = p.get('kosong') or p.get('placeholder') \
            or isi in (None, '', 'kosong', 'placeholder')
        if kosong and not p.get('belum_selesai'):
            _temuan(temuan, 'ERROR', 'panel-kosong', pid, bid,
                    'panel kosong/placeholder pada sheet yang '
                    'diklaim selesai',
                    'Panel ini menjanjikan bukti apa yang belum ada?')
        if label and isi and label != isi:
            _temuan(temuan, 'ERROR', 'sheet-basi-label', pid, bid,
                    'label panel %r tetapi isi %r (label tidak cocok '
                    'isi / sheet basi)' % (label, isi),
                    'Panel ini bukti untuk klaim yang mana?')
        if p.get('aset_ada') and p.get('label_menyatakan_belum_ada'):
            _temuan(temuan, 'ERROR', 'sheet-basi-aset', pid, bid,
                    'caption menyatakan aset belum ada padahal aset '
                    'sudah ada di manifest (sheet basi)',
                    'Sheet ini digenerate dari manifest yang mana?')
        hash_panel = p.get('hash') or p.get('aset_hash')
        hash_manifest = p.get('manifest_hash')
        if hash_panel and hash_manifest and hash_panel != hash_manifest:
            _temuan(temuan, 'ERROR', 'sheet-basi-hash', pid, bid,
                    'hash panel %s != hash manifest %s (aset sudah '
                    'diganti, sheet belum digenerate ulang)'
                    % (str(hash_panel)[:12], str(hash_manifest)[:12]),
                    'Versi aset mana yang sedang divonis di panel ini?')
        lebar = p.get('lebar_px')
        if isinstance(lebar, (int, float)) \
                and lebar < AMBANG_PANEL_SHEET_PX \
                and not p.get('versi_ponsel'):
            _temuan(temuan, 'ERROR', 'panel-terlalu-kecil', pid, bid,
                    'panel %s px < %d px; anakronisme/glif/wajah tak '
                    'bisa dinilai' % (lebar, AMBANG_PANEL_SHEET_PX),
                    'Cacat apa yang bisa terlihat pada ukuran ini?')
        if label in ('region', 'tactical') or isi in ('region',
                                                      'tactical'):
            _temuan(temuan, 'ERROR', 'panel-region-superseded',
                    pid, bid,
                    'panel berlabel %r/%r: region/tactical bukan '
                    'kategori frame, zoom kontinu dinyatakan '
                    'frame_km [LOCKED 2026-12-25]' % (label, isi),
                    'Frame_km berapa panel ini sebenarnya?')
        # Non-wash sah: panel tanpa wash bukan cacat. Wash yang
        # dinyatakan (negara VO/event) tetapi tidak terbaca baru
        # cacat; wash_terbaca kosong tidak dituntut.
        _wash_panel = p.get('wash') or p.get('mask') or []
        if _wash_panel and p.get('wash_terbaca') is False:
            _temuan(temuan, 'ERROR', 'wash-tidak-terbaca', pid, bid,
                    'panel menyatakan wash %r tetapi wash tidak '
                    'terbaca; wash hanya negara VO/area event dan '
                    'wajib terbaca bila dinyatakan' % (_wash_panel,),
                    'Negara VO/event mana yang wash-nya harus terbaca?')
        teks_px = p.get('teks_px') or p.get('ukuran_teks_px')
        if isinstance(teks_px, (int, float)) \
                and teks_px < AMBANG_TEKS_PONSEL_PX:
            _temuan(temuan, 'WARN', 'teks-ponsel-kecil', pid, bid,
                    'teks panel %s px pada stage 1080 (<%d px)'
                    % (teks_px, AMBANG_TEKS_PONSEL_PX),
                    'Teks ini untuk dibaca di ponsel, atau tidak?')


# ---------------------------------------------------------------- API
def audit(plan):
    """Audit satu plan/sheet; kembalikan daftar temuan beralamat
    panel:beat, masing-masing bukti + pertanyaan tesis.

    0 beat diperiksa = ERROR (tidak-ada-beat): audit tidak boleh
    melaporkan lolos tanpa memeriksa apa pun. Crash atas satu
    blok/beat/panel menjadi temuan audit-crash, bukan traceback.
    """
    temuan = []
    try:
        blok = _blok_daftar(plan)
    except Exception as e:  # bentuk masukan tak terduga
        _temuan(temuan, 'ERROR', 'audit-crash', None, '-',
                'audit crash membaca daftar blok: %s: %s'
                % (type(e).__name__, e),
                'Bentuk plan apa ini, dan beatnya di mana?')
        blok = []
    n_beat = 0
    warna_pihak = aturan_episode(plan).get('warna_pihak') or {}
    for b in blok:
        bid = b.get('id') or b.get('kode') or '-'
        try:
            _cek_blok(b, temuan)
        except Exception as e:
            _temuan(temuan, 'ERROR', 'audit-crash', None, bid,
                    'audit crash di blok ini: %s: %s'
                    % (type(e).__name__, e),
                    'Field blok mana yang bentuknya tidak sah?')
        beats = b.get('beats') or []
        n_beat += len(beats)
        transisi_list = []
        for beat in beats:
            try:
                transisi_list.append(_cek_beat(beat, bid, temuan,
                                                warna_pihak, plan))
            except Exception as e:
                transisi_list.append(None)
                _temuan(temuan, 'ERROR', 'audit-crash', None,
                        beat.get('id') or beat.get('kode') or bid,
                        'audit crash di beat ini: %s: %s'
                        % (type(e).__name__, e),
                        'Field beat mana yang bentuknya tidak sah?')
        try:
            _cek_antar_beat(beats, bid, transisi_list, temuan)
        except Exception as e:
            _temuan(temuan, 'ERROR', 'audit-crash', None, bid,
                    'audit crash antar-beat: %s: %s'
                    % (type(e).__name__, e),
                    'Beat mana yang bentuknya tidak sah?')
    try:
        _cek_antar_blok(blok, temuan)
    except Exception as e:
        _temuan(temuan, 'ERROR', 'audit-crash', None, '-',
                'audit crash antar-blok: %s: %s'
                % (type(e).__name__, e),
                'Blok mana yang bentuknya tidak sah?')
    try:
        panel = _panel_daftar(plan, blok)
    except Exception as e:
        panel = []
        _temuan(temuan, 'ERROR', 'audit-crash', None, '-',
                'audit crash membaca panel: %s: %s'
                % (type(e).__name__, e),
                'Panel sheet ini bentuknya apa?')
    for p in panel:
        try:
            _cek_panel([p], temuan)
        except Exception as e:
            _temuan(temuan, 'ERROR', 'audit-crash',
                    p.get('id') or p.get('kode'), p.get('beat'),
                    'audit crash di panel ini: %s: %s'
                    % (type(e).__name__, e),
                    'Field panel mana yang bentuknya tidak sah?')
    # jumlah panel melawan manifest wajib dinyatakan bila ada panel
    if panel:
        dinyatakan = None
        if isinstance(plan, dict):
            dinyatakan = plan.get('jumlah_panel_manifest')
            sheet = plan.get('sheet')
            if dinyatakan is None and isinstance(sheet, dict):
                dinyatakan = sheet.get('jumlah_panel_manifest')
        if dinyatakan is None:
            _temuan(temuan, 'ERROR', 'panel-manifest-hilang', None, '-',
                    '%d panel diaudit tanpa jumlah_panel_manifest; '
                    'kelengkapan sheet tidak terbukti' % len(panel),
                    'Manifest menyatakan berapa panel untuk sheet ini?')
        elif dinyatakan != len(panel):
            _temuan(temuan, 'ERROR', 'panel-manifest-beda', None, '-',
                    'jumlah_panel_manifest %s tetapi %d panel diaudit'
                    % (dinyatakan, len(panel)),
                    'Panel mana yang hilang atau berlebih dari sheet?')
    if n_beat == 0:
        _temuan(temuan, 'ERROR', 'tidak-ada-beat', None, '-',
                '0 beat diperiksa (%d blok, %d panel); audit tanpa '
                'beat bukan lolos' % (len(blok), len(panel)),
                'Beat plan ini ada di field apa?')
    audit.terakhir = {'beat_diperiksa': n_beat,
                      'blok_diperiksa': len(blok),
                      'panel_diperiksa': len(panel)}
    return temuan


def spesimen_efek(daftar):
    """Spesifikasi specimen efek untuk vonis Skipper (Fluke showcase
    + genjutsu the room): tiap efek satu baris panel fraksi 0/0,5/1
    berdampingan, berlabel kelas tujuan + kata pemicu, catatan
    terpin per panel. Bukan render; spesifikasi sheet frame diam.

    daftar: [{jenis, kelas_tujuan, kata_pemicu, kandidat?}] atau
    daftar string jenis. Kandidat >1 = varian berdampingan, tiap
    kandidat satu baris.
    """
    baris = []
    for item in daftar:
        if isinstance(item, str):
            item = {'jenis': item}
        kandidat = item.get('kandidat') or [item.get('nama') or 'utama']
        for k in kandidat:
            baris.append({
                'jenis': item.get('jenis'),
                'kandidat': k,
                'kelas_tujuan': item.get('kelas_tujuan'),
                'kata_pemicu': item.get('kata_pemicu'),
                'panel': [{'fraksi': f, 'catatan_terpin': None}
                          for f in (0.0, 0.5, 1.0)],
                'vonis': None,  # diisi Skipper: pilih / tolak + alasan
            })
    return {'spesimen': baris,
            'catatan': 'frame diam fraksi 0/0,5/1; vonis mata Skipper '
                       'sebelum efek masuk blok; bukan render video'}


def format_laporan(temuan):
    baris = []
    for t in temuan:
        baris.append('%s %s [%s] bukti: %s | tanya tesis: %s'
                     % (t['level'], t['lokasi'], t['kode'], t['bukti'],
                        t['pertanyaan_tesis']))
    n_err = sum(1 for t in temuan if t['level'] == 'ERROR')
    stat = getattr(audit, 'terakhir', {})
    baris.append('audit: %d ERROR, %d WARN (beat diperiksa: %s, '
                 'blok: %s, panel: %s)'
                 % (n_err, len(temuan) - n_err,
                    stat.get('beat_diperiksa', '?'),
                    stat.get('blok_diperiksa', '?'),
                    stat.get('panel_diperiksa', '?')))
    return '\n'.join(baris)


def main(argv):
    args = [a for a in argv[1:] if not a.startswith('--')]
    if '--spesimen' in argv:
        idx = argv.index('--spesimen')
        jenis = argv[idx + 1].split(',') if idx + 1 < len(argv) else []
        print(json.dumps(spesimen_efek(jenis), ensure_ascii=False,
                         indent=2))
        return 0
    if not args:
        print(__doc__.split('Masukan:')[0].strip(), file=sys.stderr)
        return 2
    try:
        teks = sys.stdin.read() if args[0] == '-' \
            else open(args[0], encoding='utf-8').read()
        plan = json.loads(teks)
    except (OSError, ValueError) as e:
        print('ERROR -:- [masukan-tidak-terbaca] bukti: %s: %s | '
              'tanya tesis: plan JSON-nya yang mana?'
              % (type(e).__name__, e))
        print('audit: 1 ERROR, 0 WARN (beat diperiksa: 0)')
        return 1
    temuan = audit(plan)
    if '--json' in argv:
        print(json.dumps(temuan, ensure_ascii=False, indent=2))
    else:
        print(format_laporan(temuan))
    gagal = any(t['level'] == 'ERROR' for t in temuan) \
        or ('--ketat' in argv and temuan)
    return 1 if gagal else 0


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
