#!/usr/bin/env python3
"""Jalur render frame peta produksi (05-video-creator).

Jalur renderer sah ep2+ [LOCKED Skipper 2026-12-28 07:03
WIB "Kunci kelimanya sesuai saranmu" vonis 2]: modul ini;
engine v1 hanya riwayat/ep1. FPS ep2+ 24 terkunci (vonis
1, FPS_KANONIK model_30s — fps lain ditolak jelas).
Subtitle TIDAK dibakar default (vonis 3): burn-in pemilik
assembly 07, segmen 05 bersih; hanya pratinjau UJI
eksplisit (--mode-uji / mode_uji:true) yang membakar.
Wash hilang dihitung sejak wash penuh (vonis 4). Mask
status TEST + banner status UJI belum dikunci (vonis 5),
klaim terkunci ditolak. Deklarasi render mencatat fps/
jalur_renderer/subtitle_terbakar/status itu.

Link renderer_opsi_c (03-raw-asset/environment, §1M/§1N)
ke produksi: beat peta dari shot-plan (04) dirender di sini,
bukan script lepas. Assembly (07) mengonsumsi frame/segmen
silent + deklarasi/provenance yang ditulis adapter ini;
gate 08 membaca bukti_piksel dari deklarasi itu.

Beat JSON:
{"kode": "P03", "frame_km": 12000, "base": "path/base.png",
 "areas": [{"negara": "abbasid", "rgb": [196,64,38],
            "mask": "path/mask.png"}],
 "labels": [{"kelas": "negara", "teks": "...", "xy": [x, y]}],
 "sungai_mask": "path/sungai.png" (opsional),
 "banner": [{"pihak": "mongol", "layer1": "skill/03-raw-asset/"
   "banner-label/result/...layer1....png", "layer2": "...layer2...",
   "xy": [x, y], "tinggi": 180, "coa_centered": true,
   "margin_px": 29}] (opsional, dua layer terkunci 19:24,
   CoA centered margin>=8px 19:23; layer1 alpha bersih),
 "pin": [{"aset": "skill/03-raw-asset/city-pin/result/...png",
   "xy": [x, y], "tinggi": 40}] (opsional, pin terkunci),
 "transisi": "zoom-kontinu"}
Path relatif terhadap file beat JSON. Level dunia
(frame_km >= 8000) wash tint saja tanpa border [LOCKED
Skipper 2026-12-27 18:41]; zoom dekat border opsi C.

Pakai:
  python3 render_frame_peta.py --beat beat.json --out frame.png
  python3 render_frame_peta.py --beat beat.json --out seg.mp4
    (beat berisi "sekuens": grammar temporal model 30s
    §1O dijalankan per frame — reveal wash sesudah settle,
    label ramp span, jalan+pin+kepadatan, settle kamera,
    chip/SFX menempel momen, wash VO bergantian hilang;
    deklarasi memuat cue SFX untuk assembly 07)
Menulis frame.png + frame.deklarasi.json (deklarasi_wash,
deklarasi_layer, bukti_piksel, provenance) dan menolak
(exit 1) bila gate piksel/deklarasi FAIL.
"""
import argparse
import json
import os
import sys

import numpy as np
from PIL import Image

_HERE = os.path.dirname(os.path.abspath(__file__))
_ENV = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset",
    "environment", "creator", "scripts"))
sys.path.insert(0, _ENV)
from model_30s import (BANNER_STATUS_KUNCI, FPS_KANONIK,  # noqa: E402
                       JALUR_RENDERER_SAH_EP2,
                       MASK_STATUS_KUNCI, SUBTITLE_DIBAKAR_DI,
                       cek_lima_vonis)
from renderer_opsi_c import (buat_label_layer, cek_piksel_opsi_c,
                             render_opsi_c)  # noqa: E402
from wash_warna import cek_deklarasi_wash  # noqa: E402


def _mode_uji(beat, cli=False):
    sek = beat.get("sekuens") or {}
    return bool(cli or beat.get("mode_uji") is True
                or sek.get("mode_uji") is True)


