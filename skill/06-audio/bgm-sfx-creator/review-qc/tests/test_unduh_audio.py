#!/usr/bin/env python3
"""Uji unduh_audio tanpa jaringan. python3 test_unduh_audio.py"""
import hashlib
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "creator" / "scripts"))
from unduh_audio import siapkan

ISI = b"audio-uji"
ASET = {"local_file": "audio/masuk/a.mp3", "sha256": hashlib.sha256(ISI).hexdigest(),
        "file_url": "https://contoh.test/A.mp3"}

with tempfile.TemporaryDirectory() as d:
    assert siapkan(ASET, d, ambil_url=lambda u: b"lain")[0] == "gagal"
    assert not (pathlib.Path(d) / "audio/masuk/a.mp3").exists(), "sha salah tidak boleh ditulis"
    assert siapkan(ASET, d, ambil_url=lambda u: ISI)[0] == "unduh"
    assert siapkan(ASET, d, ambil_url=None)[0] == "ada"

    def jangan(u):
        raise AssertionError("wav tidak boleh diambil dari url mp3")

    wav = dict(ASET, local_file="audio/masuk/b.wav")
    assert siapkan(wav, d, ambil_url=jangan)[0] == "gagal"
print("OK")
