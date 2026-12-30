"""--pecah-kartu dan ujung kartu terakhir (render uji blok 6, 2026-12-30)."""
import pathlib
import sys

SKILL = next(p for p in pathlib.Path(__file__).resolve().parents if p.name == "skill")
sys.path.insert(0, str(SKILL / "04-shot-plan/story-and-shots/creator/scripts"))
from isi_field_shotplan import isi_waktu_subtitle, pecah_kartu  # noqa: E402

TEKS = "The harvest had failed. In London, grain was selling at several times its old price."


def data():
    kata = TEKS.split()
    vo = {"unit": [{"id_baris": "X-01", "teks_kanon": TEKS, "durasi_dtk": 8.0,
                    "kata_ts": [{"kata": w, "mulai_s": i * 0.5, "selesai_s": i * 0.5 + 0.4}
                                for i, w in enumerate(kata)]}]}
    plan = {"beats": [{"kode": "X-01", "baris": ["X-01"], "durasi_detik": 8.6}]}
    return plan, vo


def test_kartu_dibuat_dan_sampai_ujung_rekaman():
    plan, vo = data()
    pecah_kartu(plan, vo)
    assert not isi_waktu_subtitle(plan, vo)
    kartu = plan["beats"][0]["subtitle_kartu"]
    assert " ".join(k["teks"] for k in kartu) == TEKS
    assert kartu[-1]["selesai_detik"] == 8.3


def test_potongan_baris_tidak_dipecah():
    plan, vo = data()
    plan["beats"][0]["vo_potongan"] = True
    pecah_kartu(plan, vo)
    assert "subtitle_kartu" not in plan["beats"][0]
