"""rel_timeline_ref / alpha / zoom: episode dari data, bukan tertanam."""
import json
import pathlib
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
S = pathlib.Path(__file__).resolve().parents[2] / "creator/scripts"
sys.path.insert(0, str(S))
import episode_data as ed  # noqa: E402
import rel_timeline_alpha as alpha  # noqa: E402
import rel_timeline_ref as ref  # noqa: E402


def jalan(skrip, *argv):
    p = subprocess.run([sys.executable, "-B", str(S / skrip), *argv],
                       capture_output=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout + p.stderr


ep2 = ed.pilih()
assert len(ref.CARDS) == 25 and len(ref.PERIODS) == 4 and ref.TICKS[1251] == 104

mentah = json.loads((ed.DATA_DIR / ed.BAWAAN_CLI).read_text(encoding="utf-8"))
mentah.update(episode_id="uji", episode=99, still_card_mengandung="uji-still")
del mentah["referensi"]
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "uji.json"
    p.write_text(json.dumps(mentah), encoding="utf-8")
    uji = ed.pilih(data=p)
    ref.pakai(uji)
    assert not ref.CARDS and not ref.TICKS
    kode, keluaran = jalan("rel_timeline_ref.py", "--data", str(p))
    assert kode and 'tanpa kunci "referensi"' in keluaran, keluaran
    # alpha: hanya still milik episode itu, warna dari arcs-nya
    for nama in ("x-baghdad-blok01.png", "x-uji-still-blok01.png"):
        (pathlib.Path(d) / nama).write_bytes(b"")
    warna, files = alpha.pilihan(d, uji)
    assert [f.name for f in files] == ["x-uji-still-blok01.png"]
    assert warna == [a[2] for a in uji["arcs"]]
    warna, files = alpha.pilihan(d, ep2)
    assert warna == alpha.ARCS and len(files) == 2
    kode, keluaran = jalan("rel_timeline_zoom_ke_world.py", "--riwayat",
                           "--data", str(p))
    assert kode and "khusus episode 2" in keluaran, keluaran
ref.pakai(ep2)
assert len(ref.CARDS) == 25
print("PASS test_ref_episode")
