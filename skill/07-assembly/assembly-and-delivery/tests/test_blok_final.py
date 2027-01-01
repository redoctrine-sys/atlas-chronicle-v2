#!/usr/bin/env python3
"""FINAL blok dan room tone opsional [Skipper 2027-01-01]."""
import pathlib
import sys
import tempfile
import wave

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "creator" / "scripts"),
                str(ROOT / "review-qc" / "scripts")]
import assemble_ep2  # noqa: E402
import manifest_check as mc  # noqa: E402

n = assemble_ep2.nama_keluaran
assert n("a.mp4", "FINAL", "blok") == "a_BLOK"
assert n("a_BLOK", "FINAL", "blok") == "a_BLOK"
assert n("a", "FINAL", "episode-penuh") == "a"
assert n("a", "ANIMATIC", "klip-uji") == "a_UJI"

# klip blok tengah boleh membawa JN penutup blok sebelumnya saja
segs = [{"heading": "Blok 1", "line_ids": ["B1-01", "JN1"]},
        {"heading": "Blok 2", "line_ids": ["B2-01", "JN2"]},
        {"heading": "Blok 3", "line_ids": ["B3-01"]}]


def man(*blok):
    return {"cakupan": "blok", "output": {"kind": "FINAL"}, "acts": [{
        "blocks": [{"heading": h, "lines": [{"id": i} for i in ids]}
                   for h, ids in blok]}]}


assert not mc.masalah_blok_final(man(("Blok 2", ["B2-01"])), segs)
assert not mc.masalah_blok_final(
    man(("Blok 1", ["JN1"]), ("Blok 2", ["B2-01"])), segs)
assert mc.masalah_blok_final(
    man(("Blok 1", ["B1-01", "JN1"]), ("Blok 2", ["B2-01"])), segs)
assert mc.masalah_blok_final(man(("Blok 3", [])), segs)

# manifest_audit: hanya baris di luar blok yang boleh diabaikan
luar = "FAIL B1-01: locked script line missing from manifest (x)\n"
akhir = "summary: 1 FAIL, 0 WARN, 0 NOT MEASURED"
m = man(("Blok 2", ["B2-01"]))
assert mc.hanya_luar_blok(m, None, luar + akhir)
assert not mc.hanya_luar_blok(m, None, luar.replace("B1-01", "B2-01") + akhir)
assert not mc.hanya_luar_blok(m, None, luar + "FAIL lain\n" + akhir)
assert not mc.hanya_luar_blok(m, None, luar + akhir.replace("0 NOT", "1 NOT"))

# room tone: tidak ada / senyap tanpa lisensi; rekaman asli tetap dipakai
d = pathlib.Path(tempfile.mkdtemp())
for nama, frame in (("senyap.wav", b"\0\0"), ("ruang.wav", b"\x05\0")):
    with wave.open(str(d / nama), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(48000)
        w.writeframes(frame * 4800)
for isi, dipakai in ((None, False), ("senyap.wav", False),
                     ("ruang.wav", True)):
    audio = {"gate0_decision": "tanpa bed, keputusan uji"}
    if isi:
        audio["room_tone"] = isi
    u = mc.audio_used({"audio": audio, "acts": []}, d)
    assert not u["problems"], u["problems"]
    assert any(x == "room_tone" for x, _ in u["used_files"]) == dipakai, isi
u = mc.audio_used({"audio": {"room_tone": "hilang.wav",
                             "gate0_decision": "tanpa bed, keputusan uji"}}, d)
assert any("room_tone not found" in p for p in u["problems"])
# orphan senyap diterima ledger, orphan berisi suara tetap ditolak
(d / "ledger.json").write_text('{"aset": []}', encoding="utf-8")
assets = d / "aset"
assets.mkdir()
(d / "senyap.wav").replace(assets / "senyap.wav")
_, baris = mc.run_ledger_check(d / "ledger.json", assets, None)
assert any("no music/SFX" in x for x in baris), baris  # bukan lolos buta
(d / "ruang.wav").replace(assets / "ruang.wav")
kode, baris = mc.run_ledger_check(d / "ledger.json", assets, None)
assert kode == 1 and any("ruang.wav" in x for x in baris), baris
print("PASS test_blok_final")
