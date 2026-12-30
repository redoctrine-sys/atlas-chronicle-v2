#!/usr/bin/env python3
"""Uji blok asing (preventif U/P/L, vonis Skipper
2026-12-28 15:17 "Oke terapkan").

Sebelum perbaikan, blok asing koheren ini kena 13 FAIL
semuanya "gate meminta Baghdad" (sungai/wilayah/koordinat/
pin subjek/chip prolog), nol cacat sungguhan. Sesudah
nama/daftar/koordinat pindah ke data_blok, blok asing
lulus dengan datanya sendiri, dan cacat sungguhan
(nama-pin tak berpasangan, label wajib hilang) tetap FAIL.
"""
import pathlib
import sys

SKILL = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(
    SKILL / "03-raw-asset/environment/creator/scripts"))
import model_30s as m  # noqa: E402

DATA_ASING = {
    "subjek_kota": "Konstantinopel",
    "kota_regional": ["Konstantinopel"],
    "kota_lokal": ["Nicaea"],
    "label_wilayah_wajib": ["Anatolia", "Byzantine Empire"],
    "label_wilayah_koordinat": {"Anatolia": [32.0, 39.0]},
    "sungai_wajib": ["Danube"],
    "chip_tanggal": "13 Apr 1204",
    "lingkup": "L",
    "wilayah": "konstantinopel",
    "sumber_jalan": ["konstantinopel-road-zoom-luas-alpha.png"],
    "sumber_daftar_kota": "20261226-umum-environment-kota-koordinat-zoom-kontinu.json",
}
LABELS = [
    {"teks": "Anatolia", "kelas": "geografi",
     "lonlat": [32.0, 39.0]},
    {"teks": "Byzantine Empire", "kelas": "negara",
     "lonlat": [30.0, 40.0]},
    {"teks": "Konstantinopel", "kelas": "kota-penting",
     "gelombang": "regional", "sisi_label": "kanan",
     "lonlat": [28.97, 41.01]},
    {"teks": "Nicaea", "kelas": "kota-cerita",
     "gelombang": "lokal", "sisi_label": "kanan",
     "lonlat": [29.72, 40.43]},
    {"teks": "Danube R.", "kelas": "sungai",
     "lonlat": [25.0, 45.0]},
]
PINS = [
    {"teks": "Konstantinopel", "kelas": "kota-penting",
     "gelombang": "regional", "lonlat": [28.97, 41.01],
     "aset_ref": "city-pin-besar", "tinggi": 58},
    {"teks": "Nicaea", "kelas": "kota-cerita",
     "gelombang": "lokal", "lonlat": [29.72, 40.43],
     "aset_ref": "city-pin-sedang", "tinggi": 28},
]
PANEL = {"sungai_ref": "x", "bbox": [20, 34, 38, 46]}  # peta regional
CHIP = [{"teks": "13 Apr 1204", "tahun_berubah": False}]

# Blok asing koheren lulus dengan data_blok-nya sendiri.
assert m.peran_pin("Konstantinopel", "regional",
                   "kota-penting", "Konstantinopel") == "subjek"
assert m.cek_sonnet_1_9(
    labels=LABELS, pins=PINS, panel=[PANEL],
    subtitle_kartu=[], chip=CHIP, wajib_tanggal=True,
    data_blok=DATA_ASING) == []

# Tanpa data_blok: FAIL tertutup, bukan memaksakan Baghdad.
tanpa = m.cek_sonnet_1_9(labels=LABELS, pins=PINS,
                         panel=[PANEL])
assert any("data_blok hilang" in x for x in tanpa), tanpa
assert not any("Tigris" in x or "MONGOL" in x
               for x in tanpa), tanpa

# Cacat sungguhan tetap FAIL di blok asing.
hilang = [l for l in LABELS if l["teks"] != "Anatolia"]
assert m.cek_sonnet_1_9(
    labels=hilang, pins=PINS, panel=[PANEL],
    chip=CHIP, wajib_tanggal=True, data_blok=DATA_ASING)
assert m.cek_sonnet_1_9(
    labels=LABELS, pins=PINS[:1], panel=[PANEL],
    chip=CHIP, wajib_tanggal=True, data_blok=DATA_ASING)

# Engine tidak lagi memuat daftar nama blok sebagai logika:
# konstanta daftar prolog sudah tidak ada.
for nama in ("SONNET_KOTA_REGIONAL", "SONNET_KOTA_LOKAL",
             "SONNET_LABEL_WILAYAH_WAJIB", "SONNET_SUNGAI_WAJIB",
             "SONNET_CHIP_TANGGAL",
             "LABEL_WILAYAH_KOORDINAT_TERKUNCI"):
    assert not hasattr(m, nama), nama
# Jalan/daftar kota per wilayah (Skipper 2026-12-28 18:21):
# blok asing memakai data jalan Baghdad FAIL.
_salah = dict(DATA_ASING, sumber_jalan=[
    "20261226-baghdad-environment-road-zoom-luas-alpha.png"])
assert any("bukan data wilayah" in x for x in
           m.cek_data_wilayah(_salah)), _salah
assert m.cek_data_wilayah(DATA_ASING) == []
# Bukan hanya nama Baghdad: daftar kota wilayah lain mana pun yang
# ada di repo ditolak, dataset umum tetap sah (R-50).
_dali = {"wilayah": "dali", "sumber_jalan": ["dali-road.png"]}
assert m.cek_data_wilayah(dict(
    _dali, sumber_daftar_kota="umum-kota-konstantinopel.json"))
assert m.cek_data_wilayah(dict(
    _dali, sumber_daftar_kota="umum-kota-koordinat.json")) == []
assert m.cek_data_wilayah({"subjek_kota": "X"})
# Review Opus S6/K4: blok asing juga diuji di gate 04, adapter,
# renderer, dan Rel Timeline (episode lain menyalin Baghdad FAIL).
import subprocess  # noqa: E402

_r = subprocess.run([sys.executable, "-X", "utf8", str(
    SKILL / "05-video-creator/motion/tests/test_review_opus_20261229.py")],
    capture_output=True, text=True, encoding="utf-8")
assert _r.returncode == 0, _r.stdout + _r.stderr
print("PASS test_blok_asing_overfit")
