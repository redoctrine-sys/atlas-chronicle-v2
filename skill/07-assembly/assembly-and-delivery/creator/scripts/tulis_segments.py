#!/usr/bin/env python3
"""Tulis segments[] manifest assembly ep2+ dari deklarasi render 05.

Input: manifest assembly tanpa/dengan segments[] + daftar segmen
mp4 berurutan (tiap <segmen>.mp4 wajib punya
<segmen>.deklarasi.json keluaran render_frame_peta.py). Ukuran,
fps, jumlah frame, dan sha diukur dari file (ffprobe), bukan
diketik. Hasil dinilai manifest_check.py seperti biasa; script
ini tidak menilai PASS.

PNG ditolak: satu frame tanpa durasi hanya bukti. Beat war/micro
dirender ke .mp4 oleh render_frame_peta.py (zoom pelan).

  python3 tulis_segments.py --manifest asm.json \\
      --segmen seg/P-R.mp4 --segmen seg/B1-01.mp4 --out asm-baru.json
"""
import argparse
import hashlib
import json
import os
import pathlib
import subprocess
import sys

STATUS_TERKUNCI = "locked"


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def probe(p):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-count_frames", "-select_streams",
         "v:0", "-show_entries",
         "stream=codec_name,width,height,pix_fmt,r_frame_rate,"
         "nb_read_frames", "-of", "json", str(p)],
        capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise ValueError(f"{p}: ffprobe gagal: {r.stderr.strip()[-300:]}")
    s = json.loads(r.stdout).get("streams")
    if not s:
        raise ValueError(f"{p}: tidak ada stream video")
    return s[0]


def status_dari(dek):
    """-> (status segmen, status_aset). Tanpa asal_aset terukur =
    UJI (tidak boleh naik ke FINAL karena tidak diketahui). LOCKED
    hanya bila renderer mencatat bukti_final (beat = keluaran
    adapter final dari plan ber-bukti G-SHOT): kata `locked` di
    beat atau deklarasi saja bukan bukti (R-10)."""
    aset = {}
    for a in dek.get("asal_aset") or []:
        if isinstance(a, dict) \
                and a.get("status") != STATUS_TERKUNCI:
            aset[str(a.get("ref"))] = {
                "test": "TEST", "penanda": "PENANDA"}.get(
                    a.get("status"), "UJI")
    for b in dek.get("banner") or []:
        k = str((b or {}).get("status_kunci") or "").upper()
        if k in ("TEST", "UJI"):
            aset[f"banner {b.get('pihak')}"] = k
    mask = str((dek.get("mask") or {}).get("status_kunci")
               or "").upper()
    if mask in ("TEST", "UJI"):
        for w in dek.get("wash") or []:
            aset[f"mask {(w or {}).get('negara')}"] = mask
    uji = bool(aset) or dek.get("mode_uji") is not False \
        or not dek.get("asal_aset") or not dek.get("bukti_final")
    return ("UJI" if uji else "LOCKED"), aset


def segmen(path, keluar_dir, onset, sid):
    path = pathlib.Path(path)
    if path.suffix.lower() != ".mp4":
        raise ValueError(
            f"{path}: segmen wajib video .mp4 keluaran renderer; "
            "PNG war/micro satu frame tanpa durasi bukan segmen dan "
            "tidak boleh diganti nama; render ulang ke .mp4")
    dpath = path.with_suffix(".deklarasi.json")
    if not path.is_file() or not dpath.is_file():
        raise ValueError(f"{path}: file atau {dpath.name} tidak ada")
    v = probe(path)
    num, den = (v["r_frame_rate"].split("/") + ["1"])[:2]
    fps = float(num) / float(den)
    frames = int(v.get("nb_read_frames") or 0)
    if v.get("codec_name") != "h264" or v.get("pix_fmt") != "yuv420p" \
            or frames < 2:
        raise ValueError(
            f"{path}: bukan segmen video renderer (codec "
            f"{v.get('codec_name')}, pix_fmt {v.get('pix_fmt')}, "
            f"{frames} frame); PNG diganti nama ditolak")
    dek = json.loads(dpath.read_text(encoding="utf-8"))
    terbakar = dek.get("subtitle_terbakar")
    if not isinstance(terbakar, bool):
        raise ValueError(f"{dpath.name}: subtitle_terbakar tidak "
                         "dinyatakan renderer")
    status, aset = status_dari(dek)
    rel = lambda p: os.path.relpath(p.resolve(), keluar_dir)
    return {"id": sid, "file": rel(path), "sha256": sha(path),
            "width": v["width"], "height": v["height"],
            "fps": int(fps) if fps == int(fps) else fps,
            "frames": frames, "durasi_s": round(frames / fps, 6),
            "onset_s": round(onset, 6), "subtitle_bersih": not terbakar,
            "subtitle_terbakar": terbakar, "mode_uji":
                dek.get("mode_uji") is not False,
            "deklarasi": rel(dpath), "deklarasi_sha256": sha(dpath),
            "status": status, "status_aset": aset}


def susun(paths, keluar_dir):
    out, onset, ids = [], 0.0, set()
    for p in paths:
        sid = pathlib.Path(p).stem
        if sid in ids:
            raise ValueError(f"segmen id ganda {sid!r}")
        ids.add(sid)
        s = segmen(p, keluar_dir, onset, sid)
        onset += s["durasi_s"]
        out.append(s)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--segmen", action="append", required=True,
                    help="segmen mp4 berurutan (ulang opsi)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    try:
        man = json.loads(pathlib.Path(a.manifest).read_text(
            encoding="utf-8"))
        keluar = pathlib.Path(a.out).resolve().parent
        man["segments"] = susun(a.segmen, keluar)
    except (ValueError, OSError, KeyError) as e:
        print("FAIL tulis_segments:", e, file=sys.stderr)
        return 1
    pathlib.Path(a.out).write_text(
        json.dumps(man, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    print(f"tulis_segments: {len(man['segments'])} segmen -> {a.out} "
          "(belum dinilai; jalankan manifest_check.py)")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
