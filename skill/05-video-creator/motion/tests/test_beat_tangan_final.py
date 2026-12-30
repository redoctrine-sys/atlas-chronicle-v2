#!/usr/bin/env python3
"""R-10: beat tulisan tangan tidak bisa jadi segmen LOCKED.

Rantai nyata render_frame_peta -> tulis_segments lewat baris
perintah; hanya pemeriksaan G-SHOT (punya tesnya sendiri di 04)
yang ditiru pada kasus positif."""
import copy
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
MOTION = os.path.join(HERE, "..", "creator", "scripts")
TULIS = os.path.join(SKILL, "07-assembly/assembly-and-delivery/"
                     "creator/scripts/tulis_segments.py")
for p in (os.path.join(SKILL, "04-shot-plan/story-and-shots/"
                       "review-qc/scripts"),
          os.path.dirname(TULIS), MOTION):
    sys.path.insert(0, p)
import plan_ke_beat as pb  # noqa: E402
import render_frame_peta as R  # noqa: E402
import shotplan_check as sc  # noqa: E402
import tulis_segments as ts  # noqa: E402


def jalan(*a):
    r = subprocess.run([sys.executable, "-X", "utf8", *a], capture_output=True,
                       text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr

# Entri uji yang lengkap: catatan kerja, sha256, dan lisensi wajib ada.
LENGKAP = {"sha256": "0" * 64, "licence": "own code", "source": "tes",
           "catatan_kerja": dict(
               dict.fromkeys(("siapa", "diminta", "alat", "cara",
                              "diperiksa"), "fixture tes"),
               tanggal="2026-12-29", versi_repo="0000000")}


def siapkan(d, status="LOCKED fixture"):
    Image.new("RGB", (1920, 1080), (90, 60, 30)).save(
        os.path.join(d, "still.png"))
    plan = {"blok": "B2", "episode": 2, "fps": 24, "beats": [
        {"kode": "B2-S", "peran": "still", "mode_still": "fullscreen",
         "aset_ref": "uji/still", "durasi_detik": 0.5}]}
    aset = [dict(LENGKAP, id="uji/still",
                 path=os.path.join(d, "still.png"),
                 status=status, licence_status="own-code")]
    for n, isi in (("plan.json", plan), ("aset.json", aset),
                   ("bukti.json", {"gate": "G-SHOT"})):
        json.dump(isi, open(os.path.join(d, n), "w", encoding="utf-8"))
    return plan


def segmen(d, *opsi):
    mp4 = os.path.join(d, "B2-S.mp4")
    rc, out = jalan(os.path.join(MOTION, "render_frame_peta.py"),
                    "--beat", os.path.join(d, "beat.json"),
                    "--out", mp4, *opsi)
    if rc:
        return rc, out
    json.dump({}, open(os.path.join(d, "asm.json"), "w", encoding="utf-8"))
    rc, out2 = jalan(TULIS, "--manifest", os.path.join(d, "asm.json"),
                     "--segmen", mp4, "--out",
                     os.path.join(d, "asm2.json"))
    assert rc == 0, out2
    return 0, json.load(open(os.path.join(d, "asm2.json"), encoding="utf-8"))[
        "segments"][0]


def beat_final(d, plan):
    b, _ = pb.konversi(plan, None, pb.load_assets(
        [os.path.join(d, "aset.json")]), "final")
    return b[0] if b else None


def tes_beat_tangan_mengaku_locked(d):
    beat = beat_final(d, siapkan(d))
    assert beat["asal_aset"][0]["status"] == "locked"
    beat["kode"] = "KARANGAN"
    json.dump(beat, open(os.path.join(d, "beat.json"), "w", encoding="utf-8"))
    rc, s = segmen(d)
    assert rc == 0 and s["status"] == "UJI" and s["mode_uji"], s
    rc, out = segmen(d, "--shot-plan", os.path.join(d, "plan.json"),
                     "--gshot-bukti", os.path.join(d, "bukti.json"),
                     "--asset-manifest", os.path.join(d, "aset.json"))
    assert rc == 1 and "G-SHOT ditolak" in out, out
    rc, out = segmen(d, "--shot-plan", os.path.join(d, "plan.json"))
    assert rc == 1 and "bersama" in out, out


def tes_bukti_dihitung_ulang(d):
    """Beat asli adapter lolos; diubah satu field, aset yang tidak
    terkunci, dan kode yang tidak ada di plan ditolak."""
    plan = siapkan(d)
    beat = json.loads(json.dumps(beat_final(d, plan)))
    arg = [os.path.join(d, n) for n in ("plan.json", "bukti.json")]
    aset = [os.path.join(d, "aset.json")]
    asli = sc.cek_bukti
    sc.cek_bukti = lambda *a, **k: (True, "ditiru")
    try:
        ok = R.bukti_final(beat, *arg, None, aset)
        assert len(ok["shot_plan_sha256"]) == 64
        ubah = copy.deepcopy(beat)
        ubah["still"]["durasi_detik"] = 9.0
        for b, pesan in ((ubah, "still.durasi_detik"),
                         (dict(beat, kode="X"), "tidak ada di plan")):
            try:
                R.bukti_final(b, *arg, None, aset)
                raise AssertionError("lolos: " + pesan)
            except ValueError as e:
                assert pesan in str(e), e
        siapkan(d, "TEST belum dikunci")
        try:
            R.bukti_final(beat, *arg, None, aset)
            raise AssertionError("aset TEST lolos final")
        except ValueError as e:
            assert "belum dikunci" in str(e), e
    finally:
        sc.cek_bukti = asli
    dek = {"asal_aset": beat["asal_aset"]}
    R.lengkapi_deklarasi(dek, beat, False, ok)
    assert ts.status_dari(dek) == ("LOCKED", {})
    R.lengkapi_deklarasi(dek, beat, False, None)
    assert ts.status_dari(dek)[0] == "UJI"


def tes_mask_test_terbawa(_d):
    """Wash bermask TEST tidak pernah LOCKED, juga bila asal_aset
    lupa mencantumkan mask-nya."""
    dek = {"asal_aset": [{"ref": "a", "status": "locked"}],
           "bukti_final": {"x": 1}, "mode_uji": False,
           "mask": {"status_kunci": "TEST"}}
    assert ts.status_dari(dek) == ("LOCKED", {})
    assert ts.status_dari(dict(dek, wash=[{"negara": "mongol"}])) == (
        "UJI", {"mask mongol": "TEST"})


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    gagal = 0
    for nama, fn in sorted(globals().copy().items()):
        if nama.startswith("tes_"):
            try:
                with tempfile.TemporaryDirectory() as d:
                    fn(d)
                print("[PASS]", nama)
            except Exception as e:  # noqa: BLE001
                gagal += 1
                print("[FAIL]", nama, type(e).__name__, str(e)[:400])
    print("FAILURES", gagal)
    sys.exit(1 if gagal else 0)
