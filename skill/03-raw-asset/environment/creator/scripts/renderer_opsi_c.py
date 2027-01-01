#!/usr/bin/env python3
"""Renderer peta opsi C penuh — pengganti renderer legacy.

Aturan kanonik: environment-rules §1L palet v4, §1M wash
opsi C [LOCKED Skipper 2026-12-27 18:24, ditegaskan 19:41
"Opsi C"] (border tebal tinta
warna area + tint tipis 0,20 + garis temu dua area satu border
bersama tinta gelap netral, bukan dua tinta berdampingan,
pigmen jauh land/sea dan bukan biru laut), §1N urutan layer
[LOCKED 17:23] (base-map -> base-wash -> wash-area-aktif ->
sungai-jalan -> pin-kota -> troop-banner -> label ->
furniture -> chip-tahun -> subtitle).

Renderer legacy (kit gradasi dosis +1, plain-tier, region/
tactical wash-semua, block_engine inventaris) SUPERSEDED
untuk wash ep2+; modul ini jalur render wash yang sah.
Zoom kontinu dinyatakan frame_km (region/tactical bukan
kategori frame); transisi crossfade/dissolve, api, dan scale
bar ditolak di pintu masuk, bukan sekadar tidak digambar.

Lima vonis terkunci Skipper 2026-12-28 07:03 WIB "Kunci
kelimanya sesuai saranmu": subtitle tidak dibakar di sini
(pemilik burn-in assembly 07; subtitle_rgba hanya pratinjau
mode_uji eksplisit), mask status TEST belum dikunci, wash
hilang dihitung sejak wash penuh (penuh_detik/
hilang_mulai_detik di deklarasi).

Gate piksel `cek_piksel_opsi_c` mengikat deklarasi ke piksel
hasil render: interior area wajib blend tint 0,20 dari base,
border wajib tinta warna area, garis temu wajib tinta gelap
netral bersama, label/sungai di atas wash tidak tertimpa.
Dipakai fixture environment + gate 08-qc (gate_aturan
`wash_piksel` bila beat menyatakan bukti_piksel).
"""
import numpy as np

from wash_warna import (WASH_BORDER_DUNIA, WASH_GARIS_TEMU_DUNIA,
                        WASH_DELTA_E_MIN, WASH_GILIRAN_TERKUNCI,
                        WASH_MODEL_TERKUNCI,
                        WASH_REVEAL_TERKUNCI, WASH_TINT_TERKUNCI,
                        WASH_TINT_PERKIRAAN,
                        border_untuk_frame_km,
                        garis_temu_untuk_frame_km, rgb_sah,
                        wash_delta_e_min, wash_level_dunia)
from layer_peta import URUTAN_LAYER

TINTA_GARIS_TEMU = (58, 34, 22)   # tinta gelap netral bersama
SUNGAI_RGB_V4 = (150, 138, 108)   # garis sungai di atas wash
RESEP_TERKUNCI = "palet-v4"
TRANSISI_SAH = ("zoom-kontinu", "cut", "cut-ke-gerak",
                "match-zoom")
_GEO_CACHE = {}


def _geser(m, dy, dx):
    out = np.zeros_like(m)
    ys = slice(max(dy, 0), m.shape[0] + min(dy, 0))
    yt = slice(max(-dy, 0), m.shape[0] + min(-dy, 0))
    xs = slice(max(dx, 0), m.shape[1] + min(dx, 0))
    xt = slice(max(-dx, 0), m.shape[1] + min(-dx, 0))
    out[yt, xt] = m[ys, xs]
    return out


def _dilasi(m, r):
    out = m.copy()
    for _ in range(r):
        out = out | _geser(out, 1, 0) | _geser(out, -1, 0) \
            | _geser(out, 0, 1) | _geser(out, 0, -1)
    return out


def _erosi(m, r):
    # Tepi frame bukan batas wilayah: di luar frame dianggap
    # lanjutan pixel tepi, supaya wilayah yang terpotong frame
    # tidak dibingkai garis border sepanjang tepi layar.
    if r and m.size:
        return _erosi_dalam(np.pad(m, r, mode="edge"), r)[
            r:-r, r:-r]
    return m.copy()


def _erosi_dalam(m, r):
    out = m.copy()
    for _ in range(r):
        out = out & _geser(out, 1, 0) & _geser(out, -1, 0) \
            & _geser(out, 0, 1) & _geser(out, 0, -1)
    return out


def _tinta_area(rgb):
    """Tinta border: pigmen area digelapkan, tetap warna area."""
    return tuple(int(round(c * 0.55)) for c in rgb)


