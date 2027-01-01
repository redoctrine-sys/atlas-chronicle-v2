#!/usr/bin/env python3
"""Panel DEM dan mask Mercator untuk banyak wilayah sekaligus, dari satu
berkas data episode. Semua gambar dibuat render_panel_dem.py dan
buat_mask_panel.py; skrip ini hanya mengurutkan pekerjaannya. Status TEST.

  python3 peta_wilayah.py --data ../support/peta/episode-02-peta-wilayah.json \\
      --out-dir <folder> [--wilayah alamut ...] [--hanya panel|mask] \\
      --tiles-dir <cache tile> --rivers-zip <zip> --cliopatria <geojson>

Data (peta-wilayah/1): {"slug", "span": [derajat besar->kecil], "wilayah":
{nama: {"pusat": [lon, lat], "span_akhir": derajat,
"pihak": [{"id", "tahun", "nama_cliopatria"?, "gabung"?: [{"id","tahun"}]}]}}}
Keluaran: <out-dir>/base-map/ (panel) dan <out-dir>/mask/. Berkas yang sudah
ada ditolak tanpa --timpa. Pendaftaran MANIFEST tidak dilakukan di sini.
--rencana hanya mencetak perintah panel dan daftar mask.
"""
import argparse
import concurrent.futures
import datetime
import json
import pathlib
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
TENGAH = "-environment-base-map-panel-dem-"


def muat(path):
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    if not isinstance(d, dict) or not d.get("slug") or not d.get("span") \
            or not d.get("wilayah"):
        raise ValueError("data wajib punya slug, span, dan wilayah: %s" % path)
    for nama, w in d["wilayah"].items():
        if len(w.get("pusat") or []) != 2:
            raise ValueError("wilayah %s: pusat [lon, lat] wajib" % nama)
        for p in w.get("pihak", []):
            if not p.get("id") or not isinstance(p.get("tahun"), int):
                raise ValueError("wilayah %s: pihak wajib id dan tahun" % nama)
    return d


def daftar_panel(data, nama_wilayah, out, tanggal):
    """[(wilayah, span, nama panel, path png)] untuk wilayah terpilih."""
    hasil = []
    for w in nama_wilayah:
        akhir = data["wilayah"][w].get("span_akhir", min(data["span"]))
        for s in data["span"]:
            if s >= akhir:
                nama = "%s-span%g-uji" % (w, s)
                png = out / "base-map" / (
                    "%s-%s%sspan%g-uji.png" % (tanggal, w, TENGAH, s))
                hasil.append((w, s, nama, png))
    return hasil


def keluaran_panel(png):
    return [png, png.with_name(png.stem + "-sungai-alpha.png"),
            png.with_suffix(".meta.json")]


def perintah_panel(a, data, w, span, nama, png):
    c = [sys.executable, "-X", "utf8", str(HERE / "render_panel_dem.py"),
         "--pusat=%g,%g" % tuple(data["wilayah"][w]["pusat"]),
         "--span-deg", "%g" % span, "--nama", nama, "--out", str(png)]
    if a.tiles_dir:
        c += ["--tiles-dir", a.tiles_dir]
    if a.rivers_zip:
        c += ["--rivers-zip", a.rivers_zip]
    if a.izinkan_unduh:
        c.append("--izinkan-unduh")
    return c


def meta_panel(out, w, span):
    """Meta panel terbaru (menurut tanggal di nama) untuk wilayah+span."""
    ada = sorted((out / "base-map").glob(
        "*-%s%sspan%g-uji.meta.json" % (w, TENGAH, span)))
    return ada[-1] if ada else None


def perintah_mask(a, data, p, meta):
    pihak = p["id"]
    if p.get("nama_cliopatria"):
        pihak += "=" + p["nama_cliopatria"]
    c = [sys.executable, "-X", "utf8", str(HERE / "buat_mask_panel.py"),
         "--pihak", pihak, "--tahun", str(p["tahun"]),
         "--panel-meta", str(meta), "--episode", data["slug"],
         "--tanggal", a.tanggal, "--out-dir", str(a.out_dir / "mask")]
    for g in p.get("gabung", []):
        c += ["--gabung", "%s:%d" % (g["id"], g["tahun"])]
    if a.cliopatria:
        c += ["--cliopatria", a.cliopatria]
    if a.perkiraan:
        c += ["--perkiraan", a.perkiraan]
    return c


def mask_sudah_ada(a, data, p, nama_panel):
    ekor = "".join("-" + g["id"] for g in p.get("gabung", []))
    if ekor:
        ekor = "-sesudah" + ekor
    dasar = "%s-%s-environment-mask-%s-%d%s" % (
        a.tanggal, data["slug"], p["id"], p["tahun"], ekor)
    calon = [a.out_dir / "mask" / ("%s%s-mercator-%s.png"
                                   % (dasar, x, nama_panel))
             for x in ("", "-perkiraan")]
    return [c for c in calon if c.exists()]


