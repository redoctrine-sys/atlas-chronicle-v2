#!/usr/bin/env python3
"""Pratinjau kecil beat peta sebelum render penuh [Skipper 2026-12-30].

Per beat peta: frame awal, tengah, akhir (ditambah saat wash penuh)
dengan perender yang sama, diperkecil, dijajarkan dalam satu PNG.
Tanpa ffmpeg. Yang diperiksa dari frame itu:

  FAIL  nama negara/kota wajib beat tidak tergambar di satu pun frame
  FAIL  wash yang direncanakan tidak pernah menyala
  FAIL  wash terlihat penuh < 2 dtk karena kamera telat berhenti
  WARN  wash terlihat penuh < 2 dtk karena negaranya disebut di akhir
  WARN  nama wajib baru tampil sesudah detik 3,5
  WARN  kamera diam lebih dari 3 detik
  WARN  nama laut ditulis dua kali (furniture dan label alam)

Posisi, keterbacaan, dan komposisi tetap dinilai mata dari PNG.

  python3 pratinjau.py --beat beat.json [--kode B6-02] --out <folder>
  python3 pratinjau.py --beat beat.json --kode B6-02 --out <folder> --profil

Keluar 0 = tidak ada FAIL; 1 = ada FAIL atau perender menolak beat.
"""
import argparse
import cProfile
import io
import json
import os
import pathlib
import pstats
import sys
import time

from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

LEBAR, TINGGI = 640, 360
DIAM_MAKS = 3.0
WASH_MIN = 2.0    # batas bawah hilang_setelah_detik (environment-rules)
NAMA_MAKS = 3.5   # [TEST pending Skipper] nama wajib sudah tampil


def beat_peta(beat):
    """True bila beat digambar sebagai peta (bukan still/data/rel)."""
    if any(beat.get(k) for k in ("still", "data", "rel_blok", "rel_prolog")):
        return False
    return bool(beat.get("sekuens") or beat.get("panel"))


