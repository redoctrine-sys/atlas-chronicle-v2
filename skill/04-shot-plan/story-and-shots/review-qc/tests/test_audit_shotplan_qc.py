#!/usr/bin/env python3
"""Tes audit_shotplan_qc: shot plan (tesis/konsep/tujuan/through-line/
pohon transisi/fingerprint/coret generik/anggaran babak) + QC
(anti-PPT mekanis, tells cacat nyata, laporan panel:beat, specimen)."""
import copy
import os
import sys

sys.path.insert(0, os.path.join(
    os.path.dirname(os.path.abspath(__file__)), *[".."] * 4,
    "08-qc", "video-qa", "creator", "scripts"))
import audit_shotplan_qc as A  # noqa: E402

n = 0


def ok(cond, nama):
    global n
    assert cond, nama
    n += 1


def kode(temuan):
    return {t['kode'] for t in temuan}


BLOK_BERSIH = {
    'id': 'B4', 'babak': 'II', 'blok_besar': True,
    'tesis_gerak': 'Air sungai yang naik menutup satu-satunya jalan '
                   'keluar kota.',
    'konsep_blok': 'sebelum-sesudah',
    'through_line': {'subjek': 'sungai Tigris', 'fraksi_durasi': 0.85},
    'fingerprint': {'objek_utama': 'sungai', 'buka': 'zoom-lokasi',
                    'tutup': 'still-kota-kosong',
                    'visual_dominan': 'war'},
    'kandidat_penataan': [
        {'nama': 'peta lalu still bergantian', 'dicoret': True,
         'alasan_coret': 'generik: penataan bawaan semua agent'},
        {'nama': 'sungai persisten, kota menyusut'},
        {'nama': 'angka ketinggian air hidup'}],
    'rekomendasi_penataan': 1,
    'anggaran_gerak': {'kelas': 'spektakel', 'alasan': 'klimaks babak'},
    'beats': [
        {'id': 'B4-09', 'visual': 'peta', 'aksi_peta': 'banjir',
         'efek': [{'jenis': 'wash-menyebar',
                   'kelas_tujuan': 'demonstrasi', 'kata_pemicu': 3,
                   'kaitan_tesis': 'air menutup jalan keluar'}],
         'transisi_masuk': {'jenis': 'shared-axis', 'hubungan': 'ruang',
                            'alasan': 'region ke tactical'}},
        {'id': 'B4-10', 'visual': 'still',
         'transisi_masuk': {'jenis': 'cut-ke-gerak',
                            'hubungan': 'di-tempat',
                            'alasan': 'still masuk di kata kejadian'}}],
}

# blok bersih lolos tanpa temuan
ok(A.audit({'blok': [copy.deepcopy(BLOK_BERSIH)]}) == [], 'blok bersih')

# tesis / konsep / through-line / fingerprint / anggaran hilang
t = A.audit({'blok': [{'id': 'BX', 'beats': []}]})
for k in ('tesis-hilang', 'konsep-hilang', 'through-line-hilang',
          'fingerprint-hilang', 'anggaran-gerak-hilang'):
    ok(k in kode(t), 'hilang: ' + k)
ok(all(x['bukti'] and x['pertanyaan_tesis'] for x in t),
   'semua temuan bukti+pertanyaan tesis')
ok(all(':' in x['lokasi'] for x in t), 'alamat panel:beat')

# konsep di luar menu + through-line tipis + tesis kepanjangan
b = copy.deepcopy(BLOK_BERSIH)
b['konsep_blok'] = 'montase-keren'
b['through_line']['fraksi_durasi'] = 0.3
b['tesis_gerak'] = 'Satu. Dua kalimat di sini.'
k = kode(A.audit({'blok': [b]}))
ok('konsep-tak-dikenal' in k and 'through-line-tipis' in k
   and 'tesis-panjang' in k, 'konsep asing/tipis/tesis panjang')

# coret kandidat generik: belum dicoret, coret tanpa alasan,
# rekomendasi menunjuk yang dicoret, blok besar kandidat kurang
b = copy.deepcopy(BLOK_BERSIH)
for kd in b['kandidat_penataan']:
    kd.pop('dicoret', None)
ok('kandidat-generik-belum-dicoret' in kode(A.audit({'blok': [b]})),
   'belum dicoret')
b = copy.deepcopy(BLOK_BERSIH)
b['kandidat_penataan'][0].pop('alasan_coret')
b['rekomendasi_penataan'] = 0
k = kode(A.audit({'blok': [b]}))
ok('coret-tanpa-alasan' in k and 'rekomendasi-dicoret' in k,
   'coret tanpa alasan + rekomendasi dicoret')
