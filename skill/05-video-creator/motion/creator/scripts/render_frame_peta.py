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
            "mask": "path/mask.png", "mask_geo":
              {"proyeksi": "mercator", "bbox": [...]}}],
 "base_bbox": [lon0,lat0,lon1,lat1] (wajib bila ada areas:
   mask ditempel menurut koordinat, bukan diregangkan),
 "labels": [{"kelas": "negara", "teks": "...", "xy": [x, y]}],
 "sungai_mask": "path/sungai.png" (opsional),
 "banner": [{"pihak": "mongol", "layer1": "skill/03-raw-asset/"
   "banner-label/result/...layer1....png", "layer2": "...layer2...",
   "xy": [x, y], "tinggi": 180, "coa_centered": true,
   "margin_px": 29, "coa_id": "...", "checklist_coa": true,
   "sumber_coa": "coa"|"flag"}] (opsional, dua layer
   terkunci 19:24; jalur still menjalankan validasi PARTIES
   coa_id/sumber_coa + anti-tabrakan warna kain yang sama
   dengan sekuens/gate 04/adapter — vonis Skipper
   2026-12-28 19:22 WIB "Pernaiki lagi", catatan tersisa
   review ulang Sonnet),
   CoA centered margin>=8px 19:23; layer1 alpha bersih),
 "pin": [{"aset": "skill/03-raw-asset/city-pin/result/...png",
   "xy": [x, y], "tinggi": 40}] (opsional, pin terkunci),
 "kepung": [{"jenis": "ponton|tanggul|mesin-kepung",
   "aset": "skill/03-raw-asset/kepung/result/"
   "20261226-umum-kepung-<jenis>-alpha.png",
   "aset_ref": "...", "xy": [x, y], "tinggi": 120,
   "kata_pemicu": "bridge of boats", "vo": "...",
   "zoom_jenis": "war|micro"}] (opsional; simbol kepung
   terkunci 2026-12-26 digambar di layer troop-banner §1N
   gabung kanvas banner, di atas pin di bawah label;
   validasi kepung_pakai penuh sebelum gambar, fail-closed
   [vonis Skipper 2026-12-28 19:26 WIB "Aturan pakainya
   terapkan ke renderer"]: kontinu/rel/sekuens, VO tanpa
   aksi semantiknya, aset salah jenis, ford belum ada
   asetnya, alpha sudut tidak bersih semua FAIL;
   deklarasi memuat kepung[] apa adanya),
 "kontak": true (wajib bersama kontak_tanda, dan sebaliknya),
 "kontak_tanda": [{"aset": "skill/03-raw-asset/panah-contact/"
   "result/20261226-umum-panah-contact-pedang-silang-alpha.png",
   "xy": [x, y], "tinggi": 72, "pihak": ["A", "B"],
   "kata_pemicu": "clashed", "vo": "...",
   "zoom_jenis": "war|micro", "schematic": false}] (opsional;
   xy = PUSAT tanda, beda dengan banner/kepung/pin yang pojok
   kiri atas; war/micro still saja, sha256 cocok MANIFEST, tidak
   menimpa label, paling atas layer troop-banner; ukuran 72
   [TEST]; vonis Skipper 2026-12-28 20:07),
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
    chip/SFX menempel momen, wash VO bergantian hilang,
    banner kain dua layer UJI + jejak dotted mengikuti
    ujungnya di layer troop-banner §1N; deklarasi memuat
    cue SFX + banner/jejak untuk assembly 07/gate 08)
    (beat berisi "rel_prolog": segmen prolog terkunci Rel
    Thumbnail hold -> Rel Timeline hold (tile prolog = world
    map, prolog+epilog di rel) -> match-zoom dua layer satu
    kamera log-linear ease in-out dari tile rect collage ->
    world non-wash hold, lalu zoom kontinu beat berikutnya;
    1920x1080@24 bersih subtitle + tanpa label UJI terbakar
    — burn-in subtitle/label UJI pemilik assembly 07,
    deklarasi memuat urutan_prolog/fase/aset/cue SFX zoom.
    Script lama rel-timeline/creator/scripts/
    rel_timeline_zoom_ke_world.py hardcode path clone
    bersih/your_files + membakar subtitle/UJI/chip: bukti
    teknik kamera saja, bukan jalur produksi; geometri
    kameranya yang dipakai ulang di sini dari rect beat)
