"""Beat sebagai data: rentang detik PERKIRAAN + visual aktif per beat.

Semua angka detik di sini PERKIRAAN (jumlah kata / laju kata), BUKAN
timing final: waktu per kata dari ASR belum ada.

Kata VO tidak disimpan di data. Baris hanya membawa vo_ref, vo_sha
(sha256 teks baris), n_kata, dan beat membawa rentang kata [mulai,
selesai] (inklusif, mulai dari 0, per baris).

validasi() hanya memeriksa STRUKTUR (celah kata, rujukan, hash lewat
verifikasi_vo) + larangan terkunci: api dihapus semua termasuk
Baghdad [LOCKED Skipper 2026-12-27] (tidak ada wajib api/JUMLAH_API;
beat yang mendeklarasikan api_nyala/api_redup_semua ditolak),
region/tactical BUKAN kategori frame (zoom kontinu frame_km
[LOCKED 2026-12-25]), crossfade/dissolve antar skala dilarang.
laporan() adalah ALAT BACA, BUKAN KUOTA.

CLI:
  python3 beat.py prolog.json [--json]
"""
import argparse
import hashlib
import json
import re
import sys

KATA_PER_DETIK = 2.24   # laju taksiran balasan Opus 2026-12-24 §4
VISUAL = ('world', 'still', 'data-sheet', 'peta', 'war', 'micro')
VISUAL_PETA = ('world', 'peta', 'war', 'micro')  # wajib frame_km
# Jenis efek animasi code peta; cermin efek_beat.JENIS (tes menjaga
# keduanya sama). api-berdenyut dihapus [LOCKED Skipper 2026-12-27].
# Beat menyebut efek + kata_pemicu + durasi_detik;
# dispatcher mapstyle/efek_beat yang menggambarnya.
EFEK = ('belah-wilayah', 'gabung-wilayah', 'wash-menyebar',
        'arsir-tumbuh', 'dim-wilayah', 'border-chase', 'border-morph',
        'rute-draw-on', 'panah-lengkung', 'jejak-memudar',
        'pin-spring', 'label-stagger', 'leader-line',
        'kamera-drift', 'momentum-handoff', 'data-sheet')
TRANSISI = ('awal', 'tanpa', 'cut', 'cut-ke-gerak', 'geser', 'zoom-0,8',
            'zoom-kontinu', 'push-through')
TRANSISI_TERLARANG = ('crossfade', 'dissolve', 'fade')  # antar skala
STATUS_ASET = ('terkunci', 'uji', 'kandidat', 'belum-ada', 'kosong')
KUNCI_TERLARANG = ('teks', 'vo_teks', 'vo_teks_terkunci', 'kata_vo',
                   'naskah')


