#!/usr/bin/env python3
"""Aturan penempatan CoA di bendera [LOCKED Skipper 2026-12-27 19:23 WIB].

Skipper: "buat aturan COA di bendera agar selalu centered dan
jangan beririsan dengan border bendera. At least ada 8px antara
border COA dan border bendera itu".

- CoA selalu centered: pusat bbox CoA = pusat bbox kain bendera
  (toleransi pembulatan 1px).
- Jarak border CoA ke border bendera minimal 8px di semua sisi
  (px pada resolusi aset akhir); CoA tidak boleh beririsan/
  menyentuh border bendera. Bila ukuran CoA melanggar, CoA
  diperkecil sampai margin 8px terpenuhi, tidak digeser dari
  tengah.
- Gate: check_coa_placement() mengembalikan daftar pelanggaran;
  kosong = lolos. Dipakai banner_coa.py dan
  banner_gemini_detail.py sebelum alpha_composite.
"""
from PIL import Image

MIN_MARGIN_PX = 8
CENTER_TOLERANCE_PX = 1


def fit_coa_size(cloth_bbox, coa_size, max_w_frac=0.62,
                 max_h_frac=0.38, min_margin=MIN_MARGIN_PX):
    """Ukuran CoA terbesar yang centered + margin >= min_margin."""
    cw = cloth_bbox[2] - cloth_bbox[0]
    ch = cloth_bbox[3] - cloth_bbox[1]
    max_w = min(round(cw * max_w_frac), cw - 2 * min_margin)
    max_h = min(round(ch * max_h_frac), ch - 2 * min_margin)
    if max_w <= 0 or max_h <= 0:
        raise ValueError(
            f"cloth {cw}x{ch}px too small for CoA with "
            f"{min_margin}px margin")
    scale = min(max_w / coa_size[0], max_h / coa_size[1])
    return (max(1, round(coa_size[0] * scale)),
            max(1, round(coa_size[1] * scale)))


def coa_bbox_centered(cloth_bbox, coa_size):
    cx = (cloth_bbox[0] + cloth_bbox[2]) / 2
    cy = (cloth_bbox[1] + cloth_bbox[3]) / 2
    x0 = round(cx - coa_size[0] / 2)
    y0 = round(cy - coa_size[1] / 2)
    return (x0, y0, x0 + coa_size[0], y0 + coa_size[1])


def check_coa_placement(cloth_bbox, coa_bbox,
                        min_margin=MIN_MARGIN_PX):
    """Gate: [] = lolos; selain itu daftar pelanggaran."""
    violations = []
    margins = {
        "left": coa_bbox[0] - cloth_bbox[0],
        "top": coa_bbox[1] - cloth_bbox[1],
        "right": cloth_bbox[2] - coa_bbox[2],
        "bottom": cloth_bbox[3] - coa_bbox[3],
    }
    for side, margin in margins.items():
        if margin < min_margin:
            violations.append(
                f"margin {side} {margin}px < {min_margin}px "
                "(CoA beririsan/terlalu dekat border bendera)")
    dx = abs((coa_bbox[0] + coa_bbox[2]) / 2
             - (cloth_bbox[0] + cloth_bbox[2]) / 2)
    dy = abs((coa_bbox[1] + coa_bbox[3]) / 2
             - (cloth_bbox[1] + cloth_bbox[3]) / 2)
    if dx > CENTER_TOLERANCE_PX or dy > CENTER_TOLERANCE_PX:
        violations.append(
            f"CoA tidak centered: geser x {dx:.1f}px, "
            f"y {dy:.1f}px dari pusat kain")
    return violations


def place_coa(canvas, cloth_bbox, shield, max_w_frac=0.62,
              max_h_frac=0.38, min_margin=MIN_MARGIN_PX):
    """Tempel CoA centered + margin >=8px; gagal keras bila gate
    tidak lolos. Mengembalikan bbox CoA terpasang."""
    bbox = shield.getchannel("A").getbbox()
    if bbox:
        shield = shield.crop(bbox)
    size = fit_coa_size(cloth_bbox, shield.size, max_w_frac,
                        max_h_frac, min_margin)
    token = shield.resize(size, Image.LANCZOS)
    placed = coa_bbox_centered(cloth_bbox, size)
    violations = check_coa_placement(cloth_bbox, placed,
                                     min_margin)
    if violations:
        raise ValueError("CoA placement gate FAIL: "
                         + "; ".join(violations))
    canvas.alpha_composite(token, (placed[0], placed[1]))
    return placed