def _validasi_lima_vonis(beat, mode_uji):
    """Tolak jelas pelanggaran lima vonis di pintu render.

    fps absen = default FPS_KANONIK; fps lain ep2+ FAIL.
    Mengembalikan dict field deklarasi lima vonis."""
    sek = beat.get("sekuens") or {}
    episode = beat.get("episode", sek.get("episode", 2))
    fps = beat.get("fps", sek.get("fps", FPS_KANONIK))
    if episode >= 2 and fps != FPS_KANONIK:
        raise ValueError(
            "fps %r ditolak: FPS ep2+ terkunci %d [LOCKED "
            "Skipper 2026-12-28 07:03 vonis 1]"
            % (fps, FPS_KANONIK))
    jalur = beat.get("jalur_renderer",
                     sek.get("jalur_renderer",
                             JALUR_RENDERER_SAH_EP2))
    if episode >= 2 and jalur != JALUR_RENDERER_SAH_EP2:
        raise ValueError(
            "jalur_renderer %r ditolak: jalur sah ep2+ %r, "
            "engine v1 riwayat/ep1 saja [LOCKED Skipper "
            "2026-12-28 07:03 vonis 2]"
            % (jalur, JALUR_RENDERER_SAH_EP2))
    terbakar = beat.get("subtitle_terbakar",
                        sek.get("subtitle_terbakar", False))
    if terbakar is True and not mode_uji:
        raise ValueError(
            "subtitle_terbakar true tanpa mode_uji ditolak: "
            "segmen 05 bersih, burn-in di 07-assembly "
            "[LOCKED Skipper 2026-12-28 07:03 vonis 3]")
    for nama, wajib in (("mask", MASK_STATUS_KUNCI),
                        ("banner", BANNER_STATUS_KUNCI)):
        nilai = beat.get(nama + "_status_kunci",
                         sek.get(nama + "_status_kunci"))
        if nilai is not None and nilai != wajib:
            raise ValueError(
                "%s status_kunci %r ditolak: wajib %r, "
                "belum dikunci, klaim terkunci FAIL "
                "[LOCKED Skipper 2026-12-28 07:03 vonis 5]"
                % (nama, nilai, wajib))
    for b in beat.get("banner") or []:
        if isinstance(b, dict) and b.get("status_kunci") \
                not in (None, BANNER_STATUS_KUNCI):
            raise ValueError(
                "banner %r status_kunci %r ditolak: wajib "
                "%r, belum dikunci [LOCKED 2026-12-28 "
                "vonis 5]" % (b.get("pihak"),
                              b.get("status_kunci"),
                              BANNER_STATUS_KUNCI))
    return {"fps": fps, "jalur_renderer": jalur,
            "subtitle_dibakar_di": SUBTITLE_DIBAKAR_DI,
            "mode_uji": bool(mode_uji),
            "mask": {"status_kunci": MASK_STATUS_KUNCI},
            "banner_status_kunci": BANNER_STATUS_KUNCI}