Menulis frame.png + frame.deklarasi.json (deklarasi_wash,
deklarasi_layer, bukti_piksel, provenance) dan menolak
(exit 1) bila gate piksel/deklarasi FAIL.
"""
import argparse
import functools
import hashlib
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw

_HERE = os.path.dirname(os.path.abspath(__file__))
_ENV = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset",
    "environment", "creator", "scripts"))
sys.path.insert(0, _ENV)
from model_30s import (BANNER_STATUS_KUNCI, FPS_KANONIK,  # noqa: E402
                       WAJIB as MODEL_30S, cek_layar_beku,
                       JALUR_RENDERER_SAH_EP2,
                       MASK_STATUS_KUNCI, SUBTITLE_DIBAKAR_DI,
                       cek_lima_vonis, cek_rel_satu_proyeksi)
from renderer_opsi_c import (buat_label_layer, cek_piksel_opsi_c,
                             render_opsi_c)  # noqa: E402
from wash_warna import cek_deklarasi_wash  # noqa: E402
from tier_render import canonical_negara  # noqa: E402
_BANNER = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset",
    "banner-label", "creator", "scripts"))
sys.path.insert(0, _BANNER)
from banner_layers import (bentuk_dari_nama,  # noqa: E402
                           cek_tabrakan_kain)
_SHIELD = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset", "shield",
    "creator", "scripts"))
sys.path.insert(0, _SHIELD)
from shield_flag_coa import validasi_coa_party  # noqa: E402
_KEPUNG = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset", "kepung",
    "creator", "scripts"))
sys.path.insert(0, _KEPUNG)
import mesin_pakai  # noqa: E402
from kepung_pakai import validasi_kepung  # noqa: E402
sys.path.insert(0, _HERE)
import ikon_gambar  # noqa: E402
from ffmpeg_pipa import tulis_ke_ffmpeg  # noqa: E402
from grammar_temporal_30s import muat_mask  # noqa: E402
_RAW = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset"))
for _k in ("rel-timeline", "still", "data-sheets", "troop"):
    sys.path.insert(0, os.path.join(_RAW, _k, "creator", "scripts"))
import rel_blok  # noqa: E402
from grammar_temporal_30s import _sprite_label  # noqa: E402
_PIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..",
                    "..", "..", "03-raw-asset", "city-pin", "result")
import legend_pakai  # noqa: E402
import still_pakai  # noqa: E402
import gerak_pakai  # noqa: E402
import troop_pakai  # noqa: E402
import data_pakai  # noqa: E402
sys.path.insert(0, os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset", "flag",
    "creator", "scripts")))
from flag_izin import tolak_flag  # noqa: E402
_CONTACT = os.path.normpath(os.path.join(
    _HERE, "..", "..", "..", "..", "03-raw-asset", "panah-contact",
    "creator", "scripts"))
sys.path.insert(0, _CONTACT)
from contact_pakai import (UKURAN_DEFAULT, bertumpuk,  # noqa: E402
                           entri_manifest, kotak_tanda,
                           validasi_pasangan, validasi_tanda)


def _mode_uji(beat, cli=False):
    """Status UJI beat (aset TEST/UJI berlabel, bukan FINAL)."""
    sek = beat.get("sekuens") or {}
    return bool(cli or beat.get("mode_uji") is True
                or sek.get("mode_uji") is True)


def _bakar_subtitle(beat, cli=False):
    """Pratinjau subtitle terbakar hanya eksplisit: --mode-uji
    CLI atau deklarasi subtitle_terbakar:true pada beat UJI.
    Beat adapter mode uji (aset UJI, subtitle_terbakar:false)
    adalah segmen produksi bersih untuk burn-in 07 (vonis 3);
    mode_uji status tidak otomatis membakar (integrasi paket
    1 2026-12-28, sebelumnya segmen bukti terbakar dobel)."""
    sek = beat.get("sekuens") or {}
    terbakar = beat.get("subtitle_terbakar",
                        sek.get("subtitle_terbakar", False))
    return bool(cli or (terbakar is True and _mode_uji(beat)))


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
    for b in list(beat.get("banner") or []) + list(
            sek.get("banner") or []):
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


def _kepung_entri(beat):
    """Entri kepung[] beat (beat + sekuens), [] bila tidak ada."""
    out = []
    for sumber in (beat, beat.get("sekuens") or {}):
        k = sumber.get("kepung")
        if k:
            out.extend(k if isinstance(k, list) else [k])
    return out


def _tolak_kepung_bukan_still(beat, jalur):
    """Kepung war/micro still saja: beat kontinu/rel yang
    membawa kepung[] ditolak jelas, tidak hilang diam-diam
    (kepung-rules Kapan dipakai, vonis 2026-12-28 19:26)."""
    if _kepung_entri(beat):
        raise ValueError(
            "kepung[] pada jalur %s ditolak: ponton/tanggul/"
            "mesin-kepung war/micro saja bila aksinya "
            "dinarasikan VO (kepung-rules Kapan dipakai, "
            "vonis Skipper 2026-12-28 19:26 \"Aturan "
            "pakainya terapkan ke renderer\")" % jalur)


def _validasi_kepung_beat(beat):
    """Validasi penuh kepung[] beat still sebelum gambar.

    Satu definisi kepung_pakai sama gate 04/adapter:
    jenis terkunci (ford FAIL belum ada aset), zoom
    war/micro (entri zoom_jenis, fallback beat), kata_
    pemicu semantik aksinya ada di vo entri/beat, aset +
    aset_ref file terkunci persis jenisnya, tinggi>0, xy
    sah. Fail-closed: satu galat = ValueError, tidak ada
    simbol yang digambar sebagian."""
    kepung = beat.get("kepung")
    if kepung is None:
        return []
    if not isinstance(kepung, list):
        raise ValueError("kepung bukan list: %r" % (kepung,))
    zoom_beat = beat.get("zoom_jenis")
    if zoom_beat is None and isinstance(beat.get("zoom"), dict):
        zoom_beat = beat["zoom"].get("jenis")
    galat = []
    for it in kepung:
        if not isinstance(it, dict):
            galat.append("kepung entri %r bukan objek" % (it,))
            continue
        galat += validasi_kepung(
            it, it.get("vo") or beat.get("vo"),
            it.get("zoom_jenis") or zoom_beat,
            aset_field="aset", cek_lonlat=False,
            konteks=it.get("konteks"))
        xy = it.get("xy")
        if not (isinstance(xy, (list, tuple)) and len(xy) == 2
                and all(isinstance(v, (int, float))
                        and not isinstance(v, bool)
                        and math.isfinite(v) for v in xy)):
            galat.append(
                "simbol %s xy %r invalid; xy panel dari "
                "lonlat adapter wajib sah"
                % (it.get("jenis"), xy))
    if galat:
        raise ValueError("kepung FAIL sebelum gambar: "
                         + "; ".join(galat))
    return kepung


def _validasi_ikon_beat(beat):
    """ikon[] beat still war/micro, fail-closed sebelum gambar."""
    ikon = beat.get("ikon") or []
    zoom = beat.get("zoom_jenis")
    if zoom is None and isinstance(beat.get("zoom"), dict):
        zoom = beat["zoom"].get("jenis")
    galat = ikon_gambar.validasi_ikon(ikon, beat.get("vo"), zoom)
    for it in ikon if isinstance(ikon, list) else []:
        xy = it.get("xy_titik") if isinstance(it, dict) else None
        if not (isinstance(xy, list) and xy and all(
                isinstance(p, (list, tuple)) and len(p) == 2
                and all(isinstance(v, (int, float))
                        and math.isfinite(v) for v in p)
                for p in xy)):
            galat.append("ikon %r xy_titik invalid"
                         % (isinstance(it, dict) and it.get("jenis")))
    if galat:
        raise ValueError("ikon FAIL sebelum gambar: "
                         + "; ".join(galat))
    return ikon

def _ada_kontak(beat):
    """(kontak dinyatakan, entri kontak_tanda[]) beat + sekuens."""
    ada, tanda = False, []
    for sumber in (beat, beat.get("sekuens") or {}):
        ada = ada or sumber.get("kontak") is True or any(
            isinstance(p, dict) and p.get("kontak") is True
            for p in sumber.get("pasukan") or [])
        t = sumber.get("kontak_tanda")
        if t:
            tanda.extend(t if isinstance(t, list) else [t])
    return ada, tanda


def _tolak_kontak_bukan_still(beat, jalur):
    ada, tanda = _ada_kontak(beat)
    if ada or tanda:
        raise ValueError(
            "kontak/kontak_tanda[] pada jalur %s ditolak: %s"
            % (jalur, "; ".join(validasi_pasangan(ada, bool(tanda),
                                                  "kontinu"))))


def _validasi_kontak_beat(beat):
    """Validasi penuh tanda contact beat still sebelum gambar
    (contact_pakai sama gate 04/adapter). Fail-closed."""
    ada, tanda = _ada_kontak(beat)
    zoom_beat = beat.get("zoom_jenis")
    if zoom_beat is None and isinstance(beat.get("zoom"), dict):
        zoom_beat = beat["zoom"].get("jenis")
    zooms = [it.get("zoom_jenis") or zoom_beat
             for it in tanda if isinstance(it, dict)]
    zoom = zoom_beat or (zooms[0] if zooms else None)
    galat = validasi_pasangan(ada, bool(tanda), zoom) \
        if (ada or tanda) else []
    for it in tanda:
        if not isinstance(it, dict):
            galat.append("kontak_tanda entri %r bukan objek" % (it,))
            continue
        # zoom beat yang bukan war/micro mengalahkan klaim entri.
        z = it.get("zoom_jenis") or zoom_beat
        if zoom_beat not in (None, "war", "micro"):
            z = zoom_beat
        galat += validasi_tanda(
            it, it.get("vo") or beat.get("vo"), z,
            aset_field="aset", posisi="xy")
    if galat:
        raise ValueError("contact FAIL sebelum gambar: "
                         + "; ".join(galat))
    return tanda


def _gambar_kontak(tanda, ukuran, path_aset, labels, frame_km):
    """Layer tanda contact (pusat di xy). Aset wajib cocok sha256
    MANIFEST; tidak keluar frame; tidak menimpa label nama."""
    if not tanda:
        return None
    w, h = ukuran
    entri = entri_manifest()
    cv = Image.new("RGBA", ukuran)
    kotak_label = []
    for lab in labels or []:
        kotak = buat_label_layer([lab], (h, w), frame_km)[0]
        kotak = Image.fromarray(kotak).getchannel("A").getbbox()
        if kotak:
            kotak_label.append((lab.get("teks"), kotak))
    for it in tanda:
        p = path_aset(it["aset"])
        with open(p, "rb") as f:
            isi = f.read()
        if hashlib.sha256(isi).hexdigest() != entri["sha256"]:
            raise ValueError(
                "contact aset %r sha256 beda dari MANIFEST panah-contact "
                "(aset lain/X merah/pointer LFS FAIL)" % it["aset"])
        im = Image.open(p).convert("RGBA")
        if any(im.getpixel(c)[3] for c in
               [(0, 0), (im.width - 1, 0), (0, im.height - 1),
                (im.width - 1, im.height - 1)]):
            raise ValueError("contact alpha sudut tidak bersih")
        t = int(it.get("tinggi", UKURAN_DEFAULT))
        kotak = kotak_tanda(it["xy"], t)
        if kotak[0] < 0 or kotak[1] < 0 or kotak[2] > w or kotak[3] > h:
            raise ValueError("contact keluar frame: kotak %r di %r"
                             % (kotak, ukuran))
        for teks, kl in kotak_label:
            if bertumpuk(kotak, kl):
                raise ValueError(
                    "contact menimpa label nama %r (kotak tanda %r, "
                    "label %r); geser tanda atau label" % (teks, kotak, kl))
        cv.alpha_composite(im.resize((t, t), Image.LANCZOS), kotak[:2])
    return np.asarray(cv)


def render_beat_peta(beat, akar=".", mode_uji=False, tanpa_troop=False):
    """Render satu beat peta; kembalikan (frame, deklarasi)."""
    # Daftar izin flag + tolak flag mentah, sebelum apa pun dibuka
    # (flag-rules, vonis 2026-12-28 20:23).
    tolak_flag(beat, (akar,))
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    # Kepung divalidasi penuh sebelum apa pun digambar
    # (fail-closed, vonis 2026-12-28 19:26).
    kepung = _validasi_kepung_beat(beat)
    ikon = _validasi_ikon_beat(beat)
    kontak_tanda = _validasi_kontak_beat(beat)
    def path(p):
        return p if os.path.isabs(p) else os.path.join(akar, p)

    base = Image.open(path(beat["base"])).convert("RGB")
    if beat.get("bingkai_px"):
        base = base.resize((LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS,
                           box=tuple(beat["bingkai_px"]))
    base = np.asarray(base)
    def mask(path_mask):
        im = Image.open(path(path_mask)).convert("L")
        if im.size != (base.shape[1], base.shape[0]):
            im = im.resize((base.shape[1], base.shape[0]),
                           Image.LANCZOS)
        return np.asarray(im) > 127

    # areas boleh []/hilang: prolog mulai world non-wash,
    # jalur komposit §1N yang sama (P1-4/P1-8).
    ukuran_base = (base.shape[1], base.shape[0])
    def _area_mask(a):
        m = np.asarray(muat_mask(
            path(a["mask"]), a.get("mask_geo"), beat.get("base_bbox"),
            ukuran_base, a["negara"]))
        if not a.get("perkiraan"):
            return {"mask": m > 127}
        return {"mask": m > 127, "lunak": m.astype(np.float32) / 255.0}

    areas = [{"negara": a["negara"], "rgb": a["rgb"], **_area_mask(a),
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
                        isinstance(it.get("margin_px"), bool) or \
                        it["margin_px"] < 8:
                    raise ValueError(
                        "banner %r CoA wajib centered "
                        "margin>=8px [LOCKED 19:23]"
                        % it.get("pihak"))
                # Jalur still = jalur sekuens (vonis Skipper
                # 2026-12-28 19:22 "Pernaiki lagi"): checklist
                # CoA + sumber_coa wajib, PARTIES dicocokkan
                # (Mamluk berlabel coa FAIL), anti-tabrakan
                # warna kain dijalankan atas layer terbuka
                # (England bertabrakan FAIL render still).
                if not it.get("coa_id") or \
                        it.get("checklist_coa") is not True or \
                        it.get("sumber_coa") not in ("coa", "flag"):
                    raise ValueError(
                        "banner %r wajib coa_id + "
                        "checklist_coa:true + sumber_coa "
                        "coa|flag [TERKUNCI 2026-12-28 "
                        "16:44 + 17:26]" % it.get("pihak"))
                _neg = (it.get("negara") or it.get("induk")
                        or it.get("pihak"))
                _err = validasi_coa_party(
                    canonical_negara(_neg) or _neg,
                    it.get("coa_id"), it.get("sumber_coa"),
                    coa_id_wajib_cocok=False)
                if _err:
                    raise ValueError(
                        "banner %r %s (PARTIES dicocokkan di "
                        "renderer still, vonis 2026-12-28 "
                        "19:22 \"Pernaiki lagi\")"
                        % (it.get("pihak"), _err))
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
                _tabrak = cek_tabrakan_kain(
                    l1, l2, it.get("bentuk")
                    or bentuk_dari_nama(it.get("layer1")))
                if _tabrak:
                    raise ValueError(
                        "banner %r %s (anti-tabrakan kain "
                        "dijalankan di renderer still, vonis "
                        "2026-12-28 19:22 \"Pernaiki lagi\")"
                        % (it.get("pihak"),
                           "; ".join(_tabrak)))
                im = l1.copy(); im.alpha_composite(l2)
            elif jenis == "kepung":
                # Simbol kepung terkunci alpha terpisah:
                # sudut wajib alpha 0 (kepung_check), sisa
                # latar generatif FAIL sebelum gambar.
                im = Image.open(aset(it["aset"])).convert("RGBA")
                sudut = [im.getpixel(c)[3] for c in
                         [(0, 0), (im.width - 1, 0),
                          (0, im.height - 1),
                          (im.width - 1, im.height - 1)]]
                if any(sudut):
                    raise ValueError(
                        "kepung %s alpha sudut tidak bersih "
                        "%r; aset terkunci alpha terpisah "
                        "sudut 0" % (it.get("jenis"), sudut))
                if it.get("jenis") == "mesin-kepung":
                    im = mesin_pakai.gambar(
                        aset(it["aset"]), int(it.get("tinggi", im.height)))
            else:
                im = Image.open(aset(it["aset"])).convert("RGBA")
            t = int(it.get("tinggi", im.height))
            im = im.resize((max(1, round(im.width * t / im.height)),
                            t), Image.LANCZOS)
            x, y = it["xy"]
            cv.alpha_composite(im, (int(x), int(y)))
        return np.asarray(cv)
    troop_rgba = kanvas(beat.get("banner"), "banner")
    # Kepung satu layer troop-banner §1N dengan banner
    # (di atas pin-kota, di bawah label): gabung kanvas
    # banner, kepung digambar sesudah banner.
    kepung_rgba = kanvas(kepung, "kepung")
    if kepung_rgba is not None:
        if troop_rgba is None:
            troop_rgba = kepung_rgba
        else:
            _gabung = Image.fromarray(troop_rgba)
            _gabung.alpha_composite(
                Image.fromarray(kepung_rgba))
            troop_rgba = np.asarray(_gabung)
    ikon_info = []
    if ikon:
        lapis = Image.new("RGBA", (base.shape[1], base.shape[0]))
        if troop_rgba is not None:
            lapis = Image.fromarray(np.array(troop_rgba))
        ikon_info = ikon_gambar.gambar(
            lapis, ikon, [it["xy_titik"] for it in ikon],
            ikon_gambar.muat(ikon))
        troop_rgba = np.asarray(lapis)
    troop_info = []
    if beat.get("troop"):
        if beat.get("zoom_jenis") not in troop_pakai.UKURAN_BLOK:
            raise ValueError("blok troop hanya di war/micro, bukan %r"
                             % beat.get("zoom_jenis"))
        lapis = Image.new("RGBA", (base.shape[1], base.shape[0]))
        # blok yang bergerak ditempel per frame oleh jalur mp4
        troop_info = troop_pakai.gambar_blok(
            lapis, beat["troop"], beat["zoom_jenis"])
        if tanpa_troop:
            lapis = Image.new("RGBA", lapis.size)
        # blok di bawah shield/panah/kepung satu layer §1N
        if troop_rgba is not None:
            lapis.alpha_composite(Image.fromarray(np.array(troop_rgba)))
        troop_rgba = np.asarray(lapis)
    # Tanda contact paling atas layer troop-banner §1N (di atas
    # banner dan kepung), di bawah label.
    kontak_rgba = _gambar_kontak(
        kontak_tanda, (base.shape[1], base.shape[0]), aset,
        beat.get("labels"), beat["frame_km"])
    if kontak_rgba is not None:
        if troop_rgba is None:
            troop_rgba = kontak_rgba
        else:
            _gabung = Image.fromarray(troop_rgba)
            _gabung.alpha_composite(Image.fromarray(kontak_rgba))
            troop_rgba = np.asarray(_gabung)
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
    # tergambar wajib >=12 pada frame_km<8000 (§1O, P1-1).
    if beat.get("kepadatan_label") == "kaya-30s" \
            and beat["frame_km"] < 8000 \
            and len(beat.get("labels") or []) < 12:
        raise ValueError(
            "kepadatan label kaya-30s FAIL §1O: frame_km %s "
            "label %d < 12" % (beat["frame_km"],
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
        # Kepung apa adanya dari beat (jenis/aset/aset_ref/
        # xy/tinggi/kata_pemicu/vo/zoom_jenis) untuk gate
        # 08/mata Skipper; layer troop-banner §1N.
        "kepung": kepung,
        "ikon": ikon_info, "troop": troop_info,
        # Tanda contact apa adanya; xy = PUSAT; ukuran [TEST].
        "kontak_tanda": kontak_tanda,
        "provenance": hasil["provenance"],
        "jalur_render": "05-video-creator/motion/creator/"
                        "scripts/render_frame_peta.py -> "
                        "03-raw-asset/environment/creator/"
                        "scripts/renderer_opsi_c.py",
    }
    return hasil["frame"], deklarasi


def _catat_mulai(mulai, sek, settle, t, inf):
    """Detik frame pertama tiap efek benar tergambar (catatan saja)."""
    from grammar_temporal_30s import timing_wash
    for a in sek.get("areas") or []:
        neg = a["negara"]
        alpha = (inf.get("alpha_wash") or {}).get(neg, 0)
        lanjut = a.get("lanjutan")
        if alpha > 0 and not lanjut:
            mulai.setdefault(("wash", neg), t)
        if a.get("padam_di_kata"):
            penuh = timing_wash(a, settle)["penuh_detik"]
            awal = lanjut["turun_detik"] if lanjut else penuh
            if t >= awal and alpha < (lanjut["sisa"] if lanjut else 1) - 5e-4:
                mulai.setdefault(("padam", neg), t)
    for i, b in enumerate(inf.get("banner") or []):
        if (b.get("fraksi_jejak") or 0) > 0:
            mulai.setdefault(("jejak", i), t)
    for jenis, nama in inf.get("sorot_tergambar") or []:
        mulai.setdefault((jenis, nama), t)


def _efek_tergambar(sek, mulai):
    """Efek yang benar tergambar. trigger_word = kata yang menggerakkan
    timingnya di plan; None bila beat tidak membawanya (tidak ditebak)."""
    from grammar_temporal_30s import FADE_HILANG, REVEAL_DURASI
    out = []

    def catat(kunci, eid, jenis, kata, lama, data):
        if kunci in mulai:
            out.append({"id": eid, "kind": jenis, "trigger_word": kata,
                        "mulai_detik": round(mulai[kunci], 3),
                        "duration_s": round(lama, 3), "data": data})

    for a in sek.get("areas") or []:
        neg = a["negara"]
        data = {"negara": neg, "rgb": list(a["rgb"])}
        catat(("wash", neg), "wash-%s" % neg, "wash-reveal",
              a.get("kata_pemicu_wash"), REVEAL_DURASI, data)
        catat(("padam", neg), "padam-%s" % neg, "dim",
              a.get("padam_di_kata"),
              1.2 if a.get("lanjutan") else FADE_HILANG, data)
    for i, b in enumerate(sek.get("banner") or []):
        j = b.get("jejak")
        if j:
            catat(("jejak", i), "jejak-%d" % i, "route-draw",
                  j.get("kata_pemicu"),
                  j.get("durasi_detik")
                  or sek["durasi_detik"] - j["mulai_detik"],
                  {"pihak": b.get("pihak"), "dari": j["dari"].get("nama"),
                   "ke": j["ke"].get("nama")})
    for s in (sek.get("jalan") or {}).get("sorot") or []:
        nama = "%s-%s" % (s.get("dari"), s.get("ke"))
        catat(("jalan", nama), "jalan-%s" % nama, "highlight",
              s.get("kata_pemicu"), s["durasi_detik"],
              {"dari": s.get("dari"), "ke": s.get("ke")})
    for s in sek.get("sungai_sorot") or []:
        nama = s.get("nama")
        catat(("sungai", nama), "sungai-%s" % nama, "highlight",
              s.get("kata_pemicu"), s["durasi_detik"], {"sungai": nama})
        catat(("sungai-padam", nama), "sungai-padam-%s" % nama, "dim",
              s.get("kata_padam"), s.get("padam_durasi") or 0,
              {"sungai": nama})
    return out


def render_sekuens_mp4(beat, akar, out_mp4, mode_uji=False):
    """Segmen grammar temporal 30s -> mp4 preset medium."""
    tolak_flag(beat, (akar,))
    from grammar_temporal_30s import (FPS, _font_wajib,
                                      cek_kepadatan_label,
                                      chip_pada, cue_sfx,
                                      render_sekuens, timing_wash,
                                      FONT_CHIP)
    _tolak_kepung_bukan_still(beat, "sekuens kontinu")
    _tolak_kontak_bukan_still(beat, "sekuens kontinu")
    sek = beat["sekuens"]
    bakar = _bakar_subtitle(beat, mode_uji)
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    # Gate sebelum ffmpeg dibuka: kepadatan label kaya-30s
    # dan font chip §1O gagal jelas, bukan mp4 setengah jadi.
    cek_kepadatan_label(sek)
    if any(chip_pada(sek.get("chip"), t)[0] for t in
           (0, sek["durasi_detik"])):
        _font_wajib(FONT_CHIP, "chip AlegreyaSans-Bold")
    settle = sek["zoom"]["mulai_detik"] + sek["zoom"]["durasi_detik"]
    info, mulai = [], {}
    with tulis_ke_ffmpeg(
            ["-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", "1920x1080", "-framerate", str(FPS), "-i", "-",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
             "-preset", "veryfast", out_mp4], "sekuens") as tulis:
        beku = LayarBeku()
        for t, frame, inf in render_sekuens(
                sek, akar, mode_uji=bakar):
            tulis(beku(frame).tobytes())
            _catat_mulai(mulai, sek, settle, t, inf)
            if len(info) == 0 or inf != info[-1][1]:
                info.append((round(t, 3), inf))
    wash_timing = [timing_wash(a, settle)
                   for a in sek.get("areas", [])]
    galat_vonis = cek_lima_vonis(
        dict(vonis, subtitle_terbakar=bool(
            bakar and sek.get("subtitle")),
            wash=wash_timing),
        episode=beat.get("episode", sek.get("episode", 2)),
        mask_tampil=bool(sek.get("areas")))
    if galat_vonis:
        raise ValueError("gate lima vonis FAIL: "
                         + "; ".join(galat_vonis))
    deklarasi = {
        "kode": beat.get("kode"),
        **vonis,
        "subtitle_terbakar": bool(bakar
                                  and sek.get("subtitle")),
        "wash": wash_timing, "layar_beku_detik": beku.detik,
        "grammar_temporal": "model-30s-1o",
        # Banner kain + jejak dotted sekuens (B1): status
        # UJI apa adanya, jejak dari/ke + timing kata
        # pemicu dinyatakan untuk gate 08/mata Skipper.
        "banner": [{
            "pihak": b.get("pihak"),
            "unit_id": b.get("unit_id"),
            "layer1": b.get("layer1"),
            "layer2": b.get("layer2"),
            "status_kunci": BANNER_STATUS_KUNCI,
            "jejak": (None if not b.get("jejak") else {
                "dari": {k: b["jejak"]["dari"].get(k)
                         for k in ("jenis", "nama",
                                   "lonlat")},
                "ke": {k: b["jejak"]["ke"].get(k)
                       for k in ("jenis", "nama",
                                 "lonlat")},
                "kata_pemicu": b["jejak"].get(
                    "kata_pemicu"),
                "mulai_detik": b["jejak"].get(
                    "mulai_detik"),
                "durasi_detik": b["jejak"].get(
                    "durasi_detik"),
                "warna_rgb": b["jejak"].get(
                    "warna_rgb")})}
            for b in sek.get("banner") or []],
        "cue_sfx": cue_sfx(sek, settle),
        "kartu_peta": None if not info else info[-1][1].get("kartu_peta"),
        "info_perubahan": info,
        "efek_tergambar": _efek_tergambar(sek, mulai),
        "jalur_render": "render_frame_peta.py --beat beat.json "
                        "--out segmen.mp4 (beat berisi sekuens) "
                        "-> grammar_temporal_30s.py -> "
                        "renderer_opsi_c.py",
    }
    return deklarasi


# Urutan prolog terkunci (Skipper 2026-12-27); definisi
# adapter plan_ke_beat.URUTAN_PROLOG, salinan persis di sini
# + gate 04, kesamaannya dites (test_rel_prolog).
URUTAN_PROLOG = ("rel-thumbnail", "rel-timeline",
                 "match-zoom-tile-prolog", "world-non-wash")
LEBAR_FRAME, TINGGI_FRAME = 1920, 1080


def _rel_validasi(beat):
    """-> rel_prolog sah; urutan/fase/tile/rect salah FAIL."""
    rel = beat.get("rel_prolog")
    if isinstance(rel, dict):
        galat = rel_blok.cek_collage_prolog(
            beat, rel.get("timeline_ref"))
        if galat:
            raise ValueError("rel_prolog FAIL: " + "; ".join(galat))
    if not isinstance(rel, dict):
        raise ValueError("beat tanpa rel_prolog{} bukan beat "
                         "rel prolog")
    if beat.get("urutan_prolog") != list(URUTAN_PROLOG):
        raise ValueError(
            "urutan_prolog %r ditolak: wajib persis %r "
            "(Rel Thumbnail -> Rel Timeline -> match-zoom "
            "tile -> world non-wash) [LOCKED Skipper "
            "2026-12-27]" % (beat.get("urutan_prolog"),
                             list(URUTAN_PROLOG)))
    if rel.get("tile_prolog") != "world-map":
        raise ValueError(
            "tile_prolog %r ditolak: wajib 'world-map' "
            "(tile prolog Rel Timeline = world map, bukan "
            "still) [LOCKED Skipper 2026-12-27 14:19]"
            % rel.get("tile_prolog"))
    fase = rel.get("fase")
    if not (isinstance(fase, list)
            and [f.get("nama") if isinstance(f, dict) else None
                 for f in fase] == list(URUTAN_PROLOG)
            and all(isinstance(f.get("durasi_detik"),
                               (int, float))
                    and not isinstance(f["durasi_detik"], bool)
                    and f["durasi_detik"] > 0 for f in fase)):
        raise ValueError(
            "rel_prolog.fase wajib urut persis %r ber-"
            "durasi_detik > 0 (dapat %r)"
            % (list(URUTAN_PROLOG), fase))
    dur = rel.get("durasi_detik")
    if not isinstance(dur, (int, float)) or isinstance(dur, bool) \
            or abs(sum(f["durasi_detik"] for f in fase)
                   - dur) > 1e-6:
        raise ValueError(
            "jumlah durasi fase %r != rel_prolog.durasi_detik "
            "%r" % (sum(f["durasi_detik"] for f in fase), dur))
    for nama in ("tile_rect_collage", "map_rect_collage"):
        r = rel.get(nama)
        if not (isinstance(r, list) and len(r) == 4
                and all(isinstance(x, (int, float))
                        and not isinstance(x, bool) for x in r)
                and 0 <= r[0] < r[2] and 0 <= r[1] < r[3]):
            raise ValueError(
                "rel_prolog.%s %r bukan rect collage "
                "[x0,y0,x1,y1] sah" % (nama, r))
    gagal_rel = cek_rel_satu_proyeksi(rel)
    if gagal_rel:
        raise ValueError("seam proyeksi P-R FAIL: "
                         + "; ".join(gagal_rel))
    for nama in ("thumbnail", "timeline", "world"):
        if not (isinstance(rel.get(nama), str)
                and rel[nama].strip()):
            raise ValueError(
                "rel_prolog.%s kosong: path aset wajib dari "
                "adapter/manifest, tidak dikarang" % nama)
    if beat.get("subtitle_terbakar") is True or \
            rel.get("subtitle_terbakar") is True:
        raise ValueError(
            "segmen rel prolog bersih subtitle: burn-in "
            "pemilik assembly 07, subtitle_terbakar true "
            "ditolak [LOCKED Skipper 2026-12-28 vonis 3]")
    return rel


def _path_aset(p, akar):
    if os.path.isabs(p):
        return p
    if p.startswith("skill/"):
        root = os.path.normpath(os.path.join(
            _HERE, "..", "..", "..", "..", ".."))
        return os.path.join(root, p)
    return os.path.join(akar, p)


class _RelProlog:
    """Frame per fase rel prolog; kamera match-zoom dua
    layer satu kamera (geometri script bukti lama, rect
    dari beat, tanpa overlay subtitle/UJI/chip)."""

    def __init__(self, beat, akar="."):
        tolak_flag(beat, (akar,))
        self.rel = _rel_validasi(beat)
        rel = self.rel
        self.thumbnail = Image.open(_path_aset(
            rel["thumbnail"], akar)).convert("RGB").resize(
                (LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS)
        collage = Image.open(_path_aset(
            rel["timeline"], akar)).convert("RGB")
        self.world = Image.open(_path_aset(
            rel["world"], akar)).convert("RGB").resize(
                (LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS)
        # Rect beat dalam koordinat collage; skala ke frame.
        kx = LEBAR_FRAME / collage.width
        ky = TINGGI_FRAME / collage.height
        self.timeline = collage.resize(
            (LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS)
        self.tile = tuple(v * (kx if i % 2 == 0 else ky)
                          for i, v in enumerate(
                              rel["tile_rect_collage"]))
        self.map = tuple(v * (kx if i % 2 == 0 else ky)
                         for i, v in enumerate(
                             rel["map_rect_collage"]))
        self.pusat_map = ((self.map[0] + self.map[2]) / 2,
                          (self.map[1] + self.map[3]) / 2)
        # Tile map memenuhi lebar frame di akhir zoom;
        # tinggi map rect contain-fit 16:9 mengikuti.
        self.skala_maks = LEBAR_FRAME / (self.map[2]
                                        - self.map[0])
        self.mulai = []
        t = 0.0
        for f in rel["fase"]:
            self.mulai.append(t)
            t += float(f["durasi_detik"])

    def frame_zoom(self, t):
        """t 0..1 match-zoom: log-linear, ease in-out
        smoothstep, pusat tile -> pusat frame."""
        if t <= 0:
            return self.timeline.copy()
        if t >= 1:
            return self.world.copy()
        e = t * t * (3 - 2 * t)
        s = math.exp(e * math.log(self.skala_maks))
        px = self.pusat_map[0] + (LEBAR_FRAME / 2
                                  - self.pusat_map[0]) * e
        py = self.pusat_map[1] + (TINGGI_FRAME / 2
                                  - self.pusat_map[1]) * e
        cx = self.pusat_map[0] - (px - LEBAR_FRAME / 2) / s
        cy = self.pusat_map[1] - (py - TINGGI_FRAME / 2) / s
        a = 1.0 / s
        im = self.timeline.transform(
            (LEBAR_FRAME, TINGGI_FRAME), Image.AFFINE,
            (a, 0, cx - LEBAR_FRAME / 2 * a,
             0, a, cy - TINGGI_FRAME / 2 * a),
            resample=Image.BICUBIC)
        x0 = (self.map[0] - cx) * s + LEBAR_FRAME / 2
        y0 = (self.map[1] - cy) * s + TINGGI_FRAME / 2
        x1 = (self.map[2] - cx) * s + LEBAR_FRAME / 2
        y1 = (self.map[3] - cy) * s + TINGGI_FRAME / 2
        layer = self.world.resize(
            (max(1, round(x1 - x0)), max(1, round(y1 - y0))),
            Image.LANCZOS)
        im.paste(layer, (round(x0), round(y0)))
        # Border tile dari layer collage ikut kamera apa
        # adanya; tidak digambar ulang di atas aset terkunci.
        return im

    def frame_pada(self, detik):
        """Frame RGB pada detik beat (fase dari deklarasi)."""
        fase = self.rel["fase"]
        for i, f in enumerate(fase):
            akhir = self.mulai[i] + float(f["durasi_detik"])
            if detik < akhir or i == len(fase) - 1:
                nama = f["nama"]
                if nama == "rel-thumbnail":
                    return self.thumbnail.copy()
                if nama == "rel-timeline":
                    return self.frame_zoom(0.0)
                if nama == "match-zoom-tile-prolog":
                    t = (detik - self.mulai[i]) / float(
                        f["durasi_detik"])
                    return self.frame_zoom(min(max(t, 0.0), 1.0))
                return self.world.copy()
        return self.world.copy()


class LayarBeku:
    """Lama terpanjang layar tidak berubah, dari frame jadi. Dibanding
    frame terakhir yang bergerak, jadi gerak sangat pelan terhitung."""

    def __init__(self):
        self.acuan, self.mulai, self.i, self.maks = None, 0, 0, 0

    def __call__(self, frame):
        kecil = np.asarray(frame)[::4, ::4].astype(np.int16)
        if self.acuan is None or np.abs(
                kecil - self.acuan).mean() > 0.25:
            self.acuan, self.mulai = kecil, self.i
        self.i += 1
        self.maks = max(self.maks, self.i - self.mulai)
        return frame

    @property
    def detik(self):
        return round(self.maks / FPS_KANONIK, 3)


# Lembar uji (lembar_uji.py): bila CONTOH berupa list, perender hanya
# menggambar frame pada CONTOH_DETIK, menaruhnya di situ, tanpa ffmpeg.
CONTOH, CONTOH_DETIK = None, ()


def _indeks(n):
    if CONTOH is None:
        return range(n)
    return sorted({min(n - 1, max(0, round(t * FPS_KANONIK)))
                   for t in CONTOH_DETIK})


def _tulis_mp4(frames, out_mp4, nama):
    if CONTOH is not None:
        CONTOH.extend(frames)
        return 0.0
    with tulis_ke_ffmpeg(
            ["-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
             "-s", "%dx%d" % (LEBAR_FRAME, TINGGI_FRAME),
             "-framerate", str(FPS_KANONIK), "-i", "-",
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17",
             "-preset", "veryfast", out_mp4], nama) as tulis:
        beku = LayarBeku()
        for frame in frames:
            tulis(beku(frame).tobytes())
    return beku.detik


# Zoom pelan war/micro: skala akhir bila plan tidak menulis
# zoom.skala_akhir. Nilai awal [UJI], dinilai mata di klip.
ZOOM_PELAN_WAR = 1.04
ZOOM_PELAN_MAKS = 1.10


def _base_beat(beat, akar="."):
    """Gambar base beat war/micro sesudah dibingkai (1920x1080)."""
    p = beat["base"]
    im = Image.open(p if os.path.isabs(p) else os.path.join(akar, p))
    return im.convert("RGB").resize(
        (LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS,
        box=tuple(beat["bingkai_px"]) if beat.get("bingkai_px") else None)


def kotak_label(beat):
    """[(teks, kotak layar)] semua nama yang digambar beat."""
    out = []
    for lab in beat.get("labels") or []:
        k = Image.fromarray(buat_label_layer(
            [lab], (TINGGI_FRAME, LEBAR_FRAME),
            beat["frame_km"])[0]).getchannel("A").getbbox()
        if k:
            out.append((lab.get("teks"), k))
    return out


def cek_gerak(beat, akar="."):
    """[pesan] letak gerak di layar: sungai, nama kota, legend, tulisan
    AI, tepi layar. Dipanggil adapter dan renderer."""
    mesin = beat.get("kepung") or []
    if beat.get("ikon") or beat.get("banner") \
            or any(k.get("jenis") != "mesin-kepung" for k in mesin):
        return ["beat bergerak (langkah/gerak_peta) belum bisa bersama "
                "ponton, tanggul, ikon, atau banner; panahnya ditulis di "
                "pasukan[].langkah[].panah"]
    pelat = still_pakai.pelat_layar((LEBAR_FRAME, TINGGI_FRAME))[1] \
        if beat.get("label_ai") else None
    label = kotak_label(beat)
    galat = gerak_pakai.cek_layar(beat, _base_beat(beat, akar), label, pelat)
    if mesin:
        dur, level = float(beat["durasi_detik"]), beat["zoom_jenis"]
        gp = beat.get("gerak_peta") or {}

        def blok(t):
            return None if t > dur else [
                (it.get("unit_id") or it["pihak"],
                 gerak_pakai._kotak(it, t, level))
                for it in beat.get("troop") or []
                if gerak_pakai.tampak(it, t) >= 1]
        galat += mesin_pakai.cek_letak(
            mesin, lambda p: _path_aset(p, akar), blok,
            [("nama %r" % n, k) for n, k in label]
            + ([("tulisan AI generated", pelat)] if pelat else [])
            + ([("legend", gerak_pakai.LEGENDA)]
               if beat.get("legend") else []),
            gp.get("tembok_xy"), float(beat.get("skala_akhir") or 1.0),
            gerak_pakai.air_denah(gp["sungai"]) if gp.get("sungai") else None)
    return galat


class _PetaGerak:
    """Satu frame peta war/micro bergerak, langsung dari detiknya.
    Urutan lapis §1N: peta, warna kota, panah, pasukan, tanda bentrok,
    nama. `deklarasi` memakai keadaan akhir beat."""

    def __init__(self, beat, akar, mode_uji):
        galat = cek_gerak(beat, akar)
        if galat:
            raise ValueError("gerak peta FAIL sebelum gambar: "
                             + "; ".join(galat))
        gp = beat.get("gerak_peta") or {}
        blok = beat.get("troop") or []
        polos = {k: v for k, v in beat.items()
                 if k not in ("troop", "labels", "kontak", "kontak_tanda",
                              "kepung")}
        self.dasar, _ = render_beat_peta(polos, akar, mode_uji=mode_uji)
        if self.dasar.shape[:2] != (TINGGI_FRAME, LEBAR_FRAME):
            raise ValueError("base beat bergerak bukan 1920x1080; isi "
                             "panel.bingkai_px")
        akhir = dict(beat, troop=[b for b in blok if not b.get("pecah")])
        _, self.deklarasi = render_beat_peta(akhir, akar, mode_uji=mode_uji)
        ukuran = (LEBAR_FRAME, TINGGI_FRAME)
        self.im, self.level = Image.fromarray(self.dasar), beat["zoom_jenis"]
        self.blok = gerak_pakai.Pasukan(blok, self.level, ukuran)
        self.kota = gerak_pakai.KotaJatuh(
            self.dasar, gp["kota_jatuh"], beat["frame_km"]) \
            if gp.get("kota_jatuh") else None
        self.nama = Image.fromarray(buat_label_layer(
            beat["labels"], ukuran[::-1], beat["frame_km"])[0]) \
            if beat.get("labels") else None
        self.tanda = []
        for it in beat.get("kontak_tanda") or []:
            lapis = _gambar_kontak([it], ukuran, lambda p: _path_aset(
                p, akar), beat.get("labels"), beat["frame_km"])
            self.tanda.append((it.get("muncul_detik") or 0.0,
                               Image.fromarray(lapis)))
        self.mesin = beat.get("kepung") or []
        self.buka = functools.partial(_path_aset, akar=akar)
        self.panah = any(s.get("panah") for b in blok
                         for s in gerak_pakai.langkah_item(b))

    def __call__(self, t):
        im = self.im.copy()
        if self.kota:
            self.kota.tempel(im, t)
        if self.panah:
            lapis = Image.new("RGBA", im.size)
            gerak_pakai.gambar_panah(lapis, self.blok.items, t, self.level)
            im.paste(lapis, (0, 0), lapis)
        self.blok.tempel(im, t)
        mesin_pakai.tempel(im, self.mesin, t, self.buka)
        for muncul, lapis in self.tanda:
            a = min(1.0, max(0.0, (t - muncul) / 0.15))
            if a > 0:
                im.paste(lapis, (0, 0), lapis.getchannel("A").point(
                    lambda v: round(v * a)))
        if self.nama:
            im.paste(self.nama, (0, 0), self.nama)
        return im


def render_beat_peta_mp4(beat, akar, out_mp4, mode_uji=False):
    """Beat war/micro -> segmen mp4: satu gambar utuh, kamera zoom
    pelan sepanjang beat (keputusan Skipper 2026-12-29 10:37 WIB).
    Easing sama dengan zoom peta. Yang bergerak sendiri hanya blok
    pasukan yang punya `masuk` di plan (pengepungan menutup). Gambar
    AI: tulisan "AI generated" diam di layar di setiap frame."""
    from grammar_temporal_30s import ease_cubic
    dur = beat.get("durasi_detik")
    if not isinstance(dur, (int, float)) or isinstance(dur, bool) \
            or dur <= 0:
        raise ValueError("beat war/micro tanpa durasi_detik: segmen "
                         "video tidak bisa dibuat")
    skala = beat.get("skala_akhir", ZOOM_PELAN_WAR)
    if not isinstance(skala, (int, float)) or isinstance(skala, bool) \
            or not 1.0 <= skala <= ZOOM_PELAN_MAKS:
        raise ValueError("zoom.skala_akhir %r di luar 1.0..%.2f"
                         % (skala, ZOOM_PELAN_MAKS))
    blok = beat.get("troop") or []
    peta = _PetaGerak(beat, akar, mode_uji) if "gerak_peta" in beat else None
    gerak = peta is None and any(b.get("masuk") for b in blok)
    if gerak and (beat.get("kepung") or beat.get("ikon")
                  or beat.get("kontak_tanda")):
        raise ValueError("blok bergerak bersama kepung/ikon/contact di satu "
                         "beat belum didukung: urutan lapisnya salah")
    if peta:
        frame, deklarasi = peta.dasar, peta.deklarasi
        deklarasi["gerak_peta"] = beat["gerak_peta"]
    else:
        frame, deklarasi = render_beat_peta(
            beat, akar, mode_uji=mode_uji, tanpa_troop=gerak)
    im = Image.fromarray(frame)
    stempel = troop_pakai.stempel_blok(blok, beat["zoom_jenis"], im.size) \
        if gerak else None
    pelat = None
    if beat.get("label_ai"):
        pelat, kotak = still_pakai.pelat_layar((LEBAR_FRAME, TINGGI_FRAME))
        deklarasi["label_ai_layar"] = kotak
    if abs(im.width * TINGGI_FRAME - im.height * LEBAR_FRAME) \
            > im.width * 2:
        raise ValueError("base war/micro %dx%d bukan 16:9"
                         % im.size)
    n = max(2, round(float(dur) * FPS_KANONIK))
    leg, legenda = beat.get("legend"), None
    if leg:
        mulai, lama = float(leg["mulai_detik"]), float(leg["durasi_detik"])
        if mulai + lama > float(dur) + 1e-6:
            raise ValueError("legend %.1f-%.1f detik lebih lama dari beat "
                             "%.1f detik" % (mulai, mulai + lama, dur))
        legenda = legend_pakai.gambar_legend(leg["entri"])
        deklarasi["legend"] = leg

    def tempel(frame, t):
        """Legend = furniture: ukuran layar tetap, tidak ikut zoom."""
        frame = frame.convert("RGB")
        if beat.get("chip"):
            frame = _chip_di(frame, beat["chip"], t)
        if pelat is not None:
            frame.paste(pelat, (0, 0), pelat)
        a = legend_pakai.alpha_legend(t, mulai, lama) if legenda else 0
        if a <= 0:
            return np.asarray(frame)
        frame.paste(legenda, (0, 0), legenda.getchannel("A").point(
            lambda v: round(v * a)))
        return np.asarray(frame)

    def bingkai():
        for i in _indeks(n):
            s = 1 + (skala - 1) * ease_cubic(i / (n - 1))
            w, h = im.width / s, im.height / s
            x, y = (im.width - w) / 2, (im.height - h) / 2
            if peta:
                isi = peta(i / FPS_KANONIK)
            else:
                isi = im if stempel is None else troop_pakai.tempel_blok(
                    im.convert("RGB"), blok, stempel, i / FPS_KANONIK)
            yield tempel(isi.resize(
                (LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS,
                box=(x, y, x + w, y + h)), i / FPS_KANONIK)
    beku = _tulis_mp4(bingkai(), out_mp4, "war/micro")
    deklarasi.update(
        layar_beku_detik=beku,
        durasi_detik=float(dur), subtitle_terbakar=False,
        gerak={"jenis": "zoom-pelan", "skala_akhir": skala,
               "blok_masuk": sum(bool(b.get("masuk")) for b in blok),
               **({"langkah": sum(len(b.get("langkah") or [])
                                  for b in blok)} if peta else {}),
               "status": "UJI"}, cue_sfx=[])
    return deklarasi


def _still_penuh(im):
    """Still -> (gambar layar penuh, kotak sumber yang dipakai).
    Satu definisi still pembuka blok dan beat still fullscreen."""
    galat = still_pakai.validasi_ukuran_gambar(*im.size)
    if galat:
        raise ValueError("; ".join(galat))
    s = max(LEBAR_FRAME / im.width, TINGGI_FRAME / im.height)
    b = im.resize((max(LEBAR_FRAME, round(im.width * s)),
                   max(TINGGI_FRAME, round(im.height * s))),
                  Image.LANCZOS)
    x = (b.width - LEBAR_FRAME) // 2
    y = (b.height - TINGGI_FRAME) // 2
    kx, ky = im.width / b.width, im.height / b.height
    return (b.crop((x, y, x + LEBAR_FRAME, y + TINGGI_FRAME)),
            (x * kx, y * ky, (x + LEBAR_FRAME) * kx,
             (y + TINGGI_FRAME) * ky))


def _cek_label_ai(im, label, crop, rect, nama):
    """Tulisan "AI generated" ada di gambar dan utuh di layar ->
    kotaknya di layar, atau None untuk gambar bukan AI."""
    if not label:
        return None
    layar = still_pakai.kotak_di_layar(label["kotak"], crop, rect)
    galat = still_pakai.label_di_gambar(im, label["kotak"], nama) \
        or still_pakai.cek_label_layar(layar, (
            LEBAR_FRAME, TINGGI_FRAME), nama)
    if galat:
        raise ValueError("; ".join(galat))
    return [round(v, 1) for v in layar]


def _chip_di(im, chip, detik):
    from grammar_temporal_30s import _gambar_chip_subtitle
    return Image.fromarray(_gambar_chip_subtitle(
        np.asarray(im), {"chip": chip}, detik))


class _RelBlok:
    """Pembuka blok: collage hold -> match-zoom ke still card
    (dua layer satu kamera, rumus prolog) sampai kartu penuh
    atas-bawah -> potongannya membuka ke kiri-kanan jadi still
    landscape -> ditahan -> world non-wash. Keputusan Skipper
    2026-12-29 09:34 dan 09:53 WIB (rel_blok.py)."""

    def __init__(self, beat, akar="."):
        blok = beat.get("blok")
        galat = rel_blok.validasi_rel_blok(
            dict(beat, peran="rel"), beat)
        rel = beat.get("rel_blok") or {}
        self.berkas = [k[:-4] for k in rel_blok.ref_wajib(beat)]
        for k in self.berkas:
            if not (isinstance(rel.get(k), str) and rel[k]):
                galat.append("rel_blok.%s path kosong" % k)
        ep = rel_blok.episode_data.cari(beat)[0]
        if not galat:
            n = rel_blok.nomor_blok(blok, ep)
            galat = rel_blok.validasi_path(n, rel["timeline"],
                                           rel["tile"], beat)
        if galat:
            raise ValueError("pembuka blok FAIL: " + "; ".join(galat))
        self.rel = rel
        self.blok_kode = blok
        self.geo = rel_blok.geometri(n, ep)
        collage = Image.open(_path_aset(
            rel["timeline"], akar)).convert("RGB")
        if list(collage.size) != self.geo["ukuran"]:
            raise ValueError("collage %r != %r"
                             % (collage.size, self.geo["ukuran"]))
        k = LEBAR_FRAME / collage.width
        self.timeline = collage.resize(
            (LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS)
        self.tile = [v * k for v in self.geo["tile"]]
        self.still = Image.open(_path_aset(
            rel["tile"], akar)).convert("RGB")
        label = rel.get("label_ai")
        self.penuh, self.crop_penuh = _still_penuh(self.still)
        if (label or {}).get("cap"):
            self.still, kotak = still_pakai.cap_label(
                self.still, self.crop_penuh)
            label = {"teks": still_pakai.TEKS_AI, "kotak": kotak}
            self.penuh, self.crop_penuh = _still_penuh(self.still)
        x0, y0, x1, y1 = self.geo["tile"]
        self.crop_tile = rel_blok._collage().ref.kotak_crop(
            self.still.size, x1 - x0, y1 - y0, self.geo["fokus"])
        self.akhir = rel_blok.rect_akhir_zoom(
            self.crop_tile, self.crop_penuh,
            (LEBAR_FRAME, TINGGI_FRAME))
        self._siapkan_label(label)
        # Kartu di tepi collage: kamera bisa melewati tepinya.
        # Kertas dan rel diteruskan, bukan hitam.
        self.pad = LEBAR_FRAME // 10
        self.luas = Image.fromarray(np.pad(
            np.asarray(self.timeline),
            ((self.pad,) * 2, (self.pad,) * 2, (0, 0)), "edge"))
        # "edge" saja mengulang tiap piksel tepi jadi garis tarikan
        # (review lembar 31 Des, B20/B24/B25-R): lajur tambahan di
        # kiri-kanan diburamkan tegak, warnanya tetap menyambung.
        from PIL import ImageFilter
        buram = self.luas.filter(ImageFilter.BoxBlur((0, 60)))
        buram = buram.filter(ImageFilter.BoxBlur((0, 60)))
        for x0_ in (0, self.luas.width - self.pad):
            self.luas.paste(buram.crop((x0_, 0, x0_ + self.pad,
                                        self.luas.height)), (x0_, 0))
        self._siapkan_tetangga(ep, rel, akar)
        self.chip = beat.get("chip") or []
        awal = rel_blok.detik_chip(rel["fase"])
        if any(c["detik"] < awal - 1e-6 for c in self.chip):
            raise ValueError("kotak tahun muncul sebelum detik %g: "
                             "menutupi judul di timeline" % awal)
        self.ujung_zoom = self._zoom(1.0)
        self.world = Image.open(_path_aset(
            rel["world"], akar)).convert("RGB").resize(
                (LEBAR_FRAME, TINGGI_FRAME), Image.LANCZOS) \
            if "world" in self.berkas else self.penuh
        self.mulai, t = [], 0.0
        for f in rel["fase"]:
            self.mulai.append(t)
            t += float(f["durasi_detik"])
        self._siapkan_tanda(rel, akar)

    def _siapkan_tanda(self, rel, akar):
        """Nama wilayah dan titik di peta pembuka (Skipper 2026-12-30):
        yang dibahas sebelum atau sesudah potongan ini."""
        self.tanda = rel.get("tanda") or []
        if not self.tanda:
            return
        path = _path_aset(rel["world"], akar)
        with open(os.path.splitext(path)[0] + ".meta.json",
                  encoding="utf-8") as fh:
            bbox = json.load(fh)["bbox_aktual"]
        self.dunia = Image.open(path).convert("RGB")
        W, H = self.dunia.size

        def y_merc(lat):
            return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
        atas, bawah = y_merc(bbox[3]), y_merc(bbox[1])
        self.titik = [((t["lonlat"][0] - bbox[0]) / (bbox[2] - bbox[0]) * W,
                       (atas - y_merc(t["lonlat"][1])) / (atas - bawah) * H)
                      for t in self.tanda]
        # tujuan kamera: kotak 16:9 berisi semua tanda, perbesaran <= 1,8x
        xs, ys = [p[0] for p in self.titik], [p[1] for p in self.titik]
        lebar = min(W, max(W / 1.8, (max(xs) - min(xs)) * 1.6,
                           (max(ys) - min(ys)) * 1.6 * W / H))
        tinggi = lebar * H / W
        cx = min(max((min(xs) + max(xs)) / 2, lebar / 2), W - lebar / 2)
        cy = min(max((min(ys) + max(ys)) / 2, tinggi / 2), H - tinggi / 2)
        self.tujuan = (cx - lebar / 2, cy - tinggi / 2, lebar)
        pin = os.path.join(_PIN, "20261226-umum-city-pin-pin-kota-bulat-"
                                 "generatif-alpha-sedang.png")
        ikon = Image.open(pin).convert("RGBA")
        ikon = ikon.crop(ikon.split()[3].getbbox())
        self.pin = ikon.resize((round(ikon.width * 40 / ikon.height), 40),
                               Image.LANCZOS)

    def _peta_bertanda(self, u):
        """Frame peta pembuka pada kemajuan u (0..1): kamera maju pelan
        dari peta dunia ke tanda-tandanya; tulisan tetap tajam."""
        W, H = self.dunia.size
        x1, y1, w1 = self.tujuan
        lebar = W + (w1 - W) * u
        x0, y0 = x1 * u, y1 * u
        im = self.dunia.resize(
            (LEBAR_FRAME, TINGGI_FRAME), Image.BICUBIC,
            box=(x0, y0, x0 + lebar, y0 + lebar * H / W)).convert("RGBA")
        skala = LEBAR_FRAME / lebar
        for t, (px, py) in zip(self.tanda, self.titik):
            x, y = (px - x0) * skala, (py - y0) * skala
            kelas = t["kelas"]
            teks = _sprite_label(kelas, t["teks"], 6000)
            if kelas == "negara":
                im.alpha_composite(teks, (round(x - teks.width / 2),
                                          round(y - teks.height / 2)))
            else:
                im.alpha_composite(self.pin, (
                    round(x - self.pin.width / 2), round(y - self.pin.height)))
                im.alpha_composite(teks, (
                    round(x + self.pin.width / 2 + 4),
                    round(y - self.pin.height / 2 - teks.height / 2)))
        return im.convert("RGB")

    def _siapkan_label(self, label):
        """Kartu di timeline adalah potongan tengah still, jadi
        tulisan "AI generated" di pojoknya ikut terpotong. Pelatnya
        dipindah ke pojok kartu dan ikut tepi kanan sampai still
        terbuka penuh, tempat pelat itu persis di posisi aslinya."""
        self.label = None
        self.still_kartu = self.still
        kotak = _cek_label_ai(
            self.still, label, self.crop_penuh,
            (0, 0, LEBAR_FRAME, TINGGI_FRAME), "still kartu")
        if not kotak:
            return
        self.label = [round(v) for v in kotak]
        x0, y0, x1, y1 = [round(v) for v in label["kotak"]]
        dx = self.crop_penuh[2] - self.crop_tile[2]
        dy = self.crop_penuh[3] - self.crop_tile[3]
        self.still_kartu = self.still.copy()
        self.still_kartu.paste(self.still.crop((x0, y0, x1, y1)),
                               (round(x0 - dx), round(y0 - dy)))

    def _pelat(self, im, kanan):
        """Pelat label di pojok jendela yang tepi kanannya `kanan`."""
        if not self.label:
            return
        x0, y0, x1, y1 = self.label
        if kanan > x0:  # pelat asli mulai terlihat: tutup utuh
            x1 = LEBAR_FRAME
        im.paste(self.penuh.crop((x0, y0, x1, y1)),
                 (x0 - (LEBAR_FRAME - kanan), y0))

    def _siapkan_tetangga(self, ep, rel, akar):
        """Still kartu lain dari `rel_blok.tetangga` {blok: path}.
        Digambar dari still aslinya seperti kartu blok itu, karena
        piksel collage diperbesar beberapa kali di akhir zoom."""
        c, k = rel_blok._collage(), LEBAR_FRAME / self.geo["ukuran"][0]
        semua = rel_blok.kartu_lain(self.geo["ubin"]["k"], ep)
        jalur = {str(n): p for n, p in
                 (rel.get("tetangga") or {}).items()}
        self.tetangga, self.tetangga_tanpa_still = [], []
        for n, g in semua.items():
            x0, y0, x1, y1 = g["tile"]
            if n == c.P and (rel.get("world") or jalur.get(c.P)):
                p, crop = rel.get("world") or jalur[c.P], None
            elif str(n) in jalur:
                p, crop = jalur[str(n)], g["fokus"]
            else:
                self.tetangga_tanpa_still.append(n)
                continue
            im = Image.open(_path_aset(p, akar)).convert("RGB")
            if crop is None:  # tile prolog: peta utuh di tengah
                f = min((x1 - x0) / im.width, (y1 - y0) / im.height)
                w, h = im.width * f, im.height * f
                mx, my = (x1 - x0 - w) / 2, (y1 - y0 - h) / 2
                kotak = (x0 + mx, y0 + my, x1 - mx, y1 - my)
                crop = (0, 0, im.width, im.height)
            else:
                kotak = g["tile"]
                crop = c.ref.kotak_crop(
                    im.size, x1 - x0, y1 - y0, crop)
                if str(n) in (rel.get("tetangga_ai") or []):
                    # Ukuran pelat sama dengan kartu blok ini saat
                    # kamera berhenti (kartu itu setinggi layar).
                    a, b = self.geo["tile"][1], self.geo["tile"][3]
                    im, _k = still_pakai.cap_label(
                        im, crop, (crop[3] - crop[1]) * (b - a)
                        / (y1 - y0) / TINGGI_FRAME)
            self.tetangga.append(dict(
                g, still=im, crop=crop,
                kotak=[v * k for v in kotak],
                tile=[v * k for v in g["tile"]]))

    def frame_zoom(self, t):
        if t <= 0:
            return self.timeline.copy()
        if t >= 1:
            return self._garis(self.ujung_zoom, 0.0)
        im = self._zoom(t * t * (3 - 2 * t))
        return self._garis(im, 0.0)

    def _zoom(self, e):
        """(gambar tanpa leader line, skala, pusat): kamera saja."""
        s, (cx, cy), rect = rel_blok.kamera_tile(
            e, self.tile, self.akhir, (LEBAR_FRAME, TINGGI_FRAME))
        a = 1.0 / s
        im = self.luas.transform(
            (LEBAR_FRAME, TINGGI_FRAME), Image.AFFINE,
            (a, 0, cx + self.pad - LEBAR_FRAME / 2 * a,
             0, a, cy + self.pad - TINGGI_FRAME / 2 * a),
            resample=Image.BICUBIC)
        for g in self.tetangga:
            self._tempel_kartu(im, g, s, cx, cy)
        for g in self.tetangga:
            self._garis_kartu(im, g, s, cx, cy, 0.0)
        x0, y0, x1, y1 = [round(v) for v in rect]
        if e >= 1:
            # Potongan dari still layar penuh itu sendiri: membuka
            # kartu tidak mengubah satu piksel pun di tengah.
            hi = self.penuh.crop((x0, 0, x1, TINGGI_FRAME))
            im.paste(hi, (x0, 0))
            self._pelat(im, x1)
        else:
            self._tempel(im, self.still_kartu, self.crop_tile, rect)
        self._tepi(im, x0, y0, x1, y1, s)
        return im, s, (cx, cy)

    @staticmethod
    def _tempel(im, still, crop, rect):
        """Layer hi-res still card. Tepi dibulatkan ke piksel,
        isinya tidak: kotak sumber mengikuti pembulatan supaya
        gambar tidak bergetar selama zoom. Bagian di luar layar
        tidak dihitung."""
        batas_layar = (0, 0, *im.size)
        bulat = [round(v) for v in rect]
        for i in range(4):
            bulat[i] = (max if i < 2 else min)(
                bulat[i], batas_layar[i])
        x0, y0, x1, y1 = bulat
        if x1 <= x0 or y1 <= y0:
            return
        k = (crop[3] - crop[1]) / (rect[3] - rect[1])
        kotak = [crop[i % 2] + (bulat[i] - rect[i % 2]) * k
                 for i in range(4)]
        batas = still.size * 2
        im.paste(still.resize(
            (x1 - x0, y1 - y0), Image.LANCZOS,
            box=[min(max(v, 0), b)
                 for v, b in zip(kotak, batas)]), (x0, y0))

    def _tempel_kartu(self, im, g, s, cx, cy):
        def layar(q):
            return [(v - (cx, cy)[i % 2]) * s
                    + (LEBAR_FRAME, TINGGI_FRAME)[i % 2] / 2
                    for i, v in enumerate(q)]
        x0, y0, x1, y1 = layar(g["tile"])
        if x1 <= 0 or y1 <= 0 or x0 >= LEBAR_FRAME \
                or y0 >= TINGGI_FRAME:
            return
        self._tempel(im, g["still"], g["crop"], layar(g["kotak"]))
        self._tepi(im, *(round(v) for v in (x0, y0, x1, y1)), s)

    def _tepi(self, im, x0, y0, x1, y1, s):
        """Garis tepi kartu collage, digambar di luar still."""
        b = max(1, round(s * LEBAR_FRAME / self.geo["ukuran"][0]))
        ImageDraw.Draw(im).rectangle(
            (x0 - b, y0 - b, x1 + b - 1, y1 + b - 1),
            outline=tuple(rel_blok._collage().INK[:3]), width=b)

    def _garis(self, zoom, geser):
        """Leader line kartu blok ini di atas salinan frame."""
        dasar, s, (cx, cy) = zoom
        im = dasar.copy()
        if geser < 1:
            self._garis_kartu(im, dict(self.geo, tile=self.tile),
                              s, cx, cy, geser)
        return im

    def _garis_kartu(self, im, g, s, cx, cy, geser):
        """Leader line + titik ujung di atas still, bentuk dan ukuran
        collage v7 digambar tajam pada skala kamera, dari titik
        ujung sampai tepi tumpukan yang menghadap rel. geser 0..1:
        tertarik keluar tepi kartu saat membuka."""
        c, u = rel_blok._collage(), g["ubin"]
        k = s * LEBAR_FRAME / self.geo["ukuran"][0]  # px layar/collage
        x = (u["stem"] - 1) * k - cx * s + LEBAR_FRAME / 2
        y = (c.ujung(u) + 0.5) * k - cy * s + TINGGI_FRAME / 2
        atas = u["sisi"] == "atas"
        tepi = (g["tile"][3 if atas else 1] - cy) * s \
            + TINGGI_FRAME / 2
        tepi += k if atas else -k
        jauh = abs(tepi - y) + c.R_TEPI * k
        dasar = (c.DASAR_ATAS if atas else c.DASAR_BAWAH) * k \
            - cy * s + TINGGI_FRAME / 2 + (k if atas else -k)
        y += jauh * geser * (1 if atas else -1)
        x0, x1 = math.floor(x - 5 * k), math.ceil(x + 8 * k)
        y0, y1 = [round(v) for v in (
            (y - c.R_TEPI * k - 1, dasar) if atas
            else (dasar, y + c.R_TEPI * k + 1))]
        y0, y1 = max(y0, 0), min(y1, im.height)
        if y1 <= y0 or x1 <= 0 or x0 >= im.width:
            return
        n = 3
        lapis = Image.new("RGBA", ((x1 - x0) * n, (y1 - y0) * n),
                          (*c.SCRIM[:3], 0))
        d = ImageDraw.Draw(lapis)

        def kotak(a, b, warna):
            ya, yb = (y, y1 + 1) if atas else (y0 - 1, y)
            if yb <= ya:
                return
            d.rectangle(((a - x0) * n, (ya - y0) * n,
                         (b - x0) * n - 1, (yb - y0) * n), fill=warna)
        kotak(x, x + 3 * k, (*c.SCRIM[:3], 150))
        kotak(x + k, x + 2 * k, (*g["warna_rel"], 255))
        px, py = (x + 1.5 * k - x0) * n, (y - y0) * n
        for r, warna in ((c.R_TEPI, c.SCRIM[:3]),
                         (c.R_UJUNG, g["warna_rel"])):
            r *= k * n
            d.ellipse((px - r, py - r, px + r, py + r),
                      fill=(*warna, 255))
        lapis = lapis.convert("RGBa").resize(
            (x1 - x0, y1 - y0), Image.LANCZOS).convert("RGBA")
        im.paste(lapis, (x0, y0), lapis)

    def frame_buka(self, t):
        """Kartu penuh atas-bawah -> still landscape layar penuh:
        hanya tepi kiri dan kanan yang bergerak."""
        if t <= 0:
            return self.frame_zoom(1.0)
        if t >= 1:
            return self.penuh.copy()
        e = t * t * (3 - 2 * t)
        dasar, s, pusat = self.ujung_zoom
        kiri, kanan = [round(v) for v in rel_blok.jendela_buka(
            e, self.akhir, LEBAR_FRAME)]
        im = dasar.copy()
        im.paste(self.penuh.crop((kiri, 0, kanan, TINGGI_FRAME)),
                 (kiri, 0))
        self._pelat(im, kanan)
        self._tepi(im, kiri, 0, kanan, TINGGI_FRAME, s)
        return self._garis((im, s, pusat), min(1.0, 2 * e))

    def frame_pada(self, detik):
        """Frame jadi: gambar + kotak tahun."""
        return _chip_di(self._gambar_pada(detik), self.chip, detik)

    def _gambar_pada(self, detik):
        fase = self.rel["fase"]
        for i, f in enumerate(fase):
            akhir = self.mulai[i] + float(f["durasi_detik"])
            if detik < akhir:
                if f["nama"] == "rel-timeline":
                    return self.frame_zoom(0.0)
                if f["nama"] == "match-zoom-tile-blok":
                    return self.frame_zoom(
                        (detik - self.mulai[i])
                        / float(f["durasi_detik"]))
                if f["nama"] == "buka-still-landscape":
                    return self.frame_buka(
                        (detik - self.mulai[i])
                        / float(f["durasi_detik"]))
                if f["nama"] == "still-layar-penuh":
                    return self.penuh.copy()
                # peta membawa sisa narasi JN: tidak boleh beku. Gerak
                # berakhir di skala 1, jadi potongan ke beat peta rapat.
                u = (detik - self.mulai[i]) / float(f["durasi_detik"])
                if self.tanda:
                    return self._peta_bertanda(min(1.0, max(0.0, u)))
                return still_pakai.perbesar(
                    self.world, 1.0 - u,
                    MODEL_30S["still_kenburns_persen"])
        return self.world.copy()


def render_rel_blok_mp4(beat, akar, out_mp4, mode_uji=False):
    """Segmen pembuka blok 1920x1080@24, bersih subtitle."""
    tolak_flag(beat, (akar,))
    _tolak_kepung_bukan_still(beat, "rel blok")
    _tolak_kontak_bukan_still(beat, "rel blok")
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    mesin = _RelBlok(beat, akar)
    rel = mesin.rel
    n_frame = round(float(beat["durasi_detik"]) * FPS_KANONIK)
    beku = _tulis_mp4((np.asarray(mesin.frame_pada(i / FPS_KANONIK))
                       for i in _indeks(n_frame)), out_mp4, "rel blok")
    return {
        "layar_beku_detik": beku,
        "kode": beat.get("kode"), "blok": beat.get("blok"), **vonis,
        "urutan_blok": list(beat["urutan_blok"]),
        "fase": [{"nama": f["nama"],
                  "mulai_detik": round(mesin.mulai[i], 3),
                  "durasi_detik": float(f["durasi_detik"])}
                 for i, f in enumerate(rel["fase"])],
        "tile_rect_collage": mesin.geo["tile"],
        "zoom_akhir": "still-card-penuh-atas-bawah",
        "rect_akhir_zoom": [round(v, 2) for v in mesin.akhir],
        "chip": mesin.chip, "label_ai_layar": mesin.label,
        "kartu_tetangga_tajam": len(mesin.tetangga),
        "kartu_tetangga_dari_collage": mesin.tetangga_tanpa_still,
        "still_ke_world": "potong-langsung"
        if "world" in mesin.berkas else "tidak-ada-world",
        "aset": {k: rel[k] for k in mesin.berkas},
        "asal_aset": beat.get("asal_aset") or [],
        "durasi_detik": float(beat["durasi_detik"]),
        "subtitle_terbakar": False,
        "cue_sfx": [{"detik": round(mesin.mulai[1] + 0.05, 3),
                     "jenis": "zoom-peta",
                     "momen": "match-zoom-tile-blok-mulai"}],
        "jalur_render": "render_frame_peta.py --beat beat.json "
                        "--out segmen.mp4 (beat berisi rel_blok)",
    }


def render_still_mp4(beat, akar, out_mp4, mode_uji=False):
    """Beat still fullscreen -> mp4 bersih subtitle (burn-in 07).
    Kontinuitas dinilai 08-qc/continuity-review, bukan di sini."""
    tolak_flag(beat, (akar,))
    _tolak_kepung_bukan_still(beat, "still fullscreen")
    _tolak_kontak_bukan_still(beat, "still fullscreen")
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    st = beat["still"]
    if beat.get("subtitle_terbakar") is True:
        raise ValueError("segmen still bersih subtitle (burn-in 07)")
    dur = st.get("durasi_detik")
    if not isinstance(dur, (int, float)) or isinstance(dur, bool) \
            or not dur > 0:
        raise ValueError("still durasi_detik %r invalid" % (dur,))
    im = Image.open(_path_aset(st["aset"], akar)).convert("RGB")
    penuh, crop = _still_penuh(im)
    lab = st.get("label_ai")
    if (lab or {}).get("cap"):
        im, kotak = still_pakai.cap_label(im, crop)
        lab = {"teks": still_pakai.TEKS_AI, "kotak": kotak}
        penuh, crop = _still_penuh(im)
    label = _cek_label_ai(im, lab, crop, (
        0, 0, LEBAR_FRAME, TINGGI_FRAME), "still %s" % beat.get("kode"))
    n = round(dur * FPS_KANONIK)
    persen = st.get("persen") or MODEL_30S["still_kenburns_persen"]
    pusat = tuple(st.get("bidik") or (0.5, 0.5))
    beku = _tulis_mp4((np.asarray(still_pakai.perbesar(
        penuh, i / max(1, n - 1), persen, label, pusat))
        for i in _indeks(n)), out_mp4, "still")
    return {"kode": beat.get("kode"), **vonis, "mode_still": "fullscreen",
            "aset": st["aset"], "aset_ref": st.get("aset_ref"),
            "label_ai_layar": label,
            "asal_aset": beat.get("asal_aset") or [],
            "durasi_detik": float(dur), "subtitle_terbakar": False,
            "gerak": {"jenis": "perbesar-linear-tengah"
                      if pusat == (0.5, 0.5) else "perbesar-linear-bidik",
                      "persen": persen, "pusat": list(pusat)},
            "layar_beku_detik": beku,
            "qc_kontinuitas": "08-qc/continuity-review (belum "
                              "dijalankan renderer)",
            "jalur_render": "render_frame_peta.py --beat beat.json "
                            "--out segmen.mp4 (beat berisi still)"}


def render_data_mp4(beat, akar, out_mp4, mode_uji=False):
    """Beat data (kartu tokoh, scroll, lembar) -> mp4 bersih subtitle.
    Gambar dan geraknya satu definisi di data_pakai.py (03)."""
    tolak_flag(beat, (akar,))
    _tolak_kepung_bukan_still(beat, "data")
    _tolak_kontak_bukan_still(beat, "data")
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    if beat.get("subtitle_terbakar") is True:
        raise ValueError("segmen data bersih subtitle (burn-in 07)")
    d = beat["data"]
    dur = d.get("durasi_detik")
    if not isinstance(dur, (int, float)) or isinstance(dur, bool) \
            or not dur > 0:
        raise ValueError("data durasi_detik %r invalid" % (dur,))
    mesin = data_pakai.Data(
        d, lambda p: Image.open(_path_aset(p, akar)))
    label = pelat = None
    if mesin.gerak is not None:       # tulisan AI digambar kode, tetap
        im, crop, rect = mesin.kotak_gambar_akhir()
        label = _cek_label_ai(im, {"kotak": mesin.gerak.kotak_ai()},
                              crop, rect, "data %s" % beat.get("kode"))
    elif d.get("label_ai"):
        im, crop, rect = mesin.kotak_gambar_akhir()
        if d["label_ai"].get("cap"):
            d = dict(d, label_ai=mesin.cap_label())
            im, crop, rect = mesin.kotak_gambar_akhir()
        label = _cek_label_ai(im, d["label_ai"], crop, rect,
                              "data %s" % beat.get("kode"))
        if d["jenis"] == "tokoh" and not mesin.diam:
            # kartu bergeser: tulisan di kartunya baru tampil di akhir
            pelat, label = still_pakai.pelat_layar(
                (LEBAR_FRAME, TINGGI_FRAME))
    n = round(dur * FPS_KANONIK)
    persen = MODEL_30S["still_kenburns_persen"]

    def bingkai():
        # Kartu tokoh turun sendiri; lembar, scroll, dan kutipan
        # diperbesar pelan seperti still.
        for i in _indeks(n):
            im = mesin.frame_pada(i / FPS_KANONIK)
            if pelat is not None:
                im = im.convert("RGB")
                im.paste(pelat, (0, 0), pelat)
            yield np.asarray(im if d["jenis"] == "tokoh"
                             and not mesin.diam else still_pakai.perbesar(
                                 im, i / max(1, n - 1), persen, label))
    beku = _tulis_mp4(bingkai(), out_mp4, "data")
    jeda = []
    if d["jenis"] == "quote":
        h = mesin.hening
        jeda = [{"jenis": "silence", "mulai_detik": 0.0,
                 "selesai_detik": h}] if h else []
        jeda.append({"jenis": "quote", "mulai_detik": h,
                     "selesai_detik": float(dur), "quote": d["teks"]})
    return {"kode": beat.get("kode"), **vonis, "mode_data": d["jenis"],
            "varian": d.get("varian"), "teks": d.get("teks"),
            **{k: d[k] for k in ("kutipan", "quote_verified", "act_boundary",
                                 "heaviest") if k in d},
            "label_ai_layar": label,
            "asal_aset": beat.get("asal_aset") or [],
            "durasi_detik": float(dur), "subtitle_terbakar": False,
            "fase_kartu": None if mesin.gerak is None
                          else mesin.gerak.fase,
            "gerak": "buka-ke-samping" if mesin.gerak is not None
                     else "turun-ke-nama" if d["jenis"] == "tokoh"
                     and not mesin.diam else {
                         "jenis": "perbesar-linear-tengah",
                         "persen": persen},
            "layar_beku_detik": beku,
            "fase_jeda": jeda,
            "jalur_render": "render_frame_peta.py --beat beat.json "
                            "--out segmen.mp4 (beat berisi data)"}


def render_rel_prolog_mp4(beat, akar, out_mp4, mode_uji=False):
    """Segmen rel prolog -> mp4 1920x1080@24 bersih.

    Subtitle/label UJI tidak dibakar segmen ini walau
    mode_uji (status HELD aset): burn-in assembly 07.
    Deklarasi memuat urutan/fase/aset/cue SFX momen zoom."""
    tolak_flag(beat, (akar,))
    _tolak_kepung_bukan_still(beat, "rel prolog")
    _tolak_kontak_bukan_still(beat, "rel prolog")
    mode_uji = _mode_uji(beat, mode_uji)
    vonis = _validasi_lima_vonis(beat, mode_uji)
    rel = _rel_validasi(beat)
    mesin = _RelProlog(beat, akar)
    fps = FPS_KANONIK
    n_frame = round(float(rel["durasi_detik"]) * fps)
    beku = _tulis_mp4((np.asarray(mesin.frame_pada(i / fps))
                       for i in _indeks(n_frame)), out_mp4, "rel prolog")
    fase = [{"nama": f["nama"],
             "mulai_detik": round(mesin.mulai[i], 3),
             "durasi_detik": float(f["durasi_detik"])}
            for i, f in enumerate(rel["fase"])]
    zoom_mulai = fase[2]["mulai_detik"]
    deklarasi = {
        "kode": beat.get("kode"),
        **vonis, "layar_beku_detik": beku,
        "urutan_prolog": list(URUTAN_PROLOG),
        "fase": fase,
        "tile_prolog": rel["tile_prolog"],
        "world_proyeksi": rel.get("world_proyeksi"),
        "world_resep": rel.get("world_resep"),
        "tile_world_ref": rel.get("tile_world_ref"),
        "world_ref": rel.get("world_ref"),
        "tile_rect_collage": list(rel["tile_rect_collage"]),
        "map_rect_collage": list(rel["map_rect_collage"]),
        "aset": {k: rel[k] for k in
                 ("thumbnail", "timeline", "world")},
        "aset_ref": {k: rel.get(k + "_ref") for k in
                     ("thumbnail", "timeline", "world")},
        "asal_aset": beat.get("asal_aset") or [],
        "durasi_detik": float(rel["durasi_detik"]),
        "subtitle": rel.get("subtitle") or [],
        "subtitle_terbakar": False,
        "label_uji_terbakar": False,
        "cue_sfx": [{"detik": round(zoom_mulai + 0.05, 3),
                     "jenis": "zoom-peta",
                     "momen": "match-zoom-tile-prolog-mulai"}],
        "jalur_render": "render_frame_peta.py --beat beat.json "
                        "--out segmen.mp4 (beat berisi "
                        "rel_prolog) -> match-zoom dua layer "
                        "satu kamera log-linear ease in-out",
        "batas": "collage rel-timeline status manifest test "
                 "(model v7 LOCKED, render gabungan menunggu "
                 "vonis): segmen HELD mode uji, bukan FINAL; "
                 "subtitle + label UJI dibakar assembly 07, "
                 "bukan segmen ini",
    }
    return deklarasi


def pilih_beat(data, kode=None):
    """Satu beat dari isi file --beat. Keluaran asli adapter
    plan_ke_beat.py ({"schema": "beat-renderer/1", "beats": [...]})
    diterima langsung dengan --kode; tanpa kode = gagal jelas,
    bukan beat pertama ditebak."""
    if not (isinstance(data, dict) and "beats" in data):
        if kode is not None and (not isinstance(data, dict)
                                 or data.get("kode") != kode):
            raise ValueError("--kode %r tidak cocok dengan beat "
                             "tunggal di file" % kode)
        return data
    beats = [b for b in data.get("beats") or [] if isinstance(b, dict)]
    ada = [b.get("kode") for b in beats]
    if kode is None:
        raise ValueError(
            "file --beat berisi beats[] (keluaran plan_ke_beat.py); "
            "pilih satu dengan --kode <KODE>, tersedia %r" % ada)
    cocok = [b for b in beats if b.get("kode") == kode]
    if len(cocok) != 1:
        raise ValueError("--kode %r cocok %d beat; tersedia %r "
                         "(beat held/ditolak adapter tidak ada di "
                         "file)" % (kode, len(cocok), ada))
    return cocok[0]


def _beda(a, b, jalur="beat"):
    """Jalur field pertama yang berbeda, None bila sama."""
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if (k in a) != (k in b):
                return "%s.%s" % (jalur, k)
            d = _beda(a[k], b[k], "%s.%s" % (jalur, k))
            if d:
                return d
        return None
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return jalur
        for i, (x, y) in enumerate(zip(a, b)):
            d = _beda(x, y, "%s[%d]" % (jalur, i))
            if d:
                return d
        return None
    return None if a == b else jalur


def bukti_final(beat, shot_plan, gshot_bukti, vo_manifest,
                asset_manifest):
    """Bukti bahwa beat ini keluaran adapter mode final dari plan
    yang lolos G-SHOT (R-10). Statusnya dihitung ulang dari
    manifest aset, tidak dipercaya dari isi beat.json: beat tulisan
    tangan yang mengaku `locked` tidak punya bukti ini, jadi
    segmennya tetap UJI. Tidak cocok -> ValueError."""
    sys.path.insert(0, os.path.normpath(os.path.join(
        _HERE, "..", "..", "..", "..", "04-shot-plan",
        "story-and-shots", "review-qc", "scripts")))
    import plan_ke_beat
    import shotplan_check
    ok, pesan = shotplan_check.cek_bukti(
        shot_plan, gshot_bukti, vo_manifest=vo_manifest,
        asset_manifests=asset_manifest)
    if not ok:
        raise ValueError("bukti G-SHOT ditolak: " + pesan)

    def muat(p):
        with open(p, encoding="utf8") as f:
            return json.load(f)

    hasil, laporan = plan_ke_beat.konversi(
        muat(shot_plan), muat(vo_manifest) if vo_manifest else None,
        plan_ke_beat.load_assets(asset_manifest), "final")
    kode = beat.get("kode")
    asli = [b for b in hasil if b.get("kode") == kode]
    if len(asli) != 1:
        raise ValueError(
            "beat %r tidak keluar dari adapter mode final: %s" % (
                kode, "; ".join(m for m in laporan["held"]
                                + laporan["ditolak"]
                                if str(kode) in m)[:600]
                or "tidak ada di plan"))
    d = _beda(json.loads(json.dumps(asli[0])), beat)
    if d:
        raise ValueError(
            "beat %r beda dari hasil adapter mode final di %s: beat "
            "diubah tangan atau adapter dijalankan dengan argumen "
            "lain" % (kode, d))

    def sha(p):
        with open(p, "rb") as f:
            return hashlib.sha256(f.read()).hexdigest()

    return {"shot_plan_sha256": sha(shot_plan),
            "gshot_bukti_sha256": sha(gshot_bukti)}


def lengkapi_deklarasi(dek, beat, cli_uji, bukti=None):
    """Status segmen untuk assembly: asal aset + mode uji efektif.
    Tanpa bukti_final() segmen selalu UJI."""
    dek.setdefault("asal_aset", beat.get("asal_aset") or [])
    dek["bukti_final"] = bukti
    dek["mode_uji"] = bool(
        cli_uji or bukti is None or beat.get("mode_uji") is True
        or (beat.get("sekuens") or {}).get("mode_uji") is True
        or dek.get("mode_uji") is True)
    beku = cek_layar_beku(dek.get("layar_beku_detik"), dek.get("kode"))
    if beku and not dek["mode_uji"]:
        raise SystemExit("FAIL render_frame_peta: " + beku[0])
    for b in beku:
        print("UJI, tertolak di final:", b)
    return dek


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--beat", required=True)
    ap.add_argument("--kode",
                    help="kode beat bila --beat berisi beats[] "
                         "(keluaran plan_ke_beat.py)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--mode-uji", action="store_true",
                    help="pratinjau UJI: subtitle dibakar "
                         "(default segmen 05 bersih, burn-in "
                         "07-assembly, vonis 3)")
    ap.add_argument("--shot-plan",
                    help="render FINAL: plan 04 sumber beat ini, "
                         "bersama --gshot-bukti dan "
                         "--asset-manifest (argumen sama dengan "
                         "adapter --mode final). Tanpa ini segmen "
                         "berstatus UJI")
    ap.add_argument("--gshot-bukti")
    ap.add_argument("--vo-manifest")
    ap.add_argument("--asset-manifest", action="append", default=[])
    a = ap.parse_args()
    try:
        with open(a.beat, encoding="utf8") as f:
            beat = pilih_beat(json.load(f), a.kode)
        bukti = None
        if a.shot_plan or a.gshot_bukti:
            if not (a.shot_plan and a.gshot_bukti
                    and a.asset_manifest):
                raise ValueError("render final wajib --shot-plan, "
                                 "--gshot-bukti, dan "
                                 "--asset-manifest bersama")
            bukti = bukti_final(beat, a.shot_plan, a.gshot_bukti,
                                a.vo_manifest, a.asset_manifest)
        else:
            print("UJI: tanpa --shot-plan/--gshot-bukti segmen ini "
                  "tidak bisa jadi FINAL")
    except (ValueError, OSError, KeyError) as e:
        print("FAIL render_frame_peta:", e, file=sys.stderr)
        return 1
    akar = os.path.dirname(os.path.abspath(a.beat))
    if beat.get("rel_prolog"):
        if not a.out.lower().endswith(".mp4"):
            print("FAIL render_frame_peta rel_prolog: --out "
                  "wajib segmen .mp4 (bukan frame tunggal)",
                  file=sys.stderr)
            return 1
        try:
            deklarasi = render_rel_prolog_mp4(
                beat, akar, a.out, mode_uji=a.mode_uji)
        except (ValueError, KeyError, OSError) as e:
            print("FAIL render_frame_peta rel_prolog:", e,
                  file=sys.stderr)
            return 1
        lengkapi_deklarasi(deklarasi, beat, a.mode_uji, bukti)
        out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
        with open(out_json, "w", encoding="utf8") as f:
            json.dump(deklarasi, f, indent=1, ensure_ascii=False)
        print("PASS", a.out, out_json,
              "urutan_prolog", ">".join(deklarasi["urutan_prolog"]),
              len(deklarasi["cue_sfx"]), "cue SFX")
        return 0
    for _kunci, _fn in (("rel_blok", render_rel_blok_mp4),
                        ("still", render_still_mp4),
                        ("data", render_data_mp4)):
        if not beat.get(_kunci):
            continue
        if not a.out.lower().endswith(".mp4"):
            print("FAIL render_frame_peta %s: --out wajib .mp4"
                  % _kunci, file=sys.stderr)
            return 1
        try:
            deklarasi = _fn(beat, akar, a.out, mode_uji=a.mode_uji)
        except (ValueError, KeyError, OSError) as e:
            print("FAIL render_frame_peta %s:" % _kunci, e,
                  file=sys.stderr)
            return 1
        lengkapi_deklarasi(deklarasi, beat, a.mode_uji, bukti)
        out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
        with open(out_json, "w", encoding="utf8") as f:
            json.dump(deklarasi, f, indent=1, ensure_ascii=False)
        print("PASS", a.out, out_json)
        return 0
    if beat.get("sekuens"):
        try:
            deklarasi = render_sekuens_mp4(
                beat, akar, a.out, mode_uji=a.mode_uji)
        except (ValueError, KeyError, OSError) as e:
            print("FAIL render_frame_peta sekuens:", e,
                  file=sys.stderr)
            return 1
        lengkapi_deklarasi(deklarasi, beat, a.mode_uji, bukti)
        out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
        with open(out_json, "w", encoding="utf8") as f:
            json.dump(deklarasi, f, indent=1, ensure_ascii=False)
        print("PASS", a.out, out_json,
              len(deklarasi["cue_sfx"]), "cue SFX")
        return 0
    if not a.out.lower().endswith(".png"):
        if not a.out.lower().endswith(".mp4"):
            print("FAIL render_frame_peta war/micro: --out wajib .mp4 "
                  "(segmen) atau .png (bukti satu frame)",
                  file=sys.stderr)
            return 1
        try:
            deklarasi = render_beat_peta_mp4(
                beat, akar, a.out, mode_uji=a.mode_uji)
        except (ValueError, KeyError, OSError) as e:
            print("FAIL render_frame_peta war/micro:", e,
                  file=sys.stderr)
            return 1
        lengkapi_deklarasi(deklarasi, beat, a.mode_uji, bukti)
        out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
        with open(out_json, "w", encoding="utf8") as f:
            json.dump(deklarasi, f, indent=1, ensure_ascii=False)
        print("PASS", a.out, out_json, deklarasi["gerak"])
        return 0
    try:
        frame, deklarasi = render_beat_peta(
            beat, akar, mode_uji=a.mode_uji)
    except (ValueError, KeyError, OSError) as e:
        print("FAIL render_frame_peta:", e, file=sys.stderr)
        return 1
    Image.fromarray(frame).save(a.out)
    lengkapi_deklarasi(deklarasi, beat, a.mode_uji, bukti)
    deklarasi["bukti_piksel"]["frame"] = os.path.basename(a.out)
    out_json = os.path.splitext(a.out)[0] + ".deklarasi.json"
    with open(out_json, "w", encoding="utf8") as f:
        json.dump(deklarasi, f, indent=1, ensure_ascii=False)
    print("PASS", a.out, out_json,
          deklarasi["provenance"]["border"])
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
