#!/usr/bin/env python3
"""Perintah python3 di MULAI-DI-SINI.md dan README.md cocok dengan
argparse script-nya (review Opus T1): opsi dikenal, opsi wajib ada,
tanpa argumen posisi yang tidak didefinisikan."""
import pathlib
import re
import shlex

AKAR = pathlib.Path(__file__).resolve().parents[2]


def perintah(teks):
    teks = re.sub(r"\\\n\s*", " ", teks)
    for m in re.finditer(r"python3 (\S+\.py)([^`\n]*)", teks):
        yield m.group(1), shlex.split(re.sub(r"<([^>]*)>", r"X", m.group(2)),
                                      comments=True)


def parser_script(sumber):
    """[(opsi, wajib, posisi)] per ArgumentParser di script."""
    out = []
    for bagian in sumber.split("ArgumentParser(")[1:]:
        opsi, wajib, posisi = {"--help"}, set(), 0
        for panggilan in bagian.split("add_argument(")[1:]:
            panggilan = panggilan.split(".parse_args(")[0]
            nama = re.findall(r"""^\s*["'](--[\w-]+)["']""", panggilan)
            if not nama:
                posisi += bool(re.match(r"""\s*["']\w""", panggilan))
                continue
            opsi.add(nama[0])
            if "required=True" in panggilan:
                wajib.add(nama[0])
        out.append((opsi, wajib, posisi))
    return out


def periksa(script, argv):
    sumber = (AKAR / script).read_text(encoding="utf-8")
    daftar = parser_script(sumber)
    pakai = [a.split("=")[0] for a in argv if a.startswith("--")]
    if not daftar:  # tanpa argparse (checklist): opsi harus disebut
        return [a for a in pakai if a not in sumber]
    cocok = [p for p in daftar if set(pakai) <= p[0]]
    if not cocok:
        return ["opsi tidak dikenal: %s" % pakai]
    opsi, wajib, posisi = cocok[0]
    galat = []
    if "--help" not in pakai and wajib - set(pakai):
        galat.append("opsi wajib hilang: %s" % sorted(wajib - set(pakai)))
    bebas = [a for i, a in enumerate(argv) if not a.startswith("--")
             and not (i and argv[i - 1].startswith("--"))]
    if len(bebas) > posisi:
        galat.append("argumen posisi tidak dikenal: %s" % bebas)
    return galat


def main():
    n = 0
    for dok in ("MULAI-DI-SINI.md", "README.md"):
        for script, argv in perintah((AKAR / dok).read_text("utf-8")):
            assert periksa(script, argv) == [], (dok, script, argv,
                                                 periksa(script, argv))
            n += 1
    assert n >= 8, n
    # negatif: perintah gate lama (argumen posisi)
    assert periksa("skill/04-shot-plan/story-and-shots/review-qc/"
                   "scripts/shotplan_check.py", ["X"])
    print("PASS test_perintah_dokumen (%d perintah)" % n)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