def render_beat_peta(beat, akar=".", mode_uji=False):
    """Render satu beat peta; kembalikan (frame, deklarasi)."""
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    def path(p):
        return p if os.path.isabs(p) else os.path.join(akar, p)

    base = np.asarray(Image.open(path(beat["base"])).convert("RGB"))
    def mask(path_mask):
        im = Image.open(path(path_mask)).convert("L")
        if im.size != (base.shape[1], base.shape[0]):
            im = im.resize((base.shape[1], base.shape[0]),
                           Image.LANCZOS)
        return np.asarray(im) > 127

    # areas boleh []/hilang: prolog mulai world non-wash,
    # jalur komposit §1N yang sama (P1-4/P1-8).
    areas = [{"negara": a["negara"], "rgb": a["rgb"],
              "mask": mask(a["mask"]),
              "hilang_setelah_detik":
                  a.get("hilang_setelah_detik", 3),
              "penuh_detik": a.get("penuh_detik"),
              "hilang_mulai_detik": a.get("hilang_mulai_detik"),
              "status_kunci": a.get("status_kunci")}
             for a in beat.get("areas") or []]
    sungai = None
    if beat.get("sungai_mask"):
        sungai = mask(beat["sungai_mask"])
    # Banner dua layer + pin terkunci dimuat dari aset repo,
    # bukan RGBA bebas caller [Skipper 19:23/19:24/19:58].
    _root = os.path.normpath(os.path.join(_HERE, "..", "..",
                                          "..", "..", ".."))
    def aset(pth):
        if os.path.isabs(pth):
            return pth
        if pth.startswith("skill/"):
            return os.path.join(_root, pth)
        return path(pth)
    def kanvas(items, jenis):
        if not items:
            return None
        cv = Image.new("RGBA", (base.shape[1], base.shape[0]))
        for it in items:
            if jenis == "banner":
                if it.get("coa_centered") is not True or \
                        not isinstance(it.get("margin_px"),
                                       (int, float)) or \
                        it["margin_px"] < 8:
                    raise ValueError(
                        "banner %r CoA wajib centered "
                        "margin>=8px [LOCKED 19:23]"
                        % it.get("pihak"))
                l1 = Image.open(aset(it["layer1"])).convert("RGBA")
                l2 = Image.open(aset(it["layer2"])).convert("RGBA")
                if l1.size != l2.size:
                    raise ValueError("banner layer1/layer2 "
                                     "kanvas beda [19:24]")
                sudut = [l1.getpixel(c)[3] for c in
                         [(0, 0), (l1.width - 1, 0),
                          (0, l1.height - 1),
                          (l1.width - 1, l1.height - 1)]]
                if any(sudut):
                    raise ValueError("banner layer1 alpha "
                                     "tidak bersih %r" % sudut)
                im = l1.copy(); im.alpha_composite(l2)
            else:
                im = Image.open(aset(it["aset"])).convert("RGBA")
            t = int(it.get("tinggi", im.height))
            im = im.resize((max(1, round(im.width * t / im.height)),
                            t), Image.LANCZOS)
            x, y = it["xy"]
            cv.alpha_composite(im, (int(x), int(y)))
        return np.asarray(cv)
    troop_rgba = kanvas(beat.get("banner"), "banner")
    pin_rgba = kanvas(beat.get("pin"), "pin")
    jalan_rgba = None
    if beat.get("jalan"):
        j = beat["jalan"]
        jim = Image.open(aset(j["aset"] if isinstance(j, dict)
                              else j)).convert("RGBA")
        if jim.size != (base.shape[1], base.shape[0]):
            jim = jim.resize((base.shape[1], base.shape[0]),
                             Image.LANCZOS)
        jalan_rgba = np.asarray(jim)
    # Kaya-30s dinyatakan eksplisit di beat still: label
    # tergambar wajib >=23 pada frame_km<8000 (§1O, P1-1).
    if beat.get("kepadatan_label") == "kaya-30s" \
            and beat["frame_km"] < 8000 \
            and len(beat.get("labels") or []) < 23:
        raise ValueError(
            "kepadatan label kaya-30s FAIL §1O: frame_km %s "
            "label %d < 23" % (beat["frame_km"],
                               len(beat.get("labels") or [])))
    hasil = render_opsi_c(
        base, areas, frame_km=beat["frame_km"],
        transisi=beat.get("transisi", "zoom-kontinu"),
        sungai_mask=sungai, jalan_rgba=jalan_rgba,
        labels=beat.get("labels"),
        pin_rgba=pin_rgba, troop_rgba=troop_rgba,
        mode_uji=mode_uji)
    label_rgba = None
    if beat.get("labels"):
        label_rgba, _ = buat_label_layer(
            beat["labels"], base.shape[:2], beat["frame_km"])
    galat = cek_piksel_opsi_c(
        hasil["frame"], base, areas, sungai_mask=sungai,
        label_rgba=label_rgba, frame_km=beat["frame_km"],
        jalan_rgba=jalan_rgba)
    galat += cek_deklarasi_wash(
        hasil["deklarasi_wash"],
        [a["negara"] for a in areas],
        frame_km=beat["frame_km"])
    if galat:
        raise ValueError("gate frame peta FAIL: " + "; ".join(galat))
    deklarasi = {
        "kode": beat.get("kode"),
        **vonis,
        "subtitle_terbakar": False,
        "wash": hasil["deklarasi_wash"],
        "frame_km": beat["frame_km"],
        "deklarasi_warna": {"wash": hasil["deklarasi_wash"]},
        "deklarasi_layer": hasil["deklarasi_layer"],
        "bukti_piksel": {
            "frame": None, "base": beat["base"],
            "mask": {a["negara"]: a["mask"]
                     for a in beat.get("areas") or []}},
        "banner": [dict(b, status_kunci=BANNER_STATUS_KUNCI)
                   if isinstance(b, dict) else b
                   for b in beat.get("banner") or []],
        "pin": beat.get("pin") or [],
        "provenance": hasil["provenance"],
        "jalur_render": "05-video-creator/motion/creator/"
                        "scripts/render_frame_peta.py -> "
                        "03-raw-asset/environment/creator/"
                        "scripts/renderer_opsi_c.py",
    }
    return hasil["frame"], deklarasi


