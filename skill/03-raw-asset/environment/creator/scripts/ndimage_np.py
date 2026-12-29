#!/usr/bin/env python3
"""Pengganti scipy.ndimage dengan numpy saja, untuk mesin tanpa scipy.

Hanya fungsi yang dipakai skrip repo ini, dengan nama, arti argumen, dan
bawaan yang sama. Dipakai lewat:

    try:
        from scipy import ndimage
    except ImportError:
        import ndimage_np as ndimage

Definisinya sama persis; hasil pecahan bisa beda di digit terakhir, jadi
sha256 panel yang dibandingkan dengan panel lama tetap butuh scipy.
Dibuktikan `review-qc/tests/test_ndimage_np.py` terhadap hitungan
langsung dari definisinya, dan terhadap scipy bila scipy ada.
"""
import numpy as np


def distance_transform_edt(input):
    """Jarak Euclid persis tiap piksel benar ke piksel salah terdekat (2D).
    Tanpa satu pun piksel salah jaraknya tak hingga."""
    m = np.asarray(input) != 0
    if m.ndim != 2:
        raise ValueError("distance_transform_edt: hanya 2D")
    h, w = m.shape
    # Lintasan 1: jarak tegak ke piksel salah terdekat di kolom itu.
    jauh = float(h + w) * 2
    baris = np.arange(h, dtype=np.float64)[:, None]
    atas = np.maximum.accumulate(np.where(m, -np.inf, baris), axis=0)
    bawah = np.minimum.accumulate(
        np.where(m, np.inf, baris)[::-1], axis=0)[::-1]
    g = np.minimum(baris - atas, bawah - baris)
    ada = np.isfinite(g)
    if not ada.any():
        return np.full(m.shape, np.inf)
    g2 = np.where(ada, np.where(ada, g, 0.0) ** 2, jauh ** 2 * 4)
    # Lintasan 2: gabung kolom tetangga; berhenti saat geseran d sudah
    # tidak mungkin memperkecil jarak mana pun.
    hasil = g2.copy()
    for d in range(1, w):
        if d * d >= hasil.max():
            break
        np.minimum(hasil[:, d:], g2[:, :-d] + d * d, out=hasil[:, d:])
        np.minimum(hasil[:, :-d], g2[:, d:] + d * d, out=hasil[:, :-d])
    return np.sqrt(hasil)


def binary_dilation(input, iterations=1):
    """Dilatasi 4-tetangga, luar gambar dianggap kosong."""
    a = np.asarray(input) != 0
    for _ in range(int(iterations)):
        b = a.copy()
        for ax in range(a.ndim):
            maju = [slice(None)] * a.ndim
            mundur = [slice(None)] * a.ndim
            maju[ax], mundur[ax] = slice(1, None), slice(None, -1)
            b[tuple(maju)] |= a[tuple(mundur)]
            b[tuple(mundur)] |= a[tuple(maju)]
        a = b
    return a


def label(input):
    """Komponen terhubung 4-tetangga (2D) -> (label int32, jumlah).
    Nomor mengikuti piksel pertama tiap komponen, kiri-atas dulu."""
    m = np.asarray(input) != 0
    if m.ndim != 2:
        raise ValueError("label: hanya 2D")
    h, w = m.shape
    batas = np.diff(np.pad(m, ((0, 0), (1, 1))).astype(np.int8), axis=1)
    y, awal = np.nonzero(batas == 1)      # satu ruas = satu deret mendatar
    _, akhir = np.nonzero(batas == -1)
    n = len(y)
    induk = list(range(n))

    def akar(i):
        while induk[i] != i:
            induk[i] = induk[induk[i]]
            i = induk[i]
        return i

    mulai = np.searchsorted(y, np.arange(h + 1))
    A, B = awal.tolist(), akhir.tolist()
    for r in range(1, h):
        i, ni = int(mulai[r - 1]), int(mulai[r])
        j, nj = ni, int(mulai[r + 1])
        while i < ni and j < nj:
            if A[i] < B[j] and A[j] < B[i]:
                p, q = akar(i), akar(j)
                if p != q:
                    induk[max(p, q)] = min(p, q)
            if B[i] <= B[j]:
                i += 1
            else:
                j += 1
    nomor, urut = {}, np.zeros(n, np.int32)
    for i in range(n):
        urut[i] = nomor.setdefault(akar(i), len(nomor) + 1)
    out = np.zeros(m.shape, np.int32)
    out[m] = np.repeat(urut, akhir - awal)
    return out, len(nomor)