def _validasi_area(areas):
    # areas kosong sah: beat non-wash memakai jalur komposit
    # yang sama (§1N satu stack; P1-4 review Opus 2026-12-27)
    # supaya urutan layer tidak berubah saat wash menyala.
    if not areas:
        return []
    bersih = []
    for a in areas:
        nama = str(a.get("negara") or "").strip()
        rgb = rgb_sah(a.get("rgb"))
        mask = np.asarray(a.get("mask"), dtype=bool)
        if not nama or rgb is None or mask.ndim != 2 \
                or not mask.any():
            raise ValueError("area wash %r tidak sah: wajib "
                             "{negara, rgb, mask 2D tak kosong}"
                             % (a.get("negara"),))
        if rgb[2] > rgb[0] + 20 and rgb[2] >= rgb[1]:
            raise ValueError("wash %r pigmen %s biru laut "
                             "dilarang (§1M [LOCKED 17:18])"
                             % (nama, list(rgb)))
        de, acuan = wash_delta_e_min(rgb)
        if de < WASH_DELTA_E_MIN:
            raise ValueError("wash %r pigmen %s terlalu dekat "
                             "%s ΔE %.1f < %.0f (§1M)"
                             % (nama, list(rgb), acuan, de,
                                WASH_DELTA_E_MIN))
        alpha = a.get("alpha", 1.0)
        if not isinstance(alpha, (int, float)) or \
                isinstance(alpha, bool) or not 0.0 <= alpha <= 1.0:
            raise ValueError("wash %r alpha %r wajib 0..1 "
                             "(envelope temporal reveal/hilang "
                             "grammar 30s §1O)" % (nama, alpha))
        if a.get("status_kunci") not in (None, "TEST"):
            raise ValueError(
                "mask %r status_kunci %r bukan 'TEST': mask "
                "belum dikunci, klaim terkunci FAIL [LOCKED "
                "Skipper 2026-12-28 07:03 vonis 5]"
                % (nama, a.get("status_kunci")))
        lunak = a.get("lunak")
        if lunak is not None:
            lunak = np.asarray(lunak, dtype=np.float32)
            if lunak.shape != mask.shape or lunak.min() < 0 \
                    or lunak.max() > 1:
                raise ValueError("wash %r lunak wajib 0..1 seukuran "
                                 "mask (luas perkiraan)" % nama)
        bersih.append({"negara": nama, "rgb": rgb, "mask": mask,
                       **({} if lunak is None else {"lunak": lunak}),
                       "alpha": float(alpha),
                       "hilang_setelah_detik": a.get(
                           "hilang_setelah_detik", 3),
                       "penuh_detik": a.get("penuh_detik"),
                       "hilang_mulai_detik": a.get(
                           "hilang_mulai_detik")})
    return bersih


def deklarasi_dari_areas(areas, frame_km=None):
    """Deklarasi_warna.wash persis kontrak gate 04+08.

    Timing wash vonis 4 (2026-12-28): penuh_detik +
    hilang_mulai_detik ikut dinyatakan bila area
    menyatakannya; hilang_mulai dihitung dari penuh_detik
    + hilang_setelah_detik bila hanya penuh yang ada."""
    out = []
    for a in _validasi_area(areas):
        kira = a.get("lunak") is not None
        e = {"negara": a["negara"], "rgb": list(a["rgb"]),
             "model": WASH_MODEL_TERKUNCI,
             "tint": WASH_TINT_TERKUNCI,
             "border": WASH_BORDER_DUNIA if kira
             else border_untuk_frame_km(frame_km),
             "garis_temu": WASH_GARIS_TEMU_DUNIA if kira
             else garis_temu_untuk_frame_km(frame_km),
             **({"perkiraan": True, "tint_perkiraan": WASH_TINT_PERKIRAAN}
                if kira else {}),
             "reveal": WASH_REVEAL_TERKUNCI,
             "giliran": WASH_GILIRAN_TERKUNCI,
             "hilang_setelah_detik": a.get(
                 "hilang_setelah_detik", 3)}
        if a.get("penuh_detik") is not None:
            e["penuh_detik"] = a["penuh_detik"]
            e["hilang_mulai_detik"] = (
                a["hilang_mulai_detik"]
                if a.get("hilang_mulai_detik") is not None
                else a["penuh_detik"]
                + e["hilang_setelah_detik"])
        out.append(e)
    return out


def _label_area(areas, ukuran):
    """(label semua area, label area berbatas pasti). Area berbatas
    pasti menang atas luas perkiraan di tanah yang sama."""
    pasti = np.zeros(ukuran, np.int16)
    for i, a in enumerate(areas, 1):
        if a.get("lunak") is None:
            pasti[(pasti == 0) & a["mask"]] = i
    lab = pasti.copy()
    for i, a in enumerate(areas, 1):
        if a.get("lunak") is not None:
            lab[(lab == 0) & a["mask"]] = i
    return lab, pasti


