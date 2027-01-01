#!/usr/bin/env python3
"""peta_wilayah.py dengan data sintetis: rencana, mask ujung-ke-ujung,
tolak timpa, masukan hilang. Butuh numpy + PIL."""
import json
import pathlib
import subprocess
import sys
import tempfile

ENV = pathlib.Path(__file__).resolve().parents[2]
SKRIP = ENV / "creator" / "scripts" / "peta_wilayah.py"


def jalan(*arg):
    return subprocess.run([sys.executable, "-X", "utf8", str(SKRIP), *arg],
                          capture_output=True, text=True, encoding="utf-8")


def main():
    with tempfile.TemporaryDirectory() as t:
        td = pathlib.Path(t)
        (td / "d.json").write_text(json.dumps({
            "slug": "uji", "span": [24, 12],
            "wilayah": {"kota": {"pusat": [10, 10], "span_akhir": 24, "pihak": [
                {"id": "raja", "tahun": 1250, "nama_cliopatria": "Raja Uji"}]}}}),
            encoding="utf-8")
        (td / "c.geojson").write_text(json.dumps({"features": [{
            "properties": {"Name": "Raja Uji", "Type": "POLITY", "FromYear": 1200, "ToYear": 1300},
            "geometry": {"type": "Polygon", "coordinates": [
                [[5, 5], [15, 5], [15, 15], [5, 15], [5, 5]]]}}]}),
            encoding="utf-8")
        dasar = ("--data", str(td / "d.json"), "--out-dir", str(td / "out"),
                 "--tanggal", "20270101", "--cliopatria", str(td / "c.geojson"))
        r = jalan(*dasar, "--rencana")
        assert r.returncode == 0 and "--span-deg 24" in r.stdout, r.stderr
        assert "--span-deg 12" not in r.stdout
        # mask tanpa panel = galat bernama
        r = jalan(*dasar, "--hanya", "mask")
        assert r.returncode == 1 and "panel belum ada" in r.stderr, r.stderr
        (td / "out" / "base-map").mkdir(parents=True)
        (td / "out" / "base-map" /
         "20270101-kota-environment-base-map-panel-dem-span24-uji.meta.json"
         ).write_text(json.dumps({"bbox": [-2, 4, 22, 16], "panel_px": [256, 144],
                                  "nama": "kota-span24-uji"}), encoding="utf-8")
        r = jalan(*dasar, "--hanya", "mask")
        assert r.returncode == 0, r.stdout + r.stderr
        assert len(list((td / "out" / "mask").glob("*.png"))) == 1
        r = jalan(*dasar, "--hanya", "mask")
        assert r.returncode == 1 and "--timpa" in r.stderr, r.stderr
        r = jalan(*dasar, "--hanya", "mask", "--timpa")
        assert r.returncode == 0, r.stderr
        r = jalan("--data", str(td / "tidak-ada.json"), "--out-dir", str(td))
        assert r.returncode == 1 and "tidak-ada.json" in r.stderr, r.stderr
    # data episode 2 yang dikirim terbaca
    r = jalan("--data", str(ENV / "creator/support/peta/episode-02-peta-wilayah.json"),
              "--out-dir", "x", "--rencana")
    assert r.returncode == 0, r.stderr
    print("PASS test_peta_wilayah")
    return 0


if __name__ == "__main__":
    sys.exit(main())
