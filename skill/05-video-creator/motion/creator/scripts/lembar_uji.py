#!/usr/bin/env python3
"""Lembar kontak satu blok: render uji bawaan (keputusan user 2026-12-31).

Frame dipilih menurut SHOT, bukan jarak waktu. Tiap beat minimal satu
shot; di dalamnya tiap perubahan (kamera berhenti, wash menyala/padam,
nama, kartu, kutipan, banner, fase rel) mendapat frame sendiri sesudah
perubahannya, plus frame akhir. Gambarnya dari kode gambar yang sama,
1920x1080, lalu dikecilkan; di bawahnya kode beat, detik, teks VO, dan
tanda mesin. Tanpa urutan frame penuh dan tanpa ffmpeg. Video hanya
dibuat bila diminta (render_blok.py --video).

  python3 lembar_uji.py --beat beat.json [--plan plan.json] --out <folder>

Tanda: BEKU (semua frame sama padahal harus bergerak), WASH DIBUANG,
LABEL HILANG, TIDAK DIGAMBAR (beat plan tanpa frame).
Keluar 0 = semua beat tergambar dan label wajibnya ada; 1 = ada beat
gagal digambar atau LABEL HILANG.
"""
import argparse
import json
import os
import pathlib
import sys
import textwrap

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import render_frame_peta as R  # noqa: E402

LEBAR, TINGGI, KOLOM = 480, 270, 4
KAKI, BARIS = 74, 6           # tinggi keterangan per beat, baris per halaman
SESUDAH = 0.6                 # detik sesudah perubahan: transisi sudah selesai
FONT = HERE.parents[3] / "03-raw-asset/typography/result/font/alegreya-sans"
# kunci waktu yang menandai sesuatu muncul, berubah, atau hilang
_WAKTU = ("mulai_detik", "selesai_detik", "penuh_detik",
          "hilang_mulai_detik", "padam_detik", "nama_detik", "kota_detik",
          "vo_detik", "disebut_vo_detik")


def durasi(beat):
    for d in (beat, beat.get("sekuens"), beat.get("still"), beat.get("data"),
              beat.get("rel_prolog"), beat.get("rel_blok")):
        x = (d or {}).get("durasi_detik")
        if isinstance(x, (int, float)) and x > 0:
            return float(x)
    return 0.0


def _kejadian(v, kunci="", out=None):
    """[(detik, nama)] semua waktu di dalam beat, kecuali subtitle."""
    out = [] if out is None else out
    if isinstance(v, dict):
        for k, x in v.items():
            if "subtitle" in str(k):
                continue
            if isinstance(x, (int, float)) and not isinstance(x, bool) \
                    and (k in _WAKTU or str(k).endswith("_pada_detik")):
                out.append((float(x), "%s %s" % (kunci, k)))
            elif k == "fase" and isinstance(x, list):
                t = 0.0
                for f in x:
                    out.append((t, "fase %s" % f.get("nama")))
                    t += float(f.get("durasi_detik") or 0)
            else:
                _kejadian(x, str(k), out)
    elif isinstance(v, list):
        for x in v:
            _kejadian(x, kunci, out)
    return out


def titik(beat, tambahan=()):
    """[(detik, sebab)] frame yang wajib ada untuk beat ini, urut."""
    dur = durasi(beat)
    if dur <= 0:
        return []
    akhir = max(0.0, dur - 1.0 / 24)
    mau = [(min(SESUDAH, dur / 2), "awal")]
    for t, sebab in list(_kejadian(beat)) + list(tambahan):
        if 0 <= t < dur:
            mau.append((min(akhir, t + SESUDAH), sebab.strip()))
    sek = beat.get("sekuens")
    if sek:
        from grammar_temporal_30s import timing_wash
        z = sek["zoom"]
        settle = z["mulai_detik"] + z["durasi_detik"]
        mau.append((min(akhir, settle + 0.1), "kamera berhenti"))
        for a in sek.get("areas", []):
            tw = timing_wash(a, settle)
            mau.append((min(akhir, tw["penuh_detik"] + 0.1),
                        "wash %s penuh" % a["negara"]))
    mau.append((akhir, "akhir"))
    out = []
    for t, sebab in sorted(mau):
        if out and t - out[-1][0] < 0.2:      # satu gambar, dua sebab
            out[-1] = (out[-1][0], out[-1][1] + "+" + sebab)
        else:
            out.append((t, sebab))
    return out


