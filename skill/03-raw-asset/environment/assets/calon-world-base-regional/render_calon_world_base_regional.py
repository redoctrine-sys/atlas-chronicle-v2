#!/usr/bin/env python3
"""World 1258 base regional A: render ulang (bukan patch gambar jadi).

Pakai: render_calon.py {kanvas|susun} <folder>   (env TEKSTUR=0|1)
Resep region_parchment.recolor_region_a menggantikan World B hanya pada
terrain; piksel wash politik tetap dari jalur lama (hue tidak berubah).
Sea wash D, grade world, garis, label, border: tidak diubah.
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

ENG = "/home/hatch/workspace/engine-lanjut-20261218/engines"
sys.path[:0] = [ENG + "/atlas-chronicle-1258/peta",
                ENG + "/atlas-chronicle-1204/engine-block"]
import base_zoom_1258 as bz
from mapstyle import world_parchment, sea_region
from mapstyle.region_parchment import recolor_region_a

TEKSTUR = float(os.environ.get("TEKSTUR", "0"))
RELIEF_K = 0.9                       # tambahan kontras lokal relief darat
MOTTLE = ((28, 0.022), (7, 0.014), (1.2, 0.010))  # (sigma px 1920, std)


def mottle(shape, seed):
    rng = np.random.default_rng(seed)
    out = np.zeros(shape, np.float32)
    for sigma, std in MOTTLE:
        n = ndimage.gaussian_filter(rng.standard_normal(shape).astype(np.float32), sigma)
        out += n / n.std() * std
    return out


def pasang(folder):
    simpan = os.path.join(folder, "kerja", "lapis.npz")
    asli_b = world_parchment.recolor_world_b
    asli_sea = sea_region.sea_wash_layer

    def recolor(im, size=(1920, 1080)):
        z = np.load(simpan)
        lama = np.asarray(asli_b(im, size=size), np.float32)
        dasar = Image.fromarray(np.clip(z["plain"], 0, 255).astype(np.uint8))
        a = np.asarray(recolor_region_a(dasar, size=size), np.float32)
        if TEKSTUR:
            darat = (z["darat"] > 0.5).astype(np.float32)
            lum = a @ np.array([0.299, 0.587, 0.114], np.float32)
            halus = (ndimage.gaussian_filter(lum * darat, 6)
                     / np.maximum(ndimage.gaussian_filter(darat, 6), 1e-3))
            f = 1 + TEKSTUR * darat * RELIEF_K * np.clip(
                (lum - halus) / np.maximum(lum, 1), -0.12, 0.12)
            f += TEKSTUR * mottle(lum.shape, 2000)
            a = np.clip(a * f[..., None], 0, 255)
        m = np.clip(z["wash"] / 0.6, 0, 1)[..., None]
        # render() memberi gain darat juga di atas wash: kembalikan ke gain lama
        lama = lama * (np.array([0.904, 0.936, 0.904], np.float32)
                       / np.array([0.95, 0.93125, 0.90625], np.float32))
        return Image.fromarray((a * (1 - m) + lama * m).astype(np.uint8), "RGB")

    def sea(land, cfg):
        img, alpha, sel = asli_sea(land, cfg)
        if TEKSTUR:
            img = np.clip(img * (1 + TEKSTUR * mottle(land.shape, 2000))[..., None],
                          0, 255).astype(img.dtype)
        return img, alpha, sel

    world_parchment.recolor_world_b = recolor
    sea_region.sea_wash_layer = sea

    siapkan_asli = bz.siapkan

    def siapkan(f):
        f, world = siapkan_asli(f)
        patch_1258 = world.patch_renderer

        def patch(src):
            src = patch_1258(src)
            for lama, baru in (
                    # simpan lapisan sebelum dibuang
                    ("del e_land\n",
                     "del e_land\nnp.savez(%r, plain="
                     "plain1, wash=ev_any, darat=a_land)\n" % simpan),
                    # gain isi darat: sepia, bukan olive World B
                    ("_fd = _td + float(touchup_fill_olive or 0.0)", "_fd = _td"),
                    ("1 - 0.060 * _fd, 1 - 0.040 * _fd,", "1 - 0.040 * _fd, 1 - 0.055 * _fd,"),
                    ("1 - 0.060 * _fd], np.float32)", "1 - 0.075 * _fd], np.float32)")):
                assert src.count(lama) == 1, "renderer berubah: %r" % lama
                src = src.replace(lama, baru)
            return src

        world.patch_renderer = patch
        return f, world

    bz.siapkan = siapkan


if __name__ == "__main__":
    tahap, folder = sys.argv[1], os.path.abspath(sys.argv[2])
    if tahap == "kanvas":
        pasang(folder)
        bz.tahap_kanvas(folder)
    else:
        bz.tahap_susun(folder)
