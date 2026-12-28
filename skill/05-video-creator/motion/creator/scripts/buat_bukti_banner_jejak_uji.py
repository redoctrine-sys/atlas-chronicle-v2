#!/usr/bin/env python3
"""Bukti UJI banner kain + jejak dotted jalur renderer sah.

Beat contoh (bukan beat produksi, bukan render full):
zoom kontinu tangga panel DEM span120/64/40/24 (aset UJI
environment), label/pin geometri prolog P-02 shot-manifest
v3, banner Mongol dua layer UJI bergerak Hamadan ->
Baghdad (kota-utama -> kota-utama) dengan jejak dotted
warna pihak. Dirender grammar_temporal_30s.render_sekuens
(jalur render_frame_peta sekuens), 1920x1080@24, 5 detik.

Keluaran --out-dir: beat-contoh-uji.json, frame awal/
tengah/akhir PNG (mentah renderer), contact-sheet
berlabel UJI, klip UJI berlabel overlay (salinan bukti;
segmen renderer sendiri bersih), deklarasi-bukti.json
(info banner per frame contoh + hitung piksel dotted),
asal-aset.md (status UJI/terkunci per aset + claim test).

Status: bukti UJI menunggu vonis mata Skipper; set
banner 87 file + panel DEM tetap UJI belum terkunci.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", "..",
                                     "..", "..", ".."))
sys.path.insert(0, HERE)
from grammar_temporal_30s import (  # noqa: E402
    FPS, FONT_CHIP, render_sekuens, xy_dari_lonlat_panel)

MANIFEST = os.path.join(
    ROOT, "skill/04-shot-plan/story-and-shots/result/"
    "shot-manifest/20261228-baghdad-story-and-shots-shot-"
    "manifest-prolog-contoh-inventaris-v3.0.0.json")
ENV = "skill/03-raw-asset/environment/result/base-map/"
BANNER = ("skill/03-raw-asset/banner-label/result/"
          "20261227-baghdad-banner-label-banner-mongol-"
          "swallowtail-")
WARNA_JEJAK = [168, 52, 42]  # merah Mongol (banner_coa PARTIES)


def beat_contoh():
    plan = json.load(open(MANIFEST, encoding="utf8"))
    p02 = [b for b in plan["beats"]
           if b["kode"] == "P-02"][0]
    panel_plan = {round(p["span_deg"]): p
                  for p in p02["panel"]}
    panel = []
    # frame_km nominal beat contoh (dari_km -> ke_km),
    # bukan frame_km panel tengah tangga P-02.
    for span, nama, nominal in ((120, "span120", 12000),
                                (64, "span64", 6000),
                                (40, "span40", 3500),
                                (24, "span24", 2000)):
        src = panel_plan[span]
        panel.append({
            "base": ENV + "20261228-baghdad-environment-"
            f"base-map-panel-dem-{nama}-uji.png",
            "span_deg": src["span_deg"],
            "frame_km": nominal,
            "bbox": src["bbox"],
            "anchor_lonlat": src["anchor_lonlat"],
            "anchor_xy": list(xy_dari_lonlat_panel(
                src["anchor_lonlat"][0],
                src["anchor_lonlat"][1], src)),
            "lebar_px": src.get("lebar_px", 2560),
            "proyeksi": "mercator", "resep": "palet-v4"})
    labels = []
    for lab in p02["labels"]:
        item = {k: lab[k] for k in
                ("kelas", "teks", "lonlat", "set",
                 "gelombang", "sisi_label")
                if k in lab}
        if lab.get("banner_nama"):
            item["banner_nama"] = lab["banner_nama"]
        item["xy_panel"] = [
            list(xy_dari_lonlat_panel(
                lab["lonlat"][0], lab["lonlat"][1], pn))
            for pn in panel]
        item["xy_panel_tactical"] = item["xy_panel"]
        labels.append(item)
    pin = []
    for p in p02["pin"]:
        pin.append({
            "aset": "skill/03-raw-asset/city-pin/result/"
            + p["aset_ref"], "teks": p["teks"],
            "lonlat": p["lonlat"], "tinggi": p["tinggi"],
            "kelas": p["kelas"], "set": p["set"],
            "gelombang": p["gelombang"],
            "xy_panel": [
                list(xy_dari_lonlat_panel(
                    p["lonlat"][0], p["lonlat"][1], pn))
                for pn in panel]})
    return {
        "kode": "UJI-banner-jejak", "fps": FPS,
        "mode_uji": True, "subtitle_terbakar": False,
        "panel": panel, "areas": [], "labels": labels,
        "pin": pin, "jalan": None,
        "banner": [{
            "pihak": "mongol", "unit_id": "mongol-1",
            "negara": "mongol",
            "layer1": BANNER
            + "layer1-base-alpha-uji-v0.1.0.png",
            "layer2": BANNER
            + "layer2-coa-alpha-uji-v0.1.0.png",
            "lonlat": [48.51, 34.80], "tinggi": 260,
            "coa_centered": True, "margin_px": 29,
            "coa_id": "shield-mongol-flag-coa",
            "checklist_coa": True, "sumber_coa": "coa",
            "bentuk": "swallowtail", "warna_kain": "merah",
            "tekstur": "polos", "status_kunci": "UJI",
            "jejak": {
                "dari": {"jenis": "kota-utama",
                         "nama": "Hamadan",
                         "lonlat": [48.51, 34.80]},
                "ke": {"jenis": "kota-utama",
                       "nama": "Baghdad",
                       "lonlat": [44.36, 33.31]},
                "kata_pemicu": "marched",
                "mulai_detik": 1.2, "durasi_detik": 2.5,
                "warna_rgb": WARNA_JEJAK}}],
        "vo": "The Mongol army marched from Hamadan "
              "toward Baghdad.",
        "chip": [{"detik": 0, "teks": "1258",
                  "tahun_berubah": True}],
        "subtitle": [],
        "zoom": {"mulai_detik": 0.6, "durasi_detik": 3.0},
        "durasi_detik": 5.0}


def _label_uji(frame, teks):
    im = Image.fromarray(frame).convert("RGB")
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(FONT_CHIP, 34)
    lebar = d.textlength(teks, font=font)
    d.rectangle([24, 24, 24 + lebar + 32, 84],
                fill=(179, 38, 30))
    d.text((40, 36), teks, font=font,
           fill=(255, 243, 214))
    return np.asarray(im)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    args = ap.parse_args()
    os.makedirs(args.out_dir, exist_ok=True)
    beat = beat_contoh()
    with open(os.path.join(args.out_dir,
                           "beat-contoh-uji.json"),
              "w", encoding="utf8") as f:
        json.dump(beat, f, indent=1, ensure_ascii=False)
    n = round(beat["durasi_detik"] * FPS)
    pilih = {0: "awal", n // 2: "tengah", n - 1: "akhir"}
    contoh, frames_klip = {}, []
    for fi, (t, frame, info) in enumerate(
            render_sekuens(beat, ROOT, mode_uji=True)):
        frames_klip.append(_label_uji(
            frame, "UJI banner kain + jejak dotted"))
        if fi in pilih:
            nama = pilih[fi]
            Image.fromarray(frame).save(os.path.join(
                args.out_dir, f"frame-{nama}-uji.png"))
            contoh[nama] = {
                "t": round(t, 3),
                "banner": info["banner"],
                "piksel_dotted_warna_jejak": int(
                    (frame == np.array(
                        WARNA_JEJAK)).all(axis=2).sum()),
                "jumlah_label": info["jumlah_label"],
                "span_deg": info["span_deg"]}
    # contact sheet berlabel UJI dari frame mentah
    lembar = Image.new("RGB", (1920, 620), (248, 235, 203))
    d = ImageDraw.Draw(lembar)
    font = ImageFont.truetype(FONT_CHIP, 30)
    d.text((24, 14), "UJI — banner kain + jejak dotted "
           "renderer zoom kontinu (belum vonis mata)",
           font=font, fill=(179, 38, 30))
    for i, nama in enumerate(("awal", "tengah", "akhir")):
        im = Image.open(os.path.join(
            args.out_dir, f"frame-{nama}-uji.png"))
        im.thumbnail((620, 520))
        x = 16 + i * 636
        lembar.paste(im, (x, 64))
        c = contoh[nama]
        d.text((x, 580), "%s t=%.2fs fraksi=%s warna-jejak=%dpx"
               % (nama, c["t"],
                  c["banner"][0]["fraksi_jejak"],
                  c["piksel_dotted_warna_jejak"]),
               font=font, fill=(62, 44, 28))
    lembar.save(os.path.join(args.out_dir,
                             "contact-sheet-uji.png"))
    klip = os.path.join(
        args.out_dir, "klip-banner-jejak-uji.mp4")
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt",
         "rgb24", "-s", "1920x1080", "-framerate", str(FPS),
         "-i", "-", "-c:v", "libx264", "-pix_fmt",
         "yuv420p", "-crf", "17", "-preset", "medium",
         klip], stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for frame in frames_klip:
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    err = proc.stderr.read().decode()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg bukti UJI FAIL: "
                         + err[-1500:])
    sha = hashlib.sha256(
        open(klip, "rb").read()).hexdigest()
    deklarasi = {
        "status": "UJI menunggu vonis mata Skipper",
        "jalur_render": "render_frame_peta.py sekuens -> "
        "grammar_temporal_30s.render_sekuens -> "
        "jejak_banner.gambar_jejak + banner dua layer "
        "layer troop-banner -> renderer_opsi_c",
        "klip": os.path.basename(klip), "sha256": sha,
        "ukuran": [1920, 1080], "fps": FPS,
        "durasi_detik": beat["durasi_detik"],
        "overlay_uji": "label UJI dibakar hanya salinan "
        "bukti ini; frame PNG mentah renderer bersih",
        "contoh_frame": contoh}
    with open(os.path.join(args.out_dir,
                           "deklarasi-bukti.json"),
              "w", encoding="utf8") as f:
        json.dump(deklarasi, f, indent=1,
                  ensure_ascii=False)
    with open(os.path.join(args.out_dir, "asal-aset.md"),
              "w", encoding="utf8") as f:
        f.write(
            "# Asal aset bukti UJI banner kain + jejak\n\n"
            "- Panel DEM span120/64/40/24: environment "
            "result/base-map `...panel-dem-span*-uji.png` "
            "status **UJI**.\n"
            "- Banner Mongol layer1/layer2: banner-label "
            "result `20261227-baghdad-...-mongol-"
            "swallowtail-layer*-uji-v0.1.0.png` status "
            "**UJI** (set 87 file belum terkunci).\n"
            "- Label/pin: geometri prolog P-02 "
            "shot-manifest v3; pin city-pin terkunci; "
            "banner-nama negara dari label P-02.\n"
            "- Jejak: Hamadan -> Baghdad kota-utama, "
            "warna merah Mongol [168,52,42], radius "
            "9/jarak 31/lengkung 0,12 terkunci model "
            "16:42; mulai 1,2s durasi 2,5s angka contoh "
            "bukti, bukan aturan.\n"
            "- Claim test: frame awal fraksi 0 banner di "
            "Hamadan tanpa titik dotted (piksel warna "
            "jejak awal = kain banner); tengah fraksi "
            "~0,5 dotted tergambar banner di ujung; "
            "akhir fraksi 1 banner di Baghdad dotted "
            "bertahan. Angka piksel warna jejak di "
            "deklarasi-bukti.json + contact-sheet-uji.png.\n"
            f"- Klip sha256 `{sha}` 1920x1080@{FPS} "
            "5,0s, label UJI overlay salinan bukti.\n")
    print("bukti UJI", klip, sha)
    print(json.dumps(contoh, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
