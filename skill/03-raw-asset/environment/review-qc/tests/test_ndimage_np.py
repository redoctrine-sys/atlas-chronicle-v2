"""ndimage_np harus sama dengan definisinya (dan dengan scipy bila ada)."""
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "creator", "scripts"))
import ndimage_np as N  # noqa: E402

rng = np.random.default_rng(7)


def pantul(i, n):
    """Indeks tepi 'reflect': d c b a | a b c d | d c b a."""
    i %= 2 * n
    return i if i < n else 2 * n - 1 - i


# --- jarak Euclid: bandingkan dengan semua pasangan piksel
for bentuk, isi in (((23, 31), .9), ((31, 23), .5), ((1, 40), .8),
                    ((40, 1), .8), ((25, 25), .995)):
    m = rng.random(bentuk) < isi
    m[rng.integers(bentuk[0]), rng.integers(bentuk[1])] = False
    ys, xs = np.nonzero(~m)
    Y, X = np.indices(bentuk)
    benar = np.sqrt(((Y[..., None] - ys) ** 2
                     + (X[..., None] - xs) ** 2).min(-1))
    assert np.allclose(N.distance_transform_edt(m), benar, atol=1e-12)
assert not N.distance_transform_edt(np.zeros((4, 5), bool)).any()
assert np.isinf(N.distance_transform_edt(np.ones((4, 5), bool))).all()

# --- dilatasi 4-tetangga n kali = jarak Manhattan <= n
m = rng.random((30, 26)) < .02
ys, xs = np.nonzero(m)
Y, X = np.indices(m.shape)
manh = (abs(Y[..., None] - ys) + abs(X[..., None] - xs)).min(-1)
assert (N.binary_dilation(m, iterations=3) == (manh <= 3)).all()


# --- label: banding dengan isi-banjir per piksel
def banjir(m):
    out, k = np.zeros(m.shape, int), 0
    for y, x in zip(*np.nonzero(m)):
        if out[y, x]:
            continue
        k += 1
        tumpuk = [(y, x)]
        out[y, x] = k
        while tumpuk:
            a, b = tumpuk.pop()
            for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1)):
                if (0 <= c < m.shape[0] and 0 <= d < m.shape[1]
                        and m[c, d] and not out[c, d]):
                    out[c, d] = k
                    tumpuk.append((c, d))
    return out, k


for isi in (.3, .55, .62, .9, 0, 1.1):
    m = rng.random((41, 37)) < isi
    a, ka = N.label(m)
    b, kb = banjir(m)
    assert ka == kb and (a == b).all(), isi
spiral = np.array([[1, 1, 1, 1, 1], [0, 0, 0, 0, 1], [1, 1, 1, 0, 1],
                   [1, 0, 0, 0, 1], [1, 1, 1, 1, 1]])
assert N.label(spiral)[1] == 1

# --- gauss, maksimum, zoom: hitungan langsung per piksel
a = rng.standard_normal((9, 13))
for s in (.6, 1.2, 4.0):          # 4.0: jari-jari lebih besar dari gambar
    r = int(4 * s + .5)
    k = np.array([math.exp(-.5 * (i / s) ** 2) for i in range(-r, r + 1)])
    k /= k.sum()
    b = np.array([[sum(k[i + r] * a[pantul(y + i, 9), x]
                       for i in range(-r, r + 1)) for x in range(13)]
                  for y in range(9)])
    b = np.array([[sum(k[i + r] * b[y, pantul(x + i, 13)]
                       for i in range(-r, r + 1)) for x in range(13)]
                  for y in range(9)])
    assert np.allclose(N.gaussian_filter(a, s, mode="reflect"), b)
assert np.allclose(N.gaussian_filter(np.full((7, 8), 3.5), 2.0), 3.5)
assert (N.gaussian_filter(a, (0, 0)) == a).all()
assert N.gaussian_filter(a.astype(np.float32), 1).dtype == np.float32
for u in (3, 5):
    b = np.array([[max(a[pantul(y + i, 9), pantul(x + j, 13)]
                       for i in range(-(u // 2), u // 2 + 1)
                       for j in range(-(u // 2), u // 2 + 1))
                   for x in range(13)] for y in range(9)])
    assert (N.maximum_filter(a, u) == b).all()
z = N.zoom(a, 3, order=1)
assert z.shape == (27, 39)
assert np.allclose([z[0, 0], z[0, -1], z[-1, 0], z[-1, -1]],
                   [a[0, 0], a[0, -1], a[-1, 0], a[-1, -1]])
miring = np.add.outer(np.arange(5.), 2 * np.arange(7.))
assert np.allclose(N.zoom(miring, 4), np.add.outer(
    np.linspace(0, 4, 20), 2 * np.linspace(0, 6, 28)))

# --- yang tidak didukung ditolak, bukan dikira-kira
for f in (lambda: N.gaussian_filter(a, 1, mode="constant"),
          lambda: N.zoom(a, 2, order=3),
          lambda: N.label(np.ones((2, 2, 2)))):
    try:
        f()
    except ValueError:
        continue
    raise AssertionError("argumen tak didukung diterima")

try:
    from scipy import ndimage as S
except ImportError:
    print("PASS test_ndimage_np terhadap definisi (scipy tidak ada di sini, "
          "perbandingan langsung TIDAK DIUKUR)")
else:
    b = rng.random((200, 260)) < .7
    f = rng.standard_normal((200, 260)).astype(np.float32)
    assert np.allclose(N.distance_transform_edt(b),
                       S.distance_transform_edt(b))
    assert (N.label(b)[0] == S.label(b)[0]).all()
    assert (N.binary_dilation(b, iterations=3)
            == S.binary_dilation(b, iterations=3)).all()
    assert np.allclose(N.gaussian_filter(f, (3, 1.2)),
                       S.gaussian_filter(f, (3, 1.2)), atol=1e-5)
    assert (N.maximum_filter(f, 5) == S.maximum_filter(f, 5)).all()
    assert np.allclose(N.zoom(f, 3, order=1), S.zoom(f, 3, order=1),
                       atol=1e-5)
    print("PASS test_ndimage_np (definisi + scipy)")
