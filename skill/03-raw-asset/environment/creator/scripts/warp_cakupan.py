"""Warp panel langkah + mask cakupan tanpa bingkai pucat.

Vonis Skipper 2026-12-27 19:59 WIB "Oh. Tanpa bingkai"
(environment §1O): coverage di luar panel hasil warp WAJIB
tepat 0. Bug model 30s manual: panel di-warp ke kanvas RGB
(238,226,198) dan mask coverage (putih) di-warp ke kanvas
yang sama, sehingga coverage luar panel = 238/255 ~ 0,93
(bukan 0); blend menarik tepi frame ke warna kanvas dan
tampak bingkai pucat persegi di tengah zoom.

Perbaikan: panel di-warp sebagai RGBA ke kanvas transparan
(alpha 0 di luar panel) dan coverage diambil dari alpha itu
sendiri — luar panel tepat 0 menurut konstruksi, bukan
diperkirakan dari warna kanvas. Jangan pernah mengisi
kanvas warp dengan warna parchment/terang lalu menurunkan
coverage dari kecerahannya.
"""
import numpy as np
from PIL import Image


def warp_panel(im, anchor, scale, target_anchor, size):
    """Warp panel ke kanvas transparan; luar panel alpha=0."""
    w, h = size
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    big = im.convert("RGBA").resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    canvas.paste(big, (round(target_anchor[0] - anchor[0] * scale),
                       round(target_anchor[1] - anchor[1] * scale)))
    return canvas


def coverage_dari_panel(panel_rgba):
    """Coverage 0..1 dari alpha panel warp; luar panel tepat 0."""
    return np.asarray(panel_rgba, np.float32)[..., 3] / 255.0


def blend_langkah(a_rgb, b_rgba, frac):
    """Blend panel langkah berikutnya b di atas a.

    Bobot b = coverage(b) * frac; di luar panel b coverage=0
    sehingga piksel a utuh (tanpa bingkai kanvas).
    """
    cov = coverage_dari_panel(b_rgba)
    al = (cov * frac)[..., None]
    b = np.asarray(b_rgba, np.float32)[..., :3]
    a = np.asarray(a_rgb.convert("RGB"), np.float32)
    return Image.fromarray(
        np.clip(a * (1 - al) + b * al, 0, 255).astype(np.uint8))


def cek_coverage_luar_nol(panel_rgba, bbox_panel):
    """Gate piksel: coverage di luar bbox panel wajib tepat 0.

    bbox_panel=(x0,y0,x1,y1) rect panel sesudah warp (boleh
    keluar frame). Mengembalikan daftar pelanggaran; kosong
    = PASS. Toleransi nol: satu piksel >0 di luar = FAIL.
    """
    cov = coverage_dari_panel(panel_rgba)
    h, w = cov.shape
    x0, y0, x1, y1 = bbox_panel
    luar = np.ones((h, w), bool)
    luar[max(0, y0):min(h, y1), max(0, x0):min(w, x1)] = False
    maks = float(cov[luar].max()) if luar.any() else 0.0
    if maks > 0:
        return [f"coverage luar panel maks {maks:.3f} != 0 "
                "(bingkai pucat; kanvas warp wajib transparan, "
                "environment §1O vonis Skipper 2026-12-27 19:59 "
                "'Tanpa bingkai')"]
    return []