def jalankan(c):
    return subprocess.run(c, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", required=True)
    ap.add_argument("--out-dir", required=True, type=pathlib.Path)
    ap.add_argument("--wilayah", nargs="+", help="bawaan: semua di data")
    ap.add_argument("--hanya", choices=("panel", "mask"))
    ap.add_argument("--tiles-dir")
    ap.add_argument("--rivers-zip")
    ap.add_argument("--izinkan-unduh", action="store_true")
    ap.add_argument("--cliopatria", help="dataset utuh; tanpa ini hanya "
                                         "subset poligon di result/mask")
    ap.add_argument("--perkiraan", help="data wilayah perkiraan episode")
    ap.add_argument("--tanggal",
                    default=datetime.date.today().strftime("%Y%m%d"))
    ap.add_argument("--paralel", type=int, default=3)
    ap.add_argument("--timpa", action="store_true")
    ap.add_argument("--rencana", action="store_true")
    a = ap.parse_args(argv)
    try:
        data = muat(a.data)
        for nama in ("tiles_dir", "rivers_zip", "cliopatria", "perkiraan"):
            v = getattr(a, nama)
            # cache tile boleh belum ada bila akan diunduh
            if v and not pathlib.Path(v).exists() \
                    and not (nama == "tiles_dir" and a.izinkan_unduh):
                raise ValueError("--%s tidak ada: %s"
                                 % (nama.replace("_", "-"), v))
    except (OSError, ValueError) as e:
        print("FAIL peta_wilayah:", e, file=sys.stderr)
        return 1
    pilih = a.wilayah or list(data["wilayah"])
    asing = [w for w in pilih if w not in data["wilayah"]]
    if asing:
        print("FAIL peta_wilayah: wilayah tidak ada di data: %s"
              % ", ".join(asing), file=sys.stderr)
        return 1
    panel = daftar_panel(data, pilih, a.out_dir, a.tanggal)
    if a.rencana:
        if a.hanya != "mask":
            for w, s, nama, png in panel:
                print("panel", " ".join(perintah_panel(a, data, w, s, nama,
                                                       png)[3:]))
        if a.hanya != "panel":
            for w, s, nama, _ in panel:
                for p in data["wilayah"][w].get("pihak", []):
                    print("mask", p["id"], p["tahun"], nama)
        return 0
    # tolak menimpa sebelum satu berkas pun dibuat
    if not a.timpa:
        ada = []
        if a.hanya != "mask":
            ada += [x for *_, png in panel for x in keluaran_panel(png)
                    if x.exists()]
        if a.hanya != "panel":
            ada += [x for w, _, nama, _ in panel
                    for p in data["wilayah"][w].get("pihak", [])
                    for x in mask_sudah_ada(a, data, p, nama)]
        if ada:
            print("FAIL peta_wilayah: %d berkas sudah ada (pakai --timpa): %s"
                  % (len(ada), ", ".join(x.name for x in ada[:5])),
                  file=sys.stderr)
            return 1
    gagal, jadi, luar = [], 0, 0
    if a.hanya != "mask":
        (a.out_dir / "base-map").mkdir(parents=True, exist_ok=True)
        with concurrent.futures.ThreadPoolExecutor(max(1, a.paralel)) as ex:
            hasil = ex.map(lambda p: jalankan(perintah_panel(
                a, data, p[0], p[1], p[2], p[3])), panel)
            for (_, _, nama, _), r in zip(panel, hasil):
                if r.returncode:
                    gagal.append("panel %s: %s"
                                 % (nama, r.stderr.strip()[-300:]))
                else:
                    jadi += 1
                    print("TEST panel", nama)
    if a.hanya != "panel":
        for w, s, nama, _ in panel:
            pihak = data["wilayah"][w].get("pihak", [])
            meta = meta_panel(a.out_dir, w, s)
            if pihak and meta is None:
                gagal.append("mask %s: panel belum ada di %s"
                             % (nama, a.out_dir / "base-map"))
                continue
            for p in pihak:
                r = jalankan(perintah_mask(a, data, p, meta))
                if not r.returncode:
                    jadi += 1
                    print("TEST mask", p["id"], p["tahun"], nama)
                elif "tidak menyentuh panel" in r.stderr:
                    luar += 1
                else:
                    gagal.append("mask %s %s: %s" % (
                        p["id"], nama, r.stderr.strip()[-300:]))
    for g in gagal:
        print("FAIL", g, file=sys.stderr)
    print("jadi %d, di luar bingkai %d, gagal %d" % (jadi, luar, len(gagal)))
    return 1 if gagal else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
