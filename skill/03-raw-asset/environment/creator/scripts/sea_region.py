"""Konstanta sea ep2+ — resep aktif palet v4 §1L (LOCKED Skipper
2026-12-27 15:03 WIB): sea hangat (204,195,169) satu resep
world+semua zoom, masking selection ~land. Konstanta sea biru
(172,199,217)/sea D di bawah SUPERSEDED riwayat, jangan dipakai;
default sea_wash_cfg/layer = SEA_PALET_V4, warna biru ditolak.

Riwayat masking selection — masking selection land mask base map.

Koreksi Skipper 2026-12-22 23:52-23:56: cara lama salah karena
fill warna laut dipaksa di atas frame contoh jadi memakai polygon
pantai kira-kira + heuristik warna piksel terang. Itu BUKAN jalur
produksi dan fungsi recolor-nya dihapus.

Jalur benar (konsul Sonnet 2026-12-22): sea wash adalah layer di
`mapstyle/kit.py:render_base()` dengan masking selection persis
`~land` dari land mask asli base map (DEM + carve selat yang sama
yang memisahkan darat/laut), digambar sebelum garis pantai,
paper_texture, label, dan furniture. Builder base world ep2+
memakai `kit.sea_wash_layer()` dengan raster land mask asli
(Natural Earth/DEM) sebelum label digambar.

Target visual region+tactical: pigmen (172,199,217), opacity
rata-rata 0,75, variasi frekuensi rendah, pooling dekat pantai,
tekstur parchment tembus, hasil kebiruan lembut B>R.

WORLD BEDA: laut world TIDAK kebiruan. Tonality TERKUNCI
Skipper 2026-12-23 07:04 memilih kandidat D: persis LAND micro
(bukan sungai micro — koreksi Skipper 06:58), acuan land micro
terukur (245,217,169), hasil sea terukur (242,215,167), pigmen
wash (248,219,170) opacity 0,75 di atas paper target perkamen
world (234,210,166). Inset WORLD di region/tactical = render
parent world asli, ikut sea D ini. War/micro acuan, ep1 tetap.
"""
SEA_WASH_EP2 = dict(
    model='sea-wash-masking-selection-land-mask-base',
    pigmen=(172, 199, 217), paper=(246, 224, 182),
    opacity=0.75, variasi=0.10, variasi_px=90.0,
    pooling=0.10, pooling_px=36.0, floor=0.55, ceil=0.92)

# Base map palet v4 [LOCKED Skipper 2026-12-27 15:03 WIB;
# aturan kanonik environment-rules.md §1L]. Satu resep world +
# semua zoom kontinu, keluarga micro/war. Konstanta di bawah
# cermin angka §1L untuk jalur sea-wash; grade penuh (ramp darat
# 6 stop, sungai, pantai) di base_map_palet_v4.py.
PALET_V4 = dict(
    sea=(204, 195, 169), inti_sungai=(194, 184, 157),
    tepi_sungai=(116, 92, 58), tinta_pantai=(124, 84, 34),
    label_sungai_laut=(92, 96, 82),
    ramp_lum=(0.50, 0.60, 0.68, 0.78, 0.85, 0.91),
    ramp_rgb=((176,136,78),(194,156,95),(214,180,120),
              (238,208,157),(247,223,175),(252,229,182)))
SEA_PALET_V4 = dict(
    model='sea-palet-v4-hangat-terkunci-1L',
    pigmen=PALET_V4['sea'], paper=PALET_V4['sea'],
    opacity=0.98, variasi=0.02, variasi_px=90.0,
    pooling=0.02, pooling_px=36.0, floor=0.90, ceil=1.0)

