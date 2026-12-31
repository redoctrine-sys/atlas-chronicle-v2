#!/usr/bin/env python3
"""Permintaan gambar still disusun dari aturan, bukan diketik bebas.

    susun(daerah, tahun, adegan, tokoh=[...]) -> prompt
    cek(prompt, daerah, tahun) -> [pesan FAIL]

    python3 still_prompt.py cek --daerah Baghdad --tahun 1258 BERKAS.txt

Yang dijaga (still-rules): kalimat wajib ST-04 apa adanya dengan daerah
dan tahun diisi, daftar tanpa-teks ST-19, dan ST-13/ST-15: tokoh bernama
boleh dari belakang, jauh, siluet, ATAU profil samping; prompt yang
memaksa semua orang membelakangi kamera ditolak (2026-12-31: perspektif
still sering aneh karena semua prompt ditulis "from behind").
"""
import argparse
import re
import sys

WAJIB = ('The Delacroix reference governs brushwork, light and palette ONLY. '
         'Do NOT copy its costumes, armour, architecture or composition. Do NOT '
         'add 19th-century Orientalist dress or ornament. Depict {daerah} in '
         '{tahun} exactly as specified below. Do NOT include any object, '
         'vehicle, clothing, material, or technology from after {tahun} — no '
         'electricity, engines, modern glass, plastic, or printed text.')
TANPA_TEKS = ("no text", "no numerals", "no writing", "no signature",
              "no letters", "no inscriptions")
SUDUT = {"profil": "seen in side profile", "belakang": "seen from behind",
         "jauh": "seen far away", "siluet": "seen in silhouette"}
BAWAAN = "profil"
# "semua orang membelakangi": dilarang, apa pun susunan katanya
_PAKSA = re.compile(
    r"\b(all|every(one| person| figure)?|everybody|people|figures)\b"
    r"[^.;]{0,40}\b(from behind|backs? (turned|to the (viewer|camera)))\b"
    r"|named historical people[^.;]{0,40}\bonly from behind\b", re.I)


def susun(daerah, tahun, adegan, tokoh=()):
    """tokoh: [(nama_atau_sebutan, sudut)]; sudut salah satu SUDUT."""
    orang = []
    for nama, sudut in tokoh:
        if sudut not in SUDUT:
            raise ValueError("sudut %r untuk %s; pilih %s (depan dan "
                             "tiga perempat dilarang, ST-13)"
                             % (sudut, nama, "/".join(SUDUT)))
        orang.append("%s %s" % (nama, SUDUT[sudut]))
    bagian = [WAJIB.format(daerah=daerah, tahun=tahun), adegan.strip().rstrip(".") + "."]
    if orang:
        bagian.append("; ".join(orang) + "; never frontal or three-quarter "
                      "face; people who interact face each other.")
    bagian.append(", ".join(TANPA_TEKS) + ".")
    return " ".join(bagian)


def cek(prompt, daerah, tahun):
    """[pesan FAIL]; kosong = lolos."""
    t = " ".join(str(prompt or "").split())
    out = []
    if not (str(daerah).strip() and re.fullmatch(r"1\d{3}|\d{3}", str(tahun))):
        out.append("daerah dan tahun wajib dinyatakan")
    elif WAJIB.format(daerah=daerah, tahun=tahun) not in t:
        out.append("kalimat wajib ST-04 untuk %s %s tidak ada apa adanya"
                   % (daerah, tahun))
    kurang = [x for x in TANPA_TEKS if x not in t.lower()]
    if kurang:
        out.append("daftar tanpa-teks ST-19 kurang: %s" % ", ".join(kurang))
    if _PAKSA.search(t):
        out.append("memaksa semua orang dari belakang; ST-13 mengizinkan "
                   "profil samping, ST-15 melarang kerumunan membelakangi "
                   "tanpa alasan")
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("perintah", choices=("cek",))
    ap.add_argument("berkas")
    ap.add_argument("--daerah", required=True)
    ap.add_argument("--tahun", required=True)
    a = ap.parse_args(argv)
    with open(a.berkas, encoding="utf-8") as f:
        gagal = cek(f.read(), a.daerah, a.tahun)
    for g in gagal:
        print("FAIL still_prompt:", g)
    if not gagal:
        print("PASS still_prompt")
    return 1 if gagal else 0


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
