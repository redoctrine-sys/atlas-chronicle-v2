#!/usr/bin/env python3
"""Lapor pihak yang belum ada di salah satu dari tiga registry PARTIES.

  python -X utf8 cek_pihak.py [pihak ...]

Tanpa argumen: laporan semua pihak (keluar 0). Dengan nama pihak
(mis. pihak episode baru): keluar 1 bila ada yang belum lengkap.
"""
import sys
from pathlib import Path

RAW = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RAW / "shield" / "creator" / "scripts"))
sys.path.insert(0, str(RAW / "banner-label" / "creator" / "scripts"))
import banner_coa  # noqa: E402
import shield  # noqa: E402
import shield_flag_coa  # noqa: E402

REGISTRY = {"shield_flag_coa.py": shield_flag_coa.PARTIES,
            "shield.py": shield.PARTIES,
            "banner_coa.py": banner_coa.PARTIES}


def kurang(pihak=None):
    """{pihak: [registry yang tidak memuatnya]}, hanya yang tidak lengkap."""
    pihak = pihak or sorted(set().union(*REGISTRY.values()))
    hasil = {p: [n for n, r in REGISTRY.items() if p not in r] for p in pihak}
    return {p: n for p, n in hasil.items() if n}


def main(argv):
    hasil = kurang(argv)
    for p, n in hasil.items():
        print("%s: tidak ada di %s" % (p, ", ".join(n)))
    print("%d pihak belum lengkap" % len(hasil))
    return 1 if argv and hasil else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