def render_opsi_c(base_rgb, areas, frame_km, resep=RESEP_TERKUNCI,
                  transisi="zoom-kontinu", sungai_mask=None, sungai_rgba=None,
                  sungai_rgb=SUNGAI_RGB_V4, jalan_rgba=None,
                  label_rgba=None,
                  pin_rgba=None, troop_rgba=None,
                  furniture_rgba=None, chip_rgba=None,
                  subtitle_rgba=None, api=False, scale_bar=False,
                  labels=None, mode_uji=False):
    """Render satu frame peta opsi C di atas base palet v4.

    base_rgb: ndarray HxWx3 (base-map + base-wash palet v4
    sudah menyatu di base; renderer tidak menggrade ulang).
    areas: [{negara, rgb, mask}] mask poligon polity sumber;
    boleh kosong (non-wash) — jalur kompositnya sama persis.
    Layer opsional RGBA HxWx4 digambar persis urutan §1N:
    sungai-jalan (sungai_mask lalu jalan_rgba, layer 4) ->
    pin-kota -> troop-banner -> label -> furniture ->
    chip-tahun -> subtitle. Jalan TIDAK lewat troop_rgba:
    di atas pin saat wash dan di bawah pin saat non-wash
    melanggar §1N (P1-4 review Opus 2026-12-27).
    Mengembalikan dict frame/layer/deklarasi/provenance.
    """
    if subtitle_rgba is not None and not mode_uji:
        raise ValueError(
            "subtitle dibakar di renderer 05 dilarang: "
            "burn-in subtitle pemilik 07-assembly, segmen "
            "05 bersih kecuali pratinjau mode_uji eksplisit "
            "[LOCKED Skipper 2026-12-28 07:03 vonis 3]")
    if api:
        raise ValueError("api dihapus semua [LOCKED Skipper "
                         "2026-12-27]; renderer menolak api")
    if scale_bar:
        raise ValueError("scale bar dicabut [LOCKED "
                         "2026-12-26]; renderer menolak")
    if resep != RESEP_TERKUNCI:
        raise ValueError("resep base %r bukan palet-v4 §1L "
                         "[LOCKED 2026-12-27]" % (resep,))
    if transisi not in TRANSISI_SAH:
        raise ValueError("transisi %r dilarang; zoom kontinu/"
                         "cut saja, crossfade/dissolve FAIL "
                         "(gate_aturan)" % (transisi,))
    if not (isinstance(frame_km, (int, float))
            and not isinstance(frame_km, bool) and frame_km > 0):
        raise ValueError("frame_km wajib angka km zoom kontinu; "
                         "region/tactical bukan kategori frame")
    base = np.asarray(base_rgb, dtype=np.float32)
    if base.ndim != 3 or base.shape[2] != 3:
        raise ValueError("base_rgb wajib HxWx3 palet v4")
    h, w = base.shape[:2]
    areas = _validasi_area(areas)
    for a in areas:
        if a["mask"].shape != (h, w):
            raise ValueError("mask %r %s != frame %s; render "
                             "dari sumber, bukan crop-zoom"
                             % (a["negara"], a["mask"].shape,
                                (h, w)))
    # Geometri mask (lab/band/temu/interior) di-cache: sekuens
    # temporal merender ratusan frame mask sama, alpha saja
    # yang berubah per frame (grammar 30s §1O).
    import hashlib as _hl
    kunci = (_hl.sha256(b"".join(
        a["mask"].tobytes() for a in areas)).hexdigest(),
        h, w, wash_level_dunia(frame_km),
        tuple((a["negara"], a.get("lunak") is not None)
              for a in areas))
    geo = _GEO_CACHE.get(kunci)
    r_border = max(2, round(6 * w / 1920))  # Sonnet 5 border tebal lembut opsi C
    if geo is None:
        lab, pasti = _label_area(areas, (h, w))
        border_masks, interior_masks = {}, {}
        for i, a in enumerate(areas, 1):
            m = lab == i
            interior_masks[a["negara"]] = _erosi(m, r_border + 2)
            if a.get("lunak") is not None:  # perkiraan: tanpa border
                border_masks[a["negara"]] = np.zeros((h, w), bool)
                continue
            band = _dilasi(m, r_border) & ~_erosi(m, r_border)
            border_masks[a["negara"]] = band & \
                ((pasti == 0) | (pasti == i))
        # garis temu per pasangan area, supaya redupnya satu area
        # tidak menghapus garis pasangan lain
        pasangan = {}
        for kiri, kanan, di_kiri, di_kanan in (
                (pasti[:, :-1], pasti[:, 1:],
                 np.s_[:, :-1], np.s_[:, 1:]),
                (pasti[:-1, :], pasti[1:, :],
                 np.s_[:-1, :], np.s_[1:, :])):
            beda = (kiri > 0) & (kanan > 0) & (kiri != kanan)
            lo, hi = np.minimum(kiri, kanan), np.maximum(kiri, kanan)
            for p, q in set(zip(lo[beda].tolist(), hi[beda].tolist())):
                temu = pasangan.setdefault((p, q), np.zeros((h, w), bool))
                kena = beda & (lo == p) & (hi == q)
                temu[di_kiri] |= kena
                temu[di_kanan] |= kena
        temu_band = {} if wash_level_dunia(frame_km) else {
            k: _dilasi(m, r_border) for k, m in pasangan.items()}
        tak_bertuan = lab == 0
        geo = (lab, border_masks, interior_masks, temu_band,
               tak_bertuan)
        if len(_GEO_CACHE) > 8:
            _GEO_CACHE.clear()
        _GEO_CACHE[kunci] = geo
    lab, border_masks, interior_masks, temu_band, tak_bertuan = geo
    frame = base.copy()
    dunia = wash_level_dunia(frame_km)
    for i, a in enumerate(areas, 1):
        m = lab == i
        tint = np.array(a["rgb"], np.float32)
        lunak = a.get("lunak")
        k = (WASH_TINT_TERKUNCI if lunak is None
             else WASH_TINT_PERKIRAAN) * a["alpha"]
        if lunak is not None:
            # tepi lembut; wilayah berbatas pasti tidak ditimpa
            kena = (lunak > 0) & tak_bertuan
            if k and kena.any():
                kk = (k * lunak[kena])[:, None]
                frame[kena] = frame[kena] * (1 - kk) + tint * kk
            continue
        if k:
            frame[m] = frame[m] * (1 - k) + tint * k
        if not dunia and a["alpha"] > 0:
            band = border_masks[a["negara"]]
            tinta = np.array(_tinta_area(a["rgb"]), np.float32)
            frame[band] = frame[band] * (1 - a["alpha"]) \
                + tinta * a["alpha"]
            # anti-gerigi: 1px luar band separuh alpha
            luar = _dilasi(band, 1) & ~band & ~interior_masks[
                a["negara"]]
            k_l = 0.5 * a["alpha"]
            frame[luar] = frame[luar] * (1 - k_l) + tinta * k_l
    temu_gabung = np.zeros((h, w), bool)
    for band in temu_band.values():
        temu_gabung |= band
    if temu_band:
        # garis temu ikut area paling redup dari DUA area yang
        # bersentuhan; alpha 0 = tidak ada border hantu
        kuat = np.zeros((h, w), np.float32)
        for (p, q), band in temu_band.items():
            a_p, a_q = areas[p - 1], areas[q - 1]
            kuat[band] = np.maximum(kuat[band],
                                    min(a_p["alpha"], a_q["alpha"]))
        kena = kuat > 0
        kk = kuat[kena][:, None]
        frame[kena] = frame[kena] * (1 - kk) \
            + np.array(TINTA_GARIS_TEMU, np.float32) * kk
    # Layer 4 sungai-jalan di atas wash, di bawah pin (§1N).
    if sungai_rgba is not None:
        sr = np.asarray(sungai_rgba, dtype=np.float32)
        if sr.shape != (h, w, 4):
            raise ValueError("sungai_rgba != frame RGBA")
        sa = sr[..., 3:4] / 255.0
        frame = frame * (1 - sa) + sr[..., :3] * sa
    if sungai_mask is not None:
        sm = np.asarray(sungai_mask, dtype=bool)
        if sm.shape != (h, w):
            raise ValueError("sungai_mask != frame")
        frame[sm] = np.array(sungai_rgb, np.float32)

    def komposit(frame, nama_layer, layer):
        if layer is None:
            return frame
        rgba = np.asarray(layer, dtype=np.float32)
        if rgba.shape != (h, w, 4):
            raise ValueError("layer %s wajib HxWx4" % nama_layer)
        # campur hanya kotak yang berisi: alpha 0 tidak mengubah piksel,
        # dan lapisan furniture hampir seluruhnya kosong
        isi = rgba[..., 3] != 0
        baris = np.flatnonzero(isi.any(axis=1))
        if not baris.size:
            return frame
        kolom = np.flatnonzero(isi.any(axis=0))
        kotak = (slice(baris[0], baris[-1] + 1),
                 slice(kolom[0], kolom[-1] + 1))
        bagian = rgba[kotak]
        alpha = (bagian[..., 3:4] / 255.0)
        out = frame.copy()
        out[kotak] = frame[kotak] * (1 - alpha) + bagian[..., :3] * alpha
        return out

    frame = komposit(frame, "sungai-jalan", jalan_rgba)
    audit_label = []
    if labels is not None:
        if label_rgba is not None:
            raise ValueError("labels spesifikasi §1H dan "
                             "label_rgba bebas tidak bersamaan; "
                             "label produksi dari font/kota "
                             "terkunci saja")
        label_rgba, audit_label = buat_label_layer(
            labels, (h, w), frame_km)
    # Layer 5-10 RGBA persis urutan §1N.
    for nama_layer, layer in (
            ("pin-kota", pin_rgba), ("troop-banner", troop_rgba),
            ("label", label_rgba), ("furniture", furniture_rgba),
            ("chip-tahun", chip_rgba),
            ("subtitle", subtitle_rgba)):
        frame = komposit(frame, nama_layer, layer)
    return {
        "frame": np.clip(np.round(frame), 0, 255).astype(np.uint8),
        "deklarasi_wash": deklarasi_dari_areas(areas, frame_km),
        "deklarasi_layer": list(URUTAN_LAYER),
        "border_masks": border_masks,
        "interior_masks": interior_masks,
        "garis_temu_mask": temu_gabung,
        "provenance": {
            "renderer": "renderer_opsi_c",
            "resep_base": resep, "frame_km": frame_km,
            "transisi": transisi, "model_wash": WASH_MODEL_TERKUNCI,
            "tint": WASH_TINT_TERKUNCI,
            "border": border_untuk_frame_km(frame_km),
            "garis_temu": garis_temu_untuk_frame_km(frame_km),
            "level_dunia_tint_saja": dunia,
            "negara": [a["negara"] for a in areas],
            "jalan_layer": "sungai-jalan" if jalan_rgba
                           is not None else None,
            "subtitle_terbakar": subtitle_rgba is not None,
            "subtitle_dibakar_di": "07-assembly",
            "mode_uji": bool(mode_uji),
            "mask_status_kunci": "TEST",
            "piksel_garis_temu": int(temu_gabung.sum()),
            "audit_label": audit_label,
        },
    }


