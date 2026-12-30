#!/usr/bin/env python3
"""Ukur lagu sebelum memilih potongannya: nada dasar, tempo, batas frasa,
dan puncak. Dipakai untuk memilih `dari_s` di peta suara dan untuk
memeriksa apakah dua lagu cocok disilang.

    python3 ukur_lagu.py lagu1.mp3 [lagu2.mp3 ...]

Angka ini taksiran mesin [TEST]; telinga Skipper yang memutuskan.
Exit 0 terukur, 1 berkas tidak terbaca.
"""
import pathlib, sys

import numpy as np

SKILL = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(SKILL / "07-assembly" / "assembly-and-delivery"
                       / "creator" / "scripts"))
import campur_suara as cs  # noqa: E402

NAMA = "C C# D Eb E F F# G Ab A Bb B".split()
MAYOR = [6.35, 2.23, 3.48, 2.33, 4.38, 4.09, 2.52, 5.19, 2.39, 3.66, 2.29,
         2.88]
MINOR = [6.33, 2.68, 3.52, 5.38, 2.60, 3.53, 2.54, 4.75, 3.98, 2.69, 3.34,
         3.17]


def spektrum(x, n, h):
    f = np.lib.stride_tricks.sliding_window_view(x, n)[::h]
    return np.concatenate([np.abs(np.fft.rfft(f[i:i + 400] * np.hanning(n)))
                           for i in range(0, len(f), 400)])


def nada_dasar(x):
    """(nomor 0-11, 'mayor'/'minor', keyakinan 0..1)."""
    n = 16384
    M = (spektrum(x, n, n // 2) ** 2).sum(0)
    f = np.fft.rfftfreq(n, 1 / cs.SR)
    i = (f > 60) & (f < 2000)
    k = np.round(12 * np.log2(f[i] / 261.63)).astype(int) % 12
    c = np.sqrt([M[i][k == j].sum() for j in range(12)])
    hasil = max((float(np.corrcoef(np.roll(p, j), c)[0, 1]), j, t)
                for t, p in (("mayor", MAYOR), ("minor", MINOR))
                for j in range(12))
    return hasil[1], hasil[2], round(hasil[0], 2)


def tempo(x):
    h = 960                                       # 20 ms
    S = np.log(spektrum(x, 2048, h) + 1e-2)
    d = np.maximum(np.diff(S, axis=0), 0).mean(1)
    d -= d.mean()
    N = 2 * len(d)
    a = np.fft.irfft(np.abs(np.fft.rfft(d, N)) ** 2, N)
    lag = np.arange(17, 76)                       # 176..40 bpm
    j = int(lag[a[lag].argmax()])
    return round(3000 / j), round(float(a[j] / a[0]), 2)


def ukur(path):
    x = cs.muat(path)
    p = cs.daya_k(x)
    mono = x.mean(1)
    n, t, y = nada_dasar(mono)
    b, yb = tempo(mono)
    k = np.ones(400) / 400
    return {"berkas": pathlib.Path(path).name,
            "durasi_s": round(len(x) / cs.SR, 1), "nada": n, "tangga": t,
            "nada_dasar": f"{NAMA[n]} {t}", "yakin_nada": y,
            "tempo_bpm": b, "yakin_tempo": yb,
            "lufs": round(cs.lufs_terpadu(p), 1),
            "puncak_s": round(float(np.convolve(p, k, "valid").argmax())
                              / 100 + 2, 1),
            "batas_frasa_s": cs.batas_frasa(p)}


def cocok(a, b):
    """Dua lagu boleh disilang: nada bertetangga di lingkaran kuint
    (setelah minor disamakan ke mayor relatifnya) dan tempo <= 8%."""
    r = [(q["nada"] + (3 if q["tangga"] == "minor" else 0)) % 12
         for q in (a, b)]
    j = (r[0] - r[1]) * 7 % 12
    t = a["tempo_bpm"] / b["tempo_bpm"]
    t = min(abs(t * m - 1) for m in (0.5, 1, 2))
    return min(j, 12 - j) <= 1 and t <= 0.08


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    try:
        semua = [ukur(p) for p in sys.argv[1:]]
    except cs.Tolak as e:
        print("FAIL", e)
        return 1
    for q in semua:
        print(f"{q['berkas']}: {q['durasi_s']} s, {q['nada_dasar']} "
              f"({q['yakin_nada']}), {q['tempo_bpm']} bpm "
              f"({q['yakin_tempo']}), {q['lufs']} LUFS, puncak "
              f"{q['puncak_s']} s\n  batas frasa: "
              + " ".join(map(str, q["batas_frasa_s"])))
    for i, a in enumerate(semua):
        for b in semua[i + 1:]:
            print(f"silang {a['berkas']} + {b['berkas']}: "
                  + ("cocok" if cocok(a, b) else "JANGAN"))
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
