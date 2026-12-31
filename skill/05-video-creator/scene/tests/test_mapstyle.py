#!/usr/bin/env python3
"""Setiap `mapstyle.X` yang diimpor kode hidup harus bisa dimuat di clone
bersih, dan kamera_world tidak boleh crash karena api_world warisan."""
import ast
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[3]
SCENE = SKILL / '05-video-creator/scene/creator/scripts'
MOTION = SKILL / '05-video-creator/motion/creator/scripts'
# Renderer lama yang menunggu dihapus (audit 2026-12-31, kelompok G).
MATI = {'render_peta_dunia_1258.py', 'efek_assembly.py', 'inset_anchor.py'}


def dipakai():
    nama = set()
    for f in SKILL.glob('*/*/creator/scripts/*.py'):
        if f.name in MATI:
            continue
        for n in ast.walk(ast.parse(f.read_text(encoding='utf-8'))):
            if isinstance(n, ast.ImportFrom) and n.module:
                bagian = n.module.split('.')
                if bagian[0] == 'mapstyle':
                    nama.update(bagian[1:2] or [a.name for a in n.names])
    return sorted(nama)


def jalan(kode, folder):
    p = subprocess.run([sys.executable, '-X', 'utf8', '-B', '-c',
                        'import sys; sys.path.insert(0, %r); %s' % (str(folder), kode)],
                       capture_output=True, text=True, encoding='utf-8', errors='replace')
    return p.returncode, (p.stderr.strip().splitlines() or [''])[-1]


def main():
    gagal = 0
    nama = dipakai()
    for m in nama:
        rc, pesan = jalan('import mapstyle.%s' % m, SCENE)
        if rc:
            gagal += 1
            print('[FAIL] mapstyle.%s: %s' % (m, pesan))
    for m, folder in (('kamera_world', MOTION), ('efek_beat', SKILL / '05-video-creator/effects/creator/scripts'),
                      ('frame_beat', SCENE), ('rigging', MOTION)):
        rc, pesan = jalan('import %s' % m, folder)
        if rc:
            gagal += 1
            print('[FAIL] import %s: %s' % (m, pesan))
    # ganti nama 2026-12-26: micro_dot -> troop, symbols -> banner_troop
    rc, pesan = jalan("import movement as M, banner_troop; "
                      "M.Blok(dict(cx=300, cy=300, bw=46, bh=112, seed=1, skala_logo=1.0, "
                      "warna=(196, 64, 38), unit='kuda', leader=True), (600, 600)).keping(); "
                      "banner_troop.banner_size", MOTION)
    if rc:
        gagal += 1
        print('[FAIL] gambar blok pasukan: %s' % pesan)
    print('%d modul mapstyle diperiksa, FAILURES %d' % (len(nama), gagal))
    return 1 if gagal or not nama else 0


if __name__ == '__main__':
    raise SystemExit(main())