def cek_cakupan_tint_mask(mask, nama="wash",
                          maks_lubang_frac=0.002):
    """[pesan FAIL] tint wajib penuh di interior border.

    Tint opsi C 0,20 merata seluruh area (§1M terkunci);
    lubang tertutup di dalam mask = interior tanpa tint
    (temuan Skipper 2026-12-28 "tint wash kok ga penuh":
    mask turunan selisih panel P04 berlubang 9.959px =
    1,87% interior terisi, 16 lubang, terbesar 2.392px).
    Mask dari poligon sumber (Cliopatria TEST) tidak
    berlubang. Ambang 0,2% = angka checker untuk derau
    raster tepi, bukan aturan Skipper. Mask yang memang
    ber-enklave sah wajib dinyatakan, bukan dilonggarkan
    diam-diam.
    """
    m = np.asarray(mask, dtype=bool)
    if m.ndim != 2 or not m.any():
        return ["mask %r kosong/bukan 2D; cakupan tint "
                "NOT MEASURED" % nama]
    try:
        from scipy import ndimage
    except ImportError:
        import ndimage_np as ndimage
    lab, k = ndimage.label(~m)
    tepi = set(np.unique(np.concatenate(
        [lab[0], lab[-1], lab[:, 0], lab[:, -1]])).tolist())
    lubang = [int((lab == i).sum()) for i in range(1, k + 1)
              if i not in tepi]
    total = sum(lubang)
    interior = int(m.sum()) + total
    frac = total / interior if interior else 0.0
    if frac > maks_lubang_frac:
        return ["wash %r tint tidak penuh: lubang interior "
                "%dpx (%.2f%% interior, %d lubang, terbesar "
                "%dpx) tanpa tint 0,20; pakai mask poligon "
                "sumber, bukan mask turunan selisih panel "
                "(§1M tint merata)"
                % (nama, total, 100 * frac, len(lubang),
                   max(lubang) if lubang else 0)]
    return []


