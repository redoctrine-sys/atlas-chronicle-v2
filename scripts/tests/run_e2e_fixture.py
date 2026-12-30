#!/usr/bin/env python3
"""End-to-end fixture jalur sah ep2+ (blok non-prolog, mode UJI):
plan 04 -> gate 04 -> plan_ke_beat -> render_frame_peta --kode ->
tulis_segments -> preflight --plan -> satu mp4 pendek.

Menggantikan fixture lama lewat adapter_04_05.py, yang BUKAN bukti
jalur ep2+ (review Opus T6; riwayatnya ada di git). Aset sintetis
di tmp (tanpa LFS): ini membuktikan sambungan antartahap, bukan
tampilan dan bukan produksi. Probe negatif: file beats[] tanpa
--kode ditolak; header episode lain ditolak gate 04 dan adapter.
Exit 0 pass, 1 mismatch, 3 ffmpeg absen (NOT MEASURED)."""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKILL = ROOT / "skill"
sys.path.insert(0, str(SKILL / "03-raw-asset/rel-timeline/creator/scripts"))
import rel_blok  # noqa: E402

GATE = SKILL / "04-shot-plan/story-and-shots/review-qc/scripts/shotplan_check.py"
ADAPTER = SKILL / "05-video-creator/motion/creator/scripts/plan_ke_beat.py"
RENDER = SKILL / "05-video-creator/motion/creator/scripts/render_frame_peta.py"
TULIS = SKILL / "07-assembly/assembly-and-delivery/creator/scripts/tulis_segments.py"
PREFLIGHT = SKILL / "08-qc/video-qa/creator/scripts/preflight.py"
FAILURES = []


