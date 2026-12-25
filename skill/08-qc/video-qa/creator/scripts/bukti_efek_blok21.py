#!/usr/bin/env python3
"""Bukti integrasi efek animasi code peta lewat jalur block_engine.

Perintah Skipper 2026-12-24 23:38 WIB "Lanjut dong": B21-02 belah
Georgia digambar block_engine (bukan script contoh): shot data
ber-beats, beat menyebut efek belah-wilayah + kata_pemicu 2 ("two"),
frame_beat.ambil_bergerak -> mapstyle/efek_beat -> animasi_wilayah.

Paket bukti ditulis ke aset produksi bukti-efek-blok21/ (config turunan
blok04, shot_plan + data-shot satu shot B21-02, dataset Georgia
West/East snapshot 1264). Frame diam di --times terpilih, TANPA render
video (tahan render Skipper tetap berlaku).

Pakai: python3 tools/bukti_efek_blok21.py
"""
import copy
import json
import os
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
EB = Path(__file__).resolve().parent.parent
REPO = EB.parents[2]
ASET = HOME / 'workspace/produksi-1258/assets-ep2-20261223'
BUKTI = ASET / 'bukti-efek-blok21'
OUT = BUKTI / 'frame-block-engine'
SHEET = (HOME / 'workspace/your_files'
         / 'contact-sheet-belah-b21-02-block-engine-20261224.png')
VO = ('Georgia had two kings at the time. The Mongols had appointed '
      'both kings, and both kings were called David.')
N_KATA = len(VO.split())            # 19; "two" = kata indeks 2
DURASI = round(N_KATA / 2.24, 3)    # PERKIRAAN kata/detik beat
MULAI = 2 / N_KATA * DURASI         # detik kata pemicu "two"
DURASI_EFEK = 3.0                   # usulan uji, bukan angka Skipper
TIMES = [0.0, MULAI + 0.75, MULAI + 1.5, MULAI + 2.25,
         MULAI + DURASI_EFEK, DURASI - 0.1]
PROY = {'meta_berkas': 'blok17-21-v26/peta/georgia-zoom-wash.json',
        'fokus': [43.5, 42.0], 'zoom': 1.05}


