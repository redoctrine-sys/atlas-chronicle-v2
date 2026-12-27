#!/usr/bin/env python3
"""Ukur ms/frame per jenis efek beat vs frame diam (1920x1080).

Langkah 4 lane C ENGINE (peruntukan empat repo 2026-12-24):
performa frame Fluke — yang berubah per frame seminimal mungkin,
ukur sebelum mengklaim. Base + dataset sintetis sama pola dengan
tools/test_efek_beat.py; tanpa render produksi, tanpa tulis berkas
(dataset di direktori temporer).

  python3 tools/ukur_ms_frame_efek.py [--ulang 5] [--fraksi 0.5]

Per jenis: panggilan pertama (dingin, cache mask kosong untuk jenis
itu) lalu --ulang panggilan panas; dilaporkan median + min panas.
Frame diam = convert/copy base apa adanya (biaya lantai frame yang
tidak bergerak). Angka mesin ini saja, bukan janji render produksi.
"""
import argparse
import json
import os
import statistics
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from mapstyle import efek_beat as eb  # noqa: E402
from mapstyle import selera_gerak as sg  # noqa: E402
from PIL import Image, ImageDraw  # noqa: E402

META = {'n': 131072, 'asal': [79937, 47862], 'k': 0.6682909850330665}
PROY = {'meta': META, 'fokus': [43.5, 42.0], 'zoom': 1.05}


def dataset_georgia(path):
    def kotak(lon0, lon1):
        return {'type': 'Polygon', 'coordinates': [[
            [lon0, 41.0], [lon1, 41.0], [lon1, 43.0], [lon0, 43.0],
            [lon0, 41.0]]]}
    data = [{'name': 'Georgia West', 'geometry': kotak(41.0, 43.5)},
            {'name': 'Georgia East', 'geometry': kotak(43.5, 46.0)}]
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    return path


def kasus_semua(dataset):
    """Data efek sintetis semua jenis, sama dengan test dispatch."""
    wilayah = {'nama': 'Georgia East', 'warna': [190, 90, 70]}
    umum = {'kata_pemicu': 1, 'durasi_detik': 2.0,
            'dataset': {'berkas': dataset}, 'proyeksi': PROY}
    return {
        'belah-wilayah': dict(
            umum, wilayah_a={'nama': 'Georgia West',
                             'warna': [70, 140, 150]},
            wilayah_b=wilayah),
        'gabung-wilayah': dict(
            umum, wilayah_a={'nama': 'Georgia West',
                             'warna': [70, 140, 150]},
            wilayah_b=wilayah),
        'wash-menyebar': dict(umum, wilayah=wilayah, asal=[44.8, 41.7]),
        'arsir-tumbuh': dict(umum, wilayah=wilayah, asal=[43.6, 42.0]),
        'dim-wilayah': dict(umum, wilayah=wilayah),
        'border-chase': dict(umum, wilayah=wilayah),
        'border-morph': dict(umum, wilayah_a={'nama': 'Georgia West'},
                             wilayah_b=wilayah),
        'rute-draw-on': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                         'titik_px': [[200, 800], [900, 400],
                                      [1600, 300]]},
        'panah-lengkung': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                           'awal_px': [200, 800],
                           'kontrol_px': [900, 200],
                           'akhir_px': [1600, 500]},
        'jejak-memudar': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                          'titik_px': [[200, 800], [900, 400],
                                       [1600, 300]]},
        'pin-spring': {'kata_pemicu': 1, 'durasi_detik': 0.45,
                       'titik_px': [960, 540]},
        'label-stagger': {'kata_pemicu': 1, 'durasi_detik': 0.25,
                          'label': [{'teks': 'SATU',
                                     'titik_px': [500, 300]},
                                    {'teks': 'DUA',
                                     'titik_px': [1200, 300]}]},
        'leader-line': {'kata_pemicu': 1, 'durasi_detik': 0.6,
                        'dari_px': [400, 300], 'ke_px': [960, 540],
                        'kartu': {'teks': 'KARTU'}},
        # api-berdenyut dicabut dari katalog (api dihapus semua
        # [LOCKED Skipper 2026-12-27]); kasus ukur mengikuti
        # efek_beat.JENIS persis, tanpa kasus api.
        'kamera-drift': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                         'bingkai': [960, 540, 1.0]},
        'momentum-handoff': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                             'bingkai_tujuan': [960, 540, 1.2],
                             'arah': [1.0, 0.0]},
        'data-sheet': {'kata_pemicu': 1, 'durasi_detik': 2.0,
                       'judul': 'UJI', 'baris': ['satu', 'dua'],
                       'counter': 10, 'label_counter': 'total'},
    }