def run(*args):
    r = subprocess.run([sys.executable, "-X", "utf8", *[str(x) for x in args]],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def cek(nama, syarat, rincian=""):
    print(f"[{'PASS' if syarat else 'FAIL'}] {nama}")
    if not syarat:
        print(rincian[-3000:])
        FAILURES.append(nama)


def aset(td):
    ep = rel_blok.episode_data.cari({"episode": 2})[0]
    daftar = []
    for ref, nama, ukuran, warna in (
            ("uji/collage", ep["collage"], (2048, 1152), (210, 190, 150)),
            ("uji/tile", "uji-baghdad-rel-timeline-still-card-blok02.png",
             (2048, 1152), (120, 20, 20)),
            ("uji/world", "world.png", (1920, 1080), (204, 195, 169)),
            ("uji/still", "still.png", (1920, 1080), (90, 60, 30))):
        Image.new("RGB", ukuran, warna).save(td / nama)
        daftar.append({"id": ref, "path": str(td / nama),
                       "status": "test", "licence_status": "own-code"})
    (td / "aset.json").write_text(json.dumps(daftar), encoding="utf-8", newline="\n")
    return ep


def rencana(ep):
    kategori = sorted(p.parent.name for p in
                      SKILL.glob("03-raw-asset/*/SKILL.md"))

    def inv(**dipakai):
        return {k: ({"status": "dipakai", "ref": dipakai[k.replace("-", "_")],
                     "trigger": "fixture", "ukuran": [1920, 1080],
                     "wash_state": "non-wash", "palet": "palet-v4"}
                    if k.replace("-", "_") in dipakai else
                    {"status": "tidak-dipakai", "alasan": "tidak tampil di beat ini"})
                for k in kategori}

    umum = {"sfx_alasan_tanpa": "fixture tanpa audio",
            "furniture_tunggal": {"chip_tahun": 1, "subtitle": 1},
            "teks_layar": [], "efek": [], "fallback": 0}
    # beat berikutnya still: pembuka tanpa peta dunia
    urut = list(rel_blok.urutan_untuk("still"))
    rel = dict(umum, kode="B2-R", baris=["B2-01"], vo="In Cairo they wait.",
               peran="rel", peta_jenis="still", durasi_detik=2.0,
               aset_ref=["uji/collage", "uji/tile"], urutan_blok=urut,
               rel_blok={"timeline_ref": "uji/collage",
                         "tile_ref": "uji/tile",
                         "tile_rect_collage": rel_blok.geometri(2, ep)["tile"],
                         "fase": [{"nama": n, "durasi_detik": d} for n, d in
                                  zip(urut, (0.5, 0.7, 0.4, 0.4))]},
               inventaris_aset=inv(rel_timeline="uji/collage"))
    still = dict(umum, kode="B2-S", baris=["B2-02"], vo="The city holds.",
                 peran="still", mode_still="fullscreen", aset_ref="uji/still",
                 durasi_detik=2.0, inventaris_aset=inv(still="uji/still"))
    return {"blok": "B2", "episode": 2, "fps": 24,
            "jalur_renderer": "render_frame_peta.py",
            "subtitle_dibakar_di": "07-assembly", "subtitle_terbakar": False,
            "status_kunci": {"mask": "TEST", "banner": "UJI"},
            "naskah_sha256": "0" * 64,
            # tujuan Rel = still: item 5 jujur pending (gate HELD)
            "rel_checklist": dict({k: "pass" for k in
                                   ("background", "rel", "script", "still")},
                                  map="pending", pending_skipper=True),
            "baris_wajib": ["B2-01", "B2-02"], "jn_hening": [],
            "beats": [rel, still]}


def main():
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        print("NOT MEASURED: ffmpeg/ffprobe absen")
        return 3
    with tempfile.TemporaryDirectory() as tmp:
        td = pathlib.Path(tmp)
        plan = rencana(aset(td))
        (td / "plan.json").write_text(json.dumps(plan), encoding="utf-8", newline="\n")
        rc, out = run(GATE, "--manifest", td / "plan.json", "--stage",
                      "sheet", "--asset-manifest", td / "aset.json")
        cek("04 gate sheet tanpa FAIL (HELD item 5)", rc == 2, out)
        rc, out = run(ADAPTER, "--shot-plan", td / "plan.json",
                      "--asset-manifest", td / "aset.json", "--mode", "uji",
                      "--out", td / "beat.json")
        cek("05 adapter menulis beats[]", (td / "beat.json").is_file(), out)
        rc, out = run(RENDER, "--beat", td / "beat.json", "--out",
                      td / "x.mp4")
        cek("probe beats[] tanpa --kode FAIL", rc == 1 and "--kode" in out,
            out)
        (td / "seg").mkdir()
        segmen = []
        for b in plan["beats"]:
            seg = td / "seg" / (b["kode"] + ".mp4")
            rc, out = run(RENDER, "--beat", td / "beat.json", "--kode",
                          b["kode"], "--out", seg, "--mode-uji")
            cek("05 render %s" % b["kode"], rc == 0 and seg.is_file(), out)
            segmen += ["--segmen", seg]
        (td / "asm.json").write_text("{}", encoding="utf-8", newline="\n")
        rc, out = run(TULIS, "--manifest", td / "asm.json", *segmen,
                      "--out", td / "asm-seg.json")
        cek("07 tulis_segments", rc == 0, out)
        rc, out = run(PREFLIGHT, "--plan", td / "plan.json", "--segmen-dir",
                      td / "seg", "--beat", td / "beat.json")
        cek("08 preflight: 0 FAIL, TIDAK DIUKUR dilaporkan (exit 3)",
            rc == 3 and " 0 FAIL" in out, out)
        (td / "daftar.txt").write_text("".join(
            "file 'seg/%s.mp4'\n" % b["kode"] for b in plan["beats"]), encoding="utf-8", newline="\n")
        r = subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
             "-i", str(td / "daftar.txt"), "-c", "copy",
             str(td / "blok-UJI.mp4")], capture_output=True, text=True, encoding="utf-8")
        cek("satu mp4 UJI", r.returncode == 0
            and (td / "blok-UJI.mp4").stat().st_size > 1000, r.stderr)
        lain = dict(plan, episode=3)
        (td / "lain.json").write_text(json.dumps(lain), encoding="utf-8", newline="\n")
        rc, out = run(GATE, "--manifest", td / "lain.json", "--stage",
                      "sheet")
        cek("probe episode lain: gate 04 FAIL",
            rc == 1 and "data Rel Timeline" in out, out)
        rc, out = run(ADAPTER, "--shot-plan", td / "lain.json",
                      "--asset-manifest", td / "aset.json", "--mode", "uji",
                      "--out", td / "beat-lain.json")
        cek("probe episode lain: adapter menolak",
            rc != 0 and "data Rel Timeline" in out, out)
    print("PASS" if not FAILURES else "FAIL %r" % FAILURES)
    return 1 if FAILURES else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
