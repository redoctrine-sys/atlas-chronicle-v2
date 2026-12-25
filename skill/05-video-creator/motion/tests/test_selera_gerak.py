#!/usr/bin/env python3
"""Tes selera_gerak: token Fluke, brief bang-motion, tells genjutsu."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from mapstyle import efek_beat as EB  # noqa: E402
from mapstyle import selera_gerak as SG  # noqa: E402

n = 0


def ok(cond, nama):
    global n
    assert cond, nama
    n += 1


# bezier token: ujung persis, monoton (back-out overshoot disengaja),
# ease-out di depan ease-in
for nama in SG.BEZIER:
    f = SG.easing_token(nama)
    ok(f(0) == 0 and f(1) == 1, nama + ' ujung')
    if nama != 'back-out':
        ok(all(f(i / 20) <= f((i + 1) / 20) + 1e-9 for i in range(20)),
           nama + ' monoton')
ok(max(SG.easing_token('back-out')(i / 50) for i in range(51)) > 1.05,
   'back-out overshoot di atas 1 lalu mendarat persis')
ok(SG.easing_token('ease-out')(0.5) > SG.easing_token('ease-in')(0.5),
   'masuk melambat, keluar mempercepat')
# skala agresivitas Fluke di tengah: expo > quint > ease-out
ok(SG.easing_token('expo-out')(0.5) > SG.easing_token('quint-out')(0.5)
   > SG.easing_token('ease-out')(0.5), 'agresivitas expo>quint>ease-out')
ok(SG.BEZIER['expo-out'] == (0.16, 1.0, 0.3, 1.0), 'expo-out persis Fluke')
# token bernama per peran + default per jenis lengkap
ok(all(t in SG.BEZIER for t in SG.PERAN_EASING.values()),
   'semua peran menunjuk token ada')
ok(set(SG.EASING_PER_JENIS) == set(EB.JENIS)
   and all(t in SG.BEZIER for t in SG.EASING_PER_JENIS.values()),
   'default easing 17 jenis bertoken')
ok(SG.PERAN_EASING['zoom-level'] == 'expo-out'
   and SG.PERAN_EASING['pin-mendarat'] == 'back-out'
   and SG.PERAN_EASING['tumbuh-garis'] == 'quint-out',
   'peran zoom/pin/garis bertoken expo/back/quint')
try:
    SG.easing_token('karangan')
    ok(False, 'easing karangan harus galat')
except ValueError:
    ok(True, 'easing karangan galat')

# token durasi semua 17 jenis dispatcher, jarak + exit
ok(set(SG.TOKEN_DURASI) == set(EB.JENIS), 'token 17 jenis lengkap')
ok(SG.durasi_usulan('belah-wilayah') == 2.0, 'token belah')
ok(SG.durasi_usulan('belah-wilayah', jarak_frac=1.0) == 3.0, 'jarak +50%')
ok(abs(SG.durasi_usulan('pin-spring', exit_=True) - 0.315) < 1e-9,
   'exit 70%')

# style brief tiga kandidat
brief = {'kandidat': ['a', 'b', 'c'], 'rekomendasi': 1,
         'fingerprint': 'zoom kata tempat',
         'palet': [{'warna': 'parchment', 'sumber': 'terkunci'}]}
ok(SG.cek_style_brief(brief) == [], 'brief sah')
ok(len(SG.cek_style_brief({'kandidat': ['a']})) >= 3, 'brief kurang gagal')

# anti-slide
ok(SG.cek_anti_slide([{'visual': 'peta'}, {'visual': 'peta'}]),
   'peta sama tanpa efek = slide')
ok(SG.cek_anti_slide([{'visual': 'peta'},
                       {'visual': 'peta', 'efek': [{'jenis': 'dim-wilayah'}]}])
   == [], 'peta + efek bukan slide')

# tells
bersih = {'visual': 'peta', 'gerak_latar': 'api-redup', 'efek': [
    {'jenis': 'belah-wilayah', 'kata_pemicu': 2, 'durasi_detik': 2.0,
     'tujuan': 'demonstrasi', 'easing': 'ease-in-out'}]}
ok(SG.cek_tells(bersih) == [], 'beat bersih')
kotor = {'visual': 'still', 'inset': True, 'efek': [
    {'jenis': 'belah-wilayah', 'durasi_detik': 9.0, 'easing': 'linear'},
    {'jenis': 'wash-menyebar', 'kata_pemicu': 1, 'durasi_detik': 1.6,
     'model': 'lingkaran', 'berdenyut_terus': True}]}
err = ' '.join(SG.cek_tells(kotor))
for tell in ('dua-efek-besar', 'inset-di-atas-still', 'easing-linear',
             'efek-tanpa-kata', 'wash-lingkaran', 'pin-berdenyut-terus',
             'durasi-karangan', 'efek-tanpa-tujuan'):
    ok(tell in err, 'tell ' + tell)
# alasan durasi membebaskan token
ok(SG.cek_tells({'efek': [{'jenis': 'belah-wilayah', 'kata_pemicu': 0,
                           'durasi_detik': 9.0, 'tujuan': 'demonstrasi',
                           'alasan_durasi': 'stillness klimaks'}]}) == [],
   'alasan durasi sah')

# kelas tujuan wajib; dekorasi wajib alasan tertulis
ok(set(SG.TUJUAN_USULAN) == set(EB.JENIS)
   and all(t in SG.KELAS_TUJUAN for t in SG.TUJUAN_USULAN.values()),
   'usulan tujuan 17 jenis berkelas sah')
dekor = {'efek': [{'jenis': 'border-chase', 'kata_pemicu': 0,
                   'durasi_detik': 1.2, 'tujuan': 'dekorasi'}]}
ok(any('dekorasi-tanpa-alasan' in e for e in SG.cek_tells(dekor)),
   'dekorasi tanpa alasan ditolak')
dekor['efek'][0]['alasan_tujuan'] = 'denyut batas sebelum vonis kota'
ok(SG.cek_tells(dekor) == [], 'dekorasi beralasan sah')
ok(any('efek-tanpa-tujuan' in e for e in SG.cek_tells(
    {'efek': [{'jenis': 'dim-wilayah', 'kata_pemicu': 0,
               'durasi_detik': 0.8, 'tujuan': 'biar-rame'}]})),
   'tujuan karangan ditolak')

# gerak latar wajib / alasan diam tertulis, tepat satu
ok(SG.cek_gerak_latar({'gerak_latar': 'api-redup'}) == [],
   'gerak latar disebut sah')
ok(SG.cek_gerak_latar(
    {'alasan_diam': 'hening batas babak, rel saja yang bergerak'})
   == [], 'alasan diam tertulis sah')
ok(any('latar-diam-tanpa-alasan' in e
       for e in SG.cek_gerak_latar({'visual': 'peta'})),
   'latar diam tanpa alasan ditolak')
ok(SG.cek_gerak_latar({'gerak_latar': 'api-redup',
                       'alasan_diam': 'diam saja'}),
   'gerak + alasan diam bersamaan ditolak')
ok(any('label-tempelan' in e for e in SG.cek_gerak_latar(
    {'gerak_latar': 'kamera-drift', 'efek': []})),
   'gerak_latar menamai efek yang tidak ada = tempelan')
ok(SG.cek_gerak_latar({'gerak_latar': 'kamera-drift', 'efek': [
    {'jenis': 'kamera-drift'}]}) == [], 'gerak_latar efek nyata sah')

# satu clock: smoothing bertumpuk ditolak tiga bentuk
ok(any('smoothing-bertumpuk' in e for e in SG.cek_satu_clock({'efek': [
    {'jenis': 'kamera-drift'}, {'jenis': 'momentum-handoff'}]})),
   'drift+momentum satu beat ditolak')
ok(any('smoothing-bertumpuk' in e for e in SG.cek_satu_clock({'efek': [
    {'jenis': 'kamera-drift', 'easing': 'quint-in-out'}]})),
   'easing data di atas smoothing internal drift ditolak')
ok(any('smoothing-bertumpuk' in e for e in SG.cek_satu_clock({'efek': [
    {'jenis': 'pin-spring', 'easing': 'back-out'}]})),
   'easing data di atas back internal pin ditolak')
ok(any('smoothing-bertumpuk' in e for e in SG.cek_satu_clock({'efek': [
    {'jenis': 'dim-wilayah', 'detik_mulai': 1.0}]})),
   'jam sendiri di data efek ditolak')
ok(SG.cek_satu_clock({'efek': [{'jenis': 'kamera-drift'},
                               {'jenis': 'dim-wilayah',
                                'easing': 'expo-out'}]}) == [],
   'satu kamera + efek bertoken sah')

# tells terpasang di validasi dispatcher
beat = {'id': 'X', 'kata': [0, 5], 'visual': 'peta',
        'gerak_latar': 'api-redup', 'efek': [
            {'jenis': 'pin-spring', 'kata_pemicu': 1,
             'durasi_detik': 0.45, 'tujuan': 'feedback',
             'easing': 'linear', 'titik_px': [10, 10]}]}
ok(any('easing-linear' in e for e in EB.validasi_efek(beat)),
   'dispatcher menolak linear')
beat2 = {'id': 'Y', 'kata': [0, 5], 'visual': 'peta', 'efek': [
    {'jenis': 'dim-wilayah', 'kata_pemicu': 1, 'durasi_detik': 0.8,
     'wilayah': {'nama': 'X'}}]}
err2 = ' '.join(EB.validasi_efek(beat2))
ok('efek-tanpa-tujuan' in err2 and 'latar-diam-tanpa-alasan' in err2,
   'dispatcher menolak tanpa tujuan + tanpa gerak latar')

# fingerprint antar-blok
def blok_contoh(konsep, visual_list):
    return {'konsep': konsep, 'beats': [
        {'visual': {'jenis': v},
         'transisi_masuk': {'jenis': 'cut'},
         'efek': [{'jenis': 'dim-wilayah', 'tujuan': 'suplemen'}]}
        for v in visual_list]}

fp_a = SG.fingerprint_blok(blok_contoh('perjalanan', ['peta', 'still']))
fp_b = SG.fingerprint_blok(blok_contoh('perjalanan', ['peta', 'still']))
fp_c = SG.fingerprint_blok(blok_contoh('sebelum-sesudah',
                                       ['still', 'peta', 'peta']))
ok(fp_a['sidik'] == fp_b['sidik'] and fp_a['n_beat'] == 2
   and fp_a['buka'] == 'peta' and fp_a['tutup'] == 'still',
   'fingerprint sama untuk struktur sama')
ok(SG.banding_fingerprint(fp_a, fp_c)['sama_persis'] is False
   and SG.banding_fingerprint(fp_a, fp_c)['rasio_visual_sama'] == 0.0,
   'banding fingerprint beda terukur')
ok(len(SG.cek_fingerprint_antar_blok(
    [blok_contoh('a', ['peta']), blok_contoh('a', ['peta'])])) == 1,
   'blok berurutan seragam diperingatkan')
ok(len(SG.cek_fingerprint_antar_blok(
    [blok_contoh('a', ['peta']), blok_contoh('a', ['still', 'peta'])]))
   == 1, 'konsep sama berurutan diperingatkan')
ok(SG.cek_fingerprint_antar_blok(
    [blok_contoh('a', ['peta']), blok_contoh('b', ['still'])]) == [],
   'blok beda konsep+struktur bersih')

# varian berdampingan
v = SG.rencana_varian('belah-wilayah', ['garis tumbuh', 'wash geser'])
ok(len(v) == 2 and v[0]['fraksi'] == [0.0, 0.5, 1.0], 'rencana varian')

# regresi Opus engine P1-1/P1-5: nama kanonik + alias, visual dict
beat_kanonik = {'visual': {'jenis': 'still'}, 'inset': True,
                'alasan_latar_diam': 'napas',
                'efek': [{'jenis': 'api-berdenyut',
                          'kelas_tujuan': 'dekorasi',
                          'alasan_dekorasi': 'penanda api',
                          'kata_pemicu': 1}]}
err = SG.cek_tells(beat_kanonik)
ok(any('inset-di-atas-still' in e for e in err),
   'inset still bentuk dict tertangkap')
ok(not any('efek-tanpa-tujuan' in e or 'dekorasi' in e for e in err),
   'kelas_tujuan kanonik diterima engine')
beat_alias = {'visual': 'peta', 'alasan_diam': 'napas',
              'efek': [{'jenis': 'api-berdenyut', 'tujuan': 'dekorasi',
                        'alasan_tujuan': 'penanda api',
                        'kata_pemicu': 1}]}
ok(SG.cek_tells(beat_alias) == [], 'alias tujuan diterima engine')
ok(SG.cek_gerak_latar(beat_kanonik) == []
   and SG.cek_gerak_latar(beat_alias) == [],
   'alasan_latar_diam + alias alasan_diam diterima')
ok(SG.cek_anti_slide([{'visual': {'jenis': 'region'}},
                      {'visual': {'jenis': 'tactical'}}]) != [],
   'anti-slide visual dict region/tactical tertangkap')
ok(SG.kelas_tujuan_efek({'kelas_tujuan': 'feedback',
                         'tujuan': 'dekorasi'}) == 'feedback',
   'kanonik menang atas alias')

print('test_selera_gerak %d/%d LULUS' % (n, n))