def beku(frames):
    """True bila semua frame contoh sama (beda rata-rata < 0,5)."""
    a = [np.asarray(f, np.int16) for f in frames]
    return len(a) > 1 and all(np.abs(a[0] - b).mean() < 0.5 for b in a[1:])


def tanda(beat, rencana, frames, infos):
    out = []
    for x in rencana.get("wash_dibuang") or []:
        out.append("WASH DIBUANG %s: %s" % (x.get("pihak"), x.get("alasan")))
    if not frames:
        return ["TIDAK DIGAMBAR"] + out
    diam_sah = (beat.get("data") or {}).get("jenis") == "quote"
    if durasi(beat) > 3 and not diam_sah and beku(frames):
        out.append("BEKU")
    sek = beat.get("sekuens")
    if sek and infos:
        tampil = {t.upper() for i in infos
                  for t in i.get("label_teks", []) + i.get("label_kota", [])}
        db = sek.get("data_blok") or {}
        wajib = list(db.get("label_wilayah_wajib") or []) \
            + [db.get("subjek_kota")] + list(db.get("kota_regional") or [])
        hilang = [w for w in wajib if w and w.upper() not in tampil]
        if hilang:
            out.append("LABEL HILANG " + ", ".join(hilang))
        for a in sek.get("areas", []):
            if not any(i["alpha_wash"].get(a["negara"], 0) > 0 for i in infos):
                out.append("WASH %s tidak menyala" % a["negara"])
    return out


def _fase_kartu(beat, akar):
    """Perubahan yang hanya diketahui mesin kartu data."""
    d = beat.get("data")
    if not d:
        return []
    mesin = R.data_pakai.Data(d, lambda p: Image.open(R._path_aset(p, akar)))
    out = []
    if d.get("jenis") == "quote" and mesin.hening:
        out.append((mesin.hening, "kutipan tampil"))
    for f in (getattr(mesin.gerak, "fase", None) or []):
        t = f.get("mulai_detik") if isinstance(f, dict) else None
        if isinstance(t, (int, float)):
            out.append((t, "kartu %s" % f.get("nama", "fase")))
    return out


def gambar(beat, akar):
    """-> (titik, frames, infos)."""
    sek = beat.get("sekuens")
    if sek:
        from grammar_temporal_30s import FPS, render_sekuens
        n = round(sek["durasi_detik"] * FPS)
        mau = titik(beat)
        idx = {min(n - 1, round(t * FPS)): (t, s) for t, s in mau}
        hasil = list(render_sekuens(sek, akar, hanya_frame=set(idx)))
        return ([idx[i] for i in sorted(idx)],
                [np.asarray(h[1])[..., :3] for h in hasil],
                [h[2] for h in hasil])
    fn = R.render_beat_peta_mp4
    for kunci, f in (("rel_prolog", R.render_rel_prolog_mp4),
                     ("rel_blok", R.render_rel_blok_mp4),
                     ("still", R.render_still_mp4),
                     ("data", R.render_data_mp4)):
        if beat.get(kunci):
            fn = f
            break
    mau = titik(beat, _fase_kartu(beat, akar))
    R.CONTOH, R.CONTOH_DETIK = [], [t for t, _ in mau]
    try:
        fn(beat, akar, "lembar.mp4", mode_uji=True)
        return mau, [np.asarray(f) for f in R.CONTOH], []
    finally:
        R.CONTOH, R.CONTOH_DETIK = None, ()


