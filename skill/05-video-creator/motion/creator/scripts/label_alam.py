"""Nama laut, gurun, pegunungan, dan wilayah di tiap level zoom.

Aturan: environment-rules "Cek fakta peta dan label alam" butir 5
(Skipper 2026-12-29 12:06 WIB: "labelling laut, arabia, gurun,
pengungunan ini ada catcat entah kurang jelas atau tidak muncul pada
level level zoom"). Hanya beat ber-`data_blok.label_alam: true`; model
prolog terkunci tidak lewat sini.

Tempat nama dihitung per level zoom (tiap panel langkah) dari bagian
alam yang terlihat, sesudah kota dan plakat negara ditata. Nama yang
tempat lamanya masih sah di level berikut tidak dipindah; yang pindah
padam dulu lalu muncul lagi. Koordinat dari data fakta peta.
"""
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
    "03-raw-asset", "environment", "creator", "scripts")))
import fakta_peta  # noqa: E402
from renderer_opsi_c import buat_label_layer  # noqa: E402

SEL = 8
SPAN_MAKS = 130.0      # di atas ini label samudra dunia yang bekerja
LUAS_MIN = 0.02        # bagian frame supaya nama wajib [TEST]
KONTRAS_MIN = 4.5      # WCAG teks ke latar [TEST]
TEPI = 26
URUT = {"laut": 0, "danau": 0, "pegunungan": 1, "gurun": 2, "wilayah": 3}
# Bagian minimal kotak nama yang jatuh di bentuk alamnya.
MUAT = {"laut": 0.9, "danau": 0.9, "pegunungan": 0.5, "gurun": 0.6,
        "wilayah": 0.55}
_sprite = {}


def _lum(rgb):
    v = np.asarray(rgb, float)[..., :3] / 255
    v = np.where(v <= 0.03928, v / 12.92, ((v + 0.055) / 1.055) ** 2.4)
    return v @ np.array([0.2126, 0.7152, 0.0722])


def kontras(a, b):
    a, b = _lum(a), _lum(b)
    return (np.maximum(a, b) + 0.05) / (np.minimum(a, b) + 0.05)