b = copy.deepcopy(BLOK_BERSIH)
b['kandidat_penataan'] = b['kandidat_penataan'][:1]
ok('kandidat-kurang' in kode(A.audit({'blok': [b]})), 'kandidat kurang')

# antar-blok: konsep sama + fingerprint sama + spektakel berurutan
b2 = copy.deepcopy(BLOK_BERSIH)
b2['id'] = 'B5'
k = kode(A.audit({'blok': [copy.deepcopy(BLOK_BERSIH), b2]}))
ok('konsep-sama-berurutan' in k and 'fingerprint-sama-berurutan' in k
   and 'spektakel-berurutan' in k, 'antar-blok seragam diperingatkan')
b2['konsep_blok'] = 'perjalanan-rute'
b2['fingerprint'] = {'objek_utama': 'jalan', 'buka': 'rel',
                     'tutup': 'peta', 'visual_dominan': 'region'}
b2['anggaran_gerak'] = {'kelas': 'restraint'}
ok(A.audit({'blok': [copy.deepcopy(BLOK_BERSIH), b2]}) == [],
   'blok tetangga beda bersih')

# kelas tujuan efek: hilang, asing, dekorasi tanpa alasan = tells;
# dekorasi beralasan lolos; tanpa kaitan tesis / kata pemicu
def beat_efek(efek):
    b = copy.deepcopy(BLOK_BERSIH)
    b['beats'] = [{'id': 'B4-01', 'visual': 'peta', 'efek': [efek]}]
    return A.audit({'blok': [b]})


ok('efek-tanpa-kelas-tujuan' in kode(beat_efek(
    {'jenis': 'pin-spring', 'kata_pemicu': 1, 'kaitan_tesis': 'x'})),
   'efek tanpa kelas')
ok('kelas-tujuan-tak-dikenal' in kode(beat_efek(
    {'jenis': 'pin-spring', 'kelas_tujuan': 'keren', 'kata_pemicu': 1,
     'kaitan_tesis': 'x'})), 'kelas asing')
ok('dekorasi-tanpa-alasan' in kode(beat_efek(
    {'jenis': 'pin-spring', 'kelas_tujuan': 'dekorasi',
     'kata_pemicu': 1, 'kaitan_tesis': 'x'})), 'dekorasi tells')
ok(beat_efek({'jenis': 'pin-spring', 'kelas_tujuan': 'dekorasi',
              'kata_pemicu': 1, 'kaitan_tesis': 'pin = kota',
              'alasan_dekorasi': 'penanda pin prolog'}) == [],
   'dekorasi beralasan lolos')
k = kode(beat_efek({'jenis': 'pin-spring',
                    'kelas_tujuan': 'feedback'}))
ok('efek-tanpa-kaitan-tesis' in k and 'efek-tanpa-kata' in k,
   'tanpa kaitan tesis/kata')

# pohon transisi: melawan pohon, section fade tanpa alasan, asing
def beat_transisi(tr):
    b = copy.deepcopy(BLOK_BERSIH)
    b['beats'] = [{'id': 'B4-01', 'visual': 'still',
                   'transisi_masuk': tr}]
    return A.audit({'blok': [b]})


ok('transisi-melawan-pohon' in kode(beat_transisi(
    {'jenis': 'fade', 'hubungan': 'ruang', 'alasan': 'x'})),
   'fade untuk hubungan ruang melawan pohon')
ok('section-fade-tanpa-alasan' in kode(beat_transisi(
    {'jenis': 'fade-through', 'hubungan': 'tanpa-hubungan'})),
   'section fade tanpa alasan')
ok(beat_transisi({'jenis': 'rel-fullscreen',
                  'hubungan': 'tanpa-hubungan',
                  'alasan': 'ganti blok'}) == [], 'rel sah tanpa hubungan')
ok('transisi-tak-dikenal' in kode(beat_transisi(
    {'jenis': 'putar-balik', 'alasan': 'x'})), 'transisi asing')

# anti-PPT mekanis: >2 level teks, Ken Burns saja, teks ponsel,
# highlight tanpa klaim, latar diam, peta sama dua beat, template
b = copy.deepcopy(BLOK_BERSIH)
b['beats'] = [
    {'id': 'B4-01', 'visual': 'peta', 'level_teks': 3,
     'kamera': {'zoom_akhir': 1.04}, 'teks_px': 18,
     'highlight': {'teks': '1258'}},
    {'id': 'B4-02', 'visual': 'peta'}]
