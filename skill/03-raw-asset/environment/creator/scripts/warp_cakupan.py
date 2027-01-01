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

Cacat kedua (Skipper 2026-12-28, frame 4s bukti prolog):
blend_langkah dipanggil sepanjang frac zoom sehingga panel
berikut (span24) tampil sebagai kotak inset bertepi keras
di kanan atas. Aturan: panel berikut tidak boleh tampil
sebagai inset sepanjang zoom — blend coverage hanya di
jendela 7 frame awal / 8 frame akhir zoom (model 30s)
dan/atau jendela 8 frame setara sebelum batas langkah
panel internal (>2 panel); di luar jendela base = warp
panel kini saja (ditegakkan grammar_temporal_30s). Di
dalam jendela pun coverage wajib feathered (blur alpha,
blend_langkah default) supaya tidak ada tepi kotak keras,
dan tepi terukur qc_tepi_panel/cek_tepi_panel: gradien
coverage efektif per piksel di atas ambang model_30s =
FAIL (coverage keras 0->1 bergradien 1,0). Coverage
mentah warp_panel tetap tepat 0 di luar panel
(cek_coverage_luar_nol); feather hanya alpha blend yang
meluber beberapa px melewati rect panel dengan warna tepi
panel diperpanjang (normalized convolution), bukan warna
kanvas dan bukan hitam transparan.
"""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from model_30s import (AMBANG_GRADIEN_COVERAGE_TEPI_PANEL,  # noqa: E402
                       FEATHER_TEPI_PANEL_PX_1920,
                       TAPER_PANEL_MAKS_PX_1920,
                       TAPER_PANEL_MIN_PX)


def warp_panel(im, anchor, scale, target_anchor, size):
    """Warp panel ke kanvas transparan; luar panel alpha=0."""
    w, h = size
    nw, nh = max(1, round(w * scale)), max(1, round(h * scale))
    canvas = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ox = round(target_anchor[0] - anchor[0] * scale)
    oy = round(target_anchor[1] - anchor[1] * scale)
    x0, y0, x1, y1 = max(0, ox), max(0, oy), min(w, ox + nw), min(h, oy + nh)
    if x1 > x0 and y1 > y0:
        # hanya bagian yang tampil yang diperbesar (box=), bukan seluruh
        # panel lalu dipotong: hasil sama, piksel dihitung 2 bukan 20 juta
        sx, sy = im.width / nw, im.height / nh
        canvas.paste(im.convert("RGBA").resize(
            (x1 - x0, y1 - y0), Image.BILINEAR,
            box=((x0 - ox) * sx, (y0 - oy) * sy,
                 (x1 - ox) * sx, (y1 - oy) * sy)), (x0, y0))
    return canvas


def coverage_dari_panel(panel_rgba):
    """Coverage 0..1 dari alpha panel warp; luar panel tepat 0."""
    return np.asarray(panel_rgba, np.float32)[..., 3] / 255.0


def maks_gradien_coverage(cov):
    """Gradien coverage maksimum antar piksel tetangga.

    Coverage keras rect panel: lompat 0->1 dalam 1 piksel =
    1,0. Coverage feathered: jauh di bawah ambang model_30s.
    """
    cov = np.asarray(cov, np.float32)
    maks = 0.0
    if cov.shape[0] > 1:
        maks = max(maks, float(np.abs(np.diff(cov, axis=0)).max()))
    if cov.shape[1] > 1:
        maks = max(maks, float(np.abs(np.diff(cov, axis=1)).max()))
    return maks


def qc_tepi_panel(cov_atau_panel,
                  ambang=AMBANG_GRADIEN_COVERAGE_TEPI_PANEL):
    """Metrik tepi panel untuk info/deklarasi renderer.

    Terima array coverage 2D 0..1 (efektif, sudah dikali
    faktor blend bila ada) atau panel RGBA PIL (coverage
    mentahnya). Mengembalikan dict
    {maks_gradien_coverage, ambang_gradien_coverage,
    status PASS/FAIL}; gate 08 menolak status FAIL.
    """
    if isinstance(cov_atau_panel, Image.Image):
        cov = coverage_dari_panel(cov_atau_panel)
    else:
        cov = np.asarray(cov_atau_panel, np.float32)
        if cov.ndim == 3:
            cov = cov[..., 3] / 255.0
    grad = maks_gradien_coverage(cov)
    return {"maks_gradien_coverage": round(grad, 4),
            "ambang_gradien_coverage": ambang,
            "status": "PASS" if grad <= ambang else "FAIL"}


def cek_tepi_panel(cov_atau_panel,
                   ambang=AMBANG_GRADIEN_COVERAGE_TEPI_PANEL):
    """Gate tepi panel: [pelanggaran] kosong = PASS.

    FAIL bila gradien coverage maksimum > ambang (tepi
    kotak keras inset panel berikut, cacat Skipper
    2026-12-28 frame 4s bukti prolog).
    """
    qc = qc_tepi_panel(cov_atau_panel, ambang)
    if qc["status"] == "FAIL":
        return ["tepi panel keras: maks_gradien_coverage "
                "%.4f > ambang %.4f (inset panel berikut "
                "bertepi kotak; blend hanya jendela 7/8 "
                "frame + coverage feathered, environment "
                "§1O)" % (qc["maks_gradien_coverage"], ambang)]
    return []


def _box_blur_sumbu(arr, radius, sumbu):
    """Box blur 1 sumbu, padding tepi replicate."""
    if radius < 1:
        return arr
    pad = [(0, 0)] * arr.ndim
    pad[sumbu] = (radius, radius)
    p = np.pad(arr, pad, mode="edge")
    c = np.cumsum(p, axis=sumbu, dtype=np.float64)
    nol = [(0, 0)] * arr.ndim
    nol[sumbu] = (1, 0)
    c = np.pad(c, nol, mode="constant")
    lebar = 2 * radius + 1
    hi = [slice(None)] * arr.ndim
    lo = [slice(None)] * arr.ndim
    hi[sumbu] = slice(lebar, None)
    lo[sumbu] = slice(None, -lebar)
    return ((c[tuple(hi)] - c[tuple(lo)]) / lebar) \
        .astype(np.float32)


def _blur_feather(arr, sigma_px):
    """Blur aproksimasi Gaussian: 3x box blur separabel."""
    radius = max(1, int(round(sigma_px)))
    hasil = np.asarray(arr, np.float32)
    for _ in range(3):
        hasil = _box_blur_sumbu(hasil, radius, 0)
        hasil = _box_blur_sumbu(hasil, radius, 1)
    return hasil


def coverage_feathered(panel_rgba, feather_px=None):
    """(coverage feathered, rgb tepi diperpanjang).

    Normalized convolution: blur(rgb*coverage)/blur(coverage)
    memperpanjang warna tepi panel melewati rect-nya,
    sehingga alpha feather yang meluber keluar rect tidak
    menarik piksel ke hitam transparan (halo gelap).
    feather_px None = konstanta model_30s diskala lebar
    frame terhadap 1920. feather_px<=0 = coverage mentah
    keras (hanya untuk uji negatif QC, bukan produksi).
    """
    arr = np.asarray(panel_rgba, np.float32)
    cov = arr[..., 3] / 255.0
    if feather_px is None:
        feather_px = FEATHER_TEPI_PANEL_PX_1920 \
            * panel_rgba.width / 1920.0
    if feather_px <= 0:
        return cov, arr[..., :3]
    # Blur di resolusi rendah lalu upsample: sigma feather
    # besar (>=8px) tidak butuh blur full-res (2,7 dtk/frame
    # 1920x1080 -> ~0,2 dtk, gradien tepi setara).
    faktor = 4 if feather_px >= 8 else 1
    if faktor > 1:
        kecil = (max(1, panel_rgba.width // faktor),
                 max(1, panel_rgba.height // faktor))
        premul = np.dstack([arr[..., :3] * cov[..., None],
                            cov[..., None] * 255.0])
        kecil_arr = np.asarray(
            Image.fromarray(
                np.clip(premul, 0, 255).astype(np.uint8))
            .resize(kecil, Image.BILINEAR), np.float32)
        cov_k = kecil_arr[..., 3] / 255.0
        cov_f = np.asarray(Image.fromarray(
            np.clip(_blur_feather(cov_k, feather_px / faktor)
                    * 255, 0, 255).astype(np.uint8))
            .resize(panel_rgba.size, Image.BILINEAR),
            np.float32) / 255.0
        rgb_f = np.asarray(Image.fromarray(
            np.clip(_blur_feather(kecil_arr[..., :3],
                                  feather_px / faktor),
                    0, 255).astype(np.uint8))
            .resize(panel_rgba.size, Image.BILINEAR),
            np.float32)
        # rgb_f di sini blur(rgb*cov) resolusi penuh aproks.;
        # pembagi cov_f yang sama seperti jalur full-res.
        rgb = np.where(cov_f[..., None] > 1e-4,
                       rgb_f / np.maximum(cov_f[..., None],
                                          1e-4),
                       0.0)
        return np.clip(cov_f, 0.0, 1.0), np.clip(rgb, 0, 255)
    cov_f = _blur_feather(cov, feather_px)
    rgb_f = _blur_feather(arr[..., :3] * cov[..., None],
                          feather_px)
    rgb = np.where(cov_f[..., None] > 1e-4,
                   rgb_f / np.maximum(cov_f[..., None], 1e-4),
                   0.0)
    return np.clip(cov_f, 0.0, 1.0), np.clip(rgb, 0, 255)


def blend_langkah_terukur(a_rgb, b_rgba, frac,
                          feather_px=None):
    """(gambar, tepi_panel) blend panel berikut di atas a.

    Bobot b = coverage feathered(b) * frac. Hanya boleh
    dipanggil di jendela blend 7/8 frame / batas langkah
    panel (grammar_temporal_30s yang menegakkan jendelanya;
    memanggilnya sepanjang frac zoom = inset kotak, cacat
    Skipper 2026-12-28). tepi_panel = qc_tepi_panel atas
    coverage efektif (feathered x frac) untuk deklarasi.
    """
    cov, b_ext = coverage_feathered(b_rgba, feather_px)
    # Interior coverage=1 wajib rgb panel asli tajam:
    # normalized convolution mem-blur seluruh rgb panel
    # (ghost blur kotak, glip-glip Skipper 2026-12-28);
    # warna perpanjangan hanya untuk pita tepi cov<1.
    arr = np.asarray(b_rgba, np.float32)
    cov_mentah = (arr[..., 3] / 255.0)[..., None]
    b = arr[..., :3] * cov_mentah + b_ext * (1 - cov_mentah)
    al = (cov * frac)[..., None]
    a = np.asarray(a_rgb.convert("RGB"), np.float32)
    gambar = Image.fromarray(
        np.clip(a * (1 - al) + b * al, 0, 255).astype(np.uint8))
    return gambar, qc_tepi_panel(cov * frac)


def blend_langkah(a_rgb, b_rgba, frac, feather_px=None):
    """Blend panel langkah berikutnya b di atas a (feathered).

    Lihat blend_langkah_terukur; versi ini tanpa metrik.
    Di luar jangkauan feather panel b piksel a utuh (tanpa
    bingkai kanvas, tanpa halo hitam).
    """
    return blend_langkah_terukur(a_rgb, b_rgba, frac,
                                 feather_px)[0]


def rect_panel(anchor, scale, target, ukuran):
    """Rect (x0,y0,x1,y1) panel sesudah warp, koordinat frame."""
    x0 = target[0] - anchor[0] * scale
    y0 = target[1] - anchor[1] * scale
    return (x0, y0, x0 + ukuran[0] * scale,
            y0 + ukuran[1] * scale)


def taper_sumbu(ukuran, rect, lebar_maks=TAPER_PANEL_MAKS_PX_1920):
    """(cov baris, cov kolom) coverage_taper_dalam; cov = cy x cx."""
    w, h = ukuran
    def sumbu(n, a, b, gap_a, gap_b):
        c = np.arange(n, dtype=np.float32) + 0.5
        cov = ((c >= a) & (c <= b)).astype(np.float32)
        for gap, jarak in ((gap_a, c - a), (gap_b, b - c)):
            if gap > 0.5:
                lebar = min(float(lebar_maks),
                            max(TAPER_PANEL_MIN_PX, gap))
                t = np.clip(jarak / lebar, 0.0, 1.0)
                cov = cov * (t * t * (3 - 2 * t))
        return cov
    return (sumbu(h, rect[1], rect[3], rect[1], h - rect[3]),
            sumbu(w, rect[0], rect[2], rect[0], w - rect[2]))


def coverage_taper_dalam(ukuran, rect, lebar_maks=TAPER_PANEL_MAKS_PX_1920):
    """Coverage panel dengan taper HANYA ke dalam rect.

    Sisi rect yang jatuh di dalam frame di-ramp smoothstep
    selebar clamp(jarak sisi ke tepi frame, MIN, lebar_maks);
    sisi di luar frame tidak di-ramp. Tidak ada pelebaran
    warna keluar rect (smear) dan tidak ada kotak keras
    (cacat bingkai detik 24-25, Skipper 2026-12-28).
    """
    cy, cx = taper_sumbu(ukuran, rect, lebar_maks)
    return cy[:, None] * cx[None, :]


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