# Base map opsi B rapat [SUPERSEDED oleh §1L 2026-12-27; dulu
# Dulu LOCKED 2026-12-26 22:01 WIB "Opsi B kunci" §1E, sudah diganti
# §1L (riwayat: support/superseded.md).
# Konstanta dipertahankan hanya agar pemanggil lama tidak pecah
# diam-diam; jangan dipakai render baru — gate shot-plan menolak
# resep opsi-b].
# tint/sea rata-rata tetap dari basis sheet; variasi sea dirapatkan,
# tekstur kertas diturunkan, relief sigma diperhalus. SEA_WASH_EP2 di
# atas adalah default era lama dan BELUM diganti global: jalur render
# lain (block_engine dsb.) belum disesuaikan ke B, jadi pemanggil base
# map wajib memakai konstanta ini eksplisit, bukan default lama.
BASE_MAP_OPSI_B = dict(
    tint=0.595, sigma=1.8, tex=1.0,
    sea=dict(opacity=0.525, variasi=0.02, pooling=0.02,
             floor=0.46, ceil=0.59))

# Default aktif = palet v4 §1L; konstanta lama di atas riwayat superseded.
MODEL = SEA_PALET_V4['model']
MODEL_LAMA_FILL_PAKSA = 'sea-kebiruan-lembut-wash-opacity-region-tactical'
OPACITY_WASH_SEA = SEA_PALET_V4['opacity']
WARNA_SEA_KEBIRUAN = SEA_WASH_EP2['pigmen']  # superseded, jangan dipakai
WARNA_SEA_REGION = PALET_V4['sea']
WARNA_SEA_TACTICAL = PALET_V4['sea']
LEVEL_SEA_KEBIRUAN = []  # sea biru superseded §1L, tidak ada level kebiruan
# World: tonality LAND micro kandidat D (Skipper 2026-12-23 07:04)
SEA_WORLD_MICRO = dict(
    model='sea-world-tonality-land-micro-d-tidak-kebiruan',
    pigmen=(248, 219, 170), paper=(234, 210, 166),
    opacity=0.75, variasi=0.10, variasi_px=90.0,
    pooling=0.10, pooling_px=36.0, floor=0.55, ceil=0.92,
    target_hasil=(242, 215, 167),  # kandidat D terukur
    acuan_land_micro=(245, 217, 169))
LEVEL_SEA_WORLD_MICRO = ['world']
INSET_IKUT_KEBIRUAN = True  # inset region/tactical; inset world ikut world
# World TANPA border oval (Skipper 2026-12-23 06:02): garis tepi oval
# globe Robinson dihilangkan dan warna laut menyatu satu sampai tepi
# frame. Selection sea wash world = ~land SELURUH frame, BUKAN
# OCEAN_ONLY renderer yang terpotong GLOBE_MASK (itu yang membuat
# dua nada: laut di dalam oval vs kertas terang di luarnya).
# Renderer dipanggil render(..., tanpa_border_oval=True) supaya
# meridian tepi lon +-180 tidak digambar. Inset WORLD equirect
# memang tidak beroval; aturan sama bila inset digambar Robinson.
WORLD_BORDER_OVAL = 'tidak-ada-laut-menyatu-satu-sampai-tepi-frame'
WORLD_SEA_SELECTION = '~land-seluruh-frame-bukan-ocean-only-globe'
# Touchup land-sea world opsi D dosis naik (Skipper 2026-12-23
# 07:17 "D. Tapi dosisnya dinaikan sedikit"): renderer world
# render(touchup_land_sea=1.25) — land olive diperdalam gain
# kanal di selection LAND_MASK + garis pantai sepia tegas; sea
# D di atas TIDAK disentuh. Inset WORLD region ikut world final.
TOUCHUP_LAND_SEA_WORLD = dict(
    model='touchup-d-land-olive-dalam-pantai-sepia-dosis-naik',
    dosis=1.25, gain_land=(0.925, 0.950, 0.925),
    pantai_sepia=(84, 64, 42), pantai_alpha=219,
    terukur_sea=(243, 215, 168), terukur_land_interior=(217, 201, 146),
    # Skipper 2026-12-23 19:50: label tidak diperbaiki, outline
    # pantai sepia sudah benar (alpha/lebar/warna di atas tetap),
    # feel olive FILL diperkuat dosis tambahan 0,35 hanya gain
    # land (total fill 1,60 -> gain 0,904/0,936/0,904), render
    # ulang layer base bukan patch.
    fill_olive_dosis_tambahan=0.35,
    fill_olive_gain_land=(0.904, 0.936, 0.904))

