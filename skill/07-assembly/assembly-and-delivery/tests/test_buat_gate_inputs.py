#!/usr/bin/env python3
"""buat_gate_inputs.py: berkas dari deklarasi + mp4 diterima pemeriksa
asli; yang fieldnya tidak tercatat tidak ditulis. Exit 3 bila ffmpeg
absen (NOT MEASURED)."""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "creator" / "scripts"))
import buat_gate_inputs as bg  # noqa: E402
import susun_manifest as sm  # noqa: E402


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def info(km):
    return {"frame_km": km, "alpha_world_furniture": 0.0, "metadata_piksel": {
        "label_rects": [{"nama": "Baghdad", "jenis": "kota",
                         "rect": [100, 100, 300, 140]}],
        "furniture": {"tahun_pojok": [20, 20, 200, 80]},
        "elemen": {"kompas": None}, "banner_rects": []}}


def segmen(td, sid, onset, dek, warna):
    mp4, d = td / (sid + ".mp4"), td / (sid + ".deklarasi.json")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                    "%s=s=1920x1080:r=24:d=1" % warna, "-pix_fmt", "yuv420p",
                    str(mp4)], check=True)
    d.write_text(json.dumps(dek), encoding="utf-8")
    return {"id": sid, "file": mp4.name, "sha256": sha(mp4), "width": 1920,
            "height": 1080, "fps": 24, "frames": 24, "durasi_s": 1.0,
            "onset_s": onset, "deklarasi": d.name,
            "deklarasi_sha256": sha(d)}


def baris(i, seg, onset):
    return {"id": "B01-%02d" % i, "text": "Baghdad.", "onset_s": onset,
            "duration_s": 0.8, "images": [{"file": seg + ".mp4",
            "owner": "05", "potong_kata": None, "fallback_tier": 0}]}


def cek(skrip, flag, f):
    r = subprocess.run([sys.executable, "-X", "utf8", str(SKILL / skrip),
                        flag, str(f)], capture_output=True, text=True,
                       encoding="utf-8")
    return r.returncode, r.stdout


def efek_sync(td, peta):
    """Efek dan sync dari catatan render; kata_ts estimated ditolak."""
    efek = {"id": "wash-X", "kind": "wash-reveal", "trigger_word": "Baghdad",
            "mulai_detik": 0.5, "duration_s": 1.6, "data": {"negara": "X"}}
    man = {"segments": [segmen(td, "E", 0.0, dict(
        peta, efek_tergambar=[efek]), "testsrc")],
        "episode": "uji", "script_sha256": "0" * 64,
        "acts": [{"id": "act-1", "blocks": [{"id": "B01", "onset_s": 0.0,
                  "lines": [dict(baris(1, "E", 0.1), subtitle_kartu=[{
                      "teks": "Baghdad.", "mulai_detik": 0.1,
                      "selesai_detik": 0.9}], kata_ts=[{
                          "kata": "Baghdad.", "mulai_s": 0.3,
                          "ts_sumber": "estimated"}])]}]}]}
    hasil, catatan = bg.buat(man, td / "efek.json")
    assert "effect_check" in hasil and "sync_check" not in hasil, catatan
    rc, out = cek("05-video-creator/motion/review-qc/scripts/"
                  "effect_check.py", "--effects", hasil["effect_check"][0])
    assert rc == 0, out
    man["acts"][0]["blocks"][0]["lines"][0]["kata_ts"][0]["ts_sumber"] = "asr"
    hasil, catatan = bg.buat(man, td / "efek.json")
    rc, out = cek("05-video-creator/sync/review-qc/scripts/sync_check.py",
                  "--sync", hasil["sync_check"][0])
    assert rc == 0, (out, catatan)
    b = json.loads(hasil["sync_check"][0].read_text(encoding="utf-8"))
    assert b["bindings"][0]["visual_onset_s"] == 0.5
    assert b["bindings"][0]["word_onset_s"] == 0.4


def kutipan(td):
    """Kartu kutipan ditulis hanya bila verifikasinya tercatat."""
    dek = {"mode_data": "quote", "quote_verified": True,
           "act_boundary": True, "fase_jeda": [{
               "jenis": "quote", "mulai_detik": 3.0, "selesai_detik": 10.0}]}
    man = {"segments": [segmen(td, "Q", 0.0, dek, "testsrc")],
           "acts": [{"id": "act-1", "blocks": [{
               "id": "B01", "onset_s": 0.0, "lines": []}]}]}
    hasil, catatan = bg.buat(man, td / "kutip.json")
    rc, out = cek("05-video-creator/effects/review-qc/scripts/"
                  "state_check.py", "--states", hasil["state_check"][0])
    assert rc == 0, out