def cek_piksel_opsi_c(frame_rgb, base_rgb, areas,
                      sungai_mask=None, label_rgba=None,
                      frame_km=None, jalan_rgba=None):
    """[pesan FAIL] deklarasi opsi C vs piksel hasil render.

    Interior (erosi melewati border, di luar sungai/label):
    piksel wajib blend tint 0,20 pigmen deklarasi di atas
    base. Border luar: median piksel dekat tinta warna area.
    Garis temu >=2 area berdampingan: wajib ada dan median
    pikselnya tinta gelap netral bersama. Label alpha penuh
    wajib utuh di atas wash (tidak tertimpa tint/border).
    """
    frame = np.asarray(frame_rgb, dtype=np.float32)
    base = np.asarray(base_rgb, dtype=np.float32)
    if frame.shape != base.shape or frame.ndim != 3:
        return ["frame/base piksel tidak seukuran; bukti piksel "
                "opsi C NOT MEASURED"]
    h, w = frame.shape[:2]
    try:
        areas = _validasi_area(areas)
    except ValueError as e:
        return [str(e)]
    for a in areas:
        if a["mask"].shape != (h, w):
            return ["mask %r != frame; bukti piksel NOT MEASURED"
                    % a["negara"]]
    lab, pasti = _label_area(areas, (h, w))
    bebas = np.ones((h, w), bool)
    if sungai_mask is not None:
        bebas &= ~np.asarray(sungai_mask, dtype=bool)
    if jalan_rgba is not None:
        bebas &= np.asarray(jalan_rgba)[..., 3] == 0
    if label_rgba is not None:
        bebas &= np.asarray(label_rgba)[..., 3] == 0
    r_border = max(2, round(6 * w / 1920))  # Sonnet 5 border tebal lembut opsi C
    galat = []
    for i, a in enumerate(areas, 1):
        m = lab == i
        lunak = a.get("lunak")
        if lunak is not None:  # perkiraan: tint mengikuti tepi lembut
            isi = m & (pasti == 0) & bebas
            if isi.sum() < 50:
                galat.append("wash %r perkiraan terukur %d px < 50; tint "
                             "NOT MEASURED" % (a["negara"], int(isi.sum())))
                continue
            k = (WASH_TINT_PERKIRAAN * lunak[isi])[:, None]
            harap = base[isi] * (1 - k) + np.array(
                a["rgb"], np.float32) * k
            med = float(np.median(np.abs(frame[isi] - harap)))
            if med > 2.0:
                galat.append("wash %r perkiraan piksel bukan tint lembut: "
                             "median |selisih| %.1f" % (a["negara"], med))
            continue
        galat += cek_cakupan_tint_mask(m, a["negara"])
        interior = _erosi(m, r_border + 2) & bebas
        if interior.sum() < 50:
            galat.append("wash %r interior terukur %d px < 50; "
                         "tint 0,20 NOT MEASURED"
                         % (a["negara"], int(interior.sum())))
        else:
            harap = base[interior] * (1 - WASH_TINT_TERKUNCI) \
                + np.array(a["rgb"], np.float32) \
                * WASH_TINT_TERKUNCI
            selisih = np.abs(frame[interior] - harap)
            med = float(np.median(selisih))
            p95 = float(np.percentile(selisih, 95))
            if med > 2.0 or p95 > 6.0:
                galat.append(
                    "wash %r piksel interior bukan tint 0,20 "
                    "opsi C: median |selisih| %.1f p95 %.1f "
                    "dari blend deklarasi di atas base (§1M)"
                    % (a["negara"], med, p95))
        band = (_dilasi(m, r_border) & ~_erosi(m, r_border)
                & ((pasti == 0) | (pasti == i)) & bebas)
        if wash_level_dunia(frame_km):
            dalam = band & m
            if dalam.sum() >= 20:
                harap = base[dalam] * (1 - WASH_TINT_TERKUNCI) \
                    + np.array(a["rgb"], np.float32) \
                    * WASH_TINT_TERKUNCI
                med = float(np.median(
                    np.abs(frame[dalam] - harap)))
                if med > 2.0:
                    galat.append(
                        "wash %r level dunia frame_km %r ada "
                        "border: piksel tepi bukan tint 0,20 "
                        "saja, median |selisih| %.1f; dunia "
                        "tanpa border (§1M [LOCKED 18:41])"
                        % (a["negara"], frame_km, med))
            continue
        if band.sum() < 20:
            galat.append("wash %r border terukur %d px < 20; "
                         "border tebal NOT MEASURED"
                         % (a["negara"], int(band.sum())))
        else:
            tinta = np.array(_tinta_area(a["rgb"]), np.float32)
            jarak = np.abs(frame[band] - tinta).mean(axis=1)
            if float(np.median(jarak)) > 12.0:
                galat.append(
                    "wash %r piksel border bukan tinta warna "
                    "area %s: median jarak %.1f (opsi C "
                    "border tebal §1M)"
                    % (a["negara"], list(_tinta_area(a["rgb"])),
                       float(np.median(jarak))))
    if len(areas) >= 2 and not wash_level_dunia(frame_km):
        temu = np.zeros((h, w), bool)
        beda = (pasti[:, :-1] > 0) & (pasti[:, 1:] > 0) \
            & (pasti[:, :-1] != pasti[:, 1:])
        temu[:, :-1] |= beda
        temu[:, 1:] |= beda
        beda = (pasti[:-1, :] > 0) & (pasti[1:, :] > 0) \
            & (pasti[:-1, :] != pasti[1:, :])
        temu[:-1, :] |= beda
        temu[1:, :] |= beda
        if temu.any():
            band = _dilasi(temu, r_border) & bebas
            px = frame[band]
            netral_gelap = (px.max(axis=1) - px.min(axis=1) <= 45) \
                & (px.mean(axis=1) <= 110)
            if float(netral_gelap.mean()) < 0.8:
                galat.append(
                    "garis temu piksel bukan satu border "
                    "bersama tinta gelap netral: hanya %.0f%% "
                    "piksel band gelap-netral, dua tinta "
                    "berdampingan dilarang (§1M opsi C)"
                    % (100 * float(netral_gelap.mean()),))
    if label_rgba is not None:
        rgba = np.asarray(label_rgba, dtype=np.float32)
        penuh = rgba[..., 3] >= 250
        if penuh.any():
            selisih = np.abs(frame[penuh] - rgba[..., :3][penuh])
            if float(np.median(selisih)) > 2.0:
                galat.append("label tertimpa wash: median "
                             "|selisih| piksel label %.1f; "
                             "label di atas wash §1N"
                             % float(np.median(selisih)))
    return galat