def tulis(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    print(path)


def paket():
    # dataset: Georgia West/East snapshot 1264 (Kingdom of Georgia
    # dibelah kotak lon 43,5 di iris snapshot; batas schematic
    # [BELUM VERIFIED]) — disalin dari cache snapshot ke aset tahan lama
    clio = json.load(open(HOME / '.cache/vox2125/clio1264.json',
                          encoding='utf-8'))
    georgia = [f for f in clio if f['name'] in
               ('Georgia West', 'Georgia East')]
    assert len(georgia) == 2
    tulis(BUKTI / 'dataset-georgia-1264.json', georgia)

    cfg = json.load(open(REPO / 'engines/atlas-chronicle-1258'
                         / 'engine-block/configs/blok04.json',
                         encoding='utf-8'))
    cfg = copy.deepcopy(cfg)
    cfg['_status'] = ('BUKTI INTEGRASI EFEK 2026-12-24: satu shot '
                      'B21-02 ber-beats+efek lewat block_engine; '
                      'bukan config produksi Blok 21')
    cfg['block'] = {'number': 21, 'expected_shots': 1,
                    'snapshot_year': 1264, 'tail_s': 0.0}
    cfg['inputs'] = dict(cfg['inputs'],
                         shot_plan='bukti-efek-blok21/shot_plan.json',
                         data_shot='bukti-efek-blok21/data-shot.json',
                         world_map='peta/world-1258-polos.png')
    tulis(BUKTI / 'config.json', cfg)

    tulis(BUKTI / 'shot_plan.json', {'blok': [{
        'blok_nomor': 21, 'blok': 'Blok 21 — bukti efek B21-02',
        'shots': [{
            'kode': 'B21-02', 'teks': VO, 'tahun_layar': 'c. 1247-1259',
            'offset_lokal_dtk': 0.0,
            'vo': {'file': None, 'durasi_dtk': DURASI,
                   'status': 'estimasi kata/2,24; VO v2.7 belum dikunci'},
            'jeda_sesudah_dtk': 0,
            'still': {'file': None, 'jenis': 'panel',
                      'status': 'belum-ada'},
            'subtitle': {'tampil': True, 'tahun_layar': 'c. 1247-1259'},
        }]}]})

    tulis(BUKTI / 'data-shot.json', {
        '_catatan': ('Beat B21-02: efek belah-wilayah mulai kata '
                     'pemicu 2 ("two"), durasi 3,0 dtk usulan uji; '
                     'batas belah schematic [BELUM VERIFIED]'),
        'shots': [{
            'kode': 'B21-02', 'cam': [43.5, 42.0, 6.0], 'pins': [],
            'beats': [{
                'id': 'B21-02', 'kata': [0, N_KATA - 1],
                'visual': {'jenis': 'peta',
                           'isi': 'Georgia terbelah dua David',
                           'chip': 'c. 1247–1259', 'proyeksi': PROY},
                'aset': {'status': 'uji',
                         'berkas': 'blok17-21-v26/peta/'
                                   'georgia-zoom-wash.png'},
                'gerak_latar': 'belah-wilayah',
                'efek': [{
                    'jenis': 'belah-wilayah', 'kata_pemicu': 2,
                    'tujuan': 'demonstrasi',
                    'durasi_detik': DURASI_EFEK, 'schematic': True,
                    'dataset': {'berkas': 'bukti-efek-blok21/'
                                          'dataset-georgia-1264.json'},
                    'proyeksi': PROY,
                    'wilayah_a': {'nama': 'Georgia West',
                                  'warna': [70, 140, 150]},
                    'wilayah_b': {'nama': 'Georgia East',
                                  'warna': [190, 90, 70]},
                    'warna_utuh': [190, 90, 70],
                    'label_sebelum': [
                        {'teks': 'GEORGIA', 'titik': [43.5, 42.35],
                         'warna': [52, 36, 22], 'ukuran': 84}],
                    'label_sesudah': [
                        {'teks': 'DAVID — west', 'titik': [41.9, 42.6]},
                        {'teks': 'DAVID — east', 'titik': [45.4, 42.4]},
                        {'teks': 'Both appointed by the Mongols',
                         'posisi': 'cap-bawah'}],
                }],
            }],
        }]})


def sheet(frames):
    from PIL import Image, ImageDraw, ImageFont
    fonts = EB / 'mapstyle/fonts'
    f_judul = ImageFont.truetype(str(fonts / 'Alegreya-VF.ttf'), 44)
    f_sub = ImageFont.truetype(str(fonts / 'Alegreya-Italic-VF.ttf'), 23)
    f_cap = ImageFont.truetype(str(fonts / 'Alegreya-VF.ttf'), 30)
    pw, ph, pad, cap_h, kolom = 960, 540, 12, 54, 3
    baris = (len(frames) + kolom - 1) // kolom
    im = Image.new('RGB', (kolom * pw + (kolom + 1) * pad,
                           118 + baris * (ph + cap_h) + baris * pad),
                   (43, 35, 27))
    d = ImageDraw.Draw(im)
    d.text((pad + 4, 12),
           'B21-02 — belah Georgia lewat block_engine (beat + efek)',
           font=f_judul, fill=(246, 232, 200))
    d.text((pad + 4, 68),
           'kata pemicu 2 "two" · durasi efek 3,0 dtk usulan uji · '
           'base georgia-zoom-wash wash dosis +1 · batas schematic '
           '[BELUM VERIFIED] · frame diam, bukan render video',
           font=f_sub, fill=(200, 184, 150))
    for i, (nama, fr) in enumerate(frames):
        x = pad + (i % kolom) * (pw + pad)
        y = 118 + (i // kolom) * (ph + cap_h + pad)
        im.paste(fr.resize((pw, ph), Image.LANCZOS), (x, y))
        d.text((x + 4, y + ph + 8), nama, font=f_cap,
               fill=(242, 214, 150))
    SHEET.parent.mkdir(parents=True, exist_ok=True)
    im.save(SHEET)
    print(SHEET, im.size)


def main():
    paket()
    OUT.mkdir(parents=True, exist_ok=True)
    # block_engine butuh cv2: venv produksi tools-venv (python sistem
    # tidak punya cv2); override lewat env PYTHON_BLOCK_ENGINE
    python = os.environ.get('PYTHON_BLOCK_ENGINE') or str(
        HOME / 'workspace/tools-venv/bin/python')
    if not os.path.exists(python):
        python = sys.executable
    cmd = [python, str(EB / 'block_engine.py'),
           str(BUKTI / 'config.json'), '--assets', str(ASET),
           '--out', str(OUT), '--no-video',
           '--times', ','.join('%.3f' % t for t in TIMES)]
    print(' '.join(cmd))
    r = subprocess.run(cmd, cwd=str(EB), capture_output=True, text=True)
    print(r.stdout[-3000:])
    if r.returncode != 0:
        print(r.stderr[-3000:], file=sys.stderr)
        return r.returncode
    from PIL import Image
    frames = []
    for t in TIMES:
        p = OUT / ('f%05d.png' % int(round(t * 30)))
        if not p.exists():
            print('frame hilang:', p, file=sys.stderr)
            return 1
        fraksi = min(max((t - MULAI) / DURASI_EFEK, 0.0), 1.0)
        frames.append(('t=%.2f dtk · fraksi efek %.2f' % (t, fraksi),
                       Image.open(p).convert('RGB')))
        print(p, frames[-1][0])
    sheet(frames)
    return 0


if __name__ == '__main__':
    sys.exit(main())