def main():
    if not shutil.which("ffmpeg"):
        print("NOT MEASURED: ffmpeg absen")
        return 3
    with tempfile.TemporaryDirectory() as tmp:
        td = pathlib.Path(tmp).resolve()
        peta = {"wash": [], "info_perubahan": [[0.0, info(2000)],
                                               [0.5, info(2000)]]}
        man = {"episode": "uji", "script_sha256": "0" * 64,
               "segments": [segmen(td, "A", 0.0, peta, "testsrc"),
                            segmen(td, "B", 1.0, peta, "testsrc2")],
               "acts": [{"id": "act-1", "blocks": [{
                   "id": "B01", "onset_s": 0.0, "lines": [
                       baris(1, "A", 0.1), baris(2, "B", 1.1)]}]}]}
        hasil, catatan = bg.buat(man, td / "asm.json")
        assert sorted(hasil) == ["layout_check", "manifest_audit",
                                 "state_check"], catatan
        # render lama (tanpa efek_tergambar): effect/sync tidak ditulis
        assert {c.split(":")[0] for c in catatan} == set(bg.TIDAK_ADA) | {
            "effect_check", "sync_check"}
        efek_sync(td, peta)
        kutipan(td)
        assert len(hasil["layout_check"]) == 1  # frame kembar sekali saja
        rc, out = cek("05-video-creator/effects/review-qc/scripts/"
                      "state_check.py", "--states", hasil["state_check"][0])
        assert rc == 0, out
        rc, out = cek("05-video-creator/scene/review-qc/scripts/"
                      "layout_check.py", "--rects", hasil["layout_check"][0])
        assert rc == 0, out
        rc, out = cek("08-qc/continuity-review/review-qc/scripts/"
                      "manifest_audit.py", "--manifest",
                      hasil["manifest_audit"][0])
        # tanpa --script: hanya teks==naskah yang NOT MEASURED
        assert rc == 3 and "0 FAIL" in out and "1 NOT MEASURED" in out, out
        # susun_manifest FINAL memasukkannya; --gate-input menang
        (td / "p.json").write_text("{}", encoding="utf-8")
        asli, sm.susun = sm.susun, lambda *a: dict(
            man, cakupan="klip-uji", output={"durasi_s": 2.0})
        try:
            argv = ["--kind", "FINAL", "--out", str(td / "asm.json"),
                    "--gate-input", "layout_check=%s" % (td / "p.json")]
            for k in ("naskah", "vo-manifest", "vo-dir", "plan",
                      "segmen-dir", "audio"):
                argv += ["--" + k, str(td / "p.json")]
            assert sm.main(argv) == 0
        finally:
            sm.susun = asli
        gi = json.loads((td / "asm.json").read_text(
            encoding="utf-8"))["gate_inputs"]
        assert gi["layout_check"] == ["p.json"], gi
        assert gi["state_check"] == ["asm.gate/states.json"], gi
        assert "sync_check" not in gi and "effect_check" not in gi
        # --blok: hanya FINAL satu blok
        assert sm.cakupan_rakit(True, "FINAL", 1, 9) == "blok"
        assert sm.cakupan_rakit(False, "FINAL", 1, 9) == "klip-uji"
        for kind, n in (("ANIMATIC", 1), ("FINAL", 2)):
            try:
                sm.cakupan_rakit(True, kind, n, 9)
            except sm.Kurang:
                continue
            raise AssertionError("--blok lolos %s %d" % (kind, n))
        # kutipan, dan peta tanpa kotak terukur: tidak ditulis
        man["segments"] = [
            segmen(td, "A", 0.0, {"mode_data": "quote"}, "testsrc"),
            segmen(td, "B", 1.0, {"wash": []}, "testsrc2")]
        hasil, catatan = bg.buat(man, td / "lain.json")
        assert list(hasil) == ["manifest_audit"], (hasil, catatan)
        # segmen berubah sesudah manifest disusun: tidak ada yang ditulis
        man["segments"][0]["sha256"] = "0" * 64
        assert bg.buat(man, td / "ubah.json")[0] == {}
    print("PASS test_buat_gate_inputs")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