def muat(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def sha_teks(teks):
    return hashlib.sha256(teks.encode('utf-8')).hexdigest()


def semua_beat(data):
    """[(baris, beat)] menurut urutan tayang."""
    return [(b, t) for b in data.get('baris', [])
            for t in b.get('beats', [])]



def rentang(data, kata_per_detik=None):
    """Rentang detik PERKIRAAN + visual aktif per beat."""
    kps = kata_per_detik if kata_per_detik is not None else data.get(
        'kata_per_detik', KATA_PER_DETIK)
    if not isinstance(kps, (int, float)) or kps <= 0:
        raise ValueError('kata_per_detik harus angka > 0')
    kata, hasil = 0, []
    for b, t in semua_beat(data):
        a, z = t['kata']
        n = z - a + 1
        if n <= 0:
            raise ValueError('rentang tidak valid di beat %s' % t['id'])
        hasil.append({
            'id': t['id'], 'baris': b['kode'],
            'mulai_dtk': round(kata / kps, 2),
            'selesai_dtk': round((kata + n) / kps, 2),
            'durasi_dtk': round(n / kps, 2),
            'perkiraan': True,
            'visual': t['visual']['jenis'],
            'inset': bool(t.get('inset')),
        })
        kata += n
    return hasil


def _cek_baris(data, err):
    total, ids = 0, []
    for i, b in enumerate(data.get('baris', []), 1):
        kode = b.get('kode')
        if kode != 'P%02d' % i:
            err.append('baris ke-%d berkode %s, harusnya P%02d' % (i, kode, i))
        if b.get('vo_ref') != kode:
            err.append('%s: vo_ref tidak sama dengan kode' % kode)
        if not re.fullmatch(r'[0-9a-f]{64}', str(b.get('vo_sha', ''))):
            err.append('%s: vo_sha bukan sha256' % kode)
        n = b.get('n_kata')
        if not isinstance(n, int) or n <= 0:
            err.append('%s: n_kata tidak valid' % kode)
            continue
        total += n
        harap = 0
        for t in b.get('beats', []):
            ids.append(t.get('id'))
            r = t.get('kata')
            if (not isinstance(r, list) or len(r) != 2
                    or not all(isinstance(x, int) for x in r)
                    or r[1] < r[0]):
                err.append('%s: rentang kata tidak valid' % t.get('id'))
                continue
            if r[0] > harap:
                err.append('%s: celah kata %d-%d' % (kode, harap, r[0] - 1))
            elif r[0] < harap:
                err.append('%s: tumpang tindih di kata %d' % (kode, r[0]))
            harap = r[1] + 1
        if harap < n:
            err.append('%s: celah kata %d-%d' % (kode, harap, n - 1))
        elif harap > n:
            err.append('%s: rentang melewati n_kata' % kode)
    if total != data.get('total_n_kata'):
        err.append('total_n_kata %s != jumlah baris %d'
                   % (data.get('total_n_kata'), total))
    if len(ids) != len(set(ids)):
        err.append('id beat ganda')
    return ids


def _cek_beat(data, ids, err):
    kosong = set()
    for _, t in semua_beat(data):
        bid = t.get('id')
        jenis_visual = (t.get('visual') or {}).get('jenis')
        if jenis_visual in ('region', 'tactical'):
            err.append('%s: visual %s superseded: region/tactical bukan '
                       'kategori frame, pakai zoom kontinu frame_km '
                       '[LOCKED Skipper 2026-12-25]' % (bid, jenis_visual))
        elif jenis_visual not in VISUAL:
            err.append('%s: visual tidak dikenal' % bid)
        if jenis_visual in VISUAL_PETA:
            fk = (t.get('visual') or {}).get('frame_km', t.get('frame_km'))
            if not isinstance(fk, (int, float)) or isinstance(fk, bool) \
                    or fk <= 0:
                err.append('%s: visual peta wajib frame_km angka > 0 '
                           '(zoom kontinu, bukan kategori level)' % bid)
            elif jenis_visual == 'war' and fk > 350:
                err.append('%s: war frame_km %s > 350 terkunci' % (bid, fk))
            elif jenis_visual == 'micro' and fk > 20:
                err.append('%s: micro frame_km %s > 20 terkunci' % (bid, fk))
        if t.get('api_nyala') or t.get('api_redup_semua') or \
                (isinstance(t.get('api'), dict) and t['api'].get('nyala')):
            err.append('%s: api ditolak: api dihapus semua termasuk '
                       'Baghdad [LOCKED Skipper 2026-12-27]' % bid)
        tr = t.get('transisi_masuk') or {}
        if tr.get('jenis') in TRANSISI_TERLARANG:
            err.append('%s: transisi %s antar skala dilarang: zoom '
                       'kontinu/cut bersih, bukan crossfade/dissolve'
                       % (bid, tr.get('jenis')))
        elif tr.get('jenis') not in TRANSISI:
            err.append('%s: jenis transisi tidak dikenal' % bid)
        if not str(tr.get('alasan', '')).strip():
            err.append('%s: alasan transisi kosong' % bid)
        if tr.get('jenis') == 'cut-ke-gerak' and not t.get('gerak'):
            err.append('%s: cut-ke-gerak tanpa deklarasi gerak' % bid)
        aset = t.get('aset')
        if aset and aset.get('status') not in STATUS_ASET:
            err.append('%s: status aset tidak dikenal' % bid)
        for e in t.get('efek') or []:
            if e.get('jenis') not in EFEK:
                err.append('%s: jenis efek tidak dikenal %r'
                           % (bid, e.get('jenis')))
                continue
            pemicu = e.get('kata_pemicu')
            kata = t.get('kata') or [0, -1]
            if not isinstance(pemicu, int) or isinstance(pemicu, bool):
                err.append('%s: efek %s kata_pemicu wajib indeks kata int'
                           % (bid, e['jenis']))
            elif not kata[0] <= pemicu <= kata[1]:
                err.append('%s: efek %s kata_pemicu %d di luar rentang '
                           'kata beat %s' % (bid, e['jenis'], pemicu, kata))
            durasi = e.get('durasi_detik')
            if not isinstance(durasi, (int, float)) or durasi <= 0:
                err.append('%s: efek %s durasi_detik wajib angka > 0'
                           % (bid, e['jenis']))
        x3 = t.get('wadah')
        if x3:
            if x3.get('fase') == 'kosong':
                kosong.add(x3.get('id'))
            elif x3.get('fase') == 'terisi':
                if x3.get('id') not in kosong:
                    err.append('%s: wadah terisi tanpa fase kosong' % bid)
                kosong.discard(x3.get('id'))
    if kosong:
        err.append('wadah tidak pernah terisi: %s' % ', '.join(sorted(kosong)))
    urut = {bid: n for n, bid in enumerate(ids)}
    for q in data.get('pertanyaan', []):
        buka, jawab = q.get('dibuka_di'), q.get('dijawab_di')
        if buka not in urut:
            err.append('%s: dibuka_di tidak dikenal' % q.get('id'))
        elif jawab is not None and (jawab not in urut
                                    or urut[jawab] <= urut[buka]):
            err.append('%s: dijawab_di harus beat sesudah pembuka'
                       % q.get('id'))



def _cari_kunci(obj, err):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in KUNCI_TERLARANG:
                err.append('kunci berkata VO dilarang: %s' % k)
            _cari_kunci(v, err)
    elif isinstance(obj, list):
        for v in obj:
            _cari_kunci(v, err)


def validasi(data, api=None):
    """Daftar kesalahan struktural; kosong = sah. Bukan kuota."""
    err = []
    ids = _cek_baris(data, err)
    _cek_beat(data, ids, err)
    _cari_kunci(data, err)
    if api is not None and (api.get('api') or api.get('api_nyala')):
        err.append('daftar api ditolak: api dihapus semua termasuk '
                   'Baghdad [LOCKED Skipper 2026-12-27]; tidak ada '
                   'wajib api')
    return err


def verifikasi_vo(data, teks_per_kode):
    """Cocokkan vo_sha dan n_kata dengan teks sumber (dari luar repo)."""
    err = []
    for b in data.get('baris', []):
        teks = teks_per_kode.get(b.get('vo_ref'))
        if teks is None:
            err.append('%s: vo_ref tidak ada di sumber' % b.get('kode'))
            continue
        if sha_teks(teks) != b.get('vo_sha'):
            err.append('%s: vo_sha tidak cocok' % b.get('kode'))
        if len(teks.split()) != b.get('n_kata'):
            err.append('%s: n_kata tidak cocok' % b.get('kode'))
    lebih = set(teks_per_kode) - {b.get('vo_ref') for b in data.get('baris', [])}
    if lebih:
        err.append('baris sumber belum ada di data: %s'
                   % ', '.join(sorted(lebih)))
    return err


def laporan(data, kata_per_detik=None):
    """Detik per beat, rentetan, kemunculan. Alat baca, bukan kuota."""
    baris = rentang(data, kata_per_detik)
    rentetan = []
    for r in baris:
        if rentetan and rentetan[-1]['visual'] == r['visual']:
            run = rentetan[-1]
            run['beat'].append(r['id'])
            run['selesai_dtk'] = r['selesai_dtk']
        else:
            rentetan.append({'visual': r['visual'], 'beat': [r['id']],
                             'mulai_dtk': r['mulai_dtk'],
                             'selesai_dtk': r['selesai_dtk']})
    for run in rentetan:
        run['durasi_dtk'] = round(run['selesai_dtk'] - run['mulai_dtk'], 2)
    visual = {}
    for r in baris:
        v = visual.setdefault(r['visual'], {'beat': 0, 'rentetan': 0})
        v['beat'] += 1
    for run in rentetan:
        visual[run['visual']]['rentetan'] += 1
    return {
        'catatan': 'PERKIRAAN, bukan timing final; alat baca, bukan kuota',
        'total_dtk': baris[-1]['selesai_dtk'] if baris else 0,
        'beat': baris,
        'rentetan': rentetan,
        'kemunculan': {'visual': visual,
                       'inset': sum(r['inset'] for r in baris)},
    }


def teks_laporan(lap):
    out = ['LAPORAN BEAT (%s)' % lap['catatan'],
           'total ~%.1f dtk' % lap['total_dtk'], '', 'DETIK PER BEAT']
    out += ['  %-5s %6.1f - %6.1f  (~%4.1f)  %s%s'
            % (r['id'], r['mulai_dtk'], r['selesai_dtk'], r['durasi_dtk'],
               r['visual'], ' + inset' if r['inset'] else '')
            for r in lap['beat']]
    out += ['', 'RENTETAN (visual sejenis berurutan)']
    out += ['  %-10s ~%5.1f dtk  %s'
            % (r['visual'], r['durasi_dtk'], ' '.join(r['beat']))
            for r in lap['rentetan']]
    k = lap['kemunculan']
    out += ['', 'KEMUNCULAN']
    out += ['  %-10s %d beat, %d rentetan' % (n, v['beat'], v['rentetan'])
            for n, v in k['visual'].items()]
    out += ['  inset      %d beat' % k['inset']]
    return '\n'.join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description='Laporan beat (alat baca).')
    p.add_argument('data')
    p.add_argument('--api', help='warisan: daftar api tidak kosong ditolak')
    p.add_argument('--json', action='store_true')
    a = p.parse_args(argv)
    data = muat(a.data)
    err = validasi(data, muat(a.api) if a.api else None)
    if err:
        print('\n'.join('ERROR ' + e for e in err), file=sys.stderr)
        return 1
    lap = laporan(data)
    print(json.dumps(lap, ensure_ascii=False, indent=1) if a.json
          else teks_laporan(lap))
    return 0


if __name__ == '__main__':
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