def sprite(teks, kelas, frame_km, baris=1, skala=1.0, sudut=0.0):
    kunci = (teks, kelas, round(frame_km / 40), baris, skala,
             round(sudut, 1))
    if kunci not in _sprite:
        kata = teks.split(" ")
        potong = [teks] if baris == 1 or len(kata) < 2 else \
            [" ".join(kata[:-1]), kata[-1]]
        bagian = []
        for p in potong:
            layer, _ = buat_label_layer(
                [{"kelas": kelas, "teks": p, "xy": (600, 80),
                  "tinta": "alam"}], (160, 1200), frame_km)
            im = Image.fromarray(layer)
            bagian.append(im.crop(im.getbbox()))
        w = max(b.width for b in bagian)
        im = Image.new("RGBA", (w, sum(b.height for b in bagian)
                                + 6 * (len(bagian) - 1)))
        y = 0
        for b in bagian:
            im.paste(b, ((w - b.width) // 2, y))
            y += b.height + 6
        if skala != 1:
            im = im.resize((round(im.width * skala),
                            round(im.height * skala)), Image.LANCZOS)
        if sudut:
            im = im.rotate(-sudut, expand=True, resample=Image.BICUBIC)
        _sprite[kunci] = im
    return _sprite[kunci]


def _jejak(im):
    w, h = max(1, round(im.width / SEL)), max(1, round(im.height / SEL))
    a = np.asarray(im.getchannel("A").resize((w, h), Image.BOX)) > 12
    out = np.zeros((h + 2, w + 2), bool)
    for dy in range(3):
        for dx in range(3):
            out[dy:dy + h, dx:dx + w] |= a
    return out


def _geser(peta_f, bentuk, jejak):
    """Jumlah sel peta di bawah jejak untuk tiap posisi kiri-atas."""
    h, w = bentuk
    J = np.fft.rfft2(jejak[::-1, ::-1].astype(float), (2 * h, 2 * w))
    r = np.fft.irfft2(peta_f * J, (2 * h, 2 * w))
    jh, jw = jejak.shape
    return r[jh - 1:h, jw - 1:w]


def _f(peta):
    h, w = peta.shape
    return np.fft.rfft2(peta.astype(float), (2 * h, 2 * w))


def _bentuk(lingkar, bbox, ukuran):
    w, h = ukuran[0] // SEL, ukuran[1] // SEL
    im = Image.new("L", (w, h))
    ImageDraw.Draw(im).polygon(
        [tuple(np.clip(fakta_peta.ke_px(lo, max(-80, min(80, la)), bbox,
                                        (w, h)), -9e4, 9e4))
         for lo, la in lingkar], fill=1)
    return np.asarray(im) > 0


def _sumbu(v):
    """Sudut sumbu panjang bentuk yang terlihat, derajat layar."""
    ys, xs = np.nonzero(v)
    c = np.cov(np.vstack((xs, ys)))
    s = math.degrees(0.5 * math.atan2(2 * c[0, 1], c[0, 0] - c[1, 1]))
    return (s + 90) % 180 - 90


def _pilihan(a, v):
    s = _sumbu(v)
    if a["kelas"] == "pegunungan":
        s = max(-55.0, min(55.0, s))
        return [(1, s, 1.0), (1, s, 0.85), (1, s * 0.6, 0.85),
                (1, 0.0, 0.85), (2, 0.0, 0.85)]
    out = [(1, 0.0, 1.0), (2, 0.0, 1.0), (1, 0.0, 0.8), (2, 0.0, 0.8)]
    if a["jenis"] in ("laut", "danau"):
        out.append((1, max(-75.0, min(75.0, s)), 0.8))
    return out


class LabelAlam:
    """Rencana satu beat: level[] dan pencampur per frame."""

    def __init__(self, beat, panel, base_ims, ukuran, tata_pada):
        """tata_pada(e) -> (bbox, span, frame_km, kotak keras[],
        alpha jalan+sungai atau None)."""
        self.ukuran = ukuran
        self.level = []
        self.dasar = sorted(
            ((p["span_deg"], p["bbox"], im, fakta_peta.peta_laut(im))
             for p, im in zip(panel, base_ims)
             if p["span_deg"] <= SPAN_MAKS), key=lambda x: x[0])
        a, b = panel[0]["span_deg"], panel[-1]["span_deg"]
        if abs(a - b) < 1e-6:
            titik = [0.0, 1.0]
        else:
            titik = sorted({min(1.0, max(0.0, math.log(
                a / p["span_deg"]) / math.log(a / b))) for p in panel})
        lama = {}
        for e in titik:
            if a * (b / a) ** e > SPAN_MAKS:
                continue
            bbox, span, km, kotak, garis = tata_pada(e)
            isi, hilang, sempit = self._tata(bbox, km, kotak, garis, lama)
            lama = {i["teks"]: i for i in isi}
            self.level.append({"e": e, "span": span, "isi": isi,
                               "hilang": hilang, "sempit": sempit})

    def _latar(self, bbox):
        """(laut bool, rgb) pada kisi SEL dari panel terhalus."""
        w, h = self.ukuran[0] // SEL, self.ukuran[1] // SEL
        rgb = np.zeros((h, w, 3), np.uint8)
        laut = np.zeros((h, w), bool)
        isi = np.zeros((h, w), bool)
        X = np.arange(w) + 0.5
        for _s, b, im, L in self.dasar:
            lo = bbox[0] + X / w * (bbox[2] - bbox[0])
            la = np.array([fakta_peta.ke_lonlat(0, y + 0.5, bbox,
                                                (w, h))[1]
                           for y in range(h)])
            px = ((lo - b[0]) / (b[2] - b[0]) * im.width).astype(int)
            py = np.array([fakta_peta.ke_px(b[0], v, b, im.size)[1]
                           for v in la]).astype(int)
            ok = ((py >= 0) & (py < im.height))[:, None] \
                & ((px >= 0) & (px < im.width))[None, :] & ~isi
            yy = np.clip(py, 0, im.height - 1)
            xx = np.clip(px, 0, im.width - 1)
            kecil = np.asarray(im)[yy][:, xx]
            rgb[ok] = kecil[ok]
            laut[ok] = L[yy][:, xx][ok]
            isi |= ok
        return laut, rgb

    def _tata(self, bbox, km, kotak, garis, lama):
        W, H = self.ukuran
        w, h = W // SEL, H // SEL
        laut, rgb = self._latar(bbox)
        keras = np.zeros((h, w), bool)
        keras[:TEPI // SEL] = keras[-(TEPI // SEL):] = True
        keras[:, :TEPI // SEL] = keras[:, -(TEPI // SEL):] = True
        for x0, y0, x1, y1 in kotak:
            keras[max(0, int(y0 // SEL)):max(0, int(-(-y1 // SEL))),
                  max(0, int(x0 // SEL)):max(0, int(-(-x1 // SEL)))] = True
        lunak = np.zeros((h, w), bool) if garis is None else \
            np.asarray(Image.fromarray(garis).resize(
                (w, h), Image.BOX)) > 40
        fl = _f(lunak)
        calon, sempit = [], {}
        for a in fakta_peta.data()["alam"]:
            v = _bentuk(a["lingkar"], bbox, self.ukuran)
            v &= laut if a["jenis"] in ("laut", "danau") else ~laut
            if v.mean() >= LUAS_MIN * 0.5:
                calon.append((URUT[a["jenis"]], -v.mean(), a, v))
            elif v.any():
                sempit[a["teks"]] = round(float(v.mean()), 4)
        calon.sort(key=lambda c: c[:2])
        isi, hilang = [], []
        for _u, luas, a, v in calon:
            ys, xs = np.nonzero(v)
            tengah = (xs.mean(), ys.mean())
            fv, fk = _f(v), _f(keras)
            dulu = lama.get(a["teks"])
            urut = _pilihan(a, v)
            if dulu:
                urut.insert(0, dulu["bentuk"])
            dapat = None
            for bentuk in urut:
                im = sprite(a["teks"], a["kelas"], km, bentuk[0],
                            bentuk[2], bentuk[1])
                j = _jejak(im)
                if j.shape[0] >= h or j.shape[1] >= w:
                    continue
                n = j.sum()
                muat = _geser(fv, v.shape, j) / n
                bebas = _geser(fk, v.shape, j) < 0.5
                nabrak = _geser(fl, v.shape, j) / n
                Y, X = np.mgrid[0:muat.shape[0], 0:muat.shape[1]]
                X = X + j.shape[1] / 2
                Y = Y + j.shape[0] / 2
                sah = bebas & (muat >= MUAT[a["jenis"]])
                if bentuk is urut[0] and dulu:
                    x, y = fakta_peta.ke_px(*dulu["lonlat"], bbox,
                                            (w, h))
                    sah &= np.hypot(X - x, Y - y) < 1.5
                if not sah.any():
                    continue
                nilai = np.where(sah, muat - 1.6 * nabrak - 0.5 * np.hypot(
                    X - tengah[0], Y - tengah[1]) / w, -9)
                k = np.unravel_index(nilai.argmax(), nilai.shape)
                dapat = (bentuk, float(X[k]), float(Y[k]), im, j)
                if nabrak[k] > 0.12 and bentuk is not urut[-1] \
                        and not dulu:
                    continue
                break
            if dapat is None:
                if -luas >= LUAS_MIN:
                    hilang.append(a["teks"])
                else:
                    sempit[a["teks"]] = round(float(-luas), 4)
                continue
            bentuk, x, y, im, j = dapat
            y0, x0 = round(y - j.shape[0] / 2), round(x - j.shape[1] / 2)
            keras[y0:y0 + j.shape[0], x0:x0 + j.shape[1]] |= j
            bawah = rgb[y0:y0 + j.shape[0], x0:x0 + j.shape[1]]
            tinta = np.asarray(im)
            tinta = tinta[tinta[..., 3] > 200]
            tinta = tinta[_lum(tinta).argsort()[:max(1, len(tinta) // 5)]]
            isi.append({
                "teks": a["teks"], "kelas": a["kelas"], "bentuk": bentuk,
                "lonlat": dulu["lonlat"] if dulu and bentuk is urut[0]
                else fakta_peta.ke_lonlat(x, y, bbox, (w, h)),
                "kontras": round(float(np.percentile(kontras(
                    np.median(tinta[:, :3], axis=0),
                    bawah.reshape(-1, 3)), 25)), 2)})
        return isi, hilang, sempit

    def pada(self, span, bbox, frame_km, nama=()):
        """[(sprite, x, y, alpha, teks)] satu frame. nama = [(pusat,
        ukuran)] kota/plakat; nama alam padam sebanding tumpangnya
        selama kamera bergerak."""
        L = self.level
        if not L:
            return []
        i = next((k for k, l in enumerate(L) if (
            l["span"] <= span + 1e-6 if L[0]["span"] >= L[-1]["span"]
            else l["span"] >= span - 1e-6)), len(L) - 1)
        masuk = max(0.0, min(1.0, (150 - span) / 30))
        if i == 0 or abs(L[i]["span"] - span) < 1e-6:
            pasangan = [(it, masuk) for it in L[i]["isi"]]
        else:
            a, b = L[i - 1], L[i]
            u = math.log(a["span"] / span) / math.log(
                a["span"] / b["span"])
            tetap = {it["teks"] for it in b["isi"]
                     if any(x["teks"] == it["teks"]
                            and x["lonlat"] == it["lonlat"]
                            for x in a["isi"])}
            pasangan = [(it, 1.0 if it["teks"] in tetap else
                         max(0.0, 1 - 2.5 * u)) for it in a["isi"]]
            # Nama yang baru muncul naik sejak awal langkah; hanya nama
            # yang pindah tempat menunggu tempat lamanya padam.
            lama = {x["teks"] for x in a["isi"]}
            pasangan += [(it, max(0.0, 2.5 * u - 1.5)
                          if it["teks"] in lama else min(1.0, 2 * u))
                         for it in b["isi"] if it["teks"] not in tetap]
        out = []
        for it, al in pasangan:
            im = sprite(it["teks"], it["kelas"], frame_km,
                        it["bentuk"][0], it["bentuk"][2],
                        it["bentuk"][1])
            x, y = fakta_peta.ke_px(*it["lonlat"], bbox, self.ukuran)
            sisa = min(x - im.width / 2, self.ukuran[0] - x - im.width / 2,
                       y - im.height / 2,
                       self.ukuran[1] - y - im.height / 2)
            al *= max(0.0, min(1.0, sisa / 12))
            kena = max([max(0.0, (im.width + w) / 2 - abs(x - cx))
                        * max(0.0, (im.height + h) / 2 - abs(y - cy))
                        for (cx, cy), (w, h) in nama] or [0])
            if kena and not it["bentuk"][1]:
                al *= max(0.0, 1 - 8 * kena / (im.width * im.height))
            if al > 0.02:
                out.append((im, x, y, al, it["teks"]))
        return out

    def laporan(self):
        return [{"span_deg": round(l["span"], 2),
                 "nama": [i["teks"] for i in l["isi"]],
                 "tidak_muat": l["hilang"],
                 "di_bawah_ambang_luas": l["sempit"],
                 "kontras_min": min((i["kontras"] for i in l["isi"]),
                                    default=None)} for l in self.level]


def tempel(label_im, daftar):
    for im, x, y, al, _n in daftar:
        if al < 1:
            im = im.copy()
            im.putalpha(im.getchannel("A").point(lambda v: int(v * al)))
        label_im.alpha_composite(im, (max(0, round(x - im.width / 2)),
                                      max(0, round(y - im.height / 2))))
