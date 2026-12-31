"""daftar_peta: panel dikumpulkan unik per pusat+span, tile dihitung."""
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "creator" / "scripts"))
import daftar_peta as D  # noqa: E402
import render_panel_dem as rpd  # noqa: E402


def main():
    bbox = rpd.bbox_dari_pusat_span((100.17, 25.69), 24, (16, 9))
    beat = lambda k: {"kode": k, "panel": [{"bbox": bbox, "span_deg": 24}]}
    with tempfile.TemporaryDirectory() as t:
        plan = pathlib.Path(t) / "plan.json"
        plan.write_text(json.dumps({"beats": [beat("B2-10"), beat("B2-2"), {"kode": "B2-3"}]}), encoding="utf-8")
        assert D.main(["--ep", "2", "--out", t, str(plan)]) == 0
        r = json.loads((pathlib.Path(t) / "daftar-peta-ep2.json").read_text(encoding="utf-8"))["panel"]
        assert len(r) == 1 and r[0]["pusat"] == [100.17, 25.69] and r[0]["jenis"] == "dekat"
        assert r[0]["beat"] == ["B2-2", "B2-10"] and r[0]["blok"] == [2]
        t_ = r[0]["tile"]
        assert t_["jumlah"] == len(rpd.daftar_tile(bbox, t_["z"]))
        assert "Izin unduh" in (pathlib.Path(t) / "daftar-peta-ep2.md").read_text(encoding="utf-8")
    print("PASS daftar_peta")


if __name__ == "__main__":
    main()
