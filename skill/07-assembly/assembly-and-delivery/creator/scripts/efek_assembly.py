#!/usr/bin/env python3
"""[BUKAN PRODUSEN SEGMEN EP2+ — paket 1 Lane C 2026-12-28]
Segmen ep2+ hanya dari render_frame_peta.py (vonis 2) dan masuk
assembly lewat manifest segments[]; modul ini jalur panel/still
lama (efek_beat), ditandai, tidak dihapus. Port vs pensiun =
keputusan Skipper tertunda; jangan pakai untuk segmen ep2+.

Integrasi efek_beat ke jalur assembly panel/still (Lane D 2026-12-25).

Keputusan jalur (terukur, laporan-laneD-animasi-20261225.md): render
full episode TIDAK lewat block_engine beat path — data beat berefek
produksi nyaris tidak ada (1 unit B21-02 dari 373) dan visual episode
adalah panel/still assembly. Jalur terpilih: assembly yang sudah
terbukti render full, dan unit yang datanya memuat beat+efek dirender
visualnya oleh modul ini (frame_beat.ambil_bergerak -> efek_beat),
lalu assembly menempel subtitle plakat + audio seperti biasa.

Kontrak untuk pemilik integrasi (render_malam.py):
  segmen visual saja, 1920x1080 24fps (fps ep2+ terkunci 24
  [LOCKED Skipper 2026-12-28 07:03 vonis 1]; segmen bersih
  subtitle, burn-in di 07-assembly vonis 3), TANPA audio/subtitle:
    python3 tools/efek_assembly.py --efek-json <efek-unit.json> \
        --kode B21-02 --durasi <detik VO+pad unit> \
        --assets <root aset ep2> --out <segmen-visual.mp4>
  Di render_malam.segmen(): bila kode unit ada di efek-unit.json,
  pakai segmen visual ini sebagai input [0:v] menggantikan zoompan
  gambar diam; plakat subtitle + audio + hash tidak berubah, kecuali
  sidik hash wajib memuat isi beat efek unit itu.
  Beat tanpa data efek: jalur assembly lama apa adanya (zoompan
  panel/still) — tidak ada efek karangan.

Format efek-unit.json: {"B21-02": {beat frame_beat utuh: id, kata,
visual, aset, gerak_latar/alasan_latar_diam, efek:[...]}, ...}
Validasi semua beat jalan sebelum frame pertama (preflight_beats);
galat = exit 2, tidak ada segmen parsial yang diklaim selesai.

Frame diam sebelum kata pemicu / sesudah efek selesai diambil dari
cache frame_beat (tidak digambar ulang); hanya frame bergerak yang
dihitung per frame. --cek-cakupan menghitung unit berefek vs total
dari peta-unit.json assembly.
"""
import argparse
import json
import os
import pathlib
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
EB = os.path.dirname(HERE)
sys.path.insert(0, EB)

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / '03-raw-asset' / 'environment' / 'creator' / 'scripts'))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / '05-video-creator' / 'motion' / 'creator' / 'scripts'))
from ffmpeg_pipa import tulis_ke_ffmpeg  # noqa: E402
from model_30s import FPS_KANONIK as FPS  # vonis 1; terpusat model_30s


def muat_efek(path):
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    if not isinstance(data, dict) or not data:
        raise SystemExit('GAGAL: efek-json wajib dict {kode: beat} '
                         'tidak kosong: %s' % path)
    return data


def cek_cakupan(peta_unit_path, efek):
    with open(peta_unit_path, encoding='utf-8') as f:
        units = json.load(f)['unit']
    kode = [u['kode'] for u in units]
    berefek = [k for k in kode if k in efek]
    asing = [k for k in efek if k not in set(kode)]
    return {'total_unit': len(kode), 'berefek': len(berefek),
            'tanpa_data_efek': len(kode) - len(berefek),
            'kode_berefek': berefek, 'kode_asing': asing}


def _furniture_beat(frame, beat, config, assets_root):
    """Furniture ep2 terkunci untuk beat peta di jalur assembly.

    Panel assembly sudah membawa furniture terbakar; segmen efek
    menggantikan panel itu, jadi border/judul/inset/legend wajib
    digambar ulang di sini (P0-2), bukan hilang. Data: beat
    ['furniture'] = {level, shot:{judul_atas, legend_ep2},
    parent_berkas?}; config blok wajib untuk gaya terkunci.
    Still/data-sheet tidak lewat sini (still bersih, inset hanya
    data sheet)."""
    furn = beat.get('furniture') or {}
    if not furn:
        return frame
    if config is None:
        raise SystemExit('GAGAL: beat %s minta furniture tapi '
                         '--config blok tidak diberi' % beat.get('id'))
    from PIL import Image
    from mapstyle.ep2_frame import compose_ep2
    parent = None
    if furn.get('parent_berkas'):
        p = os.path.join(assets_root, furn['parent_berkas'])
        if not os.path.exists(p):
            raise SystemExit('GAGAL: parent inset tidak ada: %s' % p)
        parent = Image.open(p).convert('RGB')
    out, _rects = compose_ep2(
        frame, furn.get('level', 'region'), furn.get('shot') or {},
        config, parent_img=parent, assets_root=assets_root,
        box_frac=tuple(furn['box_frac']) if furn.get('box_frac')
        else None, t_blok=10.0)
    return out