def lembar(beats, plan, akar, out_dir, nama="lembar"):
    """Tulis <nama>-NN.png + <nama>.json; -> (berkas, hasil per beat)."""
    rencana = {b.get("kode"): b for b in (plan or {}).get("beats") or []}
    ada = {b.get("kode"): b for b in beats}
    urut = list(rencana) + [k for k in ada if k not in rencana]
    font = ImageFont.truetype(str(sorted(FONT.glob("*.ttf"))[0]), 17)
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    blok, hasil, detik = [], [], 0.0   # blok = (gambar satu beat, baris)
    for kode in urut:
        b, p = ada.get(kode), rencana.get(kode, {})
        mau, frames, infos, galat = [], [], [], None
        if b:
            try:
                mau, frames, infos = gambar(b, akar)
            except (ValueError, KeyError, OSError) as e:
                galat = str(e)[:200]
        dur = float(p.get("durasi_detik") or (durasi(b) if b else 0))
        t = tanda(b or {}, p, frames, infos)
        if galat:
            t.append("GAGAL GAMBAR: " + galat)
        baris = max(1, -(-len(frames) // KOLOM))
        im = Image.new("RGB", (KOLOM * LEBAR, baris * TINGGI + KAKI),
                       (24, 22, 20))
        d = ImageDraw.Draw(im)
        for i, f in enumerate(frames):
            x, y = i % KOLOM * LEBAR, i // KOLOM * TINGGI
            im.paste(Image.fromarray(f).convert("RGB").resize(
                (LEBAR, TINGGI), Image.LANCZOS), (x, y))
            if i < len(mau):
                cap = "%.1f s %s" % (mau[i][0], mau[i][1][:44])
                d.rectangle((x, y, x + d.textlength(cap, font=font) + 8,
                             y + 22), fill=(0, 0, 0))
                d.text((x + 4, y + 1), cap, font=font, fill=(255, 255, 255))
        kaki = "%s  %d:%04.1f  (%.1f s)  %s" % (
            kode, detik // 60, detik % 60, dur, p.get("vo") or "")
        for j, x in enumerate(textwrap.wrap(kaki, 220)[:2]):
            d.text((8, baris * TINGGI + 4 + 21 * j), x, font=font,
                   fill=(235, 228, 210))
        if t:
            d.text((8, baris * TINGGI + 48), " | ".join(t)[:240], font=font,
                   fill=(255, 110, 90))
        blok.append((im, baris))
        hasil.append({"kode": kode, "detik": round(detik, 1), "tanda": t,
                      "frame": [[round(a, 2), s] for a, s in mau[:len(frames)]],
                      "gagal": bool(galat) or not frames})
        detik += dur
    halaman, isi, n = [], [], 0
    for im, baris in blok:
        if isi and n + baris > BARIS:
            halaman.append(isi)
            isi, n = [], 0
        isi.append(im)
        n += baris
    halaman += [isi] if isi else []
    berkas = []
    for h, isi in enumerate(halaman):
        hal = Image.new("RGB", (KOLOM * LEBAR, sum(i.height for i in isi)))
        y = 0
        for im in isi:
            hal.paste(im, (0, y))
            y += im.height
        berkas.append(out / ("%s-%02d.png" % (nama, h + 1)))
        hal.save(berkas[-1])
    (out / (nama + ".json")).write_text(json.dumps(
        hasil, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return berkas, hasil


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--beat", required=True)
    ap.add_argument("--plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--nama", default="lembar")
    a = ap.parse_args(argv)
    with open(a.beat, encoding="utf-8") as f:
        beats = json.load(f)["beats"]
    plan = None
    if a.plan:
        with open(a.plan, encoding="utf-8") as f:
            plan = json.load(f)
    berkas, hasil = lembar(beats, plan, os.path.dirname(
        os.path.abspath(a.beat)), a.out, a.nama)
    for h in hasil:
        for x in h["tanda"]:
            print("%s %s" % (h["kode"], x))
    gagal = sum(h["gagal"] or any(
        x.startswith("LABEL HILANG") for x in h["tanda"]) for h in hasil)
    print("LEMBAR UJI: %d beat, %d frame, %d halaman, %d beat gagal -> %s"
          % (len(hasil), sum(len(h["frame"]) for h in hasil), len(berkas),
             gagal, a.out))
    return 1 if gagal else 0


if __name__ == "__main__":
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
