#!/usr/bin/env python3
"""Vonis Skipper 2026-12-28 13:27: highlighter nama kota besar
(gaya chip tahun) dan subtitle bawah lebih besar."""
import pathlib
import sys

SKILL = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SKILL / "05-video-creator/motion/creator/scripts"))
sys.path.insert(0, str(SKILL / "03-raw-asset/environment/creator/scripts"))
import grammar_temporal_30s as g  # noqa: E402
import model_30s as m  # noqa: E402

# bahasa visual sama dengan chip tahun keadaan diam
assert m.SOROT_KOTA["fill"] == g.CHIP_PARCH
assert m.SOROT_KOTA["outline"][:3] == g.CHIP_OUTLINE
assert m.SOROT_KOTA["r"] == g.CHIP_GEOMETRI["r"]
assert m.SOROT_KOTA["shadow_offset"] == g.CHIP_GEOMETRI["shadow_offset"]

labels = [{"teks": n, "kelas": k, "gelombang": w} for n, w, k in (
    ("Baghdad", "regional", "kota-penting"),
    ("Damascus", "regional", "kota-cerita"),
    ("Edessa", "regional", "kota-tambahan"),
    ("Kufa", "lokal", "kota-cerita"))]
semua = [x["teks"] for x in labels]
assert m.cek_sorot_kota(labels, semua, ["Baghdad", "Damascus"], "Baghdad") == []
for salah in (None, [], ["Baghdad"], ["Baghdad", "Damascus", "Edessa"],
              ["Baghdad", "Damascus", "Kufa"]):
    assert m.cek_sorot_kota(labels, semua, salah, "Baghdad"), salah

# sprite: kotak parchment di belakang nama, lebih besar 2x pad + bayangan
polos = g._sprite_label("kota-cerita", "Damascus", 2232, "gelap")
sorot = g._sprite_label("kota-cerita", "Damascus", 2232, "gelap", True)
assert sorot.size == (polos.width + 20, polos.height + 11), (
    polos.size, sorot.size)
assert max(abs(a - b) for a, b in zip(sorot.getpixel(
    (4, sorot.height // 2))[:3], g.CHIP_PARCH[:3])) <= 8  # alpha 242
assert polos.getpixel((0, 0))[3] == 0

# Baghdad tidak pindah sisi permanen saat pin lain menyenggol kotak
def tata(dy_ilam, ingatan):
    lab = [{"teks": "Baghdad", "kelas": "kota-penting", "gelombang":
            "regional", "sisi_label": "kanan", "_xy": (960, 540)},
           {"teks": "Ilam", "kelas": "kota-cerita", "gelombang": "lokal",
            "sisi_label": "kiri", "_xy": (1175, 540 + dy_ilam)}]
    pakai, _ = g.tata_furniture(lab, 18.0, 1700, [], 12.0, ingatan,
                                data_blok={"subjek_kota": "Baghdad"})
    return next(x["pusat"] for x in pakai if x["lab"]["teks"] == "Baghdad")


ingat = {}
assert tata(-41, ingat)[0] > 960, "tetap di kanan"
x, y = tata(-200, ingat)
assert x > 960 and y == 540, (x, y)

assert m.cek_format_subtitle(41) == []
assert m.cek_format_subtitle(35)
assert m.SONNET_SUBTITLE_KARTU["font_px"] == 28

# kunci model prolog 15:13: koordinat label wilayah terkunci
assert m.MODEL_PROLOG_TERKUNCI["bukti_sha256"].startswith("18b48f32")
_koord = {"Anatolia": [42.0, 37.8], "Caspian Sea": [51.2, 37.9]}
assert m.cek_label_wilayah_koordinat(
    [{"teks": "Anatolia", "lonlat": [42.0, 37.8]},
     {"teks": "Caspian Sea", "lonlat": [51.2, 37.9]}], _koord) == []
assert m.cek_label_wilayah_koordinat(
    [{"teks": "Anatolia", "lonlat": [34.0, 38.8]}], _koord)  # lama FAIL
assert m.cek_label_wilayah_koordinat(
    [{"teks": "Caspian Sea", "lonlat": [51.0, 39.2]}], _koord)  # lama FAIL
# tanpa koordinat data_blok tidak dipaksakan (blok asing sah)
assert m.cek_label_wilayah_koordinat(
    [{"teks": "Anatolia", "lonlat": [32.0, 39.0]}]) == []
print("PASS test_sorot_kota")
