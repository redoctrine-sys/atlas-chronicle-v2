#!/usr/bin/env python3
"""Lompatan waktu mundur dalam satu blok harus diucapkan (script-rules,
'A backward jump requires a spoken backward marker'). Pakai tag [TAHUN]."""
import re,sys,pathlib
BARIS=re.compile(r'^- \*\*([A-Z0-9a-z-]+)\*\* \[TAHUN:([^\]]*)\] — (.*)$')
TANDA=re.compile(r"\b1[12]\d\d\b|\b(?:years?|months?|generations?|decades?|winters?) (?:earlier|before|ago)\b|\bback in\b",re.I)
def periksa(teks):
    blok,lalu,hasil=None,None,[]
    for l in teks.splitlines():
        if l.startswith('### '): blok,lalu=l[4:].split(' —')[0],None; continue
        if l.startswith('## '): blok,lalu=None,None; continue
        m=BARIS.match(l)
        if not m or blok is None or m[1].startswith('JN'): continue
        t=re.search(r'1[12]\d\d',m[2])
        if not t: continue
        th=int(t[0])
        if lalu and th<lalu[1] and not TANDA.search(m[3]):
            hasil.append((blok,m[1],lalu[1],th,m[3]))
        lalu=(m[1],th)
    return hasil
if __name__=='__main__':
    h=periksa(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
    for b,k,a,c,t in h: print(f'{b} {k}: {a} -> {c} | {t[:150]}')
    print('MUNDUR TANPA PENANDA:',len(h))
