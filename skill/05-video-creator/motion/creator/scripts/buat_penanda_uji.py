#!/usr/bin/env python3
"""Kotak penanda untuk aset yang belum ada (render UJI saja).

Perintah Ridho 2026-12-29 09.06 WIB: "Jkka butuh still atau image
dll. Kamu bisa pakai frame (kebutuhan) misal frame (still) , frame
kotak (banner) misalnya".

Membaca shot-plan, mencari ref aset yang tidak punya entri atau
file-nya tidak ada di sini (termasuk penunjuk LFS), lalu menulis
kotak polos seukuran aset bertulisan jenis + kode/ID dan manifest
berisi `"penanda": true`. Adapter mode final selalu menolak entri
itu; mode uji mencatatnya `penanda` di asal_aset, dan segmennya
tidak bisa LOCKED. Berikan manifest keluaran SEBELUM manifest 03:

    buat_penanda_uji.py --shot-plan plan.json \\
        --asset-manifest M03.json --out-dir penanda
    plan_ke_beat.py --mode uji --asset-manifest \\
        penanda/penanda-manifest.json --asset-manifest M03.json ...

Mask wilayah tidak dibuatkan penanda: bentuknya informasi, jadi
dibuat dari poligon lewat buat_mask_panel.py atau beat ditolak.
Exit 0 selesai, 1 input salah.
"""
import argparse
import hashlib
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)
import plan_ke_beat as pb  # noqa: E402

KERTAS, GARIS, TINTA = (214, 204, 180), (176, 160, 128), (92, 74, 52)
# jenis -> (ukuran px, alpha). Panel, mask, dan collage di bawah.
UKURAN = {
    "STILL": ((1920, 1080), False), "STILL-CARD": ((2048, 1152), False),
    "RUTE JALAN": ((1920, 1080), True), "PIN": ((96, 120), True),
    "BANNER": ((360, 480), True), "LAMBANG": ((360, 480), True),
    "PLAKAT": ((1200, 300), True), "KOMPAS": ((240, 240), True),
    "SIMBOL": ((240, 240), True)}
JENIS = {"tile_ref": "STILL-CARD", "layer1_ref": "BANNER",
         "layer2_ref": "LAMBANG", "coa_ref": "LAMBANG",
         "kompas_ref": "KOMPAS", "world_ref": "PETA DASAR",
         "base_ref": "PETA DASAR", "thumbnail_ref": "REL THUMBNAIL",
         "timeline_ref": "REL TIMELINE", "sungai_ref": "GARIS SUNGAI"}
# Bukan gambar penanda: mask lihat docstring.
LEWATI = {"mask_ref", "mask_panel_ref", "dataset_geometri_ref",
          "tile_world_ref"}


def cari_ref(plan):
    """-> {ref: (jenis, kode beat, konteks)} dari isi plan."""
    hasil = {}

    def catat(ref, jenis, kode, konteks):
        if isinstance(ref, str) and ref.strip():
            hasil.setdefault(ref, (jenis, kode, konteks))

    def turun(x, kode, induk, kunci):
        if isinstance(x, list):
            for v in x:
                turun(v, kode, induk, kunci)
        elif isinstance(x, dict):
            for k, v in x.items():
                if k in LEWATI or k == "inventaris_aset":
                    continue
                if k in JENIS:
                    catat(v, JENIS[k], kode, x)
                elif k == "aset_ref" and x is not beat:
                    catat(v, {"pin": "PIN", "jalan": "RUTE JALAN",
                              "banner_nama": "PLAKAT"}.get(
                                  kunci, "SIMBOL"), kode, x)
                else:
                    turun(v, kode, x, k)

    for beat in plan.get("beats") or []:
        turun(beat, beat.get("kode"), None, None)
        if beat.get("peran") == "still":
            r = beat.get("aset_ref")
            for v in r if isinstance(r, list) else [r]:
                catat(v, "STILL", beat.get("kode"), beat)
    return hasil


def ada(ref, assets):
    """File aset sungguhan ada di sini (bukan penunjuk LFS)."""
    if ref not in assets:
        return False
    path, folder = pb.entry_path(assets[ref][0]) or "", assets[ref][1]
    for p in (path, os.path.join(folder, path),
              os.path.join(pb.SKILL.parent, path),
              os.path.join(pb.SKILL, "03-raw-asset", path)):
        if path and os.path.isfile(p):
            with open(p, "rb") as f:
                return not f.read(40).startswith(b"version https://git-lfs")
    return False


