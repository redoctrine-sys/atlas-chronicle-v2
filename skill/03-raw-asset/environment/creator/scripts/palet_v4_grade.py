#!/usr/bin/env python3
"""Grade palet v4 terkunci §1L — modul impor-aman (Lane A paket 1).

Diekstrak PERSIS dari `base_map_palet_v4.py` (script sheet satu-kali-jalan,
impor = jalan, input /tmp hilang; script lama TIDAK disentuh dan jangan
rerun untuk produksi). Fungsi `grade()` di bawah byte-perilaku sama dengan
aslinya: ramp darat 6 stop dari luminansi sumber, sea hangat (204,195,169),
inti sungai (194,184,157) + tepi tinta, pantai tinta (124,84,34) alpha
0,62 + gradasi, tekstur kertas 4 oktaf seed tetap, noda kertas.

Satu rumah konstanta warna = `sea_region.PALET_V4` (§1L); modul ini
mengimpornya, tidak menyalin angka kedua. Tes
`review-qc/tests/test_render_panel_dem.py` membuktikan konstanta grade ==
sea_region == asal-aset sheet terkunci
(result/base-map/20261227-...-palet-v4-asal-aset.json).

Catatan jujur kalibrasi: grade() mengasumsikan frame sumber sheet v4 yang
hilang; menerapkannya di atas render kit DEM (render_panel_dem.py) adalah
UJI sampai vonis mata Skipper — statistik q10/median/q90 asal-aset adalah
pembandingnya, bukan bukti kunci.
"""
import numpy as np
from PIL import Image
try:
    from scipy import ndimage
except ImportError:
    import ndimage_np as ndimage

from sea_region import PALET_V4

A = lambda *v: np.array(v, np.float32)
G = lambda x, s: ndimage.gaussian_filter(x, s, mode="reflect")
LS = list(PALET_V4["ramp_lum"])
LC = np.array(PALET_V4["ramp_rgb"], np.float32)
SEA = A(*PALET_V4["sea"])
RIVER = A(*PALET_V4["inti_sungai"])
BANK = A(*PALET_V4["tepi_sungai"])
INK = A(*PALET_V4["tinta_pantai"])
STAIN = A(226, 186, 124)  # noda kertas resep v4 (bukan konstanta §1L)


def nz(seed, s, shape, an=1.):
    k = max(1, int(s // 4)); r = np.random.default_rng(seed)
    n = ndimage.gaussian_filter(r.standard_normal(
        (shape[0] // k + 2, shape[1] // k + 2)).astype(np.float32),
        (s / k, s / k * an))
    if k > 1: n = ndimage.zoom(n, k, order=1)
    n = n[:shape[0], :shape[1]]
    return (n - n.mean()) / n.std()


def mix(x, col, k): return x * (1 - k[..., None]) + col * k[..., None]


def grade(im, mask):
    """Resep Opus v3/v4 persis base_map_palet_v4.py (jangan ubah angka
    tanpa vonis; perubahan = resep baru, bukan patch).

    im: PIL RGB frame sumber; mask: bool darat (True=darat).
    Balikan: (PIL RGB hasil, sea_frac, river_frac, rv) — rv peta sungai
    terdeteksi dari dominansi biru sumber (panel DEM polos: sungai layer
    alpha terpisah §1N, rv ~0 di base)."""
    mask = np.asarray(mask, bool)
    a = np.asarray(im.convert("RGB")).astype(np.float32); sh = a.shape[:2]
    lum = a @ A(.299, .587, .114) / 255
    rv = np.clip((a[..., 2] - a[..., 0] + 5) / 50, 0, 1) * mask * (lum < .68)
    w = (mask & (ndimage.maximum_filter(rv, 5) < .05)).astype(np.float32)
    l = np.where(w > 0, lum, G(lum * w, 4) / np.maximum(G(w, 4), 1e-3))
    l = np.where(mask, l, .78)
    ls = G(l, (1.2, .6)); l2 = ls + .25 * (ls - G(ls, 8))
    tex = (6.0 * nz(11, .7, sh, 1.6) + 2.2 * nz(12, 2.5, sh)
           + 1.5 * nz(13, 7, sh) + 1.8 * nz(14, 22, sh))
    land = np.stack([np.interp(l2, LS, LC[:, i]) for i in range(3)], -1)
    land = mix(land, STAIN, .28 * np.clip(.5 * nz(15, 55, sh) + .35 * nz(16, 24, sh) - .25, 0, 1))
    land = land + tex[..., None] * A(.9, 1., 1.15)
    di = ndimage.distance_transform_edt(mask)
    do = ndimage.distance_transform_edt(~mask)
    if not mask.all(): land = mix(land, A(196, 156, 96), .22 * np.exp(-di / 9))
    s = SEA * (1 + (.9 * nz(21, 2.5, sh) + 1.0 * nz(22, 9, sh) + 1.6 * nz(23, 40, sh)
                    + 2.2 * nz(24, .7, sh, 1.6)) / 200)[..., None]
    s = mix(s, A(210, 197, 166), .35 * np.clip(.45 * nz(25, 30, sh) - .1, 0, 1))
    s = mix(s, A(162, 154, 132), .42 * np.exp(-do / 7))
    s = mix(s, A(98, 96, 78), .8 * np.clip((G(lum, 6) - lum - .05) / .30, 0, 1) * (do > 4))
    out = np.where(mask[..., None], land, s)
    if not mask.all():
        sd = np.where(mask, di - .5, -(do - .5))
        out = mix(out, INK, .62 * np.clip(1.5 - np.abs(sd), 0, 1))
    core = G(ndimage.maximum_filter(rv, 3), .6)
    bank = .80 * np.clip(G(ndimage.maximum_filter(rv, 5), .6) - core, 0, 1)
    out = mix(out, BANK, bank)
    out = out * (1 - core[..., None]) + (RIVER + .6 * tex[..., None]) * core[..., None]
    return (Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)),
            float((~mask).mean()), float((rv > .5).mean()), rv)


def stats_land(img, mask, rv):
    """q10/median/q90 darat (tanpa sungai) — persis asal-aset sheet v4."""
    a = np.asarray(img).astype(np.float32)
    sel = np.asarray(mask, bool) & (rv <= .5)
    if not sel.any():
        return None
    q = np.percentile(a[sel], [10, 50, 90], axis=0)
    return [[round(float(v)) for v in row] for row in q]


def stats_sea(img, mask):
    """Median + q10/q90 piksel laut panel hasil grade (pembanding SEA)."""
    a = np.asarray(img).astype(np.float32)
    sel = ~np.asarray(mask, bool)
    if not sel.any():
        return None
    q = np.percentile(a[sel], [10, 50, 90], axis=0)
    return [[round(float(v)) for v in row] for row in q]