# --- Label terkunci §1H: font raw-asset typography, kota data
# terkunci environment result/kota (87 entri, 78 nama unik).
import json as _json
import os as _os

_AKAR_SKILL = _os.path.normpath(_os.path.join(
    _os.path.dirname(_os.path.abspath(__file__)),
    "..", "..", "..", ".."))
FONT_TERKUNCI = {
    "cormorant-sc": _os.path.join(
        _AKAR_SKILL, "03-raw-asset", "typography", "result",
        "font", "cormorant-sc", "CormorantSC-SemiBold.ttf"),
    "cormorant-sc-medium": _os.path.join(
        _AKAR_SKILL, "03-raw-asset", "typography", "result",
        "font", "cormorant-sc", "CormorantSC-Medium.ttf"),
    "italianno": _os.path.join(
        _AKAR_SKILL, "03-raw-asset", "typography", "result",
        "font", "italianno", "Italianno-Regular.ttf"),
}
# kelas: (font, ukuran@2000km, min, max, rgb, alpha, track)
KELAS_LABEL_1H = {
    "negara": ("cormorant-sc", 40, 34, 44, (74, 58, 40), 235, 0.18),
    "kota-penting": ("cormorant-sc", 44, 40, 48, (62, 44, 28), 255, 0.0),
    "kota-cerita": ("italianno", 56, 52, 60, (112, 96, 78), 205, 0.0),  # Sonnet 1/3 sekunder abu pudar
    "kota-tambahan": ("italianno", 48, 46, 50, (128, 110, 88), 190, 0.0),
    "geografi": ("cormorant-sc-medium", 28, 26, 30, (120, 95, 60), 185, 0.25),
    "pegunungan": ("cormorant-sc-medium", 28, 26, 30, (120, 95, 60), 185, 0.25),
    "sungai": ("italianno", 43, 40, 46, (92, 96, 82), 245, 0.0),
    "laut": ("cormorant-sc-medium", 34, 32, 36, (92, 96, 82), 255, 0.35),
    "danau": ("cormorant-sc-medium", 28, 26, 36, (92, 96, 82), 255, 0.25),
}
_PERAN_KELAS = {"penting": "kota-penting", "cerita": "kota-cerita",
                "tambahan": "kota-tambahan"}