def render_sekuens_mp4(beat, akar, out_mp4, mode_uji=False):
    """Segmen grammar temporal 30s -> mp4 preset medium."""
    import subprocess
    from grammar_temporal_30s import (FPS, _font_wajib,
                                      cek_kepadatan_label,
                                      chip_pada, cue_sfx,
                                      render_sekuens, timing_wash,
                                      FONT_CHIP)
    sek = beat["sekuens"]
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    # Gate sebelum ffmpeg dibuka: kepadatan label kaya-30s
    # dan font chip §1O gagal jelas, bukan mp4 setengah jadi.
    cek_kepadatan_label(sek)
    if any(chip_pada(sek.get("chip"), t)[0] for t in
           (0, sek["durasi_detik"])):
        _font_wajib(FONT_CHIP, "chip AlegreyaSans-Bold")
    settle = sek["zoom"]["mulai_detik"] + sek["zoom"]["durasi_detik"]
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", "1920x1080", "-framerate", str(FPS), "-i", "-",
         "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
         "-preset", "medium", out_mp4],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE)
    info = []
    try:
        for t, frame, inf in render_sekuens(
                sek, akar, mode_uji=mode_uji):
            proc.stdin.write(frame.tobytes())
            if len(info) == 0 or inf != info[-1][1]:
                info.append((round(t, 3), inf))
    except BaseException:
        proc.stdin.close()
        proc.wait()
        raise
    proc.stdin.close()
    err = proc.stderr.read().decode()
    if proc.wait() != 0:
        raise ValueError("ffmpeg sekuens FAIL: " + err[-1500:])
    wash_timing = [timing_wash(a, settle)
                   for a in sek.get("areas", [])]
    galat_vonis = cek_lima_vonis(
        dict(vonis, subtitle_terbakar=bool(
            mode_uji and sek.get("subtitle")),
            wash=wash_timing),
        episode=beat.get("episode", sek.get("episode", 2)),
        mask_tampil=bool(sek.get("areas")))
    if galat_vonis:
        raise ValueError("gate lima vonis FAIL: "
                         + "; ".join(galat_vonis))
    deklarasi = {
        "kode": beat.get("kode"),
        **vonis,
        "subtitle_terbakar": bool(mode_uji
                                  and sek.get("subtitle")),
        "wash": wash_timing,
        "grammar_temporal": "model-30s-1o",
        "cue_sfx": cue_sfx(sek, settle),
        "info_perubahan": info,
        "jalur_render": "render_frame_peta.py --beat beat.json "
                        "--out segmen.mp4 (beat berisi sekuens) "
                        "-> grammar_temporal_30s.py -> "
                        "renderer_opsi_c.py",
    }
    return deklarasi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beat", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode-uji", action="store_true",
                    help="pratinjau UJI: subtitle dibakar "
                         "(default segmen 05 bersih, burn-in "
                         "07-assembly, vonis 3)")
    a = ap.parse_args()
    with open(a.beat, encoding="utf8") as f:
        beat = json.load(f)
    akar = os.path.dirname(os.path.abspath(a.beat))
    if beat.get("sekuens"):
        try:
            deklarasi = render_sekuens_mp4(
                beat, akar, a.out, mode_uji=a.mode_uji)
        except (ValueError, KeyError, OSError) as e:
            print("FAIL render_frame_peta sekuens:", e,
                  file=sys.stderr)
            return 1
        out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
        with open(out_json, "w", encoding="utf8") as f:
            json.dump(deklarasi, f, indent=1, ensure_ascii=False)
        print("PASS", a.out, out_json,
              len(deklarasi["cue_sfx"]), "cue SFX")
        return 0
    try:
        frame, deklarasi = render_beat_peta(
            beat, akar, mode_uji=a.mode_uji)
    except (ValueError, KeyError, OSError) as e:
        print("FAIL render_frame_peta:", e, file=sys.stderr)
        return 1
    Image.fromarray(frame).save(a.out)
    deklarasi["bukti_piksel"]["frame"] = os.path.basename(a.out)
    out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
    with open(out_json, "w", encoding="utf8") as f:
        json.dump(deklarasi, f, indent=1, ensure_ascii=False)
    print("PASS", a.out, out_json,
          deklarasi["provenance"]["border"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
