#!/usr/bin/env python3
"""Kirim blok yang SUDAH dikunci Skipper ke skill/09-block-result/blok-final/.

Menyalin video dan mencatat tanggal, kata vonis, dan sha256 di KUNCI.md.
Tanpa vonis ditolak; berkas yang sudah ada tidak ditimpa. Skrip ini tidak
menjalankan git: video dikomit atau tidak diputuskan terpisah.

  python3 kunci_blok.py <video.mp4> --blok 6 --vonis "kunci" \\
      --tanggal 2027-01-01 --versi 1.0.0
"""
import argparse
import datetime
import hashlib
import pathlib
import re
import shutil
import sys

RAK = pathlib.Path(__file__).resolve().parents[4] / "09-block-result" / "blok-final"


def kunci(video, blok, vonis, tanggal, versi, episode="baghdad", rak=RAK):
    video, rak = pathlib.Path(video), pathlib.Path(rak)
    if not video.is_file():
        raise ValueError("video tidak ada: %s" % video)
    if not vonis.strip():
        raise ValueError("--vonis wajib berisi kata vonis Skipper")
    if "uji" in video.name.lower() or not video.stem.endswith("_BLOK"):
        raise ValueError("bukan FINAL blok: nama harus berakhiran _BLOK "
                         "tanpa 'uji' (manifest kind FINAL + cakupan "
                         "'blok', lihat 09-block-result/blok-final/README.md)")
    if not re.fullmatch(r"\d+\.\d+\.\d+", versi):
        raise ValueError("--versi harus major.minor.patch")
    tgl = datetime.date.fromisoformat(tanggal)
    nama = "%s-%s-block-result-blok%02d-v%s%s" % (
        tgl.strftime("%Y%m%d"), episode, blok, versi, video.suffix.lower())
    tujuan = rak / nama
    if tujuan.exists():
        raise ValueError("sudah ada, naikkan --versi: %s" % nama)
    rak.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(video, tujuan)
    sidik = hashlib.sha256(tujuan.read_bytes()).hexdigest()
    catatan = rak / "KUNCI.md"
    lama = catatan.read_text(encoding="utf-8") if catatan.exists() else (
        "# Blok terkunci\n\n| Berkas | Tanggal | Vonis | sha256 |\n|---|---|---|---|\n")
    catatan.write_text(lama + "| %s | %s | %s | %s |\n" % (
        nama, tanggal, vonis.strip().replace("|", "/"), sidik),
        encoding="utf-8")
    return tujuan


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video")
    ap.add_argument("--blok", type=int, required=True)
    ap.add_argument("--vonis", required=True)
    ap.add_argument("--tanggal", required=True, help="YYYY-MM-DD vonis")
    ap.add_argument("--versi", default="1.0.0")
    ap.add_argument("--episode", default="baghdad", help="slug episode")
    a = ap.parse_args(argv)
    try:
        tujuan = kunci(a.video, a.blok, a.vonis, a.tanggal, a.versi, a.episode)
    except (ValueError, OSError) as e:
        print("FAIL kunci_blok: %s" % e, file=sys.stderr)
        return 1
    print("kunci_blok: %s (belum dikomit)" % tujuan)
    return 0


if __name__ == "__main__":
    sys.exit(main())