def _overlay_furniture(beat, config, assets_root):
    """Furniture statis beat sebagai (hitam, alpha) sekali hitung.

    compose_ep2 terukur 21-31 dtk/frame (Lane D 2026-12-25, mesin
    berbagi lane lain) — menggambar ulang border/inset/legend tiap
    frame bergerak tidak layak. Furniture beat ini statis (judul
    t_blok tetap, inset/legend/border tetap), jadi turunkan overlay
    persis dari dua compose: hitam=compose(frame hitam),
    putih=compose(frame putih), alpha=(putih-hitam)/255, lalu
    frame_final = hitam + alpha*frame_efek. Identik compose langsung
    selama compose linear terhadap frame (blend/paste alpha);
    diverifikasi uji beda piksel di laporan Lane D.
    """
    import numpy as np
    from PIL import Image
    hitam = _furniture_beat(Image.new('RGB', (1920, 1080), (0, 0, 0)),
                            beat, config, assets_root)
    putih = _furniture_beat(
        Image.new('RGB', (1920, 1080), (255, 255, 255)),
        beat, config, assets_root)
    h = np.asarray(hitam).astype(np.float32)
    alpha = np.clip((np.asarray(putih).astype(np.float32) - h) / 255.0,
                    0.0, 1.0)
    return h, alpha


def _terapkan_overlay(frame, overlay):
    import numpy as np
    from PIL import Image
    h, alpha = overlay
    arr = h + alpha * np.asarray(frame.convert('RGB')).astype(np.float32)
    return Image.fromarray(np.clip(arr, 0, 255).astype('uint8'))


def render_segmen_visual(beat, durasi_dtk, assets_root, out_path,
                         config=None):
    """Render visual beat berefek jadi mp4 diam-audio 24fps.

    Mengembalikan dict pengukuran: frame total/bergerak/cache-hit,
    detik render, ms per frame bergerak. Frame hitam tidak pernah
    ditulis diam-diam: frame hasil ambil_bergerak selalu gambar
    visual beat (galat aset = exception, bukan placeholder).
    """
    import frame_beat as fb
    from mapstyle.efek_beat import preflight_beats
    galat = preflight_beats([beat])
    if galat:
        raise SystemExit('PREFLIGHT BEAT GAGAL: ' + '; '.join(galat))
    konteks = {'assets_root': assets_root, 'config': config,
               # chip di bawah tahun pojok furniture (anti tumpang)
               'chip_dy': 88 if beat.get('furniture') else 0}
    t_overlay = 0.0
    overlay = None
    if beat.get('furniture'):
        _to = time.perf_counter()
        overlay = _overlay_furniture(beat, config, assets_root)
        t_overlay = time.perf_counter() - _to
    n = max(1, int(round(durasi_dtk * FPS)))
    bergerak = hit = 0
    t_bergerak = 0.0
    t0 = time.perf_counter()
    cache_furn = {}
    with tulis_ke_ffmpeg(
            ['-y', '-f', 'rawvideo',
             '-pix_fmt', 'rgb24', '-s', '1920x1080', '-r', str(FPS),
             '-i', '-', '-an', '-c:v', 'libx264', '-pix_fmt',
             'yuv420p', '-crf', '18', '-preset', 'veryfast',
             out_path + '.part.mp4'],
            'segmen visual %s' % beat.get('id')) as tulis:
        for i in range(n):
            t = i / FPS
            ta = time.perf_counter()
            frame, sidik, cache_hit = fb.ambil_bergerak(
                beat, konteks, t, durasi_dtk)
            if frame.size != (1920, 1080):
                frame = frame.resize((1920, 1080))
            if beat.get('furniture'):
                if sidik in cache_furn:
                    frame = cache_furn[sidik]
                    cache_hit = True
                else:
                    frame = _terapkan_overlay(frame, overlay)
                    if len(cache_furn) < 4:
                        cache_furn[sidik] = frame
            if cache_hit:
                hit += 1
            else:
                bergerak += 1
                t_bergerak += time.perf_counter() - ta
            tulis(frame.convert('RGB').tobytes())
    os.replace(out_path + '.part.mp4', out_path)
    return {'kode': beat.get('id'), 'durasi_dtk': durasi_dtk,
            'frame_total': n, 'frame_bergerak': bergerak,
            'frame_cache_hit': hit,
            'render_dtk': round(time.perf_counter() - t0, 2),
            'overlay_furniture_dtk': round(t_overlay, 2),
            'ms_per_frame_bergerak': (round(1000 * t_bergerak / bergerak)
                                      if bergerak else 0),
            'out': out_path}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--efek-json', required=True)
    ap.add_argument('--kode')
    ap.add_argument('--durasi', type=float)
    ap.add_argument('--assets')
    ap.add_argument('--out')
    ap.add_argument('--config', help='config blok JSON (furniture)')
    ap.add_argument('--cek-cakupan',
                    help='path peta-unit.json assembly')
    a = ap.parse_args()
    efek = muat_efek(a.efek_json)
    if a.cek_cakupan:
        print(json.dumps(cek_cakupan(a.cek_cakupan, efek),
                         ensure_ascii=False, indent=1))
        return 0
    if not (a.kode and a.durasi and a.assets and a.out):
        ap.error('--kode/--durasi/--assets/--out wajib untuk render')
    if a.kode not in efek:
        raise SystemExit('GAGAL: kode %s tidak ada di efek-json '
                         '(beat tanpa data efek = jalur assembly lama)'
                         % a.kode)
    config = (json.load(open(a.config, encoding='utf-8'))
              if a.config else None)
    try:
        hasil = render_segmen_visual(efek[a.kode], a.durasi,
                                     a.assets, a.out, config=config)
    except ValueError as e:
        raise SystemExit('GAGAL %s' % e)
    print(json.dumps(hasil, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