_kota_cache = None


def kota_terkunci():
    """{nama: peran} dari data kota terkunci raw-asset."""
    global _kota_cache
    if _kota_cache is None:
        path = _os.path.join(
            _AKAR_SKILL, "03-raw-asset", "environment", "result",
            "kota",
            "20261226-umum-environment-kota-koordinat-zoom-kontinu.json")
        data = _json.load(open(path, encoding="utf-8"))
        kota = {}
        for level in ("region", "tactical"):
            for wilayah in data[level].values():
                for nama, _lon, _lat, peran in wilayah["kota"]:
                    kota.setdefault(nama, peran)
        import fakta_peta
        for nama, k in fakta_peta.data()["kota"].items():
            # fakta peta lebih baru dari data zoom kontinu: peran
            # fakta menang (Kowalski auto 2027-01-01)
            kota[nama] = k["peran"]
        _kota_cache = kota
    return _kota_cache


def peran_juga(nama):
    """Peran lain yang masih sah: kota yang sama bisa berperan beda antar
    episode (data fakta peta `peran_juga`)."""
    import fakta_peta
    return fakta_peta.data()["kota"].get(nama, {}).get("peran_juga") or []


def cek_peran_kota(labels):
    """[pesan] nama kota di luar data terkunci atau kelasnya tidak
    cocok perannya. Satu fungsi untuk adapter (sebelum render) dan
    layer label."""
    kota, salah = kota_terkunci(), []
    for lab in labels or []:
        kelas = str(lab.get("kelas") or "").lower()
        teks = str(lab.get("teks") or "").strip()
        if not kelas.startswith("kota-"):
            continue
        peran = kota.get(teks)
        if peran is None:
            salah.append("kota %r tidak ada di data kota terkunci (%d "
                         "entri); label kota dari raw asset terkunci saja: "
                         "tambah dulu kotanya, dengan sumber, di data "
                         "fakta peta" % (teks, len(kota)))
        elif peran not in _PERAN_KELAS:
            salah.append("kota %r: peran %r di data kota tidak dikenal "
                         "(isi penting/cerita/tambahan)" % (teks, peran))
        elif kelas not in [_PERAN_KELAS[p]
                           for p in [peran] + peran_juga(teks)]:
            salah.append("kota %r peran terkunci %r, kelas label wajib %r "
                         "(§1H)" % (teks, peran, _PERAN_KELAS[peran]))
    return salah