def beat_dari(jenis, data):
    efek = dict(data, jenis=jenis, tujuan=sg.TUJUAN_USULAN[jenis])
    gerak = (jenis if jenis in ('kamera-drift', 'momentum-handoff')
             else 'api-redup')
    return {'id': 'UKUR', 'kata': [0, 9], 'visual': {'jenis': 'peta'},
            'gerak_latar': gerak, 'efek': [efek]}


def ukur(fn, ulang):
    """(ms dingin panggilan pertama, [ms panas...])."""
    t0 = time.perf_counter()
    fn()
    dingin = (time.perf_counter() - t0) * 1000.0
    panas = []
    for _ in range(ulang):
        t0 = time.perf_counter()
        fn()
        panas.append((time.perf_counter() - t0) * 1000.0)
    return dingin, panas


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--ulang', type=int, default=5,
                    help='panggilan panas per jenis (default 5)')
    ap.add_argument('--fraksi', type=float, default=0.5,
                    help='fraksi efek yang diukur (default 0.5)')
    args = ap.parse_args()

    base = Image.new('RGB', (1920, 1080), (247, 232, 194))
    d = ImageDraw.Draw(base)
    for x in range(0, 1920, 160):
        d.rectangle([x, 0, x + 80, 1080], fill=(210, 190, 150))
    for y in range(0, 1080, 160):
        d.rectangle([0, y, 1920, y + 80], fill=(225, 205, 165))

    with tempfile.TemporaryDirectory() as tmp:
        dataset = dataset_georgia(os.path.join(tmp, 'clio.json'))
        konteks = {'assets_root': tmp}
        kasus = kasus_semua(dataset)
        assert set(kasus) == set(eb.JENIS), 'kasus != katalog JENIS'

        _, diam = ukur(lambda: base.convert('RGB'), args.ulang)
        diam_ms = statistics.median(diam)
        print('frame diam 1920x1080: median %.2f ms/frame '
              '(min %.2f, n=%d)' % (diam_ms, min(diam), args.ulang))
        print('%-18s %10s %10s %10s %8s' % (
            'jenis', 'dingin ms', 'median ms', 'min ms', 'x diam'))
        hasil = []
        for jenis in eb.JENIS:
            beat = beat_dari(jenis, kasus[jenis])
            err = eb.validasi_efek(beat)
            assert not err, (jenis, err)
            dingin, panas = ukur(
                lambda b=beat: eb.terapkan(
                    base, b, [args.fraksi], konteks,
                    detik_dalam_beat=1.0),
                args.ulang)
            med = statistics.median(panas)
            hasil.append((jenis, dingin, med, min(panas)))
            print('%-18s %10.2f %10.2f %10.2f %7.1fx' % (
                jenis, dingin, med, min(panas),
                med / diam_ms if diam_ms else 0.0))
        total = sum(r[2] for r in hasil)
        print('jumlah median semua jenis (satu-satu, bukan satu beat): '
              '%.2f ms; termahal %s %.2f ms' % (
                  total, max(hasil, key=lambda r: r[2])[0],
                  max(r[2] for r in hasil)))
        print('catatan: fraksi %.2f, base+dataset sintetis, cache mask '
              'panas sesudah panggilan dingin; angka mesin ini saja.'
              % args.fraksi)


if __name__ == '__main__':
    main()
