#!/usr/bin/env python3
"""Sheet bukti UJI panel DEM Baghdad span 24 + 12 (Lane A paket 1).

Panel polos + komposit sungai alpha berdampingan crop sheet palet v4
terkunci (menengah/dekat) + statistik vs pembanding asal-aset. Label
UJI terlihat di tiap panel (§1J). Keluaran bukti untuk vonis mata
Skipper, bukan aset terkunci.

Pakai: buat_sheet_bukti_panel_dem.py --out <sheet.png> [--asal-aset <json>]
Panel dibaca dari result/base-map/20261228-...-panel-dem-span{24,12}-uji.*
"""
import argparse, hashlib, json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ENV = os.path.abspath(os.path.join(HERE, "..", ".."))
SKILL = os.path.abspath(os.path.join(ENV, "..", ".."))
BASE = os.path.join(ENV, "result/base-map")
FONT = os.path.join(SKILL, "03-raw-asset/typography/result/font")
PW, PH = 960, 540
INK = (62, 44, 28); PAPER = (248, 235, 203); RED = (179, 38, 30)


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT, name), size)
    except Exception:
        return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--asal-aset")
    a = ap.parse_args()
    sheet_v4 = Image.open(os.path.join(
        BASE, "20261227-baghdad-environment-base-map-palet-v4-sheet.png")
    ).convert("RGB")
    asal_v4 = json.load(open(os.path.join(
        BASE, "20261227-baghdad-environment-base-map-palet-v4-"
              "asal-aset.json"), encoding="utf-8"))
    pembanding = {p["panel"]: p for p in asal_v4["panel"]}
    baris = []
    for span, kunci in ((24, "ZOOM MENENGAH - wash Abbasid saja"),
                        (12, "ZOOM DEKAT - wash Abbasid saja")):
        stem = (f"20261228-baghdad-environment-base-map-panel-dem-"
                f"span{span}-uji")
        panel = Image.open(os.path.join(BASE, stem + ".png")).convert("RGB")
        sungai = Image.open(os.path.join(
            BASE, stem + "-sungai-alpha.png")).convert("RGBA")
        komposit = panel.convert("RGBA")
        komposit.alpha_composite(sungai)
        meta = json.load(open(os.path.join(BASE, stem + ".meta.json"), encoding="utf-8"))
        crop = sheet_v4.crop((0, PH if span == 24 else 2 * PH,
                              PW, 2 * PH if span == 24 else 3 * PH))
        baris.append((span, panel, komposit.convert("RGB"), crop,
                      meta, pembanding[kunci]))
    tinggi_teks = 430
    sheet = Image.new("RGB", (PW * 3, PH * 2 + tinggi_teks), PAPER)
    d = ImageDraw.Draw(sheet)
    f_judul = font("cormorant-sc/CormorantSC-SemiBold.ttf", 30)
    f_teks = font("cormorant-sc/CormorantSC-Medium.ttf", 25)
    f_kecil = font("alegreya-sans/AlegreyaSans-Bold.ttf", 21)

    def paste(im, col, row, label, uji=True):
        x, y = col * PW, row * PH
        sheet.paste(im.resize((PW, PH), Image.LANCZOS), (x, y))
        tag = ("UJI - " if uji else "") + label
        w = int(d.textlength(tag, font=f_judul)) + 28
        d.rectangle([x, y, x + w, y + 44], fill=RED if uji else INK)
        d.text((x + 14, y + 8), tag, font=f_judul, fill=PAPER)

    for row, (span, panel, komposit, crop, meta, _pb) in enumerate(baris):
        paste(panel, 0, row, f"PANEL DEM POLOS span {span} - Baghdad")
        paste(komposit, 1, row, f"PANEL + SUNGAI ALPHA span {span}")
        paste(crop, 2, row,
              f"PEMBANDING SHEET v4 TERKUNCI span {span} (wash+furniture)",
              uji=False)
    y = PH * 2 + 18
    d.rectangle([0, PH * 2, PW * 3, PH * 2 + 52], fill=RED)
    d.text((16, PH * 2 + 10),
           "UJI - panel DEM palet v4 belum vonis mata Skipper; "
           "lebar 2560 keputusan tertunda; bukan aset terkunci",
           font=f_judul, fill=PAPER)
    y += 52
    for span, _p, _k, _c, meta, pb in baris:
        st = meta["statistik"]
        garis = [
            f"span {span} (frame_km {meta['frame_km']:.0f}, z"
            f"{meta['terrarium']['z']}, {meta['panel_px'][0]}x"
            f"{meta['panel_px'][1]}): sea_frac {st['sea_frac']} "
            f"(pembanding {pb['sea_frac']}, pusat sheet v4 beda) | "
            f"sea median {st['sea_q10_median_q90'][1] if st['sea_q10_median_q90'] else 'tidak ada laut'} "
            f"target [204, 195, 169] | biru-dominan {st['biru_dominan_frac']}",
            f"  darat q10/med/q90 UJI {st['darat_q10_median_q90']} vs "
            f"pembanding terkunci {pb['darat_q10_median_q90']}",
            f"  bbox_aktual {[round(v, 3) for v in meta['bbox_aktual']]} "
            f"sha panel {meta['keluaran']['panel']['sha256'][:16]}... "
            f"sungai {len(meta['sungai']['nama'])} nama NE",
        ]
        for g in garis:
            d.text((16, y), g, font=f_kecil, fill=INK); y += 30
        y += 8
    catatan = ("Asal aset: DEM Terrarium cache produksi-1258 (AWS Terrain "
               "Tiles, atribusi E3 di meta), sungai Natural Earth public "
               "domain, grade palet_v4_grade.py dari resep §1L terkunci, "
               "kit render_base washes=[] contour mati (usulan), "
               "plain_tier superseded-untuk-base. Panel polos tanpa "
               "wash/label; sungai alpha terpisah §1N.")
    kata, line = catatan.split(), ""
    for wd in kata:
        if d.textlength(line + " " + wd, font=f_teks) > PW * 3 - 32 and line:
            d.text((16, y), line, font=f_teks, fill=INK); y += 32
            line = wd
        else:
            line = (line + " " + wd).strip()
    if line:
        d.text((16, y), line, font=f_teks, fill=INK); y += 32
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    sheet.save(a.out)
    print(f"sheet {a.out} {sheet.size} sha256 "
          f"{hashlib.sha256(open(a.out,'rb').read()).hexdigest()}")
    if a.asal_aset:
        daftar = []
        for span, _p, _k, _c, meta, pb in baris:
            daftar.append(dict(
                panel=f"base-map/20261228-baghdad-environment-base-map-"
                      f"panel-dem-span{span}-uji.png",
                status="UJI", jenis_base="polos", resep="palet-v4",
                izin="paket 1 engine Komponen A; belum vonis mata Skipper",
                meta=meta, pembanding_sheet_v4=pb))
        json.dump(dict(
            status="UJI",
            sheet=os.path.basename(a.out),
            sheet_sha256=hashlib.sha256(
                open(a.out, "rb").read()).hexdigest(),
            pembanding="result/base-map/20261227-baghdad-environment-"
                       "base-map-palet-v4-sheet.png + asal-aset.json "
                       "(TERKUNCI Skipper 2026-12-27 15:03 WIB)",
            daftar_asal_aset=daftar),
            open(a.asal_aset, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
        print(f"asal-aset {a.asal_aset}")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
