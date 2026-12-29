#!/usr/bin/env python3
"""Legend war/micro dari dua lapis terkunci (environment-rules §1A):
plakat kosong + isi. Bentuk swatch, garis, letak, dan ukuran huruf
diambil dari lapis isi terkunci; nama dan warnanya dari plan. Muncul
sebentar sesudah potongan war/micro lalu memudar, tidak pernah tetap.
Satu definisi untuk gate 04, adapter, dan renderer 05."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(HERE, "..", "..", "result", "furniture",
                 "20261226-umum-environment-furniture-legend-%s-alpha.png")
FONT = os.path.join(HERE, "..", "..", "..", "typography", "result", "font",
                    "italianno", "Italianno-Regular.ttf")
REF = ["furniture/" + os.path.basename(F % n)
       for n in ("plakat-kosong", "isi")]
MAKS_ENTRI = 2                       # plakat terkunci muat dua baris
MULAI, LAMA, PUDAR = 0.3, 4.0, 0.5   # [TEST pending Skipper], detik
LAMA_MAKS = 6.0                      # "sebentar", bukan tetap [TEST]
# piksel kanvas terkunci 2048x1152
BARIS = ((919, 929), (1003, 1009))   # tengah swatch, garis dasar huruf
SWATCH = (75, 972, 180, 1036)
GARIS = (44, 1058, 412, 1072)
TEKS_X, TEKS_KANAN, HURUF, HURUF_MIN = 198, 396, 61, 44
TINTA = (74, 44, 20)


def entri_legend(beat):
    """Objek furniture legend beat, atau None."""
    for f in beat.get("furniture") or []:
        if isinstance(f, dict) and f.get("jenis") == "legend":
            return f
        if f == "legend":
            return {"jenis": "legend"}
    return None


def kurang_legend(beat):
    """[pesan] legend yang belum bisa digambar. Hanya untuk simbol
    tampil yang tidak berlabel sendiri: blok pasukan beat ini."""
    leg = entri_legend(beat)
    if leg is None:
        return []
    ada = {p.get("pihak") for p in beat.get("pasukan") or []
           if isinstance(p, dict) and p.get("wujud") == "blok"}
    isi = leg.get("entri")
    if not isinstance(isi, list) or not 1 <= len(isi) <= MAKS_ENTRI:
        return ["legend.entri wajib 1-%d {pihak, teks}" % MAKS_ENTRI]
    out = ["legend.entri %r: pihak tanpa blok pasukan di beat ini atau "
           "teks kosong" % (e,) for e in isi
           if not (isinstance(e, dict) and e.get("pihak") in ada
                   and str(e.get("teks") or "").strip())]
    lama = leg.get("durasi_detik", LAMA)
    if not isinstance(lama, (int, float)) or not 1 <= lama <= LAMA_MAKS:
        out.append("legend.durasi_detik %r di luar 1-%g detik; legend "
                   "tidak pernah tetap" % (lama, LAMA_MAKS))
    return out


def gambar_legend(entri, ukuran=(1920, 1080)):
    """entri [{teks, warna_rgb}] -> RGBA seukuran layar."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFont
    plakat = Image.open(F % "plakat-kosong").convert("RGBA")
    isi = Image.open(F % "isi").convert("RGBA")
    out = plakat.copy()
    out.alpha_composite(isi.crop(GARIS), GARIS[:2])
    s = np.asarray(isi.crop(SWATCH)).astype(float)
    terang = s[..., :3].mean(-1)
    acuan = np.median(terang[s[..., 3] > 200])
    d = ImageDraw.Draw(out)
    geser = 0 if len(entri) > 1 else (BARIS[1][0] - BARIS[0][0]) // 2
    for e, (yc, dasar) in zip(entri, BARIS):
        # tekstur cat air swatch terkunci, warna pihak
        beda = (terang - acuan)[..., None]
        rgb = np.clip(np.array(e["warna_rgb"], float) * 0.8 + 255 * 0.2
                      + beda, 0, 255)
        sw = Image.fromarray(np.dstack([rgb, s[..., 3]]).astype(np.uint8),
                             "RGBA")
        out.alpha_composite(sw, (SWATCH[0], yc + geser - sw.height // 2))
        px = HURUF
        while px >= HURUF_MIN:
            f = ImageFont.truetype(FONT, px)
            if TEKS_X + f.getlength(e["teks"]) <= TEKS_KANAN:
                break
            px -= 1
        else:
            raise ValueError("nama legend %r terlalu panjang untuk plakat"
                             % e["teks"])
        d.text((TEKS_X, yc + geser + 16), e["teks"], font=f, anchor="ls",
               fill=TINTA + (255,))
    return out.resize(ukuran, Image.LANCZOS)


def alpha_legend(t, mulai, lama):
    """0..1 pada detik t: muncul, tampil, memudar."""
    return max(0.0, min(1.0, (t - mulai) / PUDAR,
                        (mulai + lama - t) / PUDAR))
