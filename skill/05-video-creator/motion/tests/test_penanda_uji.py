#!/usr/bin/env python3
"""Kotak penanda: jalan di mode uji, tercatat `penanda`, dan tidak
pernah lolos mode final walau statusnya diubah jadi locked."""
import json
import os
import subprocess
import sys
import tempfile

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.normpath(os.path.join(HERE, "..", "creator", "scripts"))
SKILL = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, SCRIPTS)
sys.path.insert(0, os.path.join(SKILL, "07-assembly/assembly-and-"
                                "delivery/creator/scripts"))
import buat_penanda_uji as B  # noqa: E402
import plan_ke_beat as pb  # noqa: E402
import tulis_segments as ts  # noqa: E402


def rencana():
    ep = pb.rel_blok.episode_data.cari({"episode": 2})[0]
    fase = [{"nama": n, "durasi_detik": 0.2}
            for n in pb.rel_blok.urutan_untuk("still")]
    rel = {"kode": "B5-00", "peran": "rel", "durasi_detik": 0.2 * len(fase),
           "urutan_blok": list(pb.rel_blok.urutan_untuk("still")),
           "rel_blok": {"timeline_ref": "collage/" + ep["collage"],
                        "tile_ref": "x/" + ep["still_card_mengandung"]
                        + "-blok05.png", "world_ref": "uji/dunia",
                        "tile_rect_collage":
                            pb.rel_blok.geometri(5, ep)["tile"],
                        "world_proyeksi": "mercator",
                        "world_resep": "palet-v4", "fase": fase}}
    still = [{"kode": k, "peran": "still", "mode_still": "fullscreen",
              "aset_ref": r, "durasi_detik": 0.5}
             for k, r in (("B5-03", "uji/belum-ada"),
                          ("B5-04", "uji/sudah-ada"),
                          ("B5-05", "uji/penunjuk-lfs"))]
    return {"blok": "B5", "episode": 2, "beats": [rel] + still}

# Entri uji yang lengkap: catatan kerja, sha256, dan lisensi wajib ada.
LENGKAP = {"sha256": "0" * 64, "licence": "own code", "source": "tes",
           "catatan_kerja": dict(
               dict.fromkeys(("siapa", "diminta", "alat", "cara",
                              "diperiksa"), "fixture tes"),
               tanggal="2026-12-29", versi_repo="0000000")}


def siapkan(d):
    Image.new("RGB", (1920, 1080), (9, 9, 9)).save(d + "/ada.png")
    with open(d + "/lfs.png", "w", encoding="utf-8") as f:
        f.write("version https://git-lfs.github.com/spec/v1\n")
    with open(d + "/m03.json", "w", encoding="utf-8") as f:
        json.dump([dict(LENGKAP, id="uji/sudah-ada", path=d + "/ada.png",
                        status="LOCKED uji"),
                   dict(LENGKAP, id="uji/penunjuk-lfs",
                        path=d + "/lfs.png", status="LOCKED uji")], f)
    with open(d + "/plan.json", "w", encoding="utf-8") as f:
        json.dump(rencana(), f)
    r = subprocess.run(
        [sys.executable, "-X", "utf8", os.path.join(SCRIPTS, "buat_penanda_uji.py"),
         "--shot-plan", d + "/plan.json", "--asset-manifest",
         d + "/m03.json", "--out-dir", d + "/p"],
        capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout + r.stderr
    return d + "/p/penanda-manifest.json"


def main():
    with tempfile.TemporaryDirectory() as d:
        m = siapkan(d)
        isi = {e["id"]: e for e in json.load(open(m, encoding="utf-8"))}
        # aset yang benar-benar ada tidak diganti
        assert "uji/sudah-ada" not in isi and len(isi) == 5, list(isi)
        assert isi["uji/penunjuk-lfs"]["status_aset_asli"] == "LOCKED uji"
        assert Image.open(isi["uji/belum-ada"]["path"]).size == (1920, 1080)
        aset = pb.load_assets([m, d + "/m03.json"])
        beats, lap = pb.konversi(rencana(), None, aset, "uji")
        assert len(beats) == 4, lap["ditolak"]
        st = {b["kode"]: {a["status"] for a in b["asal_aset"]}
              for b in beats}
        assert st == {"B5-00": {"penanda"}, "B5-03": {"penanda"},
                      "B5-04": {"locked"}, "B5-05": {"penanda"}}, st
        print("[PASS] uji jalan, asal_aset mencatat penanda")
        # status diubah tangan jadi LOCKED: tetap ditolak final
        for e in isi.values():
            e["status"] = "LOCKED palsu"
        with open(m, "w", encoding="utf-8") as f:
            json.dump(list(isi.values()), f)
        beats, lap = pb.konversi(rencana(), None, pb.load_assets(
            [m, d + "/m03.json"]), "final")
        assert [b["kode"] for b in beats] == ["B5-04"], beats
        assert all("penanda" in t for t in lap["ditolak"]), lap
        print("[PASS] final menolak penanda walau status LOCKED")
        s, a = ts.status_dari({
            "asal_aset": [{"ref": "x", "status": "penanda"}],
            "mode_uji": False, "bukti_final": {"x": 1}})
        assert (s, a) == ("UJI", {"x": "PENANDA"}), (s, a)
        print("[PASS] segmen berpenanda tidak LOCKED, tercatat PENANDA")
        im = B.kotak((400, 200), "STILL\nB5-03")
        assert im.getpixel((200, 40)) == B.KERTAS
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