def frame_cek(sek, fps, settle):
    """Indeks frame: awal, tengah, akhir, detik nama, wash penuh."""
    from grammar_temporal_30s import timing_wash
    n = round(sek["durasi_detik"] * fps)
    out = {0, n // 2, n - 1, min(n - 1, round(NAMA_MAKS * fps))}
    for a in sek.get("areas", []):
        penuh = timing_wash(a, settle)["penuh_detik"]
        out.add(min(n - 1, round(penuh * fps) + 1))
    return sorted(out)


def wash_telat(sek, settle):
    """-> (fail[], warn[]): lama wash terlihat penuh di dalam beat."""
    from grammar_temporal_30s import HOLD_NONWASH, timing_wash
    fail, warn = [], []
    for a in sek.get("areas", []):
        if a.get("lanjutan"):
            continue
        tw = timing_wash(a, settle)
        lihat = min(tw["hilang_mulai_detik"],
                    sek["durasi_detik"]) - tw["penuh_detik"]
        if lihat >= WASH_MIN - 0.05:
            continue
        pesan = "wash %s cuma penuh %.1f detik" % (a["negara"], max(0, lihat))
        if settle + HOLD_NONWASH > a["disebut_vo_detik"]:
            fail.append(pesan + ": kamera baru berhenti detik %.1f" % settle)
        else:
            warn.append(pesan + ": baru disebut detik %.1f"
                        % a["disebut_vo_detik"])
    return fail, warn


def periksa(sek, infos, awal=None):
    """-> (fail[], warn[]) dari info frame yang dirender.

    awal = label yang tampil sampai detik NAMA_MAKS (cek nama telat)."""
    fail, warn = [], []
    tampil = {t.upper() for i in infos
              for t in i.get("label_teks", []) + i.get("label_kota", [])}
    db = sek.get("data_blok") or {}
    wajib = list(db.get("label_wilayah_wajib") or [])
    wajib += [db.get("subjek_kota")] + list(db.get("kota_regional") or [])
    hilang = [w for w in wajib if w and w.upper() not in tampil]
    if hilang:
        fail.append("nama wajib tidak tergambar: " + ", ".join(hilang))
    if awal:
        sudah = {t.upper() for t in awal.get("label_teks", [])
                 + awal.get("label_kota", [])}
        telat = [w for w in wajib if w and w not in hilang
                 and w.upper() not in sudah]
        if telat:
            warn.append("nama baru tampil sesudah detik %.1f: %s"
                        % (NAMA_MAKS, ", ".join(telat)))
    for a in sek.get("areas", []):
        if not any(i["alpha_wash"].get(a["negara"], 0) > 0 for i in infos):
            fail.append("wash %s tidak pernah menyala" % a["negara"])
    z, dur = sek["zoom"], sek["durasi_detik"]
    # hanyut_sampai_detik: kamera tetap bergerak pelan sebelum dan sesudah
    # zoom (kamera_zoom), yang diam hanya sisa sesudah hanyut habis
    if z.get("hanyut_sampai_detik"):
        diam = dur - z["hanyut_sampai_detik"]
    else:
        diam = max(z["mulai_detik"],
                   dur - (z["mulai_detik"] + z["durasi_detik"]))
    if diam > DIAM_MAKS + 0.05:
        warn.append("kamera diam %.1f detik (batas %.0f)" % (diam, DIAM_MAKS))
    laut = ((sek.get("world_furniture") or {}).get("label_samudra") or [])
    bentrok = set()  # dobel = tergambar dua kali di frame yang sama
    for i in infos:
        bentrok |= {t.upper() for t in i.get("label_alam", [])} \
            & {t.upper() for t in i.get("label_samudra", [])}
    dobel = [x[0] for x in laut if x[0].upper() in bentrok]
    if dobel:
        warn.append("nama laut dobel: " + ", ".join(dobel))
    return fail, warn


def pratinjau(beat, akar, out_dir):
    """Tulis <KODE>.png + <KODE>.json; -> (fail[], warn[])."""
    kode = beat.get("kode") or "beat"
    fail, warn, frames, infos = [], [], [], []
    mulai = time.time()
    if beat.get("sekuens"):
        from grammar_temporal_30s import FPS, render_sekuens
        sek = beat["sekuens"]
        settle = sek["zoom"]["mulai_detik"] + sek["zoom"]["durasi_detik"]
        pilih = set(frame_cek(sek, FPS, settle))
        detik_nama = min(max(pilih), round(NAMA_MAKS * FPS))
        urut = sorted(pilih)
        for _, frame, info in render_sekuens(sek, akar, hanya_frame=pilih):
            frames.append(frame)
            infos.append(info)
        # nama yang sudah sempat tampil sampai detik itu (boleh lalu hilang)
        dulu = infos[:urut.index(detik_nama) + 1]
        fail, warn = periksa(sek, infos, {
            k: [t for i in dulu for t in i.get(k, [])]
            for k in ("label_teks", "label_kota")})
        telat = wash_telat(sek, settle)
        fail, warn = fail + telat[0], warn + telat[1]
    else:
        from render_frame_peta import render_beat_peta
        frames.append(render_beat_peta(beat, akar)[0])
    kolom = min(3, len(frames))
    lembar = Image.new("RGB", (kolom * LEBAR,
                               -(-len(frames) // kolom) * TINGGI))
    for i, f in enumerate(frames):
        im = f if isinstance(f, Image.Image) else Image.fromarray(f)
        lembar.paste(im.convert("RGB").resize((LEBAR, TINGGI), Image.LANCZOS),
                     (i % kolom * LEBAR, i // kolom * TINGGI))
    out = pathlib.Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    lembar.save(out / (kode + ".png"))
    (out / (kode + ".json")).write_text(json.dumps(
        {"kode": kode, "fail": fail, "warn": warn, "frame": len(frames),
         "detik": round(time.time() - mulai, 1)}, ensure_ascii=False,
        indent=1) + "\n", encoding="utf-8")
    return fail, warn


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--beat", required=True)
    ap.add_argument("--kode")
    ap.add_argument("--out", required=True)
    ap.add_argument("--profil", action="store_true",
                    help="cetak waktu per fungsi perender")
    a = ap.parse_args(argv)
    from render_frame_peta import pilih_beat
    akar = os.path.dirname(os.path.abspath(a.beat))
    prof = cProfile.Profile() if a.profil else None
    try:
        with open(a.beat, encoding="utf-8") as f:
            beat = pilih_beat(json.load(f), a.kode)
        if not beat_peta(beat):
            print("LEWAT %s: bukan beat peta" % beat.get("kode"))
            return 0
        if prof:
            prof.enable()
        fail, warn = pratinjau(beat, akar, a.out)
    except (ValueError, KeyError, OSError) as e:
        print("FAIL pratinjau:", e)
        return 1
    if prof:
        prof.disable()
        buf = io.StringIO()
        pstats.Stats(prof, stream=buf).sort_stats("tottime").print_stats(15)
        print(buf.getvalue())
    for w in warn:
        print("WARN", w)
    for x in fail:
        print("FAIL", x)
    print("PRATINJAU %s: %d FAIL, %d WARN -> %s" % (
        beat.get("kode"), len(fail), len(warn),
        pathlib.Path(a.out) / (str(beat.get("kode")) + ".png")))
    return 1 if fail else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