def tulis(im, teks, tengah=True):
    """Tulisan selebar kotak; mengecil sampai muat."""
    d = ImageDraw.Draw(im)
    besar = max(10, im.height // 9)
    while besar > 8:
        f = ImageFont.load_default(besar)
        k = d.multiline_textbbox((0, 0), teks, font=f, align="center")
        if k[2] - k[0] <= im.width * 0.86 and \
                k[3] - k[1] <= im.height * 0.7:
            break
        besar -= max(1, besar // 12)
    y = (im.height - (k[3] - k[1])) / 2 if tengah else im.height * 0.02
    d.multiline_text(((im.width - (k[2] - k[0])) / 2 - k[0], y - k[1]),
                     teks, font=f, fill=TINTA + ((255,) if
                                                 im.mode == "RGBA" else ()),
                     align="center")
    return im


def kotak(ukuran, teks, alpha=False, isi=KERTAS):
    im = Image.new("RGBA" if alpha else "RGB", ukuran,
                   isi + ((255,) if alpha else ()))
    t = max(2, min(ukuran) // 60)
    ImageDraw.Draw(im).rectangle(
        (t, t, ukuran[0] - 1 - t, ukuran[1] - 1 - t),
        outline=TINTA + ((255,) if alpha else ()), width=t)
    return tulis(im, teks)


def peta(bbox, lebar=3840):
    """Kertas polos + garis lintang/bujur Mercator bbox, supaya
    gerak kamera dan letak bisa diperiksa. Tanpa daratan."""
    w, h = lebar, round(lebar * 9 / 16)
    im = Image.new("RGB", (w, h), KERTAS)
    d = ImageDraw.Draw(im)
    span = bbox[2] - bbox[0]
    langkah = next(s for s in (1, 2, 5, 10, 15, 30) if span / s <= 14)
    f = ImageFont.load_default(h // 54)
    for i in range(math.ceil(bbox[0] / langkah),
                   math.floor(bbox[2] / langkah) + 1):
        x = pb.xy_dari_lonlat(i * langkah, 0, bbox, (w, h))[0]
        d.line((x, 0, x, h), fill=GARIS, width=max(2, w // 1280))
        d.text((x + 6, h * 0.5), "%d BT" % (i * langkah), font=f,
               fill=GARIS)
    for i in range(math.ceil(bbox[1] / langkah),
                   math.floor(bbox[3] / langkah) + 1):
        y = pb.xy_dari_lonlat(0, i * langkah, bbox, (w, h))[1]
        d.line((0, y, w, y), fill=GARIS, width=max(2, w // 1280))
        d.text((w * 0.5, y + 4), "%d LU" % (i * langkah), font=f,
               fill=GARIS)
    d.text((w * 0.02, h * 0.02), "PETA DASAR (PENANDA)", font=ImageFont
           .load_default(h // 30), fill=GARIS)
    return im


def still_card(n):
    """Still landscape bergaris bernomor. Kartu di collage dipotong
    dari gambar ini dengan rumus collage asli, jadi letak potongan,
    sambungan, dan arah membukanya bisa diperiksa mata."""
    w, h = UKURAN["STILL-CARD"][0]
    im = Image.new("RGB", (w, h), KERTAS)
    d = ImageDraw.Draw(im)
    f = ImageFont.load_default(h // 14)
    for i in range(16):
        x0, x1 = w * i // 16, w * (i + 1) // 16
        d.rectangle((x0, 0, x1, h), fill=(
            (196, 184, 156), (176, 162, 130))[i % 2])
        for y in (0.13, 0.87):
            d.text(((x0 + x1) / 2, h * y), str(i + 1), font=f,
                   fill=TINTA, anchor="mm")
    for y in (0.25, 0.75):
        d.line((0, h * y, w, h * y), fill=TINTA, width=4)
    kotak_teks = tulis(Image.new("RGB", (w * 3 // 16, h // 3), KERTAS),
                       "STILL (PENANDA)\nblok %s" % n)
    for x in (w // 6, w // 2, w * 5 // 6):
        im.paste(kotak_teks, (x - kotak_teks.width // 2, h // 3))
    return im


def collage(plan):
    """Tata collage asli (rect tile dari data episode), isi kotak."""
    ep, galat = pb.rel_blok.episode_data.cari(plan)
    if galat:
        raise ValueError("; ".join(galat))
    nomor = [c["blok"] for c in ep["cards"] if isinstance(c["blok"], int)]
    geo = {n: pb.rel_blok.geometri(n, ep) for n in nomor}
    geo = {n: g for n, g in geo.items() if g}
    im = Image.new("RGB", tuple(next(iter(geo.values()))["ukuran"]), KERTAS)
    d = ImageDraw.Draw(im)
    for y in sorted({g["node"][1] for g in geo.values()}):
        d.line((0, y, im.width, y), fill=GARIS, width=4)
    for g in geo.values():  # garis dulu, kotak menutupinya
        (nx, ny), (_, y0, _, y1) = g["node"], g["tile"]
        d.line((nx, ny, nx, y1 if y1 < ny else y0), fill=TINTA, width=3)
        d.ellipse((nx - 5, ny - 5, nx + 5, ny + 5), fill=TINTA)
    for n, g in geo.items():
        x0, y0, x1, y1 = (round(v) for v in g["tile"])
        im.paste(pb.rel_blok._collage().ref.crop(
            still_card(n), x1 - x0, y1 - y0, g["fokus"]), (x0, y0))
        d.rectangle((x0, y0, x1 - 1, y1 - 1), outline=TINTA)
    d.text((40, 30), "REL TIMELINE (PENANDA)", fill=TINTA,
           font=ImageFont.load_default(44))
    return im, ep["collage"]


def buat(plan, assets, folder):
    """-> daftar entri manifest; file ditulis ke folder."""
    os.makedirs(folder, exist_ok=True)
    keluar = []
    for ref, (jenis, kode, x) in cari_ref(plan).items():
        if ada(ref, assets):
            continue
        lama = assets.get(ref, ({},))[0]
        tambah, nama = {}, None
        pendek = os.path.splitext(os.path.basename(ref))[0]
        if jenis == "PETA DASAR":
            bbox = x.get("bbox") or [-180, -58, 180, 78.37908294932043]
            im = peta(bbox)
            tambah = {"bbox": bbox, "proyeksi": "mercator",
                      "jenis_base": "polos", "panel_px": list(im.size)}
        elif jenis == "REL TIMELINE":
            im, nama = collage(plan)
        elif jenis == "STILL-CARD":
            ep = pb.rel_blok.episode_data.cari(plan)[0]
            n = pb.rel_blok.nomor_blok(plan.get("blok"), ep)
            im = still_card(n)
            nama = "penanda-%s-blok%02d.png" % (
                (ep or {}).get("still_card_mengandung"), n or 0)
        elif jenis == "REL THUMBNAIL":
            im = kotak((1920, 1080), "REL THUMBNAIL")
        elif jenis == "GARIS SUNGAI":
            # Bening: garis sungai adalah data, tidak dikarang.
            im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
            ImageDraw.Draw(im).text(
                (40, 1020), "GARIS SUNGAI (PENANDA)",
                fill=TINTA + (150,), font=ImageFont.load_default(20))
        elif jenis == "RUTE JALAN":
            im = Image.new("RGBA", UKURAN[jenis][0], (0, 0, 0, 0))
            ImageDraw.Draw(im).rectangle(
                (2, 2, im.width - 3, im.height - 3), width=3,
                outline=TINTA + (150,))
            tambah = {"bbox": x.get("bbox")}
        else:
            ukuran, alpha = UKURAN[jenis]
            pihak = x.get("pihak") or x.get("coa_id") or x.get("teks") \
                or x.get("party") or ""
            if jenis == "STILL":
                pihak = kode
            teks = jenis if jenis in ("PIN", "KOMPAS") else \
                "%s\n%s" % (jenis, pihak or pendek)
            if jenis == "LAMBANG":  # di tengah kain, tepi bening
                w, h = ukuran
                im = Image.new("RGBA", ukuran, (0, 0, 0, 0))
                im.paste(kotak((w // 2, h // 3), teks, True,
                               (150, 128, 88)), (w // 4, h // 3))
            else:
                im = kotak(ukuran, teks, alpha)
                if jenis == "BANNER":  # sudut wajib bening
                    w, h = ukuran
                    kain = im.resize((w - 40, h - 40), Image.LANCZOS)
                    im = Image.new("RGBA", ukuran, (0, 0, 0, 0))
                    im.paste(kain, (20, 20))
        nama = nama or "penanda-%s-%s.png" % (
            jenis.lower().replace(" ", "-"),
            hashlib.sha256(ref.encode()).hexdigest()[:10])
        p = os.path.abspath(os.path.join(folder, nama))
        im.save(p)
        with open(p, "rb") as f:
            sha = hashlib.sha256(f.read()).hexdigest()
        keluar.append(dict(
            {"id": ref, "path": p, "sha256": sha, "penanda": True,
             "jenis_penanda": jenis, "beat": kode,
             "status": "test: kotak penanda UJI, bukan aset",
             "status_aset_asli": lama.get("status"),
             "licence_status": "own-code"}, **tambah))
    return keluar


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--shot-plan", required=True)
    ap.add_argument("--asset-manifest", action="append", default=[])
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    try:
        with open(a.shot_plan, encoding="utf8") as f:
            plan = json.load(f)
        entri = buat(plan, pb.load_assets(a.asset_manifest), a.out_dir)
    except (OSError, ValueError, KeyError) as e:
        print("penanda FAIL:", e)
        return 1
    p = os.path.join(a.out_dir, "penanda-manifest.json")
    with open(p, "w", encoding="utf8") as f:
        json.dump(entri, f, ensure_ascii=False, indent=1)
    for e in entri:
        print("PENANDA %-14s %s" % (e["jenis_penanda"], e["id"]))
    print(p)
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