k = kode(A.audit({'blok': [b]}))
for kode_ in ('teks-lebih-dua-level', 'ken-burns-saja',
              'teks-ponsel-kecil', 'highlight-tanpa-klaim',
              'latar-diam-tanpa-alasan', 'peta-sama-dua-beat'):
    ok(kode_ in k, 'anti-PPT: ' + kode_)
b = copy.deepcopy(BLOK_BERSIH)
b['beats'] = [{'id': 'B4-0%d' % i, 'visual': 'still',
               'transisi_masuk': {'jenis': 'fade',
                                  'hubungan': 'di-tempat',
                                  'alasan': 'ganti isi'}}
              for i in range(1, 6)]
ok('transisi-template' in kode(A.audit({'blok': [b]})),
   'transisi template sama semua')

# tells cacat nyata Atlas
b = copy.deepcopy(BLOK_BERSIH)
b['beats'] = [{'id': 'B4-09', 'visual': 'still', 'inset': True,
               'efek': [{'jenis': 'wash-menyebar',
                         'kelas_tujuan': 'demonstrasi',
                         'kata_pemicu': 1, 'kaitan_tesis': 'banjir',
                         'model': 'lingkaran'}],
               'pasukan': [
                   {'nama': 'garnisun Baghdad', 'bergerak': False,
                    'kontak': False, 'warna_rgb': [45, 105, 185]},
                   {'nama': 'Abbasid', 'bergerak': True,
                    'warna_rgb': [10, 12, 30]}],
               'label': [{'teks': 'Baghdad'}]}]
t = A.audit({'blok': [b]})
k = kode(t)
for kode_ in ('inset-di-atas-still', 'wash-lingkaran',
              'garnisun-diam-digambar', 'titik-hitam',
              'label-tempelan'):
    ok(kode_ in k, 'tells: ' + kode_)
# garnisun diam TAPI kontak = sah (syarat gabungan persis);
# garnisun diam tidak digambar = sah; biru terbaca bukan titik hitam
b['beats'][0].update({'visual': 'peta', 'inset': False, 'efek': [],
                      'aksi_peta': 'kontak di gerbang',
                      'label': [{'teks': 'Baghdad',
                                 'objek': 'kota'}],
                      'pasukan': [
                          {'nama': 'garnisun', 'bergerak': False,
                           'kontak': True,
                           'warna_rgb': [45, 105, 185]},
                          {'nama': 'cadangan', 'bergerak': False,
                           'kontak': False, 'digambar': False}]})
ok(A.audit({'blok': [b]}) == [], 'kontak/tidak-digambar/biru terbaca sah')

# panel/sheet: kosong, basi label/aset/hash, kecil, region tanpa wash;
# alamat laporan panel:beat persis
plan = {'blok': [copy.deepcopy(BLOK_BERSIH)],
        'jumlah_panel_manifest': 3,
        'panel': [
            {'id': 'P01', 'beat': 'B4-09', 'isi_jenis': 'kosong',
             'label_jenis': 'kosong', 'lebar_px': 640},
            {'id': 'P02', 'beat': 'B4-09', 'isi_jenis': 'still',
             'label_jenis': 'peta', 'lebar_px': 320},
            {'id': 'P03', 'beat': 'B4-10', 'isi_jenis': 'region',
             'label_jenis': 'region', 'lebar_px': 640,
             'wash_terbaca': False, 'aset_ada': True,
             'label_menyatakan_belum_ada': True,
             'hash': 'aaaa1111bbbb', 'manifest_hash': 'cccc2222dddd'}]}
t = A.audit(plan)
k = kode(t)
for kode_ in ('panel-kosong', 'sheet-basi-label', 'panel-terlalu-kecil',
              'region-tanpa-wash', 'sheet-basi-aset', 'sheet-basi-hash'):
    ok(kode_ in k, 'sheet: ' + kode_)
ok(any(x['lokasi'] == 'P02:B4-09' for x in t), 'alamat P02:B4-09')
laporan = A.format_laporan(t)
ok('P02:B4-09' in laporan and 'tanya tesis:' in laporan
   and 'ERROR' in laporan, 'format laporan panel:beat')
# sheet belum selesai: placeholder sah, tidak disebut lulus
plan['jumlah_panel_manifest'] = 1
plan['panel'] = [{'id': 'P01', 'beat': 'B4-09', 'isi_jenis': 'kosong',
                  'label_jenis': 'kosong',
                  'belum_selesai': True, 'lebar_px': 640}]
