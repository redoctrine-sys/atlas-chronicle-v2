#!/usr/bin/env python3
"""Contact sheet semua transisi Rel dari manifest-rel.json.

Dua panel per transisi: (a) tengah fase rel (geser/layang/jeda/quote),
(b) tengah still-fullscreen (rel tetap terlihat). Panel 640x360
(>=480 px gerbang contact sheet gabungan review_kontinuitas), maks
4 kolom, TANPA slot kosong: baris terakhir berisi panel lebih lebar
merata. Label tiap panel: transisi + jenis + JN + durasi / fase.

Pakai: python3 buat_contact_sheet_rel.py <folder-klip> <sheet.png>
       python3 buat_contact_sheet_rel.py --config <config.json> <sheet.png>
Mode --config: frame digenerate langsung engine (QC sebelum klip
selesai); label sama, sumber dicatat di stdout.
"""
import json
import pathlib
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
FONT = (pathlib.Path(__file__).resolve().parents[4] / "03-raw-asset/typography"
        / "result/font/alegreya/Alegreya.ttf")
PANEL_W, PANEL_H, LABEL_H, KOLOM = 640, 360, 34, 4
INK = (74, 52, 32)
BG = (243, 226, 188)


def frame_pada(klip, t, out):
    subprocess.check_call(
        ["ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(klip),
         "-frames:v", "1", str(out)])


def titik_panel(transisi):
    fase = {n: (a, b) for n, a, b in transisi["fase"]}
    kunci_rel = next(k for k in ("quote-rel", "jeda-rel", "layang-node",
                                  "geser-rel") if k in fase)
    a, b = fase[kunci_rel]
    c, d = fase["still-fullscreen"]
    return [(kunci_rel, (a + b) / 2), ("still-fullscreen", (c + d) / 2)]


def panel_dari_config(config_path):
    """Frame panel langsung dari engine frame_pada (halaman sekali)."""
    import rel_fullscreen_engine as R
    cfg = R.muat_config(config_path)
    halaman, rel, _ = R.susun_halaman_cached(cfg)
    blok = {b["kode"]: b for b in cfg["blok"]}
    panel = []
    for kunci, t in cfg["transisi"].items():
        dari, ke = kunci.split("->")
        peta = Image.open(blok[ke]["peta"]).convert("RGB")
        fp, batas, total = R.buat_frame_pada(
            cfg, dari, ke, 1280, 720, halaman, rel, peta)
        entri = {"dari": dari, "ke": ke, "jenis": t.get("jenis", "biasa"),
                 "jn": t.get("jn"), "durasi_dtk": total,
                 "fase": [[n, a, b] for n, a, b in batas]}
        for fase, tt in titik_panel(entri):
            im = fp(tt).resize((PANEL_W, PANEL_H), Image.LANCZOS)
            jn = t.get("jn") or "tanpa JN"
            panel.append((f"{dari}->{ke} {entri['jenis']} {jn} "
                          f"{total:.1f}dtk · {fase} @{tt:.1f}dtk", im))
    return panel, len(cfg["transisi"])


def main():
    if sys.argv[1] == "--config":
        panel, jumlah = panel_dari_config(sys.argv[2])
        out = pathlib.Path(sys.argv[3])
        manifest = {"jumlah_transisi": jumlah}
    else:
        folder = pathlib.Path(sys.argv[1])
        out = pathlib.Path(sys.argv[2])
        manifest = json.loads((folder / "manifest-rel.json").read_text(
            encoding="utf-8"))
        panel = []
        with tempfile.TemporaryDirectory() as tmp:
            for i, t in enumerate(manifest["transisi"]):
                for j, (fase, tt) in enumerate(titik_panel(t)):
                    fp = pathlib.Path(tmp) / f"p{i}-{j}.png"
                    frame_pada(t["file"], tt, fp)
                    im = Image.open(fp).convert("RGB").resize(
                        (PANEL_W, PANEL_H), Image.LANCZOS)
                    jn = t.get("jn") or "tanpa JN"
                    label = (f"{t['dari']}->{t['ke']} {t['jenis']} {jn} "
                             f"{t['durasi_dtk']:.1f}dtk · {fase} @{tt:.1f}dtk")
                    panel.append((label, im))
    n = len(panel)
    baris = [panel[i:i + KOLOM] for i in range(0, n, KOLOM)]
    lebar_sheet = KOLOM * PANEL_W
    # Baris terakhir <4 panel: panel direntangkan merata, tanpa slot
    # kosong (gerbang sheet butir 1); tinggi baris mengikuti aspek.
    tinggi_baris = [int(PANEL_H * (lebar_sheet // len(isi)) / PANEL_W)
                    + LABEL_H for isi in baris]
    sheet = Image.new("RGB", (lebar_sheet, sum(tinggi_baris)), BG)
    d = ImageDraw.Draw(sheet)
    f = ImageFont.truetype(str(FONT), 24)
    y = 0
    for isi, tb in zip(baris, tinggi_baris):
        w = lebar_sheet // len(isi)
        h = tb - LABEL_H
        for c, (label, im) in enumerate(isi):
            x = c * w
            sheet.paste(im.resize((w, h), Image.LANCZOS), (x, y))
            d.text((x + 10, y + h + 4), label, font=f, fill=INK)
        y += tb
    sheet.save(out)
    print(f"{out}: {n} panel ({manifest['jumlah_transisi']} transisi x2), "
          f"panel {PANEL_W}x{PANEL_H}, sheet {sheet.width}x{sheet.height}, "
          f"{len(baris)} baris, tanpa slot kosong")


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
