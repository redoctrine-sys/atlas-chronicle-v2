"""ambil_flag/ambil_coa: unduhan gagal tidak membuang entri MANIFEST lama."""
import importlib.util
import json
import pathlib
import tempfile

RAW = pathlib.Path(__file__).resolve().parents[3]


def muat(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    for rel in ("flag/creator/scripts/ambil_flag.py", "coa/creator/scripts/ambil_coa.py"):
        m = muat(RAW / rel)
        with tempfile.TemporaryDirectory() as t:
            m.RESULT = pathlib.Path(t)
            man = m.RESULT / "MANIFEST.json"
            man.write_text(json.dumps([{"name": "A.png", "status": "locked"},
                                       {"name": "B.png", "status": "locked"}]), encoding="utf-8")
            base = dict(size=1, sha256="x", game="eu4", key="K", name="n", tier="", width=1,
                        height=1, mode="RGBA", url="u", source_page="s", licence="l")
            m.grab = lambda r: r
            assert m.finish([dict(base, file="A.png", ok=True),
                             dict(base, file="B.png", ok=False, error="404")]) == 1
            d = {x["name"]: x for x in json.loads(man.read_text(encoding="utf-8"))}
            assert set(d) == {"A.png", "B.png"} and d["A.png"]["status"] == "locked", d
            sebelum = man.read_text(encoding="utf-8")
            assert m.finish([]) == 1 and man.read_text(encoding="utf-8") == sebelum
        print("PASS", rel)


if __name__ == "__main__":
    main()
