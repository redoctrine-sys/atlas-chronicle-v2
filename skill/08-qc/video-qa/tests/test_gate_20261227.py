#!/usr/bin/env python3
"""Fixture FAIL/PASS gate aturan terkunci 2026-12-27 (lane C).

Membuktikan P0 rescan 17-21 tertutup di 08-qc:
- palet v4 §1L sea hangat (204,195,169); sea biru/opsi B FAIL
  di preflight beat, pixel, dan deklarasi resep.
- api/crossfade FAIL (ERROR), bukan WARN.
- zoom kontinu frame_km; region->tactical FAIL.
- wash hanya negara VO/area event; non-wash SAH (PASS).
- inventaris_aset per beat, tile prolog world map,
  environment <=5%, subtitle light, tahun merah saat berganti,
  landmark/jangkar lokasi.
- kompas world saja; inset/legend kondisional war/micro.
- pigmen wash jauh dari land/sea palet v4 (environment §1M
  [LOCKED Skipper 2026-12-27 15:55]): beat ber-wash/mask wajib
  deklarasi_warna.wash=[{negara, rgb}], ΔE CIE76 < 35 FAIL
  (dekat sea/land), Abbasid (45,105,185) PASS, tanpa deklarasi
  FAIL; label power/city/river tanpa wash PASS.
- manifest_audit: tile prolog world map sah duplikat hash,
  tile still FAIL, duplikat tanpa deklarasi FAIL.
- empat gate prolog cacat [LOCKED Skipper 2026-12-27 16:31]:
  wash_bentuk (poligon polity Cliopatria; elips/skematik/
  lingkaran FAIL, tanpa-wash poligon-tidak-ada+alasan PASS),
  furniture_tunggal (chip tahun + subtitle tepat 1),
  sfx_terpasang (cue {cue,detik,file} terpasang:true atau
  sfx_alasan_tanpa), transisi_timing_vo (zoom/match-zoom
  menyatu jendela VO, cut bebas). Tiap gate FAIL dan PASS.

- rel_prolog + tepi_panel (2026-12-28): urutan rel prolog
  persis rel-thumbnail -> rel-timeline ->
  match-zoom-tile-prolog -> world-non-wash, tile_prolog
  world-map, bukti segmen prolog tanpa fase rel FAIL;
  tepi_panel lane blend status pass + maks_gradien_coverage
  <= ambang checker bersama model_30s 0,08 fraksi (angka checker, bukan
  Skipper), beat zoom kontinu tanpa deklarasi tepi_panel
  FAIL NOT MEASURED.
- lima vonis terkunci Skipper 2026-12-28 07:03: fps 24 ep2+,
  jalur_renderer render_frame_peta.py, burn-in subtitle
  07-assembly (segmen 05 bersih kecuali mode_uji), wash
  hilang sejak penuh, mask TEST + banner UJI belum dikunci;
  probe negatif tiap vonis FAIL gate lima_vonis (cek bersama
  model_30s.cek_lima_vonis).

Jalankan: python3 skill/08-qc/video-qa/tests/test_gate_20261227.py
"""
import copy
import hashlib
import importlib.util
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.normpath(os.path.join(HERE, '..', 'creator', 'scripts'))
sys.path.insert(0, SCRIPTS)

from PIL import Image, ImageDraw  # noqa: E402

import gate_aturan  # noqa: E402
import pixel_qc  # noqa: E402
import visual_gate  # noqa: E402
from audit_shotplan_qc import audit  # noqa: E402