__all__ = ['PALET_V4', 'SEA_PALET_V4', 'BASE_MAP_OPSI_B', 'MODEL', 'MODEL_LAMA_FILL_PAKSA', 'OPACITY_WASH_SEA',
           'WARNA_SEA_KEBIRUAN', 'WARNA_SEA_REGION',
           'WARNA_SEA_TACTICAL', 'LEVEL_SEA_KEBIRUAN',
           'INSET_IKUT_KEBIRUAN', 'SEA_WASH_EP2', 'SEA_WORLD_MICRO',
           'LEVEL_SEA_WORLD_MICRO', 'WORLD_BORDER_OVAL',
           'WORLD_SEA_SELECTION', 'TOUCHUP_LAND_SEA_WORLD',
           'sea_wash_cfg', 'sea_wash_layer']


def sea_wash_cfg(cfg, level=None):
    """style.sea_region_terkunci -> dict sea palet v4 (§1L) atau None.

    Satu resep semua level/zoom: sea hangat (204,195,169).
    Deklarasi warna sea biru lama (172,199,217) ditolak keras
    (superseded, map lama dihapus 2026-12-27)."""
    if not cfg:
        return None
    if isinstance(cfg, dict) and cfg.get('on') is False:
        return None
    out = dict(SEA_PALET_V4)
    out['world_border_oval'] = WORLD_BORDER_OVAL
    out['selection'] = WORLD_SEA_SELECTION
    if isinstance(cfg, dict):
        for key in ('warna_sea_region', 'warna_sea_world'):
            if cfg.get(key) and tuple(cfg[key]) == (172, 199, 217):
                raise ValueError(
                    'warna sea biru (172,199,217) superseded oleh '
                    'palet v4 (204,195,169) environment \u00a71L')
        if cfg.get('opacity_wash') is not None:
            out['opacity'] = float(cfg['opacity_wash'])
    return out

def sea_wash_layer(land, cfg=None, scale=1.0):
    """Layer sea wash dari masking selection land mask asli.

    Selection persis ~land. Alpha hanya hidup di selection itu;
    darat tidak pernah disentuh. Pooling dari jarak ke pantai asli,
    variasi pigmen frekuensi rendah deterministik.
    Mengembalikan (sea_img float RGB, alpha, sea_mask).
    """
    import numpy as np
    from PIL import Image, ImageFilter
    try:
        from scipy import ndimage as _ndi
    except ImportError:
        import ndimage_np as _ndi
    cfg = dict(SEA_PALET_V4, **(cfg or {}))
    land = np.asarray(land, bool)
    sea_mask = ~land
    paper = np.array(cfg['paper'], np.float32)
    pigmen = np.array(cfg['pigmen'], np.float32)
    dist = _ndi.distance_transform_edt(sea_mask) / float(scale)
    pooling = float(cfg['pooling']) * np.exp(-dist / float(cfg['pooling_px']))
    rng = np.random.default_rng(1258)
    kasar = rng.random((max(2, land.shape[0] // 90),
                        max(2, land.shape[1] // 90)), dtype=np.float32)
    variasi = np.asarray(
        Image.fromarray((kasar * 255).astype(np.uint8)).resize(
            (land.shape[1], land.shape[0]), Image.BICUBIC).filter(
            ImageFilter.GaussianBlur(24 * float(scale))),
        dtype=np.float32) / 255.0
    variasi = (variasi - 0.5) * 2.0
    if sea_mask.any():  # rata-rata opacity laut terbuka tetap cfg opacity
        variasi = variasi - float(variasi[sea_mask].mean())
    alpha = np.clip(float(cfg['opacity'])
                    + float(cfg['variasi']) * variasi + pooling,
                    float(cfg['floor']), float(cfg['ceil'])).astype(np.float32)
    alpha = np.where(sea_mask, alpha, 0.0).astype(np.float32)
    sea_img = (paper[None, None, :] * (1 - alpha[..., None])
               + pigmen[None, None, :] * alpha[..., None])
    return sea_img.astype(np.float32), alpha, sea_mask
