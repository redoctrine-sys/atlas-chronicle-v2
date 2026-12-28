#!/usr/bin/env python3
"""Validasi + gambar ikon peta (ship, shield, panah-gerak) untuk
renderer sah: beat still (render_frame_peta) dan sekuens kontinu
(grammar_temporal_30s). Aturan dirumahkan di modul *_pakai 03;
di sini hanya dipanggil dan digambar. Ukuran = frac x tinggi
frame."""
import os
import pathlib
import sys

import numpy as np
from PIL import Image, ImageDraw

_HERE = pathlib.Path(__file__).resolve()
_ROOT = _HERE.parents[5]
_RAW = _HERE.parents[4] / "03-raw-asset"
for _k in ("ship", "panah-gerak", "shield"):
    sys.path.insert(0, str(_RAW / _k / "creator" / "scripts"))
sys.path.insert(0, str(_HERE.parent))
from panah_pakai import JENIS as JENIS_PANAH  # noqa: E402
from panah_pakai import validasi_jumlah, validasi_panah  # noqa: E402
from shield_pakai import KREDIT, validasi_shield  # noqa: E402
from ship_pakai import titik, validasi_kapal  # noqa: E402
from war_anim import _draw_arrow_gradasi  # noqa: E402

JENIS_IKON = ("kapal", "shield") + JENIS_PANAH
# Tebal badan panah resep terkunci di 1080p (w1 war_anim).
W1_RESEP = 14.0
SS = 2


def validasi_ikon(items, vo, zoom_jenis):
    """-> daftar galat; items entri beat (aset = path file)."""
    if not isinstance(items, list):
        return ["ikon bukan list"]
    galat = []
    for it in items:
        jenis = it.get("jenis") if isinstance(it, dict) else None
        v = it.get("vo") if isinstance(it, dict) else None
        v = v or vo
        if jenis == "kapal":
            galat += validasi_kapal(it, v, zoom_jenis, aset_field="aset")
        elif jenis == "shield":
            galat += validasi_shield(it, v, zoom_jenis,
                                     pasukan=it.get("pasukan") or (),
                                     aset_field="aset")
        elif jenis in JENIS_PANAH:
            galat += validasi_panah(it, v, zoom_jenis,
                                    kontak=it.get("kontak") is True,
                                    aset_field="aset")
        else:
            galat.append("ikon jenis %r tidak dikenal" % jenis)
    return galat + validasi_jumlah(items)


def titik_ikon(it):
    """Semua lonlat satu ikon (kapal armada / rute / satu)."""
    if it["jenis"] == "kapal":
        return titik(it)
    if it["jenis"] == "shield":
        return [it["lonlat"]]
    return list(it["rute"])


def _path(p):
    if os.path.isabs(p):
        return p
    return str(_ROOT / p) if p.startswith("skill/") else p


def muat(items):
    """Sprite PNG terkunci ber-alpha (panah digambar resep)."""
    out = {}
    for it in items:
        if it["jenis"] in ("kapal", "shield") and it["aset"] not in out:
            im = Image.open(_path(it["aset"])).convert("RGBA")
            if any(im.getpixel(c)[3] for c in (
                    (0, 0), (im.width - 1, 0), (0, im.height - 1),
                    (im.width - 1, im.height - 1))):
                raise ValueError("ikon %s alpha sudut tidak bersih"
                                 % it["aset"])
            out[it["aset"]] = im
    return out


def _rapat(P, n=160):
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, P[:, 0]),
                     np.interp(t, d, P[:, 1])], 1)


def gambar(layer, items, xy, sprite, t=None):
    """Tempel ikon ke layer RGBA. xy[i] = daftar titik px ikon i.
    Panah dulu, kapal/shield di atasnya."""
    W, H = layer.size
    info = []
    urut = sorted(range(len(items)),
                  key=lambda i: items[i]["jenis"] not in JENIS_PANAH)
    for i in urut:
        it, pts = items[i], xy[i]
        jenis = it["jenis"]
        if jenis in JENIS_PANAH:
            frac = 1.0
            if t is not None and it.get("mulai_detik") is not None:
                frac = min(1.0, max(0.0, (t - it["mulai_detik"])
                                    / max(it.get("durasi_detik") or 1.0,
                                          1e-6)))
            if frac <= 0:
                continue
            S = SS * (H / 1080) * (it["lebar_frac"] * 1080 / W1_RESEP)
            besar = Image.new("RGBA", (W * SS, H * SS))
            rgb = tuple(int(c) for c in it["warna_rgb"])
            _draw_arrow_gradasi(
                ImageDraw.Draw(besar, "RGBA"),
                _rapat(np.asarray(pts, float) * SS), frac, rgb,
                tuple(int(c * 0.6) for c in rgb), 1.0,
                jenis[len("panah-"):], S)
            layer.alpha_composite(besar.resize((W, H), Image.LANCZOS))
            info.append({"jenis": jenis,
                         "lebar_px": round(it["lebar_frac"] * H, 1),
                         "schematic": it.get("schematic",
                                             it.get("skematik"))})
            continue
        im = sprite[it["aset"]]
        tinggi = max(1, round(it["tinggi_frac"] * H))
        im = im.resize((max(1, round(im.width * tinggi / im.height)),
                        tinggi), Image.LANCZOS)
        for x, y in pts:
            x0 = round(x - im.width / 2)
            y0 = round(y - im.height / 2)
            a, b = max(0, x0), max(0, y0)
            c, d = min(W, x0 + im.width), min(H, y0 + im.height)
            if c > a and d > b:
                layer.alpha_composite(
                    im.crop((a - x0, b - y0, c - x0, d - y0)), (a, b))
        info.append({"jenis": jenis, "tinggi_px": tinggi,
                     "jumlah": len(pts),
                     "kredit": KREDIT.get(it.get("sumber_coa"))
                     if jenis == "shield" else None})
    return info
