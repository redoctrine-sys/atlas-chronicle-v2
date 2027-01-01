"""Pratinjau beat peta dan upscale_wilayah_maks versi array."""
import pathlib
import random
import sys

SKILL = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(SKILL / "05-video-creator/motion/creator/scripts"))
sys.path.insert(0, str(SKILL / "03-raw-asset/environment/creator/scripts"))
import model_30s  # noqa: E402
import pratinjau  # noqa: E402


def _lama(panel_rect, ukuran=(1920, 1080), sel=10):
    """Versi perulangan sebelumnya, patokan hasil."""
    w, h = ukuran
    pakai = [(r, f) for r, f, b in panel_rect if b >= 0.5]
    terburuk = 0.0
    for j in range(h // sel):
        for i in range(w // sel):
            x, y = (i + 0.5) * sel, (j + 0.5) * sel
            terburuk = max(terburuk, min(
                (f for r, f in pakai
                 if r[0] <= x <= r[2] and r[1] <= y <= r[3]),
                default=panel_rect[0][1]))
    return terburuk


def test_upscale_sama_dengan_perulangan():
    acak = random.Random(7)
    for _ in range(40):
        rect = []
        for _k in range(acak.randint(1, 4)):
            x, y = acak.uniform(-500, 1900), acak.uniform(-300, 1000)
            rect.append(((x, y, x + acak.uniform(0, 2500),
                          y + acak.uniform(0, 1500)),
                         acak.uniform(0.2, 9.0), acak.random()))
        assert model_30s.upscale_wilayah_maks(rect) == _lama(rect)


def _sek(**lain):
    sek = {"durasi_detik": 8.0, "areas": [{"negara": "england"}],
           "zoom": {"mulai_detik": 0.5, "durasi_detik": 6.0},
           "data_blok": {"label_wilayah_wajib": ["ENGLAND"],
                         "subjek_kota": "London", "kota_regional": []}}
    sek.update(lain)
    return sek


def _info(label, alpha, alam=(), samudra=()):
    return {"label_teks": label, "label_kota": [], "label_alam": list(alam),
            "label_samudra": list(samudra),
            "alpha_wash": {"england": alpha}}


def test_lolos():
    assert pratinjau.periksa(
        _sek(), [_info(["ENGLAND", "London"], 0.9)]) == ([], [])


def test_nama_hilang_dan_wash_mati_fail():
    fail, _ = pratinjau.periksa(_sek(), [_info(["ENGLAND"], 0.0)])
    assert "London" in fail[0] and "wash england" in fail[1]


def test_peta_diam_dan_laut_dobel_warn():
    sek = _sek(zoom={"mulai_detik": 0.5, "durasi_detik": 2.0},
               world_furniture={"label_samudra": [["Red Sea", 38, 20]]})
    _, warn = pratinjau.periksa(
        sek, [_info(["ENGLAND", "London"], 1.0, ["RED SEA"], ["Red Sea"])])
    assert "diam 5.5" in warn[0] and "Red Sea" in warn[1]


def test_kamera_hanyut_bukan_diam():
    sek = _sek(durasi_detik=12.0, zoom={
        "mulai_detik": 0.5, "durasi_detik": 2.0, "hanyut_sampai_detik": 12.0})
    assert pratinjau.periksa(sek, [_info(["ENGLAND", "London"], 1.0)])[1] == []
    sek["zoom"]["hanyut_sampai_detik"] = 6.0
    _, warn = pratinjau.periksa(sek, [_info(["ENGLAND", "London"], 1.0)])
    assert "diam 6.0" in warn[0]


def test_laut_dobel_hanya_bila_sama_sama_tergambar():
    sek = _sek(world_furniture={"label_samudra": [["RED SEA", 38, 20]]})
    assert pratinjau.periksa(
        sek, [_info(["ENGLAND", "London"], 1.0, ["Red Sea"])])[1] == []


def test_samudra_mengalah_pada_nama_alam():
    import grammar_temporal_30s as g
    panel = [{"span_deg": 130.0, "bbox": [-65, -40, 65, 60],
              "anchor_lonlat": [0, 10], "anchor_xy": [960, 540]}]
    beat = {"world_furniture": {
        "label_samudra": [["ATLANTIC OCEAN", -30, 20]]}}

    def gambar(**lain):
        kotak = {}
        im, _a = g._layer_world_furniture(
            beat, panel, 0.0, 130.0, (1920, 1080), None, kotak, **lain)
        return int(im[..., 3].max()), [
            x["nama"] for x in kotak.get("label", [])]

    penuh, nama = gambar()
    assert nama == ["ATLANTIC OCEAN"]
    separuh, _ = gambar(alam={"ATLANTIC OCEAN": 0.4})
    assert 0 < separuh < penuh
    _, nama = gambar(alam={"ATLANTIC OCEAN": 1.0})
    assert nama == []


def test_wash_akhir_kalimat_dimajukan():
    import plan_ke_beat as p

    def area(negara, detik, **lain):
        return dict(negara=negara, disebut_vo_detik=detik,
                    hilang_setelah_detik=3, **lain)

    a = [area("jin", 6.5)]
    pesan = p.majukan_wash(a, 7.6, 1.9)
    assert a[0]["disebut_vo_detik"] == 4.1 and "jin" in pesan[0]
    assert pratinjau.wash_telat(
        {"durasi_detik": 7.6, "areas": a}, 1.9) == ([], [])

    a = [area("aragon", 6.11), area("navarre", 7.93)]  # urutan VO tetap
    p.majukan_wash(a, 8.836, 3.1)
    assert a[0]["disebut_vo_detik"] < a[1]["disebut_vo_detik"] <= 5.336

    a = [area("england", 2.0), area("lama", 9.0, lanjutan={"sisa": 1})]
    assert p.majukan_wash(a, 10.0, 1.9) == []
    assert [x["disebut_vo_detik"] for x in a] == [2.0, 9.0]

    a = [area("song", 9.0)]  # kamera telat: tidak pernah di tengah gerak
    p.majukan_wash(a, 10.0, 8.0)
    assert a[0]["disebut_vo_detik"] == 8.445


def test_wash_telat():
    area = {"negara": "england", "disebut_vo_detik": 2.0,
            "hilang_setelah_detik": 5}
    lambat = _sek(durasi_detik=10.0, areas=[area])
    fail, warn = pratinjau.wash_telat(lambat, 8.5)
    assert "kamera baru berhenti" in fail[0] and not warn
    assert pratinjau.wash_telat(lambat, 2.9) == ([], [])
    akhir = _sek(durasi_detik=10.0, areas=[dict(area, disebut_vo_detik=9.0)])
    fail, warn = pratinjau.wash_telat(akhir, 2.9)
    assert not fail and "baru disebut" in warn[0]


def test_nama_telat_warn():
    _, warn = pratinjau.periksa(
        _sek(), [_info(["ENGLAND", "London"], 0.9)], _info(["ENGLAND"], 0.0))
    assert "sesudah detik 3.5: London" in warn[0]


def test_hanya_beat_peta():
    assert pratinjau.beat_peta({"sekuens": {}, "panel": [1]})
    assert not pratinjau.beat_peta({"still": {"a": 1}, "panel": [1]})