ok(A.audit(plan) == [], 'placeholder sheet belum selesai sah')

# specimen efek: fraksi 0/0,5/1, varian berdampingan, vonis kosong
s = A.spesimen_efek([
    {'jenis': 'belah-wilayah', 'kelas_tujuan': 'demonstrasi',
     'kata_pemicu': 2, 'kandidat': ['mask-poligon', 'arsir-tumbuh']},
    'pin-spring'])
ok(len(s['spesimen']) == 3, 'specimen 2 varian + 1 tunggal')
ok(all([p['fraksi'] for p in r['panel']] == [0.0, 0.5, 1.0]
       for r in s['spesimen']), 'specimen fraksi 0/0,5/1')
ok(all(r['vonis'] is None for r in s['spesimen']),
   'specimen vonis menunggu Skipper')

print('test_audit_shotplan_qc: %d/%d lulus' % (n, n))

# bentuk data beat nyata ep2: blok nama string, beat di baris[].beats
t = A.audit({'blok': 'PROLOG', 'baris': [
    {'kode': 'P01', 'beats': [{'id': 'P01a', 'visual': 'peta'}]}]})
ok('tesis-hilang' in kode(t)
   and any(x['lokasi'] == '-:P01a' for x in t),
   'data nyata baris[].beats terbaca, bukan lolos diam-diam')
print('test_audit_shotplan_qc tambahan: bentuk data nyata lulus')
ok(beat_transisi({'jenis': 'tanpa'}) == [], 'alias tanpa sah')
ok('section-fade-tanpa-alasan' in kode(beat_transisi(
    {'jenis': 'crossfade', 'hubungan': 'di-tempat'})),
   'alias crossfade dinilai sebagai fade')
print('test_audit_shotplan_qc tambahan: alias transisi lulus')


# --- regresi review Opus malam: lolos palsu / crash / field kosong
# 0 beat diperiksa = ERROR, bukan lolos
for masukan in ({}, {'blok': []}, {'panel': []}, {'beat': []},
                'bukan-dict', 42):
    t = A.audit(masukan)
    ok('tidak-ada-beat' in kode(t)
       and any(x['level'] == 'ERROR' for x in t),
       '0 beat ERROR: %r' % (masukan,))
ok(A.audit.terakhir['beat_diperiksa'] == 0, 'statistik 0 beat')

# bentuk data nyata: blok angka, kunci beat, panel angka (jumlah)
t = A.audit({'blok': 24, 'panel': 16, 'beat': [
    {'kode': 'B24-01', 'jenis': 'PETA REGION', 'vo': 'x'},
    {'kode': 'B24-02', 'jenis': 'STILL', 'vo': 'y'}]})
ok(A.audit.terakhir['beat_diperiksa'] == 2, 'data nyata 2 beat')
ok('tidak-ada-beat' not in kode(t), 'data nyata bukan 0 beat')
ok(any(x['lokasi'] == '-:B24' for x in t), 'blok angka jadi B24')

# beat.panel dict (frame_beat) + panel bukan list tidak crash
b = copy.deepcopy(BLOK_BERSIH)
b['beats'][0]['panel'] = {'mode': 'panel', 'judul': 'x'}
b['panel'] = 7
ok(A.audit({'blok': [b]}) == [], 'panel dict/angka diabaikan')

# crash satu beat menjadi temuan, beat lain tetap diaudit
b = copy.deepcopy(BLOK_BERSIH)
b['beats'] = [{'id': 'B4-01', 'visual': 'still',
               'efek': [{'jenis': 'pin-spring', 'kelas_tujuan': 'feedback',
                         'kata_pemicu': 1, 'kaitan_tesis': 'x',
                         'alasan_dekorasi': 123}]},
              {'id': 'B4-02', 'visual': 'still'}]
# alasan_dekorasi angka hanya disentuh bila kelas dekorasi; pakai
# bentuk yang benar-benar meledak di cek lama: pasukan bukan dict
b['beats'][0]['pasukan'] = ['bukan-dict']
t = A.audit({'blok': [b]})
ok('audit-crash' in kode(t), 'crash beat jadi temuan')
ok(A.audit.terakhir['beat_diperiksa'] == 2, 'beat lain tetap dihitung')

# field panel kosong gagal satu-satu
def panel_satu(p, manifest=1):
    return A.audit({'blok': [copy.deepcopy(BLOK_BERSIH)],
                    'jumlah_panel_manifest': manifest, 'panel': [p]})
