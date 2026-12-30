#!/usr/bin/env python3
"""Tabel "Angka tampilan" di MULAI-DI-SINI.md sama dengan konstanta
yang dibaca renderer. Angka di dokumen yang tidak dipakai mesin, atau
sebaliknya, membuat agent lain menghasilkan video yang berbeda."""
import importlib
import json
import pathlib
import re
import sys

AKAR = pathlib.Path(__file__).resolve().parents[2]
for d in (AKAR / "skill").glob("*/*/creator/scripts"):
    sys.path.append(str(d))
sys.path.append(str(AKAR / "skill/03-raw-asset/environment/creator/scripts"))


def baris(teks):
    bagian = teks.split("## Angka tampilan", 1)[1].split("\n## ", 1)[0]
    for b in bagian.splitlines():
        sel = [x.strip() for x in b.strip().strip("|").split(" | ")]
        if b.startswith("|") and len(sel) == 4 and "`" in sel[2]:
            yield sel[0], sel[1], sel[2].strip("`"), sel[3]


def main():
    galat, n = [], 0
    for arti, nilai, ekspresi, status in baris(
            (AKAR / "MULAI-DI-SINI.md").read_text("utf-8")):
        n += 1
        modul = set(re.findall(r"\b([a-z_0-9]+)\.[A-Z]", ekspresi))
        isi = eval(ekspresi, {m: importlib.import_module(m)  # noqa: S307
                              for m in modul})
        if json.loads(nilai) != json.loads(json.dumps(isi)):
            galat.append("%s: dokumen %s, kode %s" % (
                arti, nilai, json.dumps(isi)))
        if status not in ("LOCKED", "TEST"):
            galat.append("%s: status %r" % (arti, status))
    assert n >= 20, "tabel Angka tampilan tidak terbaca (%d baris)" % n
    assert not galat, "\n".join(galat)
    print("PASS %d angka tampilan sama dengan kode" % n)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
