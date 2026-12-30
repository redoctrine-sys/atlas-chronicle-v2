#!/usr/bin/env python3
"""Membuka rekaman VO sumber (.wav atau .mp3) sebagai objek `wave`.

Satu definisi untuk vo_manifest.py, gvo_check.py, dan
manifest_check.py 07. Berkas sumber tidak diubah: sha256 selalu dari
berkas asli, MP3 hanya didekode ke PCM 16-bit di memori lewat ffmpeg
(pada rate dan kanal aslinya) saat diukur.
"""
import io
import os
import shutil
import subprocess
import wave

EKSTENSI = (".wav", ".mp3")


def cari(folder, id_baris):
    """Path rekaman satu baris; None bila tidak ada. Dua sumber untuk
    baris yang sama = ValueError, tidak dipilih diam-diam."""
    ada = [p for p in (os.path.join(folder, id_baris + e)
                       for e in EKSTENSI) if os.path.exists(p)]
    if len(ada) > 1:
        raise ValueError("%s: dua rekaman sumber %s" % (
            id_baris, ", ".join(map(os.path.basename, ada))))
    return ada[0] if ada else None


def buka(path):
    """-> objek baca `wave`. ValueError/OSError bila tidak terbaca."""
    path = str(path)
    if not path.lower().endswith(".mp3"):
        return wave.open(path, "rb")
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        raise OSError("ffmpeg/ffprobe tidak ada: %s tidak bisa "
                      "didekode" % os.path.basename(path))
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0",
         "-show_entries", "stream=sample_rate,channels", "-of",
         "csv=p=0", path], capture_output=True, text=True,
        stdin=subprocess.DEVNULL, encoding="utf-8")
    try:
        rate, kanal = map(int, r.stdout.strip().split(","))
    except ValueError:
        raise ValueError("%s bukan audio yang terbaca: %s" % (
            os.path.basename(path), r.stderr.strip()[-200:]))
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-nostdin", "-i", path, "-map",
         "0:a:0", "-f", "s16le", "-c:a", "pcm_s16le", "-"],
        capture_output=True)
    if r.returncode or not r.stdout:
        raise ValueError("%s gagal didekode: %s" % (
            os.path.basename(path),
            r.stderr.decode("utf-8", "replace").strip()[-200:]))
    isi = io.BytesIO()
    with wave.open(isi, "wb") as w:
        w.setnchannels(kanal)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(r.stdout)
    isi.seek(0)
    return wave.open(isi, "rb")