dasar = {'id': 'P01', 'beat': 'B4-09', 'isi_jenis': 'peta',
         'label_jenis': 'peta', 'lebar_px': 640}
ok(panel_satu(dict(dasar)) == [], 'panel lengkap lolos')
for medan in ('lebar_px', 'label_jenis', 'isi_jenis'):
    p = dict(dasar); del p[medan]
    ok('panel-field-kosong' in kode(panel_satu(p)),
       'panel tanpa %s gagal' % medan)
p = dict(dasar, isi_jenis='region', label_jenis='region')
ok('region-wash-tidak-dinyatakan' in kode(panel_satu(p)),
   'region tanpa wash_terbaca gagal')
ok(panel_satu(dict(p, wash_terbaca=True)) == [],
   'region wash dinyatakan lolos')
# jumlah panel manifest: hilang / beda
t = A.audit({'blok': [copy.deepcopy(BLOK_BERSIH)],
             'panel': [dict(dasar)]})
ok('panel-manifest-hilang' in kode(t), 'manifest panel hilang gagal')
ok('panel-manifest-beda' in kode(panel_satu(dict(dasar), manifest=5)),
   'manifest panel beda gagal')

# alias tujuan/alasan_tujuan/alasan_diam diterima (satu nama kanonik
# kelas_tujuan, alias lama sah)
ok(beat_efek({'jenis': 'pin-spring', 'tujuan': 'dekorasi',
              'kata_pemicu': 1, 'kaitan_tesis': 'pin',
              'alasan_tujuan': 'penanda pin'}) == [],
   'alias tujuan/alasan_tujuan lolos audit')

# teks internal di medan tampil; catatan internal sah
b = copy.deepcopy(BLOK_BERSIH)
b['beats'] = [{'id': 'B6-15', 'visual': 'peta', 'aksi_peta': 'x',
               'chip': 'JANJI SALE dibayar B18-11',
               'catatan': 'janji [BELUM VERIFIED]'}]
ok('teks-internal-di-layar' in kode(A.audit({'blok': [b]})),
   'chip internal gagal')
b['beats'][0]['chip'] = '1258'
ok(A.audit({'blok': [b]}) == [], 'chip tahun + catatan internal lolos')

# JN bukan rel, pemicu di luar VO, level-km, el blok diam, warna pihak
b = copy.deepcopy(BLOK_BERSIH)
b['beats'] = [{'id': 'JN16', 'jenis': 'DATA SHEET FULLSCREEN'}]
ok('jn-bukan-rel' in kode(A.audit({'blok': [b]})), 'JN data sheet gagal')
b['beats'] = [{'id': 'JN16', 'jenis': 'REL FULLSCREEN'}]
ok('jn-bukan-rel' not in kode(A.audit({'blok': [b]})), 'JN rel lolos')
b = copy.deepcopy(BLOK_BERSIH)
b['beats'] = [{'id': 'B10-12', 'visual': 'peta', 'vo': 'his agents came',
               'efek': [{'jenis': 'pin-spring',
                         'kelas_tujuan': 'feedback',
                         'kata_pemicu': "king's agents",
                         'kaitan_tesis': 'x'}]}]
ok('pemicu-di-luar-vo' in kode(A.audit({'blok': [b]})),
   'pemicu bukan potongan VO gagal')
b['beats'] = [{'id': 'B22-02', 'visual': 'peta', 'aksi_peta': 'x',
               'level': 'tactical', 'km': 336}]
ok('level-km-tidak-cocok' in kode(A.audit({'blok': [b]})),
   'tactical 336km gagal')
b['beats'] = [{'id': 'B21-12', 'jenis': 'PETA TACTICAL',
               'el': [{'t': 'blok', 'teks': 'Mongol support',
                       'warna': [188, 88, 72]}]}]
k = kode(A.audit({'blok': [b]}))
ok('garnisun-diam-digambar' in k and 'warna-pihak' in k,
   'el blok diam + warna Mongol salah gagal')
b['beats'][0]['el'].append({'t': 'panah', 'teks': 'march'})
b['beats'][0]['el'][0]['warna'] = [168, 52, 42]
k = kode(A.audit({'blok': [b]}))
ok('garnisun-diam-digambar' not in k and 'warna-pihak' not in k,
   'el blok berpanah warna terkunci lolos')
print('test_audit_shotplan_qc regresi Opus malam: lulus')