def ukuran_label_1h(kelas, frame_km):
    """Ukuran dynamic §1H: clamp(min,max,base@(2000/frame_km)^0,18)."""
    _f, base, lo, hi, _rgb, _a, _t = KELAS_LABEL_1H[kelas]
    return int(round(max(lo, min(hi, base * (2000.0 / frame_km) ** 0.18))))


def buat_label_layer(labels, shape, frame_km):
    """Layer label RGBA dari spesifikasi terkunci §1H.

    labels: [{kelas, teks, xy:(x,y)}]. Font hanya file terkunci
    typography result/font (Cormorant SC/Italianno), ukuran
    dynamic §1H dari frame_km, kelas kota wajib nama ada di
    data kota terkunci dengan peran cocok kelasnya, sungai
    wajib "Nama R.". Chip/kotak/sans tidak punya jalur masuk.
    Mengembalikan (rgba ndarray, audit list per label).
    """
    from PIL import Image, ImageDraw, ImageFont
    h, w = shape
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    audit = []
    for lab in labels or []:
        kelas = str(lab.get("kelas") or "").lower()
        teks = str(lab.get("teks") or "").strip()
        if kelas not in KELAS_LABEL_1H or not teks:
            raise ValueError("label %r kelas %r tidak dikenal "
                             "§1H %s" % (teks, kelas,
                                         sorted(KELAS_LABEL_1H)))
        salah = cek_peran_kota([lab])
        if salah:
            raise ValueError(salah[0])
        if kelas == "sungai" and not teks.endswith(" R."):
            raise ValueError("label sungai %r wajib format "
                             "\"Nama R.\" (§1H)" % teks)
        font_nama, _b, _lo, _hi, rgb, alpha, track = \
            KELAS_LABEL_1H[kelas]
        path = FONT_TERKUNCI[font_nama]
        if not _os.path.isfile(path):
            raise ValueError("font terkunci %s tidak ditemukan; "
                             "label NOT MEASURED" % path)
        if lab.get("tinta") == "gelap":
            # Nama kota penting/lokal tinta gelap ala 30s;
            # warna = kelas kota-penting §1H, halo tetap.
            rgb, alpha = KELAS_LABEL_1H["kota-penting"][4:6]
        elif lab.get("tinta") == "alam":
            # Nama alam: kontras >= 4,5 di atas peta (label_alam).
            rgb = (46, 62, 64) if kelas in ("laut", "danau", "sungai") \
                else (80, 58, 32)
            alpha = 255
        ukuran = ukuran_label_1h(kelas, frame_km)
        font = ImageFont.truetype(path, ukuran)
        x, y = lab["xy"]
        tampil = teks.upper() if kelas in (
            "negara", "geografi", "pegunungan", "laut",
            "danau") else teks
        # Halo label kota 1px: halo krem 2px membuat font
        # kota terlihat lebih tebal/terang saat fade
        # dibanding klip 30s (Skipper 2026-12-28 11:08).
        _halo_w = 1 if kelas.startswith("kota-") else 2
        if track:
            lebar = sum(draw.textlength(c, font=font)
                        for c in tampil) \
                + track * ukuran * max(0, len(tampil) - 1)
            cx = x - lebar / 2
            for c in tampil:
                draw.text((cx, y), c, font=font,
                          fill=rgb + (alpha,), anchor="lm",
                          stroke_width=_halo_w,
                          stroke_fill=(248, 235, 203, 200))
                cx += draw.textlength(c, font=font) \
                    + track * ukuran
        else:
            draw.text((x, y), tampil, font=font,
                      fill=rgb + (alpha,), anchor="mm",
                      stroke_width=_halo_w,
                      stroke_fill=(248, 235, 203, 200))
        audit.append({"kelas": kelas, "teks": teks,
                      "font": font_nama, "ukuran_px": ukuran,
                      "sumber_font": _os.path.relpath(path, _AKAR_SKILL)
                      .replace(_os.sep, "/")})
    return np.asarray(layer), audit