def _muat_preflight():
    spec = importlib.util.spec_from_file_location(
        'preflight_08', os.path.join(SCRIPTS, 'preflight.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


preflight = _muat_preflight()
GAGAL = []


def cek(nama, kond, info=''):
    print(('PASS' if kond else 'FAIL'), nama, info if not kond else '')
    if not kond:
        GAGAL.append(nama)


def inventaris(peta=True):
    inv = {}
    for kat in gate_aturan.kategori_raw_asset():
        inv[kat] = {'status': 'tidak-dipakai',
                    'alasan': 'tidak dipakai di beat fixture ini'}
    inv['environment'] = {
        'status': 'dipakai',
        'ref': 'base map palet v4 §1L sea hangat (204,195,169)',
        'sublayer': {
            'kota': {'status': 'dipakai', 'ref': 'daftar kota 87'},
            'label': {'status': 'dipakai', 'ref': 'label §1H'},
            'jalan': {'status': 'tidak-dipakai',
                      'alasan': 'pita world, road fade-in zoom menengah'}}}
    inv['typography'] = {'status': 'dipakai',
                         'ref': 'subtitle plakat light + label'}
    inv['pin-api'] = {'status': 'tidak-dipakai',
                      'alasan': 'api dihapus semua termasuk Baghdad'}
    return inv


def deklarasi_30s(frame_km=12000):
    import importlib.util as _ilu
    _p = os.path.normpath(os.path.join(
        HERE, '..', '..', '..', '03-raw-asset', 'environment',
        'creator', 'scripts', 'model_30s.py'))
    _s = _ilu.spec_from_file_location('model_30s_fix', _p)
    _m = _ilu.module_from_spec(_s); _s.loader.exec_module(_m)
    d = dict(_m.WAJIB)
    d.update(base_sumber='dem', plakat_subtitle='satu-baris-30s',
             hold_nonwash_sebelum_reveal_detik=0.445,
             hold_wash_sesudah_reveal_detik=0.5,
             jalan_tampil=bool(frame_km and frame_km < 8000))
    if frame_km and frame_km < 8000:
        d['jumlah_label'] = 23
    return d


def beat_sah(**kw):
    b = dict(
        id='P01a', kode='P01a', visual='world', level='world',
        frame_km=12000, resep_base='palet-v4',
        warna_sea=[204, 195, 169],
        negara_vo=[], mask=[],  # non-wash: keadaan SAH
        environment_persen=2.8,
        jangkar_lokasi={'nama': 'Tigris', 'jenis': 'sungai',
                        'cara_baca': 'berlabel'},
        furniture=['kompas', 'subtitle', 'border'],
        subtitle_fill=[246, 238, 218],
        tahun=1258, tahun_sebelum=1258,
        # [LOCKED Skipper 2026-12-27 16:31] beat lengkap:
        # chip/subtitle tunggal + SFX terpasang.
        furniture_tunggal={'chip_tahun': 1, 'subtitle': 1},
        sfx={'direncanakan': [
            {'cue': 'whoosh-zoom', 'detik': 1.2,
             'file': 'sfx/whoosh-zoom.wav'}],
            'terpasang': True},
        transisi={'jenis': 'cut'},
        # [LOCKED Skipper 2026-12-27 17:23 §1N] stack layer
        deklarasi_layer=['base-map', 'base-wash',
                         'wash-area-aktif', 'sungai-jalan',
                         'pin-kota', 'troop-banner', 'label',
                         'furniture', 'chip-tahun', 'subtitle'],
        inventaris_aset=inventaris(),
        # Urutan rel prolog persis + tile world-map + tepi
        # panel lane blend lolos (gate rel_prolog/tepi_panel).
        urutan_prolog=['rel-thumbnail', 'rel-timeline',
                       'match-zoom-tile-prolog',
                       'world-non-wash'],
        rel_prolog={'fase': ['rel-thumbnail', 'rel-timeline',
                             'match-zoom-tile-prolog',
                             'world-non-wash'],
                    'tile_prolog': 'world-map',
                    'world_ref': 'base-map/world-mercator-uji.png',
                    'tile_world_ref':
                        'base-map/world-mercator-uji.png',
                    'world_proyeksi': 'mercator',
                    'world_resep': 'palet-v4'},
        tile_prolog='world-map',
        tepi_panel={'status': 'pass',
                    'maks_gradien_coverage': 0.01},
        model_acuan='prolog-30s-manual',
        deklarasi_model_30s=deklarasi_30s(kw.get('frame_km', 12000)))
    b.update(kw)
    return b


def highlight_poligon(polity='Abbasid'):
    """highlight_lokasi sah [LOCKED 2026-12-27 16:31]."""
    return {'jenis': 'poligon-polity', 'bentuk_wash': 'poligon',
            'sumber': 'Cliopatria irisan 1258', 'polity': polity}


def gates_beat(b):
    return {g for g, _ in gate_aturan.cek_beat_aturan(b)}


def main():
    # ---- kontrol positif: non-wash + palet v4 + kompas world
    cek('POSITIF beat world non-wash palet v4 PASS',
        gates_beat(beat_sah()) == set(), str(gates_beat(beat_sah())))
    # Flag anakronistik (vonis 2026-12-28 18:42 "Perbaiki"):
    # USA/AUS/CAN/MEX di beat 1258 FAIL flag_anakronistik;
    # Mamluk pihak periode lolos.
    for _ref in ('USA-united-states.png', 'AUS-australia.png',
                 'CAN-canada.png', 'MEX-mexico.png'):
        _b = beat_sah()
        _b['inventaris_aset']['flag'] = {
            'status': 'dipakai', 'ref': _ref}
        cek('NEGATIF flag anakronistik %s beat 1258 FAIL' % _ref,
            'flag_anakronistik' in gates_beat(_b),
            str(gate_aturan.cek_beat_aturan(_b)))
    _b = beat_sah()
    _b['inventaris_aset']['flag'] = {
        'status': 'dipakai', 'ref': 'MAM-mamluks.png'}
    cek('POSITIF flag Mamluk pihak periode PASS',
        gates_beat(_b) == set(), str(gates_beat(_b)))
    cek('POSITIF wash negara VO PASS',
        gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [
                {'negara': 'Abbasid', 'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tanpa-border-tint-saja', 'garis_temu': 'tanpa-border-tint-saja', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}))
        == set())
    cek('POSITIF wash area event PASS',
        gates_beat(beat_sah(
            negara_vo=['Abbasid'], area_event=['Mosul'],
            mask=['Abbasid', 'Mosul'],
            highlight_lokasi=highlight_poligon(
                ['Abbasid', 'Mosul']),
            deklarasi_warna={'wash': [
                {'negara': 'Abbasid', 'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tanpa-border-tint-saja', 'garis_temu': 'tanpa-border-tint-saja', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3},
                {'negara': 'Mosul', 'rgb': [110, 50, 110], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tanpa-border-tint-saja', 'garis_temu': 'tanpa-border-tint-saja', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}))
        == set())
    # Label power/city/river boleh tampil tanpa wash (§1M:
    # highlight di wash, label bukan highlight).
    cek('POSITIF label power/city/river tanpa wash PASS §1M',
        gates_beat(beat_sah(
            furniture=['kompas', 'subtitle', 'border',
                       'label-wilayah', 'label-kota',
                       'label-sungai'],
            deklarasi_label=[
                {'kelas': 'negara', 'teks': 'ABBASID',
                 'font': 'Cormorant SC SemiBold',
                 'ukuran_px': 40},
                {'kelas': 'kota-penting', 'teks': 'Baghdad',
                 'font': 'Cormorant SC SemiBold',
                 'ukuran_px': 44, 'ref_daftar87': True},
                {'kelas': 'kota-tambahan', 'teks': 'Hillah',
                 'font': 'Italianno', 'ukuran_px': 48,
                 'ref_daftar87': True},
                {'kelas': 'sungai', 'teks': 'Tigris R.',
                 'font': 'Italianno', 'ukuran_px': 44}]))
        == set())
    cek('POSITIF inset/legend kondisional war PASS',
        gates_beat(beat_sah(
            visual='war', level='war', frame_km=350,
            furniture=[{'jenis': 'inset', 'sifat': 'sementara-fade'},
                       {'jenis': 'legend', 'sifat': 'sementara-fade'},
                       'subtitle'])) == set(),
        str(gates_beat(beat_sah(
            visual='war', level='war', frame_km=350,
            furniture=[{'jenis': 'inset', 'sifat': 'sementara-fade'},
                       {'jenis': 'legend', 'sifat': 'sementara-fade'},
                       'subtitle']))))
    # ---- P0-5/P0-7 (2026-12-28): gate model 30s hanya zoom
    # kontinu; skema kanonik 04-08 satu definisi bersama.
    def _tanpa_30s(b):
        return {k: v for k, v in b.items()
                if k not in ('model_acuan', 'deklarasi_model_30s')}
    cek('POSITIF war tanpa deklarasi model 30s PASS semua gate P0-5',
        gates_beat(_tanpa_30s(beat_sah(
            visual='war', level='war', frame_km=350,
            furniture=[{'jenis': 'inset', 'sifat': 'sementara-fade'},
                       {'jenis': 'legend', 'sifat': 'sementara-fade'},
                       'subtitle']))) == set(),
        str(gate_aturan.cek_beat_aturan(_tanpa_30s(beat_sah(
            visual='war', level='war', frame_km=350,
            furniture=[{'jenis': 'inset', 'sifat': 'sementara-fade'},
                       {'jenis': 'legend', 'sifat': 'sementara-fade'},
                       'subtitle'])))))
    cek('POSITIF micro tanpa deklarasi model 30s PASS semua gate P0-5',
        gates_beat(_tanpa_30s(beat_sah(
            visual='micro', level='micro', frame_km=20,
            furniture=['subtitle', 'border']))) == set(),
        str(gate_aturan.cek_beat_aturan(_tanpa_30s(beat_sah(
            visual='micro', level='micro', frame_km=20,
            furniture=['subtitle', 'border'])))))
    cek('NEGATIF kontinu tanpa deklarasi model 30s FAIL model_30s P0-5',
        'model_30s' in gates_beat(_tanpa_30s(beat_sah(
            level='kontinu', frame_km=2000,
            furniture=['subtitle', 'border']))))
    _d30 = deklarasi_30s(2000); del _d30['jumlah_label']
    cek('NEGATIF kontinu deklarasi 30s tidak lengkap FAIL model_30s',
        'model_30s' in gates_beat(beat_sah(
            level='kontinu', frame_km=2000,
            furniture=['subtitle', 'border'],
            deklarasi_model_30s=_d30)))
    # Environment kanonik environment_overlay (04), persen
    # deprecated hanya cadangan; beda keduanya FAIL.
    _b = beat_sah(environment_overlay={
        'frame_px': [1920, 1080],
        'bbox_terburuk': [{'jenis': 'kompas',
                           'bbox_px': [0, 0, 192, 108]}]})
    del _b['environment_persen']
    cek('POSITIF environment_overlay kanonik 1% PASS P0-7',
        gates_beat(_b) == set(), str(gates_beat(_b)))
    cek('NEGATIF environment_overlay >5% FAIL environment_persen',
        'environment_persen' in gates_beat(beat_sah(
            environment_overlay={
                'frame_px': [1000, 1000],
                'bbox_terburuk': [{'jenis': 'kompas',
                                   'bbox_px': [0, 0, 300, 300]}]},
            environment_persen=9.0)))
    cek('NEGATIF environment_persen deprecated beda overlay FAIL',
        'environment_persen' in gates_beat(beat_sah(
            environment_overlay={'frame_px': [1920, 1080],
                                 'bbox_terburuk': []},
            environment_persen=2.8)))
    # Banner kanonik pasukan[].banner.layer*_ref; alias
    # deprecated banner[].layer1/layer2 diterima; hilang FAIL.
    cek('POSITIF banner kanonik pasukan[].banner PASS P0-7',
        gates_beat(beat_sah(
            furniture=['banner', 'subtitle', 'border'],
            pasukan=[{'pihak': 'mongol', 'wujud': 'banner',
                      'banner': {'layer1_ref': 'l1.png',
                                 'layer2_ref': 'l2.png',
                                 'coa_centered': True,
                                 'margin_px': 29}}])) == set(),
        str(gates_beat(beat_sah(
            furniture=['banner', 'subtitle', 'border'],
            pasukan=[{'pihak': 'mongol', 'wujud': 'banner',
                      'banner': {'layer1_ref': 'l1.png',
                                 'layer2_ref': 'l2.png',
                                 'coa_centered': True,
                                 'margin_px': 29}}]))))
    cek('POSITIF banner deprecated banner[].layer1/layer2 PASS',
        'banner_layer' not in gates_beat(beat_sah(
            furniture=['banner', 'subtitle', 'border'],
            banner=[{'layer1': 'l1.png', 'layer2': 'l2.png',
                     'coa_centered': True, 'margin_px': 8}])))
    cek('NEGATIF banner tampil tanpa deklarasi dua layer FAIL',
        'banner_layer' in gates_beat(beat_sah(
            furniture=['banner', 'subtitle', 'border'])))
    cek('NEGATIF banner kanonik layer2 hilang FAIL banner_layer',
        'banner_layer' in gates_beat(beat_sah(
            furniture=['banner', 'subtitle', 'border'],
            pasukan=[{'pihak': 'mongol', 'wujud': 'banner',
                      'banner': {'layer1_ref': 'l1.png',
                                 'coa_centered': True,
                                 'margin_px': 29}}])))
    # Subtitle satu pada satu waktu: kartu detik tetap
    # berganti PASS, tumpang tindih / string dobel FAIL.
    cek('POSITIF subtitle_kartu detik tetap berganti PASS P0-7',
        gates_beat(beat_sah(subtitle_kartu=[
            {'teks': 'satu', 'mulai_detik': 0, 'selesai_detik': 2},
            {'teks': 'dua', 'mulai_detik': 2, 'selesai_detik': 4},
            {'teks': 'tiga', 'mulai_detik': 4,
             'selesai_detik': 6}])) == set())
    cek('NEGATIF subtitle_kartu tumpang tindih FAIL furniture_tunggal',
        'furniture_tunggal' in gates_beat(beat_sah(subtitle_kartu=[
            {'teks': 'satu', 'mulai_detik': 0, 'selesai_detik': 3},
            {'teks': 'dua', 'mulai_detik': 2,
             'selesai_detik': 4}])))
    cek('NEGATIF daftar subtitle string dobel tanpa waktu FAIL',
        'furniture_tunggal' in gates_beat(
            beat_sah(subtitle=['satu', 'dua'])))
    cek('NEGATIF deklarasi_warna.subtitle_fill hitam FAIL subtitle_light',
        'subtitle_light' in gates_beat(beat_sah(
            subtitle_fill=[246, 238, 218],
            deklarasi_warna={'subtitle_fill': [20, 18, 16]})))
    cek('POSITIF tile prolog world-map PASS',
        gates_beat(beat_sah(
            id='P00', kode='P00', visual='rel', peran='rel-prolog',
            tile_prolog='world-map')) == set(),
        str(gates_beat(beat_sah(
            id='P00', kode='P00', visual='rel', peran='rel-prolog',
            tile_prolog='world-map'))))
    cek('POSITIF tahun berganti merah PASS',
        gates_beat(beat_sah(tahun=1258, tahun_sebelum=1257,
                            warna_tahun='merah')) == set())
    # Chip tahun code §1O: tahun tetap parchment sah (gate lama
    # menolak semua non-merah), merah tetap FAIL, parchment saat
    # berganti FAIL.
    cek('POSITIF tahun tetap parchment PASS §1O',
        gates_beat(beat_sah(warna_tahun=[248, 235, 203])) == set())
    cek('POSITIF tahun tetap deklarasi bersarang parchment PASS',
        gates_beat(beat_sah(deklarasi_warna={
            'tahun_berubah': False,
            'tahun_fill': [248, 235, 203]})) == set())
    cek('NEGATIF tahun tetap merah FAIL tahun_merah',
        'tahun_merah' in gates_beat(beat_sah(warna_tahun='merah')))
    cek('NEGATIF tahun berganti parchment FAIL tahun_merah',
        'tahun_merah' in gates_beat(beat_sah(
            tahun=1258, tahun_sebelum=1257,
            warna_tahun=[248, 235, 203])))
    # ---- positif empat gate [LOCKED Skipper 2026-12-27 16:31]
    beat_lengkap = beat_sah(
        negara_vo=['Abbasid'], mask=['Abbasid'],
        highlight_lokasi=highlight_poligon(),
        deklarasi_warna={'wash': [
            {'negara': 'Abbasid', 'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tanpa-border-tint-saja', 'garis_temu': 'tanpa-border-tint-saja', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]},
        transisi={'jenis': 'match-zoom', 'dari_km': 12000,
                  'ke_km': 1500, 'mulai_detik': 10.2,
                  'selesai_detik': 12.0, 'vo_mulai_detik': 10.0,
                  'vo_selesai_detik': 14.0})
    cek('POSITIF beat lengkap wash poligon+furniture tunggal+'
        'SFX terpasang+match-zoom timing VO PASS semua gate',
        gates_beat(beat_lengkap) == set(),
        str(gate_aturan.cek_beat_aturan(beat_lengkap)))
    cek('POSITIF tanpa wash poligon tidak ada + alasan PASS',
        gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=[],
            highlight_lokasi={
                'jenis': 'tanpa-wash-poligon-tidak-ada',
                'alasan': 'poligon polity tidak ada di Cliopatria '
                          'irisan ini'})) == set())
    _b = beat_sah()
    del _b['furniture_tunggal']
    cek('POSITIF furniture alias chip_tahun_jumlah/'
        'subtitle_jumlah PASS',
        gates_beat(dict(_b, chip_tahun_jumlah=1,
                        subtitle_jumlah=1)) == set())
    _b = beat_sah()
    del _b['sfx']
    cek('POSITIF sfx_alasan_tanpa eksplisit PASS',
        gates_beat(dict(_b, sfx_alasan_tanpa='beat hening '
                        'disengaja, jeda napas')) == set())
    cek('POSITIF sfx direncanakan kosong + alasan PASS',
        gates_beat(beat_sah(
            sfx={'direncanakan': [], 'terpasang': False},
            sfx_alasan_tanpa='beat hening disengaja')) == set())
    cek('POSITIF match-zoom batas timing persis PASS '
        '(mulai vo-0,5, selesai vo+0,5)',
        gates_beat(beat_sah(transisi={
            'jenis': 'match-zoom', 'mulai_detik': 9.5,
            'selesai_detik': 14.5, 'vo_mulai_detik': 10.0,
            'vo_selesai_detik': 14.0})) == set())
    cek('POSITIF cut bersih bebas timing PASS',
        gates_beat(beat_sah(transisi={'jenis': 'cut'})) == set())

    cek('NEGATIF wash biru laut FAIL wash_warna 17:18',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [
                {'negara': 'Abbasid',
                 'rgb': [45, 105, 185]}]})))
    _w = {'negara': 'Abbasid', 'rgb': [196, 64, 38],
          'model': 'opsi-c', 'tint': 0.20,
          'border': 'tebal-tinta-warna-area',
          'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}
    cek('NEGATIF wash motif D FAIL wash_warna opsi C 18:24',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [dict(_w, model='motif-d')]})))
    cek('NEGATIF wash reveal sejak zoom FAIL wash_warna 19:41',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [dict(
                _w, reveal='sejak-keyframe-zoom-pertama')]})))
    cek('NEGATIF wash tanpa reveal FAIL wash_warna 19:41',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [
                {k: v for k, v in _w.items() if k != 'reveal'}]})))
    cek('NEGATIF wash menetap bukan bergantian FAIL 19:45',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [dict(
                _w, giliran='semua-area-menetap')]})))
    cek('NEGATIF wash hilang terlalu lama FAIL 19:45',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [dict(
                _w, hilang_setelah_detik=30)]})))
    cek('NEGATIF wash tanpa hilang_setelah_detik FAIL 19:45',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [
                {k: v for k, v in _w.items()
                 if k != 'hilang_setelah_detik'}]})))
    cek('NEGATIF wash field dosis/peak lama FAIL wash_warna',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [dict(_w, dosis=1, peak=0.80)]})))
    cek('NEGATIF wash tint bukan 0,20 FAIL wash_warna 18:24',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': [dict(_w, tint=0.13)]})))
    cek('NEGATIF dua area tanpa garis temu bersama FAIL 18:24',
        'wash_warna' in gates_beat(beat_sah(
            negara_vo=['Abbasid'], mask=['Abbasid', 'Mosul'],
            highlight_lokasi=highlight_poligon(
                ['Abbasid', 'Mosul']),
            deklarasi_warna={'wash': [
                _w, dict(_w, negara='Mosul',
                         rgb=[170, 60, 50])]})))
    cek('NEGATIF label chip sans kecil FAIL label_font 17:19',
        'label_font' in gates_beat(beat_sah(
            frame_km=1112, furniture=['label-kota'],
            deklarasi_label=[{'kelas': 'kota-penting',
                'teks': 'Baghdad', 'font': 'DejaVu Sans',
                'ukuran_px': 14, 'bentuk': 'chip'}])))
    _lay = list(beat_sah()['deklarasi_layer'])
    _lay[2], _lay[6] = _lay[6], _lay[2]
    cek('NEGATIF layer label di bawah wash FAIL layer_peta §1N',
        'layer_peta' in gates_beat(beat_sah(deklarasi_layer=_lay)))
    _b = beat_sah(); del _b['deklarasi_layer']
    cek('NEGATIF deklarasi_layer hilang FAIL layer_peta §1N',
        'layer_peta' in gates_beat(_b))
    cek('NEGATIF layer subtitle hilang FAIL layer_peta §1N',
        'layer_peta' in gates_beat(beat_sah(
            deklarasi_layer=beat_sah()['deklarasi_layer'][:-1])))
    cek('NEGATIF layer asing pin-api FAIL layer_peta §1N',
        'layer_peta' in gates_beat(beat_sah(
            deklarasi_layer=beat_sah()['deklarasi_layer']
            + ['pin-api'])))
    cek('NEGATIF zoom dekat tanpa deklarasi_label FAIL',
        'label_font' in gates_beat(beat_sah(frame_km=1112)))
    # ---- negatif satu-satu (break one thing)
    kasus = [
        ('sea biru FAIL palet_v4',
         beat_sah(warna_sea=[172, 199, 217]), 'palet_v4'),
        ('resep opsi-b FAIL palet_v4',
         beat_sah(resep_base='opsi-b'), 'palet_v4'),
        ('api menyala FAIL beat_api',
         beat_sah(api_nyala=['Baghdad']), 'beat_api'),
        ('crossfade FAIL beat_transisi',
         beat_sah(transisi={'jenis': 'crossfade', 'alasan': 'halus'}),
         'beat_transisi'),
        ('dissolve FAIL beat_transisi',
         beat_sah(transisi={'jenis': 'dissolve'}), 'beat_transisi'),
        ('zoom region->tactical FAIL zoom_kontinu',
         beat_sah(transisi={'jenis': 'zoom-0.8',
                            'alasan': 'region ke tactical'}),
         'zoom_kontinu'),
        ('beat peta tanpa frame_km FAIL zoom_kontinu',
         beat_sah(frame_km=None), 'zoom_kontinu'),
        ('level region FAIL zoom_kontinu',
         beat_sah(level='region'), 'zoom_kontinu'),
        ('wash negara bukan VO FAIL wash_event',
         beat_sah(mask=['Mongol Empire']), 'wash_event'),
        ('wash dekat sea FAIL wash_warna §1M',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [204, 195, 169]}]}), 'wash_warna'),
        ('wash dekat land FAIL wash_warna §1M',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [214, 180, 120]}]}), 'wash_warna'),
        ('wash tetangga warna mirip FAIL wash_warna §1M 19:43',
         beat_sah(negara_vo=['Abbasid'], area_event=['Mosul'],
                  mask=['Abbasid', 'Mosul'],
                  highlight_lokasi=highlight_poligon(
                      ['Abbasid', 'Mosul']),
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid', 'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tanpa-border-tint-saja', 'garis_temu': 'tanpa-border-tint-saja', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3},
                      {'negara': 'Mosul', 'rgb': [170, 60, 50], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tanpa-border-tint-saja', 'garis_temu': 'tanpa-border-tint-saja', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_warna'),
        ('wash tanpa deklarasi warna FAIL wash_warna §1M',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid']),
         'wash_warna'),
        ('deklarasi_warna.wash kosong FAIL wash_warna §1M',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  deklarasi_warna={'wash': []}), 'wash_warna'),
        ('wash rgb bukan [r,g,b] FAIL wash_warna §1M',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid', 'rgb': 'biru'}]}),
         'wash_warna'),
        ('tanpa deklarasi negara_vo/mask FAIL wash_event',
         {k: v for k, v in beat_sah().items()
          if k not in ('negara_vo', 'mask')}, 'wash_event'),
        ('tanpa inventaris FAIL inventaris_aset',
         {k: v for k, v in beat_sah().items()
          if k != 'inventaris_aset'}, 'inventaris_aset'),
        ('environment 7% FAIL environment_persen',
         beat_sah(environment_persen=7.0), 'environment_persen'),
        ('subtitle fill hitam FAIL subtitle_light',
         beat_sah(subtitle_fill=[20, 18, 16]), 'subtitle_light'),
        ('tahun berganti tanpa merah FAIL tahun_merah',
         beat_sah(tahun=1258, tahun_sebelum=1257), 'tahun_merah'),
        ('tahun hitam FAIL tahun_merah',
         beat_sah(warna_tahun='hitam'), 'tahun_merah'),
        ('tanpa landmark FAIL landmark',
         {k: v for k, v in beat_sah().items()
          if k != 'jangkar_lokasi'}, 'landmark'),
        ('kompas di kontinu dekat FAIL furniture_zoom',
         beat_sah(level='kontinu', frame_km=1500), 'furniture_zoom'),
        ('inset di kontinu FAIL furniture_zoom',
         beat_sah(level='kontinu', frame_km=1500,
                  furniture=[{'jenis': 'inset',
                              'sifat': 'sementara-fade'}]),
         'furniture_zoom'),
        ('legend permanen war FAIL furniture_zoom',
         beat_sah(visual='war', level='war', frame_km=350,
                  furniture=[{'jenis': 'legend', 'sifat': 'permanen'}]),
         'furniture_zoom'),
        ('tile prolog still P02 FAIL tile_prolog',
         beat_sah(id='P00', kode='P00', visual='rel',
                  peran='rel-prolog', tile_prolog='still-P02'),
         'tile_prolog'),
        # ---- empat gate [LOCKED Skipper 2026-12-27 16:31]
        ('wash tanpa highlight_lokasi FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('wash elips FAIL wash_bentuk walau lengkap',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi=dict(
                      highlight_poligon(), bentuk_wash='elips'),
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('wash skematik FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi=dict(
                      highlight_poligon(), bentuk_wash='skematik'),
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('wash lingkaran FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi=dict(
                      highlight_poligon(), bentuk_wash='lingkaran'),
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('wash poligon tanpa sumber FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi=dict(
                      highlight_poligon(), sumber=''),
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('wash poligon sumber bukan Cliopatria FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi=dict(
                      highlight_poligon(), sumber='gambar tangan'),
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('wash poligon tanpa polity FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi=dict(
                      highlight_poligon(), polity=''),
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('wash poligon polity hilang FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi={k: v for k, v in
                                    highlight_poligon().items()
                                    if k != 'polity'},
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('ber-wash jenis tanpa-wash FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=['Abbasid'],
                  highlight_lokasi={
                      'jenis': 'tanpa-wash-poligon-tidak-ada',
                      'alasan': 'tidak ada poligon'},
                  deklarasi_warna={'wash': [
                      {'negara': 'Abbasid',
                       'rgb': [196, 64, 38], 'model': 'opsi-c', 'tint': 0.20, 'border': 'tebal-tinta-warna-area', 'garis_temu': 'satu-border-bersama-tinta-gelap-netral', 'reveal': 'sesudah-kamera-settle', 'giliran': 'bergantian-sesuai-vo', 'hilang_setelah_detik': 3}]}),
         'wash_bentuk'),
        ('tanpa wash poligon tidak ada tanpa alasan '
         'FAIL wash_bentuk',
         beat_sah(negara_vo=['Abbasid'], mask=[],
                  highlight_lokasi={
                      'jenis': 'tanpa-wash-poligon-tidak-ada'}),
         'wash_bentuk'),
        ('bentuk_wash elips field lepas FAIL wash_bentuk',
         beat_sah(bentuk_wash='elips'), 'wash_bentuk'),
        ('tanpa deklarasi furniture_tunggal '
         'FAIL furniture_tunggal',
         {k: v for k, v in beat_sah().items()
          if k != 'furniture_tunggal'}, 'furniture_tunggal'),
        ('chip tahun dobel jumlah 2 FAIL furniture_tunggal',
         beat_sah(furniture_tunggal={'chip_tahun': 2,
                                     'subtitle': 1}),
         'furniture_tunggal'),
        ('subtitle dobel jumlah 2 FAIL furniture_tunggal',
         beat_sah(furniture_tunggal={'chip_tahun': 1,
                                     'subtitle': 2}),
         'furniture_tunggal'),
        ('subtitle jumlah 0 FAIL furniture_tunggal',
         beat_sah(furniture_tunggal={'chip_tahun': 1,
                                     'subtitle': 0}),
         'furniture_tunggal'),
        ('furniture subtitle dobel entri FAIL walau deklarasi 1',
         beat_sah(furniture=['kompas', 'subtitle', 'subtitle',
                             'border']),
         'furniture_tunggal'),
        ('tanpa sfx dan tanpa alasan FAIL sfx_terpasang',
         {k: v for k, v in beat_sah().items() if k != 'sfx'},
         'sfx_terpasang'),
        ('sfx direncanakan kosong tanpa alasan '
         'FAIL sfx_terpasang',
         beat_sah(sfx={'direncanakan': [], 'terpasang': True}),
         'sfx_terpasang'),
        ('sfx terpasang false FAIL sfx_terpasang',
         beat_sah(sfx={'direncanakan': [
             {'cue': 'whoosh', 'detik': 1.0,
              'file': 'sfx/whoosh.wav'}], 'terpasang': False}),
         'sfx_terpasang'),
        ('sfx tanpa terpasang FAIL sfx_terpasang',
         beat_sah(sfx={'direncanakan': [
             {'cue': 'whoosh', 'detik': 1.0,
              'file': 'sfx/whoosh.wav'}]}),
         'sfx_terpasang'),
        ('sfx cue tanpa detik FAIL sfx_terpasang',
         beat_sah(sfx={'direncanakan': [
             {'cue': 'whoosh', 'file': 'sfx/whoosh.wav'}],
             'terpasang': True}),
         'sfx_terpasang'),
        ('sfx cue tanpa file FAIL sfx_terpasang',
         beat_sah(sfx={'direncanakan': [
             {'cue': 'whoosh', 'detik': 1.0}],
             'terpasang': True}),
         'sfx_terpasang'),
        ('match-zoom tanpa timing VO FAIL transisi_timing_vo',
         beat_sah(transisi={'jenis': 'match-zoom',
                            'dari_km': 12000, 'ke_km': 1500}),
         'transisi_timing_vo'),
        ('zoom tanpa jendela VO FAIL transisi_timing_vo',
         beat_sah(transisi={'jenis': 'zoom',
                            'mulai_detik': 10.0,
                            'selesai_detik': 12.0}),
         'transisi_timing_vo'),
        ('match-zoom mulai>=selesai FAIL transisi_timing_vo',
         beat_sah(transisi={'jenis': 'match-zoom',
                            'mulai_detik': 12.0,
                            'selesai_detik': 12.0,
                            'vo_mulai_detik': 10.0,
                            'vo_selesai_detik': 14.0}),
         'transisi_timing_vo'),
        ('match-zoom mulai sebelum vo-0,5 '
         'FAIL transisi_timing_vo',
         beat_sah(transisi={'jenis': 'match-zoom',
                            'mulai_detik': 8.0,
                            'selesai_detik': 11.0,
                            'vo_mulai_detik': 10.0,
                            'vo_selesai_detik': 14.0}),
         'transisi_timing_vo'),
        ('match-zoom selesai sesudah vo+0,5 '
         'FAIL transisi_timing_vo',
         beat_sah(transisi={'jenis': 'match-zoom',
                            'mulai_detik': 12.0,
                            'selesai_detik': 15.0,
                            'vo_mulai_detik': 10.0,
                            'vo_selesai_detik': 14.0}),
         'transisi_timing_vo'),
        ('match-zoom tidak tumpang tindih VO '
         'FAIL transisi_timing_vo',
         beat_sah(transisi={'jenis': 'match-zoom',
                            'mulai_detik': 9.6,
                            'selesai_detik': 9.9,
                            'vo_mulai_detik': 10.0,
                            'vo_selesai_detik': 14.0}),
         'transisi_timing_vo'),
        ('transisi_masuk match-zoom tanpa timing '
         'FAIL transisi_timing_vo',
         beat_sah(transisi_masuk={'jenis': 'match-zoom'}),
         'transisi_timing_vo'),
    ]
    inv_hilang = inventaris()
    del inv_hilang['ship']
    kasus.append(('inventaris kategori hilang FAIL',
                  beat_sah(inventaris_aset=inv_hilang),
                  'inventaris_aset'))
    inv_api = inventaris()
    inv_api['pin-api'] = {'status': 'dipakai', 'ref': 'api Baghdad'}
    kasus.append(('inventaris pin-api dipakai FAIL beat_api',
                  beat_sah(inventaris_aset=inv_api), 'beat_api'))
    for nama, b, gate in kasus:
        cek(nama, gate in gates_beat(b), str(gates_beat(b)))

    # ---- preflight cek_beat: severity ERROR, bukan WARN
    shot = dict(kode='P01', vo_ref='P01', vo_sha='x', n_kata=4,
                beats=[dict(beat_sah(), kata=[1, 4],
                            peran_peta='world non-wash',
                            api_nyala=['Baghdad'],
                            transisi={'jenis': 'crossfade'})])
    temuan = preflight.cek_beat([shot])
    sev = {(t['gate'], t['severity']) for t in temuan}
    cek('preflight api+crossfade ERROR bukan WARN',
        ('beat_api', 'error') in sev
        and ('beat_transisi', 'error') in sev, str(sev))
    shot_sah = dict(kode='P01', vo_ref='P01', vo_sha='x', n_kata=4,
                    beats=[dict(beat_sah(), kata=[1, 4],
                                peran_peta='world non-wash')])
    temuan_sah = preflight.cek_beat([shot_sah])
    cek('POSITIF preflight beat sah tanpa ERROR aturan',
        not [t for t in temuan_sah if t['severity'] == 'error'],
        str(temuan_sah))

    # ---- audit_shotplan: LOCKED ERROR + panel non-wash sah
    plan_sah = {'blok': [{'id': 'B1', 'beats': [
        dict(beat_sah(id='B1-01', kode='B1-01', visual='peta',
                      level='kontinu', frame_km=1500,
                      furniture=['subtitle', 'border'],
                      deklarasi_label=[{'kelas': 'kota-penting', 'teks': 'Baghdad',
                                        'font': 'Cormorant SC SemiBold',
                                        'ukuran_px': 44, 'ref_daftar87': True}]))]}],
        'panel': [{'id': 'P01', 'beat': 'B1-01', 'isi_jenis': 'peta',
                   'label_jenis': 'peta', 'lebar_px': 640,
                   'wash_terbaca': False}]}  # non-wash sah
    t_audit = audit(copy.deepcopy(plan_sah))
    cek('POSITIF audit beat+panel non-wash tanpa ERROR',
        not [t for t in t_audit if t['level'] == 'ERROR'],
        str(t_audit))
    plan_rusak = copy.deepcopy(plan_sah)
    plan_rusak['blok'][0]['beats'][0]['api_nyala'] = ['Baghdad']
    plan_rusak['blok'][0]['beats'][0]['transisi_masuk'] = \
        {'jenis': 'crossfade'}
    plan_rusak['panel'][0]['label_jenis'] = 'region'
    plan_rusak['panel'][0]['isi_jenis'] = 'region'
    t_rusak = audit(plan_rusak)
    kode_rusak = {t['kode'] for t in t_rusak if t['level'] == 'ERROR'}
    cek('audit api/crossfade/panel-region ERROR',
        {'beat_api', 'beat_transisi', 'panel-region-superseded'}
        <= kode_rusak, str(kode_rusak))

    # ---- visual_gate legend wash
    cek('POSITIF legend wash negara VO war digambar',
        visual_gate.leg_drawn(
            {'negara_vo': ['Abbasid'], 'mask': ['Abbasid']},
            'wash', 'war'))
    cek('legend wash non-wash = stale (tidak digambar)',
        not visual_gate.leg_drawn(
            {'negara_vo': [], 'mask': []}, 'wash', 'war'))
    cek('legend di kontinu = stale',
        not visual_gate.leg_drawn(
            {'negara_vo': ['Abbasid'], 'mask': ['Abbasid']},
            'wash', 'kontinu'))

    # ---- pixel_qc: sea v4 vs biru, subtitle, tahun, level
    frame_v4 = Image.new('RGB', (1920, 1080), (204, 195, 169))
    d = ImageDraw.Draw(frame_v4)
    d.rectangle([200, 200, 1200, 800], fill=(238, 208, 157))
    cek('POSITIF pixel sea hangat v4 + land ramp PASS',
        pixel_qc.cek_sea_palet_v4(frame_v4, 'kontinu') == []
        and pixel_qc.cek_coklat_land(frame_v4, 'kontinu') == [],
        str(pixel_qc.cek_coklat_land(frame_v4, 'kontinu')))
    frame_biru = Image.new('RGB', (1920, 1080), (172, 199, 217))
    d = ImageDraw.Draw(frame_biru)
    d.rectangle([200, 200, 1200, 800], fill=(238, 208, 157))
    cek('pixel sea biru opsi B FAIL SEA_BIRU_SUPERSEDED',
        [t['kode'] for t in pixel_qc.cek_sea_palet_v4(
            frame_biru, 'kontinu')] == ['SEA_BIRU_SUPERSEDED'])
    cek('pixel level region FAIL LEVEL_SUPERSEDED',
        pixel_qc.cek_coklat_land(frame_v4, 'region')[0]['kode']
        == 'LEVEL_SUPERSEDED')
    cek('pixel default level kontinu',
        pixel_qc.qc_frame.__defaults__ is not None
        and 'kontinu' in str(pixel_qc.qc_frame.__defaults__))

    def frame_furniture(subtitle_fill, tahun_fill):
        img = Image.new('RGB', (1920, 1080), (204, 195, 169))
        d = ImageDraw.Draw(img)
        d.rectangle([200, 200, 1200, 800], fill=(238, 208, 157))
        d.rectangle([392, 62, 1527, 169], fill=(246, 238, 218))
        d.rectangle([422, 90, 900, 110], fill=(62, 44, 28))
        d.rectangle([702, 958, 1217, 1028], fill=subtitle_fill)
        if subtitle_fill != (20, 18, 16):
            d.rectangle([732, 980, 1100, 1000], fill=(62, 44, 28))
        d.rectangle([70, 80, 220, 140], fill=(246, 238, 218))
        d.rectangle([85, 95, 205, 125], fill=tahun_fill)
        return img

    furn = {'judul': (392, 62, 1528, 170),
            'subtitle': (702, 958, 1218, 1029),
            'tahun_pojok': (70, 80, 220, 140)}
    t = pixel_qc.cek_elemen_wajib(
        frame_furniture((246, 238, 218), (168, 52, 42)),
        level='world', furniture=furn, banner_rects=[],
        tahun=1258, tahun_sebelum=1257)
    cek('POSITIF pixel subtitle light + tahun merah PASS',
        t == [], str(t))
    t = pixel_qc.cek_elemen_wajib(
        frame_furniture((20, 18, 16), (30, 28, 26)),
        level='world', furniture=furn, banner_rects=[],
        tahun=1258, tahun_sebelum=1257)
    kode = {x['kode'] for x in t}
    cek('pixel subtitle hitam + tahun bukan merah FAIL',
        {'SUBTITLE_HITAM', 'TAHUN_BUKAN_MERAH'} <= kode, str(kode))
    t = pixel_qc.cek_elemen_wajib(
        frame_furniture((246, 238, 218), (168, 52, 42)),
        level='kontinu', furniture=furn,
        elemen={'kompas': (70, 830, 170, 930),
                'inset': (1560, 80, 1832, 234)},
        banner_rects=[])
    kode = {x['kode'] for x in t}
    cek('pixel kompas+inset di kontinu FAIL ELEMEN_TERLARANG',
        'ELEMEN_TERLARANG' in kode, str(kode))

    # ---- preflight penuh: config palet v4 SAH, opsi B FAIL
    def config_v4(**style_extra):
        style = dict(
            short={}, cities=[], landscape=dict(on=True),
            resep_base='palet-v4',
            subtitle_terkunci=dict(
                on=True, model='A-plakat-perkamen-bawah-tengah',
                font='Alegreya', font_px_1080p=24,
                lebar_box_faktor=1.3, dasar_y_1080p=1029,
                maks_baris=2, maks_karakter_per_baris=42,
                fill=[246, 238, 218]),
            frame_furniture_terkunci=dict(
                on=True,
                model='sobekan-plat-buku-A-inset272-legend-sama-tanpa-timeline',
                inset=dict(lebar_px_1080p=272, tinggi_px_1080p=154),
                sifat_inset_legend='kondisional-war-micro-fade',
                timeline_bar='tidak ada'),
            shield_river_plakat_terkunci=dict(
                on=True,
                model='shield-terverifikasi-polos-river-curve-legend-plakat-subtitle-ring-emas-city-pin',
                border_pattern='plakat-subtitle-radius8-garis-ganda-sepia',
                inset_border_pattern='plakat-subtitle-radius8-garis-ganda-sepia'),
            label_sea_presisi_terkunci=dict(
                on=True,
                model='presisi-footprint-di-air-river-anchor-tengah-busur'),
            judul_atas_terkunci=dict(
                on=True,
                model='act-arc-blok-tahun-divider-acanthus-atas-ditinggikan-garis-bawah-center-skala90-bawah-border',
                format_nama='Act {babak}. {arc}: {blok} ({tahun})',
                format_prolog_epilog='Prologue: {blok} ({tahun}) / Epilogue: {blok} ({tahun})',
                skala=0.9, y_1080p=62, tinggi_1080p=108,
                tinggi_px_1080p=108, ornamen_tinggi_1080p=58,
                tampil_awal_dtk_uji=3.0, fade_dtk_uji=0.5,
                tahun_pojok='kiri atas'),
            font_legend_inset_terkunci=dict(
                on=True, model='alegreya-sama-subtitle-size-disesuaikan',
                font_family='Alegreya'),
            sea_palet_v4_terkunci=dict(
                on=True, model='sea-palet-v4-hangat-terkunci-1L',
                warna_sea_kontinu=[204, 195, 169],
                warna_sea_world=[204, 195, 169], opacity_wash=0.98,
                level=['world', 'kontinu'],
                world_border_oval='tidak-ada-laut-menyatu-satu-sampai-tepi-frame'),
            castle_micro_terkunci=dict(
                on=True,
                model='denah-datar-tampak-atas-footprint-dinding-menara-persegi-gerbang-blok-atap-jalan',
                zoom_micro_km=20),
            war_micro_terkunci=dict(on=True, zoom_micro_km=20,
                                    blok_pasukan_micro_skala=0.7),
            zoom_kontinu_terkunci=dict(
                on=True, model='zoom-kontinu-war350-micro20',
                zoom_km=dict(war=350, micro=20)))
        style.update(style_extra)
        return dict(
            block=dict(number=1, expected_shots=0,
                       snapshot_year=1258, tail_s=1.2),
            inputs=dict(data_shot='data-shot/blok01.json',
                        cliopatria='peta/cliopatria.geojson',
                        still_dir='still'),
            style=style, rail=dict(title='1251-1264'),
            legend=dict(max_rows=3))

    def jalan_preflight(cfg):
        with tempfile.TemporaryDirectory() as td:
            assets = os.path.join(td, 'assets')
            epdir = os.path.join(td, 'episode')
            for sub in ('data-shot', 'peta', 'still'):
                os.makedirs(os.path.join(assets, sub))
            os.makedirs(os.path.join(epdir, 'engine-block', 'configs'))
            os.makedirs(os.path.join(epdir, 'engine-block', 'data'))
            shot = dict(kode='B1-01', cam=[30.0, 40.0, 20.0],
                        level='kontinu', frame_km=1500, pins=[],
                        shields=[], caption='', year_dec=1258.0,
                        fullscreen_dur=3.5, fullscreen_start=0,
                        fullscreen_still='still/B1-01.jpg',
                        resep_base='palet-v4')
            json.dump(dict(shots=[shot]), open(os.path.join(
                assets, 'data-shot', 'blok01.json'), 'w', encoding="utf-8"))
            json.dump(dict(type='FeatureCollection', features=[]),
                      open(os.path.join(
                          assets, 'peta', 'cliopatria.geojson'), 'w', encoding="utf-8"))
            open(os.path.join(assets, 'still', 'B1-01.jpg'),
                 'wb').write(b'\xff\xd8\xff\xd9')
            json.dump(cfg, open(os.path.join(
                epdir, 'engine-block', 'configs', 'blok01.json'), 'w', encoding="utf-8"))
            json.dump(dict(entries=[]), open(os.path.join(
                epdir, 'engine-block', 'data',
                'label-deny-list.json'), 'w', encoding="utf-8"))
            json.dump(dict(negara={}, pasukan_nama=[]), open(
                os.path.join(epdir, 'engine-block', 'data',
                             'shield-kinds.json'), 'w', encoding="utf-8"))
            baris = dict(kode='B1-01', teks='Baghdad falls.',
                         tahun_layar='1258', offset_global_dtk=0.0,
                         vo=dict(durasi_dtk=10.0), episode=2,
                         babak='BABAK I 1251-1257', blok=1,
                         still=dict(jenis='selingan',
                                    file='still/B1-01.jpg'),
                         teks_selingan='Baghdad, 1258',
                         quote='We came from the east.',
                         sumber_quote='fixture terverifikasi',
                         judul_babak='BABAK I — 1251-1257',
                         jeda_napas_dtk=3.0)
            json.dump(dict(proyek='Baghdad (1251-1264)',
                           blok=[dict(blok_nomor=1, babak='BABAK I')],
                           baris=[baris]),
                      open(os.path.join(assets, 'shot_plan.json'), 'w', encoding="utf-8"))
            out_json = os.path.join(td, 'out.json')
            r = subprocess.run(
                [sys.executable, "-X", "utf8", os.path.join(SCRIPTS, 'preflight.py'),
                 '--assets', assets, '--episode', '2',
                 '--episode-dir', epdir, '--blocks', '1',
                 '--json', out_json],
                capture_output=True, text=True, encoding="utf-8")
            temuan = json.load(open(out_json, encoding="utf-8")) \
                if os.path.exists(out_json) else []
            return r.returncode, temuan, r.stdout + r.stderr

    rc, t, out = jalan_preflight(config_v4())
    cek('POSITIF preflight config palet v4 tanpa parchment/'
        'regrading lama exit 0',
        rc == 0 and not [x for x in t if x['severity'] == 'error'],
        'rc=%s %s %s' % (rc, [x for x in t
                              if x['severity'] == 'error'], out[-400:]))
    rc, t, out = jalan_preflight(config_v4(
        resep_base='opsi-b',
        sea_palet_v4_terkunci=dict(
            on=True, model='sea-opsi-b',
            warna_sea_kontinu=[172, 199, 217], opacity_wash=0.525,
            level=['region', 'tactical'])))
    gates_cfg = {x['gate'] for x in t if x['severity'] == 'error'}
    cek('preflight config opsi B/sea biru FAIL palet_v4+sea_region',
        rc == 2 and {'palet_v4', 'sea_region'} <= gates_cfg,
        'rc=%s %s' % (rc, gates_cfg))
    rc, t, out = jalan_preflight(config_v4(
        world_parchment_terkunci=dict(
            on=True, model='B-parchment-olive-tanpa-legend',
            legend='tidak ada')))
    cek('preflight config parchment lama FAIL palet_v4 superseded',
        rc == 2 and 'palet_v4' in {x['gate'] for x in t
                                   if x['severity'] == 'error'},
        'rc=%s' % rc)

    # ---- lima vonis terkunci 2026-12-28 07:03 (gate lima_vonis)
    def lima(**kw):
        d = dict(episode=2, fps=24,
                 jalur_renderer='render_frame_peta.py',
                 subtitle_dibakar_di='07-assembly',
                 subtitle_terbakar=False,
                 status_kunci={'mask': 'TEST', 'banner': 'UJI'})
        d.update(kw)
        return beat_sah(**d)

    cek('POSITIF lima vonis deklarasi lengkap PASS',
        gates_beat(lima()) == set(), str(gates_beat(lima())))
    cek('POSITIF subtitle terbakar pratinjau mode_uji PASS lima',
        'lima_vonis' not in gates_beat(lima(
            subtitle_terbakar=True, mode_uji=True)))
    cek('NEGATIF vonis1 fps 30 ep2 FAIL lima_vonis',
        'lima_vonis' in gates_beat(lima(fps=30)))
    cek('NEGATIF vonis2 jalur engine v1 ep2 FAIL lima_vonis',
        'lima_vonis' in gates_beat(lima(
            jalur_renderer='block_engine.py')))
    cek('NEGATIF vonis3 subtitle dibakar di 05 FAIL lima_vonis',
        'lima_vonis' in gates_beat(lima(
            subtitle_dibakar_di='05-video-creator')))
    cek('NEGATIF vonis3 segmen 05 subtitle terbakar non-UJI '
        'FAIL lima_vonis',
        'lima_vonis' in gates_beat(lima(subtitle_terbakar=True)))
    _wash_timing = [{'negara': 'Abbasid', 'rgb': [196, 64, 38],
                     'model': 'opsi-c', 'tint': 0.20,
                     'border': 'tanpa-border-tint-saja',
                     'garis_temu': 'tanpa-border-tint-saja',
                     'reveal': 'sesudah-kamera-settle',
                     'giliran': 'bergantian-sesuai-vo',
                     'hilang_setelah_detik': 3,
                     'penuh_detik': 5.0, 'hilang_mulai_detik': 8.0}]
    cek('POSITIF vonis4 wash hilang sejak penuh PASS lima',
        'lima_vonis' not in gates_beat(lima(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': _wash_timing})))
    _wash_cepat = [dict(_wash_timing[0], hilang_mulai_detik=6.0,
                        hilang_setelah_detik=2)]
    cek('NEGATIF vonis4 wash hilang sebelum penuh+minimum '
        'FAIL lima_vonis',
        'lima_vonis' in gates_beat(lima(
            negara_vo=['Abbasid'], mask=['Abbasid'],
            highlight_lokasi=highlight_poligon(),
            deklarasi_warna={'wash': _wash_cepat})))
    cek('NEGATIF vonis5 mask klaim terkunci FAIL lima_vonis',
        'lima_vonis' in gates_beat(lima(
            status_kunci={'mask': 'terkunci', 'banner': 'UJI'})))
    cek('NEGATIF vonis5 banner klaim terkunci FAIL lima_vonis',
        'lima_vonis' in gates_beat(lima(
            status_kunci={'mask': 'TEST', 'banner': 'locked'})))

    # ---- rel_prolog + tepi_panel (2026-12-28) ----------------
    def _tanpa(b, *kunci):
        return {k: v for k, v in b.items() if k not in kunci}

    def _pesan(b, gate):
        return ' | '.join(m for g, m in
                          gate_aturan.cek_beat_aturan(b)
                          if g == gate)

    cek('POSITIF urutan rel prolog persis + tile world-map + '
        'tepi_panel pass PASS',
        gates_beat(beat_sah()) == set(),
        str(gate_aturan.cek_beat_aturan(beat_sah())))
    _toleran = _tanpa(beat_sah(), 'urutan_prolog', 'rel_prolog',
                      'tile_prolog', 'tepi_panel')
    _toleran.update(
        deklarasi_render={
            'urutan_prolog': 'rel-thumbnail > rel-timeline > '
                             'match-zoom > world-non-wash',
            'rel_prolog': {'fase': 'rel-timeline',
                           'tile_prolog': {'jenis': 'world-map'},
                           'world_ref': 'base-map/world-mercator-uji.png',
                           'tile_world_ref':
                               'base-map/world-mercator-uji.png',
                           'world_proyeksi': 'mercator',
                           'world_resep': 'palet-v4'}},
        info_sekuens={'tepi_panel': {
            'status': 'PASS',
            # tepat di ambang checker 0,08 = masih lolos
            'maks_gradien_coverage': '0.08'}})
    cek('POSITIF bentuk toleran deklarasi render/info sekuens '
        'PASS rel+tepi', gates_beat(_toleran) == set(),
        str(gate_aturan.cek_beat_aturan(_toleran)))
    cek('POSITIF war non-prolog tanpa urutan/tepi PASS',
        gates_beat(_tanpa(
            beat_sah(id='B1-01', kode='B1-01', visual='war',
                     level='war', frame_km=350,
                     furniture=[
                         {'jenis': 'inset',
                          'sifat': 'sementara-fade'},
                         {'jenis': 'legend',
                          'sifat': 'sementara-fade'},
                         'subtitle']),
            'urutan_prolog', 'rel_prolog', 'tile_prolog',
            'tepi_panel')) == set())
    cek('POSITIF rel-fullscreen antarblok bukan urutan prolog '
        'PASS rel_prolog',
        'rel_prolog' not in gates_beat(_tanpa(
            beat_sah(id='B2-01', kode='B2-01', visual='rel',
                     peran='rel-fullscreen'),
            'urutan_prolog', 'rel_prolog', 'tile_prolog')))
    cek('NEGATIF prolog tanpa urutan_prolog FAIL rel_prolog',
        'rel_prolog' in gates_beat(_tanpa(
            beat_sah(), 'urutan_prolog', 'rel_prolog')))
    cek('NEGATIF urutan rel tertukar FAIL rel_prolog',
        'rel_prolog' in gates_beat(beat_sah(urutan_prolog=[
            'rel-timeline', 'rel-thumbnail',
            'match-zoom-tile-prolog', 'world-non-wash'])))
    cek('NEGATIF urutan rel kurang world-non-wash FAIL',
        'rel_prolog' in gates_beat(_tanpa(
            beat_sah(urutan_prolog=[
                'rel-thumbnail', 'rel-timeline',
                'match-zoom-tile-prolog']), 'rel_prolog')))
    cek('NEGATIF deklarasi urutan bertentangan FAIL rel_prolog',
        'rel_prolog' in gates_beat(beat_sah(
            deklarasi_render={'urutan_prolog': [
                'rel-thumbnail', 'world-non-wash']})))
    cek('NEGATIF rel_prolog.tile_prolog still FAIL rel_prolog',
        'rel_prolog' in gates_beat(beat_sah(rel_prolog={
            'fase': ['rel-thumbnail', 'rel-timeline',
                     'match-zoom-tile-prolog', 'world-non-wash'],
            'tile_prolog': 'still-P02'})))
    cek('NEGATIF seam P-R Robinson lama FAIL rel_prolog',
        'rel_prolog' in gates_beat(beat_sah(rel_prolog={
            'fase': ['rel-thumbnail', 'rel-timeline',
                     'match-zoom-tile-prolog',
                     'world-non-wash'],
            'tile_prolog': 'world-map',
            'world_ref': 'base-map/palet-v4-world.png',
            'tile_world_ref': 'base-map/palet-v4-world.png',
            'world_proyeksi': 'robinson1920',
            'world_resep': 'palet-v4'})))
    cek('NEGATIF prolog tanpa tile_prolog FAIL rel_prolog',
        'rel_prolog' in gates_beat(_tanpa(
            beat_sah(rel_prolog={
                'fase': ['rel-thumbnail', 'rel-timeline',
                         'match-zoom-tile-prolog',
                         'world-non-wash']}),
            'tile_prolog')))
    _bukti_tanpa_rel = _tanpa(
        beat_sah(id='BUKTI-1', kode='BUKTI-1'),
        'urutan_prolog', 'rel_prolog', 'tile_prolog')
    _bukti_tanpa_rel['bukti_segmen'] = {
        'segmen': 'prolog', 'frame': 'bukti/frame-prolog.png'}
    cek('NEGATIF bukti segmen prolog tanpa rel FAIL rel_prolog',
        'rel_prolog' in gates_beat(_bukti_tanpa_rel)
        and 'frame bukti' in _pesan(_bukti_tanpa_rel,
                                    'rel_prolog'),
        _pesan(_bukti_tanpa_rel, 'rel_prolog'))
    _bukti_fase_kurang = _tanpa(
        beat_sah(id='BUKTI-2', kode='BUKTI-2',
                 rel_prolog={'fase': ['rel-thumbnail',
                                      'match-zoom-tile-prolog'],
                             'tile_prolog': 'world-map'}),
        'urutan_prolog')
    _bukti_fase_kurang['bukti_segmen'] = {'segmen': 'prolog'}
    cek('NEGATIF bukti prolog fase rel kurang FAIL rel_prolog',
        'rel_prolog' in gates_beat(_bukti_fase_kurang))
    # Cacat Skipper 2026-12-28: anchor salah proyeksi
    # (1197,600 Madagaskar) FAIL jalur_kamera. Robinson
    # superseded (19:41): panel robinson1920 FAIL apa
    # pun walau anchor Baghdad Robinson (1174,348)
    # benar; Mercator anchor benar PASS.
    _panel_salah = [
        {'span_deg': 360, 'proyeksi': 'robinson1920',
         'bbox': [-180, -58, 180, 84],
         'anchor_lonlat': [44.36, 33.31],
         'anchor_xy': [1196.59, 599.84]},
        {'span_deg': 24, 'proyeksi': 'mercator',
         'bbox': [32.36, 26.8, 56.36, 39.8],
         'anchor_lonlat': [44.36, 33.31],
         'anchor_xy': [960.0, 559.38]}]
    cek('NEGATIF panel Robinson anchor Madagaskar FAIL jalur',
        'jalur_kamera' in gates_beat(
            beat_sah(panel=_panel_salah))
        and 'robinson1920' in _pesan(
            beat_sah(panel=_panel_salah), 'jalur_kamera'))
    _panel_robinson = [dict(_panel_salah[0],
                            anchor_xy=[1173.89, 348.32]),
                       _panel_salah[1]]
    cek('NEGATIF panel Robinson anchor benar tetap FAIL',
        {'jalur_kamera', 'satu_proyeksi_zoom'}
        <= gates_beat(beat_sah(panel=_panel_robinson)))
    cek('NEGATIF semua panel Robinson FAIL satu_proyeksi',
        'satu_proyeksi_zoom' in gates_beat(beat_sah(panel=[
            dict(p, proyeksi='robinson1920')
            for p in _panel_robinson])))
    cek('NEGATIF panel tunggal Robinson FAIL satu_proyeksi',
        'satu_proyeksi_zoom' in gates_beat(
            beat_sah(panel=_panel_robinson[:1])))
    _panel_merc = [dict(_panel_salah[0],
                        proyeksi='mercator'),
                   _panel_salah[1]]
    cek('POSITIF anchor world Mercator Baghdad PASS jalur',
        'jalur_kamera' not in gates_beat(
            beat_sah(panel=_panel_merc)))
    # Smoothness + timing furniture (Skipper 2026-12-28
    # 08:59): tangga 5 panel tanpa pemetaan log-utuh FAIL
    # kontinuitas_zoom+timing_furniture; log-utuh PASS.
    _tangga = [
        {'span_deg': s, 'lebar_px': w,
         'proyeksi': 'mercator',
         'bbox': [-180, -58, 180, 84] if s >= 180 else
                 [44.36 - s / 2, 33.31 - s * 0.27,
                  44.36 + s / 2, 33.31 + s * 0.27],
         'anchor_lonlat': [44.36, 33.31],
         'anchor_xy': [1196.59, 599.84] if s >= 180
                      else [960.0, 540.0]}
        for s, w in [(360, 1920), (120, 3840), (64, 2560),
                     (40, 2560), (24, 2560)]]
    cek('NEGATIF tangga panel tanpa pemetaan FAIL smooth',
        {'kontinuitas_zoom', 'timing_furniture'}
        <= gates_beat(beat_sah(panel=_tangga)))
    cek('POSITIF tangga panel log-utuh PASS smooth',
        not ({'kontinuitas_zoom', 'timing_furniture'}
             & gates_beat(beat_sah(
                 panel=_tangga,
                 pemetaan_span='log-utuh'))))
    cek('NEGATIF kontinu tanpa tepi_panel FAIL NOT MEASURED',
        'tepi_panel' in gates_beat(_tanpa(beat_sah(),
                                          'tepi_panel'))
        and 'NOT MEASURED' in _pesan(
            _tanpa(beat_sah(), 'tepi_panel'), 'tepi_panel'))
    cek('NEGATIF tepi_panel status bukan pass FAIL',
        'tepi_panel' in gates_beat(beat_sah(tepi_panel={
            'status': 'fail', 'maks_gradien_coverage': 0.001})))
    _tepi_lebih = beat_sah(tepi_panel={
        'status': 'pass', 'maks_gradien_coverage': 0.081})
    cek('NEGATIF coverage di atas ambang checker 0,08 FAIL',
        'tepi_panel' in gates_beat(_tepi_lebih)
        and 'angka checker' in _pesan(_tepi_lebih, 'tepi_panel')
        and 'bukan angka Skipper' in _pesan(_tepi_lebih,
                                            'tepi_panel'),
        _pesan(_tepi_lebih, 'tepi_panel'))
    cek('NEGATIF tepi_panel tanpa coverage/status FAIL',
        'tepi_panel' in gates_beat(beat_sah(
            tepi_panel={'status': 'pass'}))
        and 'tepi_panel' in gates_beat(beat_sah(
            tepi_panel={'maks_gradien_coverage': 0.001})))
    cek('NEGATIF coverage persen bukan fraksi FAIL tepi_panel',
        'tepi_panel' in gates_beat(beat_sah(tepi_panel={
            'status': 'pass', 'maks_gradien_coverage': 2})))
    cek('NEGATIF tepi_panel dinyatakan di war tetap dinilai',
        'tepi_panel' in gates_beat(beat_sah(
            id='B1-02', kode='B1-02', visual='war', level='war',
            frame_km=350,
            furniture=[{'jenis': 'inset',
                        'sifat': 'sementara-fade'},
                       {'jenis': 'legend',
                        'sifat': 'sementara-fade'},
                       'subtitle'],
            tepi_panel={'status': 'fail',
                        'maks_gradien_coverage': 0.5})))

    # ---- manifest_audit tile prolog
    manifest = os.path.normpath(os.path.join(
        HERE, '..', '..', 'continuity-review', 'review-qc',
        'scripts', 'manifest_audit.py'))
    with tempfile.TemporaryDirectory() as td:
        img = Image.new('RGB', (960, 540), (204, 195, 169))
        for nama in ('world.png', 'tile.png', 'sheet.png'):
            img.save(os.path.join(td, nama))
        sha = hashlib.sha256(
            open(os.path.join(td, 'world.png'), 'rb').read()).hexdigest()

        def unit(uid, berkas, **kw):
            u = dict(id=uid, teks_kanon='Baghdad falls in 1258.',
                     claim='x', fact_refs=['f'], fingerprint='fp',
                     labels=[], important_names=[],
                     images=[dict(file=berkas, kind='map',
                                  display='fullscreen', owner='qc',
                                  fallback_tier=0, sha256=sha, **kw)])
            return u

        def jalan(units):
            man = dict(schema='frame-manifest/1', complete=True,
                       units=units,
                       sheets=[dict(
                           file='sheet.png', columns=2, panels=len(units),
                           filled=len(units),
                           panels_detail=[
                               dict(unit_id=u['id'], label=u['id'])
                               for u in units])])
            path = os.path.join(td, 'manifest.json')
            json.dump(man, open(path, 'w', encoding="utf-8"))
            r = subprocess.run([sys.executable, "-X", "utf8", manifest, '--manifest', path],
                               capture_output=True, text=True, encoding="utf-8")
            return r.returncode, r.stdout + r.stderr

        rc, out = jalan([unit('P01', 'world.png'),
                         unit('P02', 'tile.png',
                              tile_prolog='world-map')])
        cek('POSITIF manifest tile prolog world-map duplikat sah',
            'duplicate content' not in out, out[-500:])
        rc, out = jalan([unit('P01', 'world.png'),
                         unit('P02', 'tile.png')])
        cek('manifest duplikat tanpa tile_prolog FAIL',
            rc == 1 and 'duplicate content' in out, out[-500:])
        u_still = unit('P02', 'tile.png', tile_prolog='still-P02')
        u_still['images'][0]['kind'] = 'still'
        rc, out = jalan([unit('P01', 'world.png'), u_still])
        cek('manifest tile prolog still FAIL',
            rc == 1 and 'tile_prolog' in out and 'still' in out,
            out[-500:])

    print('FAILURES:', GAGAL or 'none')
    return 1 if GAGAL else 0


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
