#!/usr/bin/env python3
"""Siapkan berkas audio katalog, diverifikasi sha256.

    python -X utf8 unduh_audio.py --keluar FOLDER [--titipan REPO-TITIPAN]

Berkas audio tidak disimpan di repo. Urutan sumber: berkas yang sudah
ada dan sha-nya cocok; salinan di atlas-titipan (origin/main); unduhan
`file_url` bila formatnya sama (musik). Efek suara wav adalah hasil
konversi yang perintahnya tidak tercatat, jadi hanya bisa dari titipan.
Keluar 1 bila ada berkas yang tidak didapat.
"""
import argparse
import hashlib
import json
import pathlib
import subprocess
import sys
import urllib.parse
import urllib.request

KATALOG = pathlib.Path(__file__).resolve().parents[1] / "assets" / "asset-catalog.json"
RAK_TITIPAN = "dari-muse/bgm-sfx/"


def unduh(url):
    req = urllib.request.Request(url, headers={"User-Agent": "atlas-unduh-audio"})
    return urllib.request.urlopen(req, timeout=60).read()


def dari_titipan(titipan, nama):
    r = subprocess.run(["git", "-C", str(titipan), "show",
                        "origin/main:" + RAK_TITIPAN + nama], capture_output=True)
    return r.stdout if r.returncode == 0 else None


def siapkan(aset, keluar, titipan=None, ambil_url=unduh):
    """-> (status, pesan). status: ada / titipan / unduh / gagal."""
    nama = aset["local_file"]
    tujuan = pathlib.Path(keluar) / nama
    cocok = lambda d: d is not None and hashlib.sha256(d).hexdigest() == aset["sha256"]
    if tujuan.is_file() and cocok(tujuan.read_bytes()):
        return "ada", nama
    sumber, data, sebab = None, None, ("tidak ada di titipan" if titipan
                            else "hanya ada di titipan: beri --titipan")
    if titipan:
        data = dari_titipan(titipan, nama)
        sumber = "titipan"
    url = aset.get("file_url") or ""
    if not cocok(data) and url and \
            pathlib.PurePosixPath(urllib.parse.urlparse(url).path).suffix == tujuan.suffix:
        try:
            data, sumber = ambil_url(url), "unduh"
        except OSError as e:
            sebab = "unduhan gagal: %s" % e
    if not cocok(data):
        if data is not None:
            sebab = "sha256 tidak cocok"
        return "gagal", "%s: %s" % (nama, sebab)
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    tujuan.with_name(tujuan.name + ".part").write_bytes(data)
    tujuan.with_name(tujuan.name + ".part").replace(tujuan)
    return sumber, nama


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--keluar", required=True)
    ap.add_argument("--titipan")
    a = ap.parse_args(argv)
    hasil = [siapkan(x, a.keluar, a.titipan)
             for x in json.loads(KATALOG.read_text(encoding="utf-8"))["assets"]]
    for status, pesan in hasil:
        print("%-8s %s" % (status.upper(), pesan))
    gagal = sum(s == "gagal" for s, _ in hasil)
    print("%d berkas, %d gagal" % (len(hasil), gagal))
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