def _per_sumbu(nilai, ndim):
    if np.isscalar(nilai):
        return [nilai] * ndim
    nilai = list(nilai)
    if len(nilai) != ndim:
        raise ValueError("jumlah nilai beda dari jumlah sumbu")
    return nilai


def _bantal(a, kiri, kanan, ax):
    lebar = [(0, 0)] * a.ndim
    lebar[ax] = (kiri, kanan)
    return np.pad(a, lebar, mode="symmetric")


def _iris(a, ax, mulai, panjang):
    s = [slice(None)] * a.ndim
    s[ax] = slice(mulai, mulai + panjang)
    return a[tuple(s)]


def _cek_mode(mode):
    if mode != "reflect":
        raise ValueError("hanya mode='reflect'")


def gaussian_filter(input, sigma, mode="reflect", truncate=4.0):
    """Gauss per sumbu; tepi dipantulkan (d c b a | a b c d | d c b a)."""
    _cek_mode(mode)
    a = np.asarray(input)
    tipe = a.dtype if a.dtype.kind == "f" else np.dtype(np.float64)
    a = a.astype(tipe)
    for ax, s in enumerate(_per_sumbu(sigma, a.ndim)):
        s = float(s)
        if s <= 1e-15:
            continue
        r = int(truncate * s + 0.5)
        x = np.arange(-r, r + 1)
        k = np.exp(-0.5 / (s * s) * x ** 2)
        k /= k.sum()
        n = a.shape[ax]
        p = _bantal(a.astype(np.float64), r, r, ax)
        hasil = k[r] * _iris(p, ax, r, n)
        for i in range(1, r + 1):
            hasil += k[r + i] * (_iris(p, ax, r - i, n)
                                 + _iris(p, ax, r + i, n))
        a = hasil.astype(tipe)
    return a


def maximum_filter(input, size, mode="reflect"):
    _cek_mode(mode)
    a = np.asarray(input)
    for ax, u in enumerate(_per_sumbu(size, a.ndim)):
        u = int(u)
        n, kiri = a.shape[ax], u // 2
        p = _bantal(a, kiri, u - 1 - kiri, ax)
        hasil = _iris(p, ax, 0, n).copy()
        for i in range(1, u):
            np.maximum(hasil, _iris(p, ax, i, n), out=hasil)
        a = hasil
    return a


def zoom(input, zoom, order=1):
    """Pembesaran bilinear, sudut ke sudut (seperti scipy tanpa grid_mode)."""
    if order != 1:
        raise ValueError("hanya order=1")
    a = np.asarray(input)
    tipe = a.dtype
    a = a.astype(np.float64)
    for ax, z in enumerate(_per_sumbu(zoom, a.ndim)):
        n = a.shape[ax]
        m = int(round(n * z))
        x = (np.arange(m) * ((n - 1) / (m - 1)) if m > 1
             else np.zeros(m))
        i = np.clip(np.floor(x).astype(int), 0, max(n - 2, 0))
        t = x - i
        bentuk = [1] * a.ndim
        bentuk[ax] = m
        t = t.reshape(bentuk)
        j = np.minimum(i + 1, n - 1)
        a = np.take(a, i, axis=ax) * (1 - t) + np.take(a, j, axis=ax) * t
    if tipe.kind != "f":
        a = np.rint(a)
    return a.astype(tipe)
