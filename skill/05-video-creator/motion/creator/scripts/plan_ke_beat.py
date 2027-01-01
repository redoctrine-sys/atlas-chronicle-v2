#!/usr/bin/env python3
"""Adapter plan 04 -> beat JSON renderer peta (paket 1 Lane B).

Jembatan yang hilang di audit 2026-12-27: shot-plan 04
(manifest-contract story-and-shots, field geometri paket 1)
+ vo-manifest 02 (kata_ts) + manifest aset 03 menjadi beat
JSON yang benar-benar dibaca render_frame_peta.py:

- beat peta kontinu -> {"kode", ..., "sekuens": {panel[],
  areas[], labels[], pin[], jalan, chip[], subtitle[],
  zoom{mulai_detik,durasi_detik}, durasi_detik}} persis
  skema grammar_temporal_30s.
- beat peta war/micro -> beat still render_frame_peta
  {base, frame_km, areas, labels[xy], pin[xy], jalan,
  banner[layer1,layer2,xy], kepung[jenis,aset,aset_ref,xy,
  tinggi,kata_pemicu,vo,zoom_jenis]} (rename layer*_ref di
  sini). Simbol kepung ponton/tanggul/mesin-kepung
  divalidasi kepung_pakai yang sama dengan gate 04 +
  renderer (vonis Skipper 2026-12-28 19:26 WIB "Aturan
  pakainya terapkan ke renderer"): war/micro saja, aksi
  dinarasikan VO, aset file terkunci persis jenisnya
  ter-resolve manifest; beat kontinu ber-simbol kepung
  DITOLAK jelas, ford ditolak belum ada asetnya — tidak
  ada simbol kepung yang hilang diam-diam.
- beat rel prolog (P-R) -> beat rel_prolog render_frame_peta
  {kode, urutan_prolog, rel_prolog{thumbnail, timeline,
  world, tile_prolog, tile_rect_collage, map_rect_collage,
  fase, subtitle, durasi_detik}}: urutan terkunci Rel
  Thumbnail -> Rel Timeline (tile prolog = world map,
  prolog+epilog di rel) -> match-zoom tile -> world
  non-wash -> zoom kontinu beat berikutnya. Beat rel tanpa
  urutan_prolog persis ditolak FAIL (bukan unmapped), kecuali
  pembuka blok ber-urutan_blok/rel_blok (vonis 2026-12-28
  20:27), yang dipetakan adapter ini juga. Collage rel-timeline status test
  di manifest (model v7 LOCKED, render gabungan menunggu
  vonis) = HELD mode uji berlabel, mode final ditolak.

Yang dihitung adapter (bukan dikarang): xy_panel/anchor_xy
dari lonlat+bbox panel (lon linear, lat Mercator, rumus sama
grammar_temporal_30s.xy_dari_lonlat — dites cocok +
cek_georeferensi_beat), span_deg dari bbox, subtitle dari
subtitle_kartu + gap-fill kartu kosong, chip dari tahun_layar
+ carry-forward antar-beat (dinyatakan di report) +
chip_tengah, areas dari mask_ref+deklarasi_warna.wash,
disebut_vo_detik dari kata_ts VO 02 (tanpa kata_ts:
proporsional + flag estimated, dinyatakan), resolusi path
dari manifest 03, persen environment_overlay (model_30s).

Yang ditolak jelas (beat tidak dikeluarkan, report menyebut
alasan): field geometri wajib hilang, label <12 pada
frame_km<8000, environment_overlay >5%, base komposit/plain
tier, aset superseded/unclassified/tidak ada di manifest,
kata pemicu wash tidak di VO, bukti G-SHOT render tidak
cocok (exit 1, tanpa output), mode final tanpa bukti G-SHOT.

HELD apa adanya, tidak diam-diam lolos FINAL: mask status
TEST + banner status UJI + panel uji (vonis 5 Skipper
2026-12-28 07:03 + panel DEM belum vonis mata) — mode final
menolak beat yang memakainya (report held), mode uji
mengeluarkannya berlabel mode_uji + asal_aset per beat.
Beat kontinu gerak=tahan HELD: grammar sekuens belum
mendukung panel tunggal, keputusan Skipper terbuka (rencana
paket 1 keputusan 9); dukungan tidak dikarang di sini.
Banner kain + jejak dotted di sekuens kontinu digambar
grammar (tersambung lane B 2026-12-28, review Sonnet B1;
sebelumnya NOT MEASURED): pasukan[].banner dua layer
UJI + posisi{lonlat,tinggi} + jejak{dari,ke,kata_pemicu,
warna_rgb,durasi_detik?} menjadi sekuens.banner[] —
xy_panel per panel dari lonlat, mulai_detik jejak dari
kata_ts kata_pemicu (estimated dinyatakan), warna jejak
dari jejak.warna_rgb atau deklarasi_warna.wash pihak.
Still non-fullscreen bukan beat renderer ini: unmapped di
report.

Exit: 0 semua beat peta terpetakan bersih (final), 2 output
ditulis tetapi held/not_measured/unmapped/ditolak tersisa
(termasuk mode uji berlabel), 1 input tidak terbaca / bukti
G-SHOT tidak cocok / final tanpa bukti.
"""
import argparse
import json
import os
import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve()
SKILL = HERE.parents[4]
sys.path.insert(0, str(SKILL / "03-raw-asset"))
sys.path.insert(0, str(SKILL / "03-raw-asset" / "environment"
                       / "creator" / "scripts"))
sys.path.insert(0, str(SKILL / "04-shot-plan" / "story-and-shots"
                       / "review-qc" / "scripts"))
sys.path.insert(0, str(SKILL / "03-raw-asset" / "shield"
                       / "creator" / "scripts"))
from shield_flag_coa import validasi_coa_party, validasi_tanpa_lambang  # noqa: E402
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "flag" / "creator" / "scripts"))
from flag_izin import cek_flag, cek_flag_izin  # noqa: E402
sys.path.insert(0, str(SKILL / "03-raw-asset" / "kepung"
                       / "creator" / "scripts"))
import mesin_pakai  # noqa: E402
from kepung_pakai import (JENIS_KEPUNG, aset_persis_jenis,  # noqa: E402
                          konteks_kepung, validasi_kepung)
sys.path.insert(0, str(SKILL / "03-raw-asset" / "panah-contact"
                       / "creator" / "scripts"))
from contact_pakai import (UKURAN_DEFAULT, entri_manifest,  # noqa: E402
                           validasi_pasangan, validasi_tanda)
sys.path.insert(0, str(SKILL / "03-raw-asset" / "banner-label"
                       / "creator" / "scripts"))
from tier_render import canonical_negara  # noqa: E402
sys.path.insert(0, str(HERE.parent))
import ikon_gambar  # noqa: E402
import kemampuan_renderer as _kemampuan  # noqa: E402  satu sumber gate+adapter
for _k in ("rel-timeline", "troop", "data-sheets", "still"):
    sys.path.insert(0, str(SKILL / "03-raw-asset" / _k / "creator"
                           / "scripts"))
import data_pakai  # noqa: E402
import kartu_tokoh  # noqa: E402
import rel_blok  # noqa: E402
import still_pakai  # noqa: E402
import legend_pakai  # noqa: E402
import fakta_peta  # noqa: E402
from renderer_opsi_c import cek_peran_kota  # noqa: E402
import gerak_pakai  # noqa: E402
import troop_pakai  # noqa: E402
from troop_pakai import validasi_blok  # noqa: E402
from asset_manifest import verify_asset_file  # noqa: E402
from mask_geo import cek_bbox_plan, cek_geo, geo_dari_entri  # noqa: E402
from asset_manifest import (classify_status, entry_path, kurang_entri,  # noqa: E402
                            entry_refs, load_manifest)
from model_30s import (BANNER_STATUS_KUNCI, FPS_KANONIK,  # noqa: E402
                       FRAME_KM_KAYA, JALUR_RENDERER_SAH_EP2,
                       SPAN_WORLD_ROBINSON_MIN,
                       PEMETAAN_SPAN_SAH, cek_kontinuitas_zoom,
                       cek_timing_furniture,
                       cek_satu_proyeksi_zoom,
                       cek_rel_satu_proyeksi,
                       cek_rasio_upscale_zoom,
                       KELAS_LABEL, LABEL_KAYA_MIN,
                       MASK_STATUS_KUNCI, SUBTITLE_DIBAKAR_DI,
                       UKURAN_FRAME, cek_sonnet_1_9,
                       persen_environment_overlay)
# Konstanta profil model 30s terpusat model_30s.py (dipindah
# integrasi paket 1 2026-12-28, TODO Lane B selesai).

# Urutan prolog terkunci (Skipper 2026-12-27): Rel Thumbnail
# -> Rel Timeline (tile prolog = world map, prolog+epilog di
# rel) -> match-zoom tile -> world non-wash -> zoom kontinu.
# Satu definisi di sini; gate 04 + renderer menyalin persis
# dan kesamaannya dites (test_rel_prolog).
URUTAN_PROLOG = ("rel-thumbnail", "rel-timeline",
                 "match-zoom-tile-prolog", "world-non-wash")


WASH_PENUH_MIN = 2.0    # sama dengan pratinjau.WASH_MIN
JARAK_GILIRAN = 0.4     # wash bergantian tetap berurutan sesudah dimajukan


def majukan_wash(areas, durasi, settle):
    """Negara yang disebut di akhir baris: wash mulai lebih awal supaya
    terlihat penuh 2 detik [Skipper 2027-01-01]. Durasi beat tidak
    berubah, dan wash tidak pernah mendahului kamera berhenti.

    Mengubah disebut_vo_detik di tempat; -> pesan tiap yang dimajukan.
    """
    import grammar_temporal_30s as grammar
    lantai = settle + grammar.HOLD_NONWASH
    batas = durasi - WASH_PENUH_MIN - grammar.REVEAL_DURASI
    atas, pesan = batas, []
    for a in sorted(areas, key=lambda x: x["disebut_vo_detik"],
                    reverse=True):
        # lanjutan sudah menyala; padam_di_kata punya batasnya sendiri
        if a.get("lanjutan") or a.get("padam_di_kata"):
            continue
        asli = a["disebut_vo_detik"]
        baru = round(max(lantai, atas), 3)
        if asli > atas and baru < asli:
            a["disebut_vo_detik"] = baru
            pesan.append("wash %s dimajukan dari detik %.2f ke %.2f"
                         % (a["negara"], asli, baru))
        atas = min(batas, a["disebut_vo_detik"] - JARAK_GILIRAN)
    return pesan


class TolakBeat(Exception):
    """Beat ditolak jelas; alasan masuk report ditolak/held."""


def _num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def _merc(lat):
    return math.log(math.tan(math.pi / 4
                             + math.radians(lat) / 2))


# Bingkai war/micro boleh membesarkan gambar base paling banyak segini
# sebelum tampak buram [TEST].
BINGKAI_MAKS = 1.35


def xy_dari_lonlat(lon, lat, bbox, ukuran=UKURAN_FRAME):
    """Panel DEM Mercator — rumus sama
    grammar_temporal_30s.xy_dari_lonlat (impor grammar
    menarik numpy/PIL/renderer; adapter murni, kesamaan
    dites di test_plan_ke_beat)."""
    w, h = ukuran
    return [round((lon - bbox[0]) / (bbox[2] - bbox[0]) * w, 2),
            round((_merc(bbox[3]) - _merc(lat))
                  / (_merc(bbox[3]) - _merc(bbox[1])) * h, 2)]


# Robinson world palet v4 LEGACY aset lama saja (bukan
# jalur panel): salinan tabel
# grammar_temporal_30s.xy_robinson1920 /
# base_map_palet_v4.robinson1920, kesamaan dites.
_ROBINSON_RX = (1.0000, 0.9986, 0.9954, 0.9900, 0.9822,
                0.9730, 0.9600, 0.9427, 0.9216, 0.8962,
                0.8679, 0.8350, 0.7986, 0.7597, 0.7186,
                0.6732, 0.6213, 0.5722, 0.5322)
_ROBINSON_RY = (0.0000, 0.0620, 0.1240, 0.1860, 0.2480,
                0.3100, 0.3720, 0.4340, 0.4958, 0.5571,
                0.6176, 0.6769, 0.7346, 0.7903, 0.8435,
                0.8936, 0.9394, 0.9761, 1.0)
# Hanya Mercator: Robinson superseded, panel robinson1920
# ditolak apa pun (Skipper 2026-12-28 19:41).
PROYEKSI_PANEL = ("mercator",)


def xy_robinson1920(lon, lat, ukuran=UKURAN_FRAME):
    a = abs(lat)
    i = min(int(a // 5), 17)
    f = (a - i * 5) / 5
    rx = _ROBINSON_RX[i] * (1 - f) + _ROBINSON_RX[i + 1] * f
    ry = _ROBINSON_RY[i] * (1 - f) + _ROBINSON_RY[i + 1] * f
    skala = 2440 * 1.5 / (2 * 0.8487 * math.pi) * 2
    x = (7680 / 2 + 0.8487 * math.radians(lon) * rx * skala) / 4
    y = (4320 / 2 - 1.3523 * ry
         * (1 if lat >= 0 else -1) * skala) / 4
    return [round(x * ukuran[0] / 1920.0, 2),
            round(y * ukuran[1] / 1080.0, 2)]


def xy_dari_lonlat_panel(lon, lat, panel, ukuran=UKURAN_FRAME):
    """Lonlat -> xy panel Mercator; proyeksi lain ditolak.

    Robinson superseded (Skipper 2026-12-28 19:41):
    xy_robinson1920 tinggal legacy aset lama, tidak
    dipakai jalur panel.
    """
    proy = panel.get("proyeksi", "mercator")
    if proy == "mercator":
        return xy_dari_lonlat(lon, lat, panel["bbox"], ukuran)
    raise TolakBeat("proyeksi panel %r ditolak; jalur panel "
                    "hanya %r (Robinson superseded)"
                    % (proy, PROYEKSI_PANEL))


def _bbox_sah(v):
    return (isinstance(v, (list, tuple)) and len(v) == 4
            and all(_num(x) for x in v)
            and -180 <= v[0] < v[2] <= 180
            and -85 < v[1] < v[3] < 85)


def _lonlat_sah(v):
    return (isinstance(v, (list, tuple)) and len(v) == 2
            and all(_num(x) for x in v)
            and -180 <= v[0] <= 180 and -85 < v[1] < 85)


def load_assets(paths):
    """-> {ref: (entry, manifest_dir)}; manifest plain list 03."""
    assets = {}
    for path in paths:
        data = json.loads(pathlib.Path(path).read_text(
            encoding="utf-8"))
        items, err = load_manifest(data)
        if err:
            raise ValueError(f"asset manifest {path}: {err}")
        for it in items:
            if isinstance(it, dict):
                for ref in entry_refs(it):
                    assets.setdefault(
                        ref, (it, pathlib.Path(path).parent))
    return assets


SUNGAI_PADAM_DETIK = 1.0  # sorot sungai kembali ke warna peta [UJI]
SOROT_TAHAN_MIN = 0.7  # detik sorot tetap menyala sebelum potong [TEST]


class Adapter:
    def __init__(self, plan, vo_units=None, assets=None,
                 mode="final"):
        self.plan = plan
        self.vo_units = vo_units or {}
        self.assets = assets or {}
        self.mode = mode
        self.report = {"mode": mode, "held": [],
                       "not_measured": [], "unmapped": [],
                       "warnings": [], "ditolak": [],
                       "catatan": []}
        self.tahun_prev = None
        self.chip_teks_prev = None
        self.rel_prolog_prev = None  # seam P-R->zoom

    # --- resolusi aset 03 ---
    def resolve(self, kode, label, ref, held_test=False):
        """-> (path, entry). TEST/UJI: final = TolakBeat held,
        uji = path + report held berlabel."""
        if not (isinstance(ref, str) and ref.strip()):
            raise TolakBeat(f"{kode}: {label} ref kosong; wajib "
                            "id manifest 03")
        if ref not in self.assets:
            raise TolakBeat(f"{kode}: {label} {ref!r} tidak ada "
                            "di manifest aset 03 yang diberikan; "
                            "path tidak dikarang")
        entry, manifest_dir = self.assets[ref]
        status = classify_status(entry.get("status"))
        if status in ("superseded", "unclassified"):
            raise TolakBeat(f"{kode}: {label} {ref!r} status "
                            f"{status} di manifest 03: tidak "
                            "bisa dipakai")
        if entry.get("penanda") is True:
            status = "penanda"  # kotak UJI: tidak pernah final
        if status != "locked":
            msg = (f"{kode}: {label} {ref!r} status {status} "
                   f"({entry.get('status')!r}) belum dikunci")
            if self.mode != "uji":
                self.report["held"].append(
                    msg + "; HELD FINAL (mode uji berlabel "
                    "saja yang boleh jalan)")
                raise TolakBeat(msg + " — HELD, bukan FINAL")
            self.report["held"].append(
                msg + "; HELD belum dikunci, jalan mode UJI berlabel saja, bukan FINAL")
        galat = [] if entry.get("penanda") is True else \
            kurang_entri(entry)
        if galat:
            msg = (f"{kode}: {ref!r} tanpa catatan kerja lengkap "
                   f"({'; '.join(galat)[:300]})")
            self.report["held"].append(msg + "; HELD, bukan FINAL")
            if self.mode != "uji":
                raise TolakBeat(msg)
        path = entry_path(entry)
        if not path:
            raise TolakBeat(f"{kode}: {label} {ref!r} tanpa "
                            "path/name di manifest 03")
        if "name" in entry and "id" not in entry:
            path = os.path.abspath(manifest_dir / path)
        return path, entry, status

    def resolve_banner(self, kode, pihak, field, ref):
        """layer*_ref id manifest 03 atau path file result;
        set banner UJI belum dikunci: final ditolak HELD,
        uji jalan berlabel (path tanpa entri manifest =
        status tidak terukur, dinyatakan)."""
        if isinstance(ref, str) and ref in self.assets:
            path, _e, status = self.resolve(
                kode, f"banner {pihak} {field}", ref,
                held_test=True)
            return path, status
        if isinstance(ref, str) and "/" in ref \
                and os.path.basename(ref) in self.assets:
            # ref path result menunjuk entri manifest bernama basename
            # sama; status entri itu yang menentukan (Kowalski auto
            # 2027-01-01, banner Mongol LOCKED Kowalski auto)
            path, _e, status = self.resolve(
                kode, f"banner {pihak} {field}",
                os.path.basename(ref), held_test=True)
            return path, status
        if isinstance(ref, str) and "/" in ref:
            msg = (f"{kode}: banner {pihak} {field} {ref!r} "
                   "path di luar manifest aset; set banner "
                   "UJI belum dikunci")
            if self.mode != "uji":
                self.report["held"].append(
                    msg + "; HELD FINAL")
                raise TolakBeat(msg + " — HELD, bukan FINAL")
            self.report["held"].append(
                msg + "; HELD jalan mode UJI berlabel")
            return ref, "test"
        raise TolakBeat(f"{kode}: banner {pihak} {field} "
                        f"{ref!r} bukan id manifest/path file")

    def _asal(self, asal, ref, path, status, jenis):
        asal.append({"ref": ref, "path": path,
                     "status": status, "jenis": jenis})

    def _label_ai(self, kode, ref):
        """label_ai gambar AI dari manifest 03; None untuk gambar
        lain. Gambar AI tanpa tulisan itu: renderer mencap pelatnya."""
        entri = self.assets[ref][0]
        galat = still_pakai.cek_label_ai(entri, ref)
        if galat:
            self.report["held"].append(
                f"{kode}: {galat[0]}; HELD, bukan FINAL")
            if self.mode != "uji":
                raise TolakBeat(f"{kode}: {galat[0]}")
            return None
        return (entri.get("label_ai") or {"cap": True}) \
            if still_pakai.gambar_ai(entri) else None

    # --- potongan terhitung ---
    def subtitle(self, kode, beat):
        kartu = beat.get("subtitle_kartu")
        if not kartu:
            furn = beat.get("furniture") or []
            if "subtitle" in furn:
                self.report["not_measured"].append(
                    f"{kode}: furniture subtitle tampil tapi "
                    "subtitle_kartu kosong; subtitle tidak "
                    "dikarang dari vo")
            return []
        out, gap = [], 0
        dur = float(beat["durasi_detik"])
        prev_selesai = 0.0
        for i, k in enumerate(sorted(
                kartu, key=lambda x: x["mulai_detik"])):
            mulai = float(k["mulai_detik"])
            selesai = float(k["selesai_detik"])
            if mulai > prev_selesai + 1e-9:
                out.append({"detik": round(prev_selesai, 3),
                            "teks": ""})
                gap += 1
            out.append({"detik": round(mulai, 3),
                        "teks": k["teks"]})
            prev_selesai = max(prev_selesai, selesai)
        if prev_selesai < dur - 1e-9:
            out.append({"detik": round(prev_selesai, 3),
                        "teks": ""})
            gap += 1
        if gap:
            self.report["catatan"].append(
                f"{kode}: subtitle gap-fill {gap} kartu kosong "
                "(jeda antar/sesudah kartu detik tetap)")
        return out

    def _cek_sebelum_render(self, kode, sekuens):
        """Syarat renderer yang tidak butuh menggambar frame, satu
        definisi di grammar. Pustaka/font tidak ada = tidak diukur,
        bukan lolos."""
        try:
            import grammar_temporal_30s as grammar
            grammar.cek_sebelum_render(dict(sekuens, mode_uji=False))
        except (ImportError, OSError) as e:
            self.report["not_measured"].append(
                f"{kode}: syarat sebelum render tidak diukur: {e}")
        except ValueError as e:
            if "[BELUM ADA] font" not in str(e):
                raise TolakBeat(f"{kode}: {e}")
            self.report["not_measured"].append(
                f"{kode}: syarat sebelum render tidak diukur: {e}")

    def chip(self, kode, beat):
        furn = beat.get("furniture") or []
        tahun = beat.get("tahun_layar")
        deklarasi = beat.get("deklarasi_warna") or {}
        out = []
        if tahun is not None:
            berubah = deklarasi.get("tahun_berubah")
            if not isinstance(berubah, bool):
                berubah = tahun != self.tahun_prev
            teks_chip = str(tahun)
            if self.chip_teks_prev and str(tahun) in \
                    self.chip_teks_prev:
                teks_chip = self.chip_teks_prev  # Sonnet 8 tanggal bertahan antar beat
            out.append({"detik": 0, "teks": teks_chip,
                        "tahun_berubah": bool(berubah)})
            self.tahun_prev = tahun
        elif "tahun" in furn and self.tahun_prev is not None:
            out.append({"detik": 0,
                        "teks": str(self.tahun_prev),
                        "tahun_berubah": False})
            self.report["catatan"].append(
                f"{kode}: chip tahun carry-forward "
                f"{self.tahun_prev} dari beat sebelumnya "
                "(tahun_layar tidak dinyatakan beat ini; "
                "dinyatakan, bukan tebakan diam)")
        elif "tahun" in furn:
            raise TolakBeat(
                f"{kode}: furniture tahun tampil tapi "
                "tahun_layar kosong dan tidak ada tahun beat "
                "sebelumnya untuk carry-forward")
        for c in beat.get("chip_tengah") or []:
            out.append({"detik": float(c["detik"]),
                        "teks": str(c["teks"]),
                        "tahun_berubah":
                            bool(c["tahun_berubah"])})
            self.chip_teks_prev = str(c["teks"])
            if str(c["teks"]).isdigit():
                self.tahun_prev = int(c["teks"])
        return sorted(out, key=lambda c: c["detik"])

    def disebut_vo(self, kode, beat, kata):
        """(detik lokal beat, estimated) dari kata_ts 02."""
        norm = lambda w: str(w).strip(".,;:!?\"'").lower()  # noqa: E731
        target = [norm(w) for w in str(kata).split()]
        # Suara mulai di `vo_mulai_detik`, atau di kartu pertama (sama
        # dengan perakit 07), bukan di detik 0 beat.
        kartu = beat.get("subtitle_kartu") or [{}]
        if beat.get("vo_potongan"):  # lewati kartu beat sebelumnya
            kartu = [k for k in kartu if str(k.get("teks"))
                     in str(beat.get("vo"))] or kartu
        offset = beat.get("vo_mulai_detik")
        if offset is None:
            offset = kartu[0].get("mulai_detik") or 0.0
        offset, pertama = float(offset), True
        for code in beat.get("baris") or []:
            unit = self.vo_units.get(code)
            if unit is None:
                break
            kata_ts = unit.get("kata_ts") or []
            words = [norm(k.get("kata", "")) for k in kata_ts]
            awal = 0
            if beat.get("vo_potongan") and pertama and words:
                # Satu baris VO dibagi dua beat (`vo_potongan: true`):
                # detik lokal dihitung dari kata pertama beat ini,
                # bukan dari awal baris.
                buka = [norm(w) for w in
                        str(beat.get("vo") or "").split()][:3]
                awal = next((i for i in range(1, len(words))
                             if buka and words[i:i + len(buka)] == buka),
                            0 if words[:len(buka)] == buka else None)
                if awal is None:
                    raise TolakBeat(
                        f"{kode}: vo_potongan, tetapi awal vo beat tidak "
                        f"ada di kata_ts {code}")
                offset -= float(kata_ts[awal]["mulai_s"])
            pertama = False
            for i in range(awal, len(words) - len(target) + 1):
                if words[i:i + len(target)] == target:
                    est = kata_ts[i].get("ts_sumber") \
                        == "estimated"
                    return (round(offset + float(
                        kata_ts[i]["mulai_s"]), 3), est)
            offset += float(unit.get("durasi_dtk") or 0) \
                + float(unit.get("jeda_sesudah_rancang") or 0)
        # Tanpa kata_ts: letak kata di kartu subtitle yang memuatnya
        # (kartu mengikuti rekaman VO), lalu proporsional di vo beat.
        # Keduanya dinyatakan estimated.
        for k in beat.get("subtitle_kartu") or []:
            if beat.get("vo_potongan") and str(
                    k.get("teks")) not in str(beat.get("vo")):
                continue  # kartu bersambung dari beat sebelumnya
            m = re.search(r"(?<!\w)" + re.escape(str(kata)) + r"(?!\w)",
                          str(k.get("teks") or ""), re.I)
            if m and _num(k.get("mulai_detik")) \
                    and _num(k.get("selesai_detik")):
                detik = round(k["mulai_detik"] + m.start()
                              / max(len(k["teks"]), 1)
                              * (k["selesai_detik"]
                                 - k["mulai_detik"]), 3)
                self.report["warnings"].append(
                    f"{kode}: disebut_vo_detik kata {kata!r} estimated "
                    f"dari kartu subtitle {detik}s (kata_ts VO 02 "
                    "tidak ada)")
                return detik, True
        vo = beat.get("vo") or ""
        m = re.search(r"(?<!\w)" + re.escape(str(kata))
                      + r"(?!\w)", vo, re.I)
        if m is None:
            raise TolakBeat(
                f"{kode}: kata pemicu {kata!r} tidak ada "
                "di vo beat; timing VO tidak dikarang")
        frac = m.start() / max(len(vo), 1)
        detik = round(frac * float(beat["durasi_detik"]), 3)
        self.report["warnings"].append(
            f"{kode}: disebut_vo_detik kata {kata!r} "
            f"estimated proporsional {detik}s (kata_ts VO 02 "
            "tidak ada/tidak cocok)")
        return detik, True

    def hilang_di_kata(self, kode, beat, area, kata):
        """Wash mulai pudar tepat di `kata` VO (prolog P04:
        "surrendered"). Tampil penuh 2-5 detik tetap berlaku (vonis 4):
        di luar itu shot plan yang diatur ulang, bukan aturannya."""
        import grammar_temporal_30s as grammar
        z = beat.get("zoom") or {}
        settle = 1 / FPS_KANONIK if z.get("gerak") == "tahan" else \
            float(z.get("mulai_detik") or 0) \
            + float(z.get("durasi_detik") or 0)
        detik, _est = self.disebut_vo(kode, beat, kata)
        lama = round(detik - grammar.timing_wash(area, settle)[
            "penuh_detik"], 3)
        if not 2 <= lama <= 5:
            raise TolakBeat(
                f"{kode}: wash {area['negara']!r} padam di kata {kata!r} "
                f"= {lama} detik sesudah penuh, wajib 2-5 detik")
        area["hilang_setelah_detik"] = lama
        area["padam_di_kata"] = kata

    def geometri(self, kode, beat, asal):
        """labels/pin/jalan inline atau dataset_geometri_ref."""
        ref = beat.get("dataset_geometri_ref")
        if not ref:
            return beat
        path, entry, status = self.resolve(
            kode, "dataset_geometri_ref", ref)
        self._asal(asal, ref, path, status, "dataset-geometri")
        ds = entry.get("dataset")
        if isinstance(ds, dict):
            return ds
        p = pathlib.Path(path)
        if not p.is_absolute():
            # path selection relatif manifest; resolve() sudah
            # mengembalikan apa adanya untuk selection entry.
            manifest_dir = self.assets[ref][1]
            p = manifest_dir / path
        if not p.is_file():
            raise TolakBeat(
                f"{kode}: dataset_geometri_ref {ref!r} file "
                f"{p} tidak ada; geometri dataset tidak "
                "dikarang")
        ds = json.loads(p.read_text(encoding="utf-8"))
        if not isinstance(ds, dict):
            raise TolakBeat(f"{kode}: dataset {ref!r} bukan "
                            "objek {{labels,pin,jalan}}")
        return ds

    def _bingkai(self, kode, beat, p, entry):
        """panel.bingkai_px [x0,y0,x1,y1]: kamera war/micro memotret
        sebagian gambar base (berkasnya tidak diubah), misalnya untuk
        membuang sambungan gambar di tepi. -> panel dengan bbox bagian
        itu, jadi kota, label, dan pasukan ikut bergeser benar."""
        b = p["bingkai_px"]
        W, H = entry.get("panel_px") or UKURAN_FRAME
        if (beat.get("zoom") or {}).get("jenis") not in ("war", "micro"):
            raise TolakBeat(f"{kode}: bingkai_px hanya untuk war/micro")
        if not (isinstance(b, (list, tuple)) and len(b) == 4
                and all(_num(v) for v in b)
                and 0 <= b[0] < b[2] <= W and 0 <= b[1] < b[3] <= H) \
                or abs((b[2] - b[0]) * 9 - (b[3] - b[1]) * 16) > 32:
            raise TolakBeat(f"{kode}: bingkai_px {b!r} wajib 16:9 di dalam "
                            f"gambar {W}x{H}")
        if UKURAN_FRAME[0] / (b[2] - b[0]) > BINGKAI_MAKS:
            raise TolakBeat(
                f"{kode}: bingkai_px memperbesar gambar lebih dari "
                f"{BINGKAI_MAKS} kali; akan buram")
        if beat.get("mask") or beat.get("jalan") or p.get("sungai_ref"):
            raise TolakBeat(f"{kode}: bingkai_px belum mendukung wash, "
                            "jalan, atau lapis sungai")
        x0, y0, x1, y1 = p["bbox"]

        def my(lat):
            return math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))

        def lat(py):
            m = my(y1) + (my(y0) - my(y1)) * py / H
            return math.degrees(2 * math.atan(math.exp(m)) - math.pi / 2)
        lon = (x1 - x0) / W
        bbox = [x0 + b[0] * lon, lat(b[3]), x0 + b[2] * lon, lat(b[1])]
        return dict(p, bbox=bbox, span_deg=round(bbox[2] - bbox[0], 6),
                    bingkai_px=[float(v) for v in b])

    def panel(self, kode, beat, asal):
        panel = beat.get("panel")
        if not panel or not isinstance(panel, list):
            raise TolakBeat(
                f"{kode}: panel[] hilang; base/span/anchor "
                "tidak bisa dihitung adapter (file base, span "
                "dari frame_km, anchor dari nama pusat tidak "
                "dikarang)")
        out = []
        for i, p in enumerate(panel):
            if not _bbox_sah(p.get("bbox")):
                raise TolakBeat(f"{kode}: panel[{i}] bbox "
                                f"{p.get('bbox')!r} invalid")
            if not _lonlat_sah(p.get("anchor_lonlat")):
                raise TolakBeat(
                    f"{kode}: panel[{i}] anchor_lonlat "
                    f"{p.get('anchor_lonlat')!r} invalid")
            proy = p.get("proyeksi", "mercator")
            if proy not in PROYEKSI_PANEL:
                raise TolakBeat(
                    f"{kode}: panel[{i}] proyeksi {proy!r} "
                    f"ditolak; jalur panel hanya "
                    f"{PROYEKSI_PANEL} (Robinson superseded)")
            span = round(p["bbox"][2] - p["bbox"][0], 6)
            # Hanya Mercator sah: vonis Skipper 2026-12-28
            # "Gapapa" + 19:41 Robinson superseded ditolak
            # apa pun; anchor diverifikasi cocok Mercator.
            if _num(p.get("span_deg")) and abs(
                    p["span_deg"] - span) > 0.01:
                raise TolakBeat(
                    f"{kode}: panel[{i}] span_deg "
                    f"{p['span_deg']} != lebar bbox {span}")
            path, entry, status = self.resolve(
                kode, f"panel[{i}] base_ref", p.get("base_ref"),
                held_test=True)
            beda = cek_bbox_plan(p["bbox"], entry, f"panel[{i}]")
            if beda:
                raise TolakBeat(f"{kode}: {beda[0]}")
            if entry.get("jenis_base") == "komposit":
                # Pengecualian sempit §1O vonis 15: panel[0]
                # leg world->menengah NE+SR grade v4 dengan
                # deklarasi base_zoom_leg persis + nominal
                # dunia >=8000; panel lain/flash tetap ditolak.
                dek = beat.get("deklarasi_model_30s") or {}
                leg_world = (
                    i == 0
                    and dek.get("base_zoom_leg") ==
                    "ne-sr-grade-v4-world-ke-menengah-syarat-1o"
                    and _num(p.get("frame_km"))
                    and p["frame_km"] >= FRAME_KM_KAYA)
                if not leg_world:
                    raise TolakBeat(
                        f"{kode}: panel[{i}] base komposit "
                        f"{p['base_ref']!r} ditolak zoom kontinu "
                        "(§1D; komposit acuan, bukan base render; "
                        "leg world §1O hanya panel[0] nominal "
                        ">=8000 + deklarasi base_zoom_leg persis)")
                self.report["catatan"].append(
                    f"{kode}: panel[0] {p['base_ref']!r} komposit "
                    "terkunci leg world NE+SR §1O vonis 15, "
                    "berlabel apa adanya; panel berikutnya DEM "
                    "polos")
            hay = " ".join(str(entry.get(f) or "") for f in
                           ("id", "name", "path", "kind"))
            if "plain" in hay.lower():
                raise TolakBeat(
                    f"{kode}: panel[{i}] plain tier "
                    f"{p['base_ref']!r} ditolak: plain tier "
                    "bukan permintaan Skipper, status TEST")
            self._asal(asal, p["base_ref"], path, status,
                       "panel-base")
            if (beat.get("zoom") or {}).get("jenis") in ("war", "micro") \
                    and entry.get("panel_px") and not p.get("bingkai_px") \
                    and abs(entry["panel_px"][0] * 9
                            - entry["panel_px"][1] * 16) > 32:
                raise TolakBeat(
                    f"{kode}: gambar {p['base_ref']!r} "
                    f"{entry['panel_px']} bukan 16:9; isi bingkai_px")
            if p.get("bingkai_px") is not None:
                p = self._bingkai(kode, beat, p, entry)
                span = p["span_deg"]
            sungai_path = None
            if p.get("sungai_ref"):
                sungai_path, _se, sstatus = self.resolve(
                    kode, f"panel[{i}] sungai_ref",
                    p["sungai_ref"], held_test=True)
                self._asal(asal, p["sungai_ref"], sungai_path,
                           sstatus, "panel-sungai")
            out.append({
                "base": path, "base_ref": p["base_ref"],
                "bbox": list(p["bbox"]), "span_deg": span,
                # frame_km = nominal zoom beat; frame_km_panel
                # = lebar geografis aset span x 93 (meta/MANIFEST),
                # dua besaran beda (integrasi paket 1).
                "frame_km": p["frame_km"],
                "frame_km_panel": p.get(
                    "frame_km_panel",
                    entry.get("frame_km_panel")),
                "proyeksi": proy,
                "resep": p.get("resep"),
                # lebar native panel untuk gate rasio
                # upscale (tengah zoom, Skipper 2026-12-28);
                # dari MANIFEST panel_px, bukan tebakan.
                "lebar_px": (entry.get("panel_px") or
                             [p.get("lebar_px")])[0],
                "anchor_lonlat": list(p["anchor_lonlat"]),
                **({"bingkai_px": p["bingkai_px"]}
                   if p.get("bingkai_px") else {}),
                "anchor_xy": xy_dari_lonlat_panel(
                    p["anchor_lonlat"][0],
                    p["anchor_lonlat"][1], p),
                "sungai": sungai_path,
                "sungai_ref": p.get("sungai_ref")})
        gagal_upscale = cek_rasio_upscale_zoom(out)
        if gagal_upscale:
            raise TolakBeat(
                f"{kode}: rasio upscale zoom FAIL: "
                + "; ".join(gagal_upscale))
        # Smoothness + timing furniture 30s: plan yang
        # mendeklarasikan pemetaan lama ditolak; adapter
        # menulis log-utuh ke sekuens.
        pemetaan = beat.get("pemetaan_span",
                            PEMETAAN_SPAN_SAH)
        gagal_smooth = cek_kontinuitas_zoom(out, pemetaan) \
            + cek_satu_proyeksi_zoom(out) \
            + (cek_rel_satu_proyeksi(
                self.rel_prolog_prev, out[0])
               if self.rel_prolog_prev and out
               and out[0]["span_deg"] >= 180 else []) \
            + cek_timing_furniture(out, pemetaan,
                (beat.get("zoom") or {}).get("durasi_detik"))
        if gagal_smooth:
            raise TolakBeat(
                f"{kode}: smoothness/timing furniture FAIL: "
                + "; ".join(gagal_smooth))
        return out

    def _geo_mask(self, kode, negara, entri):
        geo = geo_dari_entri(entri)
        galat = cek_geo(geo, repr(negara))
        if galat:
            raise TolakBeat(f"{kode}: {galat[0]}")
        return geo

    def areas(self, kode, beat, panel, asal):
        mask = beat.get("mask") or []
        wash = {w.get("negara"): w for w in
                (beat.get("deklarasi_warna") or {}).get("wash")
                or [] if isinstance(w, dict)}
        tanpa = ", ".join(str(n) for n in wash if n not in mask)
        if not mask:
            if tanpa:
                self.report["warnings"].append(
                    f"{kode}: wash {tanpa} tidak digambar: mask[] kosong")
            return []
        if tanpa:
            raise TolakBeat(
                f"{kode}: wash {tanpa} tanpa mask[]; "
                "wash yang direncanakan tidak boleh hilang diam-diam")
        refs = {mr.get("negara"): mr for mr in
                beat.get("mask_ref") or []
                if isinstance(mr, dict)}
        out = []
        for negara in mask:
            mr = refs.get(negara)
            if mr is None:
                raise TolakBeat(
                    f"{kode}: mask {negara!r} tanpa mask_ref "
                    "{ref,tahun,kata_pemicu_wash}; file mask "
                    "tidak dikarang")
            w = wash.get(negara)
            if w is None or not w.get("rgb"):
                raise TolakBeat(
                    f"{kode}: mask {negara!r} tanpa "
                    "deklarasi_warna.wash rgb")
            if not _num(w.get("hilang_setelah_detik")):
                raise TolakBeat(
                    f"{kode}: wash {negara!r} "
                    "hilang_setelah_detik kosong; timing wash "
                    "tidak dikarang adapter")
            path, _e, status = self.resolve(
                kode, f"mask_ref {negara}", mr.get("ref"),
                held_test=True)
            geo = self._geo_mask(kode, negara, _e)
            self._asal(asal, mr["ref"], path, status, "mask")
            detik, est = self.disebut_vo(
                kode, beat, mr.get("kata_pemicu_wash"))
            area = {"negara": negara, "rgb": list(w["rgb"]),
                    "mask": path, "mask_ref": mr["ref"],
                    "mask_geo": geo,
                    **({"perkiraan": True}
                       if isinstance(_e, dict) and _e.get("perkiraan")
                       else {}),
                    "tahun_mask": mr.get("tahun"),
                    "kata_pemicu_wash":
                        mr.get("kata_pemicu_wash"),
                    "disebut_vo_detik": detik,
                    "disebut_vo_estimated": est,
                    "hilang_setelah_detik":
                        w["hilang_setelah_detik"],
                    "status_kunci": MASK_STATUS_KUNCI}
            if w.get("lanjutan") is not None:
                area["lanjutan"] = self._wash_lanjutan(
                    kode, negara, w["lanjutan"])
            if w.get("kata_pemicu_hilang"):
                self.hilang_di_kata(kode, beat, area,
                                    w["kata_pemicu_hilang"])
            mpr = mr.get("mask_panel_ref")
            if mpr is not None:
                if len(mpr) == 1 and len(panel) == 2 \
                        and panel[0] == panel[1]:
                    mpr = list(mpr) * 2  # peta diam satu panel
                if len(mpr) != len(panel):
                    raise TolakBeat(
                        f"{kode}: mask_panel_ref {negara!r} "
                        "panjang != panel[]")
                per, per_geo = [], []
                for r in mpr:
                    if r is None:
                        per.append(None)
                        per_geo.append(None)
                    else:
                        mp, _e2, st2 = self.resolve(
                            kode, f"mask_panel_ref {negara}",
                            r, held_test=True)
                        self._asal(asal, r, mp, st2,
                                   "mask-panel")
                        per.append(mp)
                        per_geo.append(
                            self._geo_mask(kode, negara, _e2))
                area["mask_panel"] = per
                area["mask_panel_geo"] = per_geo
            out.append(area)
        z = beat.get("zoom") or {}
        if z.get("jenis") == "kontinu":
            settle = 1 / FPS_KANONIK if z.get("gerak") == "tahan" else \
                float(z.get("mulai_detik") or 0) \
                + float(z.get("durasi_detik") or 0)
            self.report["warnings"] += [
                f"{kode}: {m}" for m in majukan_wash(
                    out, float(beat["durasi_detik"]), settle)]
        return out

    def _wash_lanjutan(self, kode, negara, lanjut):
        """Wash yang diteruskan dari beat sebelumnya (tidak menyapu
        ulang): beat sebelumnya wajib menampilkan negara yang sama."""
        beats = self.plan.get("beats") or []
        n = next((i for i, b in enumerate(beats)
                  if b.get("kode") == kode), 0)
        if n == 0 or negara not in (beats[n - 1].get("mask") or []):
            raise TolakBeat(
                f"{kode}: wash {negara!r} lanjutan, tapi beat "
                "sebelumnya tidak menampilkan wash itu")
        sisa = lanjut.get("sisa") if isinstance(lanjut, dict) else None
        turun = lanjut.get("turun_detik", 1.0) \
            if isinstance(lanjut, dict) else None
        if not _num(sisa) or not 0.3 <= sisa <= 1 \
                or not _num(turun) or turun <= 0:
            raise TolakBeat(
                f"{kode}: wash {negara!r} lanjutan wajib {{sisa 0,3-1, "
                "turun_detik > 0}")
        return {"sisa": sisa, "turun_detik": turun}

    def _jalan_sorot(self, kode, beat, s):
        """{dari, ke, kata_pemicu} -> jalur menyala antarkota lewat
        ruas data fakta; kota tujuan wajib disebut VO beat ini."""
        db = beat.get("data_blok") or {}
        titik = fakta_peta.rute(db.get("wilayah"), s.get("dari"),
                                s.get("ke"))
        if not titik:
            raise TolakBeat(f"{kode}: jalan.sorot {s.get('dari')!r} ke "
                            f"{s.get('ke')!r}: tidak ada ruas yang "
                            "menghubungkannya di data fakta peta")
        if s["ke"] not in fakta_peta.kota_disebut(beat.get("vo")):
            raise TolakBeat(f"{kode}: jalan.sorot ke {s['ke']} yang tidak "
                            "disebut narasi beat ini")
        detik, _est = self.disebut_vo(kode, beat, s.get("kata_pemicu"))
        z = beat.get("zoom") or {}
        settle = float(z.get("mulai_detik") or 0) + float(
            z.get("durasi_detik") or 0)
        return {"dari": s["dari"], "ke": s["ke"], "titik": titik,
                "kata_pemicu": s.get("kata_pemicu"),
                "mulai_detik": max(detik, settle),
                "durasi_detik": float(s.get("durasi_detik", 1.5))}

    def _sungai_sorot(self, kode, beat, labels):
        """Sungai yang disebut VO menyala sejak namanya diucapkan.
        VO yang menunjuk sungai tanpa nama ("It was water"):
        `sungai_sorot: [{"sungai": "Tigris", "kata_pemicu": "water"}]`."""
        if not (beat.get("data_blok") or {}).get("label_alam"):
            return []
        out = []
        ada = {fakta_peta.nama_sungai(l["teks"]) for l in labels
               if l["kelas"] == "sungai"}
        for s in beat.get("sungai_sorot") or []:
            if s.get("sungai") not in ada:
                raise TolakBeat(f"{kode}: sungai_sorot "
                                f"{s.get('sungai')!r} tidak berlabel di "
                                "peta beat ini")
            detik, _est = self.disebut_vo(kode, beat,
                                          s.get("kata_pemicu"))
            lama = float(s.get("durasi_detik", 1.5))
            if detik + lama + SOROT_TAHAN_MIN > beat["durasi_detik"]:
                raise TolakBeat(
                    f"{kode}: sungai_sorot mulai {detik} + {lama} detik "
                    f"tidak sempat terlihat (tahan {SOROT_TAHAN_MIN} "
                    "detik): panjangkan beat atau percepat sorotnya")
            out.append({"nama": s["sungai"], "mulai_detik": detik,
                        "kata_pemicu": s.get("kata_pemicu"),
                        "durasi_detik": lama,
                        "titik": fakta_peta.data()["sungai"]
                        [s["sungai"]]["titik"]})
        for l in labels:
            n = fakta_peta.nama_sungai(l["teks"])
            if l["kelas"] == "sungai" and fakta_peta.disebut(
                    n, beat.get("vo")) \
                    and all(x["nama"] != n for x in out):
                detik, _est = self.disebut_vo(kode, beat, n)
                out.append({"nama": n, "mulai_detik": detik,
                            "kata_pemicu": n,
                            "durasi_detik": 1.5,
                            "titik": fakta_peta.data()["sungai"][n]
                            ["titik"]})
        for p in beat.get("sungai_padam") or []:
            s = [x for x in out if x["nama"] == p.get("sungai")]
            if not s:
                raise TolakBeat(f"{kode}: sungai_padam {p.get('sungai')!r} "
                                "tidak sedang menyala di beat ini")
            detik, _est = self.disebut_vo(kode, beat, p.get("kata_pemicu"))
            for x in s:
                if detik < x["mulai_detik"] + x["durasi_detik"] \
                        + SOROT_TAHAN_MIN or detik + SUNGAI_PADAM_DETIK \
                        > beat["durasi_detik"]:
                    raise TolakBeat(
                        f"{kode}: sungai_padam mulai {detik} detik: terlalu "
                        "dekat dengan nyalanya atau akhir beat")
                x.update(padam_detik=detik, kata_padam=p.get("kata_pemicu"),
                         padam_durasi=SUNGAI_PADAM_DETIK)
        return out

    def _label_fakta(self, kode, beat, labels, panel):
        """Label beat ber-label_alam (environment-rules "Cek fakta
        peta dan label alam"): nama alam dari data (label_alam.py),
        label sungai ditaruh di garisnya, sorot hanya subjek dan kota
        yang disebut VO, kota lain tinta gelap tanpa plakat."""
        db, out = beat["data_blok"], []
        salah, belum = fakta_peta.cek_kota(
            labels, int(beat.get("tahun_layar") or 0), beat.get("vo"))
        if salah:
            raise TolakBeat(f"{kode}: " + "; ".join(salah))
        if belum and self.mode != "uji":
            raise TolakBeat(f"{kode}: " + "; ".join(belum))
        self.report["warnings"] += [f"{kode}: {b}" for b in belum]
        disebut = set(fakta_peta.kota_disebut(beat.get("vo")))
        bbox = panel[-1]["bbox"]
        for l in labels:
            l = dict(l)
            if l["kelas"] in ("geografi", "pegunungan", "laut", "danau"):
                continue
            if l["kelas"] == "sungai":
                n = fakta_peta.nama_sungai(l["teks"])
                t = fakta_peta.tempat_sungai(
                    n, bbox, l.get("lonlat"), wilayah=db.get("wilayah"),
                    kota=[k["lonlat"] for k in labels
                          if k["kelas"].startswith("kota-")]) \
                    if n in fakta_peta.data()["sungai"] else None
                if t is None:
                    self.report["warnings"].append(
                        f"{kode}: label sungai {n} tidak digambar: garis "
                        "bernama itu tidak ada di layar akhir")
                    continue
                l.update(lonlat=t[0], sudut=t[1], set="bersama",
                         tinta="alam")
                if fakta_peta.disebut(n, beat.get("vo")):
                    l["skala"] = 1.2
                l.pop("sudut_tactical", None)
            elif l["kelas"].startswith("kota-"):
                if rel_blok.blok_prolog(self.plan.get("blok")):
                    # plakat semua kota besar milik model prolog
                    out.append(l)
                    continue
                n = fakta_peta.nama_baku(l["teks"])
                l["sorot"] = l["teks"] == db.get("subjek_kota") \
                    or n in disebut
                l["tinta"] = "gelap"
                if n in disebut and l["teks"] != db.get("subjek_kota"):
                    l.update(bertahan=True, skala=1.15)
            out.append(l)
        return out

    def labels_pin_jalan(self, kode, beat, geo, panel, asal):
        labels_in = geo.get("labels")
        if labels_in is None:
            raise TolakBeat(
                f"{kode}: labels[] geometri hilang; label "
                "tidak dikarang adapter")
        labels = []
        if (beat.get("data_blok") or {}).get("label_alam"):
            labels_in = self._label_fakta(kode, beat, labels_in, panel)
        salah = cek_peran_kota(labels_in)
        if salah:
            raise TolakBeat(f"{kode}: " + "; ".join(salah))
        for lab in labels_in:
            if lab.get("kelas") not in KELAS_LABEL:
                raise TolakBeat(
                    f"{kode}: label {lab.get('teks')!r} kelas "
                    f"{lab.get('kelas')!r} invalid renderer "
                    "(wilayah -> negara)")
            if not _lonlat_sah(lab.get("lonlat")):
                raise TolakBeat(
                    f"{kode}: label {lab.get('teks')!r} "
                    "lonlat invalid")
            off = lab.get("offset_xy") or [0, 0]
            # Sonnet 1: xy kota = titik pin; renderer menaruh
            # nama kiri/kanan sejajar tengah. Offset diagonal
            # lama hanya menentukan sisi, tidak lagi posisi.
            if lab["kelas"].startswith("kota-"):
                off = [0, 0]
            off_t = lab.get("offset_xy_tactical") or off
            xy = []
            xy_t = []
            for p in panel:
                x, y = xy_dari_lonlat_panel(lab["lonlat"][0],
                                            lab["lonlat"][1], p)
                xy.append([round(x + off[0], 2),
                           round(y + off[1], 2)])
                xy_t.append([round(x + off_t[0], 2),
                             round(y + off_t[1], 2)])
            item = {"kelas": lab["kelas"], "teks": lab["teks"],
                    "lonlat": list(lab["lonlat"]),
                    "offset_xy": list(off),
                    "set": lab.get("set", "region"),
                    "gelombang": lab.get("gelombang"),
                    "sisi_label": lab.get("sisi_label") or (
                        "kiri" if (lab.get("offset_xy") or [0])[0] < 0
                        else "kanan"),
                    "xy_panel": xy, "xy_panel_tactical": xy_t}
            for f in ("sudut", "sudut_tactical", "tinggi",
                      "tinggi_tactical", "bertahan", "sorot",
                      "tinta", "skala", "tampil_sejak_span"):
                if lab.get(f) is not None:
                    item[f] = lab[f]
            # Banner-nama country label (vonis Skipper
            # 2026-12-28 17:06): raw asset banner-nama
            # di-link ke positioning label negara yang
            # sudah ada (lonlat di atas), mengganti font
            # teks polos negara; wilayah/laut tetap teks.
            bn = lab.get("banner_nama")
            if _kemampuan.negara_tanpa_plakat(lab, beat.get("zoom")):
                raise TolakBeat(
                    f"{kode}: label negara {lab['teks']!r} tanpa "
                    "banner_nama di zoom kontinu (juga dari "
                    "dataset_geometri_ref; vonis 2026-12-28 17:06)")
            if bn is not None:
                if lab["kelas"] != "negara":
                    raise TolakBeat(
                        f"{kode}: label {lab['teks']!r} kelas "
                        f"{lab['kelas']!r} banner_nama ditolak; "
                        "plakat hanya country label kelas "
                        "negara, wilayah/laut tetap teks polos")
                netral = isinstance(bn, dict) and bn.get("tanpa_lambang") is True
                if netral:
                    _err = validasi_tanpa_lambang(bn, lab["teks"])
                    if _err:
                        raise TolakBeat(f"{kode}: label negara {lab['teks']!r} {_err}")
                elif not isinstance(bn, dict) or not bn.get(
                        "party") or not bn.get("coa_id") \
                        or bn.get("checklist_coa") is not True \
                        or bn.get("sumber_coa") not in (
                            "coa", "flag") \
                        or not isinstance(bn.get("lebar_px"),
                                          (int, float)) \
                        or bn["lebar_px"] <= 0:
                    raise TolakBeat(
                        f"{kode}: label negara {lab['teks']!r} "
                        "banner_nama wajib {party, coa_id, "
                        "checklist_coa: true, sumber_coa: "
                        "coa|flag, lebar_px > 0} "
                        "(aturan banner-CoA 2026-12-28 16:44; "
                        "sumber_coa vonis 17:26)")
                _err = None if netral else validasi_coa_party(
                    bn.get("party"), bn.get("coa_id"),
                    bn.get("sumber_coa"))
                if _err:
                    raise TolakBeat(
                        f"{kode}: label negara {lab['teks']!r} "
                        f"banner_nama {_err} (B4/C1 review "
                        "Sonnet raw1-5, vonis 2026-12-28 18:42)")
                for f in ("aset_ref", "coa_ref"):
                    if bn.get(f):
                        path, status = self.resolve_banner(
                            kode, bn["party"],
                            "banner-nama " + f, bn[f])
                        self._asal(asal, bn[f], path, status,
                                   "banner-nama-" + f)
                item["banner_nama"] = dict(bn)
            labels.append(item)
        min_frame = min(p["frame_km"] for p in panel)
        if min_frame < FRAME_KM_KAYA \
                and len(labels) < LABEL_KAYA_MIN \
                and (beat.get("zoom") or {}).get("jenis") not in (
                    "war", "micro") \
                and not (beat.get("data_blok") or {}).get("label_alam"):
            raise TolakBeat(
                f"{kode}: label {len(labels)} < "
                f"{LABEL_KAYA_MIN} pada frame_km "
                f"{min_frame} (<{FRAME_KM_KAYA}): kepadatan "
                "kaya-30s FAIL sebelum render")
        pin = []
        for p in geo.get("pin") or []:
            if not _lonlat_sah(p.get("lonlat")):
                raise TolakBeat(f"{kode}: pin lonlat invalid "
                                "(xy mentah bukan xy_panel)")
            path, _e, status = self.resolve(
                kode, "pin aset_ref", p.get("aset_ref"))
            self._asal(asal, p["aset_ref"], path, status, "pin")
            xy = [xy_dari_lonlat_panel(p["lonlat"][0],
                                       p["lonlat"][1], pn)
                  for pn in panel]
            item = {"aset": path, "aset_ref": p["aset_ref"],
                    "teks": p.get("teks") or p.get("nama"),
                    "lonlat": list(p["lonlat"]),
                    "tinggi": p.get("tinggi"),
                    "kelas": p.get("kelas", "kota-penting"),
                    "set": p.get("set", "region"),
                    "gelombang": p.get("gelombang"),
                    "xy_panel": xy, "xy_panel_tactical": xy}
            if p.get("tinggi_tactical") is not None:
                item["tinggi_tactical"] = p["tinggi_tactical"]
            for f in ("bertahan", "tampil_sejak_span"):
                if p.get(f) is not None:
                    item[f] = p[f]
            pin.append(item)
        jalan = None
        if geo.get("jalan"):
            j = geo["jalan"]
            if not _bbox_sah(j.get("bbox")):
                raise TolakBeat(
                    f"{kode}: jalan tanpa bbox georeferensi; "
                    "aset jalan wajib bbox supaya di-warp, "
                    "bukan ditempel statis")
            path, _e, status = self.resolve(
                kode, "jalan aset_ref", j.get("aset_ref"))
            beda = cek_bbox_plan(j["bbox"], _e, "jalan", wajib=True)
            if beda:
                raise TolakBeat(f"{kode}: {beda[0]}")
            self._asal(asal, j["aset_ref"], path, status,
                       "jalan")
            jalan = {"aset": path, "aset_ref": j["aset_ref"],
                     "bbox": list(j["bbox"]),
                     "set": j.get("set", "region")}
            if j.get("sorot"):
                jalan["sorot"] = [self._jalan_sorot(kode, beat, s)
                                  for s in j["sorot"]]
            lama = j.get("sebelumnya")
            if lama:
                # Jalan region yang padam saat jalan tactical
                # + nama lokal masuk (simpul tanpa nama).
                if not _bbox_sah(lama.get("bbox")):
                    raise TolakBeat(
                        f"{kode}: jalan.sebelumnya tanpa bbox "
                        "georeferensi")
                p_l, _e, st_l = self.resolve(
                    kode, "jalan.sebelumnya aset_ref",
                    lama.get("aset_ref"))
                self._asal(asal, lama["aset_ref"], p_l, st_l,
                           "jalan")
                jalan["sebelumnya"] = {
                    "aset": p_l, "aset_ref": lama["aset_ref"],
                    "bbox": list(lama["bbox"])}
        furn = beat.get("furniture") or []
        if "road" in furn and jalan is None:
            raise TolakBeat(f"{kode}: furniture road tampil "
                            "tapi jalan geometri kosong")
        if "city-pin" in furn and not pin:
            raise TolakBeat(f"{kode}: furniture city-pin "
                            "tampil tapi pin[] kosong")
        return labels, pin, jalan

    def kepung(self, kode, beat, panel, asal):
        """Simbol kepung shot-plan -> beat still kepung[].

        Validasi kepung_pakai sama gate 04/renderer (vonis
        Skipper 2026-12-28 19:26): war/micro saja, kata_
        pemicu semantik aksinya di VO, lonlat sah, tinggi>0,
        aset_ref file terkunci persis jenisnya; ford
        ditolak belum ada asetnya. Aset di-resolve lewat
        manifest seperti pin (resolve), path hasil resolve
        wajib tetap file terkunci jenis itu. xy dari lonlat
        panel pertama (beat still satu panel)."""
        simbol = beat.get("simbol") or []
        if not isinstance(simbol, list):
            raise TolakBeat(f"{kode}: simbol bukan list; "
                            "simbol kepung tidak bisa dicek")
        zoom_jenis = (beat.get("zoom") or {}).get("jenis") \
            if isinstance(beat.get("zoom"), dict) else None
        out = []
        for s in simbol:
            if not isinstance(s, dict) \
                    or s.get("jenis") not in JENIS_KEPUNG:
                continue
            jenis = s["jenis"]
            konteks = konteks_kepung(beat)
            galat = validasi_kepung(s, beat.get("vo"), zoom_jenis,
                                    konteks=konteks)
            if (s.get("muncul") or s.get("lempar")) \
                    and not gerak_pakai.punya(beat):
                galat.append("muncul/lempar hanya di beat bergerak "
                             "(langkah atau gerak_peta)")
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
            path, _e, status = self.resolve(
                kode, f"kepung {jenis} aset_ref",
                s.get("aset_ref"))
            if not aset_persis_jenis(jenis, path):
                raise TolakBeat(
                    f"{kode}: kepung {jenis} aset_ref "
                    f"{s.get('aset_ref')!r} ter-resolve ke "
                    f"{path!r}, bukan file terkunci persis "
                    "jenisnya di manifest 03")
            self._asal(asal, s["aset_ref"], path, status,
                       "kepung")
            out.append({
                "jenis": jenis, "aset": path,
                "aset_ref": s["aset_ref"],
                "xy": xy_dari_lonlat_panel(
                    s["lonlat"][0], s["lonlat"][1], panel[0]),
                "lonlat": list(s["lonlat"]),
                "tinggi": s["tinggi"],
                "kata_pemicu": s["kata_pemicu"],
                "vo": beat.get("vo") or "",
                "zoom_jenis": zoom_jenis,
                **({"sumber": s["sumber"], "konteks": konteks}
                   if s.get("sumber") else {}),
                **mesin_pakai.item(s, lambda q: xy_dari_lonlat_panel(
                    q[0], q[1], panel[0]))})
        return out

    def ikon(self, kode, beat, asal):
        """Simbol kapal/shield/panah-gerak shot-plan -> entri
        ikon[] (vonis 2026-12-28 20:27). Validasi modul *_pakai
        yang sama dengan gate 04 dan renderer."""
        simbol = [s for s in beat.get("simbol") or []
                  if isinstance(s, dict)
                  and s.get("jenis") in ikon_gambar.JENIS_IKON]
        if not simbol:
            return []
        zoom_jenis = (beat.get("zoom") or {}).get("jenis")
        pasukan = [p for p in beat.get("pasukan") or []
                   if isinstance(p, dict)]
        kontak = beat.get("kontak") is True or any(
            p.get("kontak") is True for p in pasukan)
        out = []
        for s in simbol:
            path, _e, status = self.resolve(
                kode, f"{s['jenis']} aset_ref", s.get("aset_ref"),
                held_test=True)
            self._asal(asal, s["aset_ref"], path, status, s["jenis"])
            out.append(dict(
                s, aset=path, vo=beat.get("vo") or "",
                kontak=kontak,
                pasukan=[{"pihak": p.get("pihak"),
                          "wujud": p.get("wujud")} for p in pasukan]))
        galat = ikon_gambar.validasi_ikon(
            out, beat.get("vo"), zoom_jenis)
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))
        return out

    def beat_rel_blok(self, beat):
        """Pembuka blok Rel Timeline (bukan prolog)."""
        kode = beat.get("kode", "?")
        blok = self.plan.get("blok")
        galat = rel_blok.validasi_rel_blok(beat, self.plan)
        if rel_blok.blok_prolog(blok):
            galat.append("blok prolog memakai urutan_prolog "
                         "terkunci, bukan urutan_blok")
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))
        rel = beat["rel_blok"]
        asal, path = [], {}
        for k in (r[:-4] for r in rel_blok.ref_wajib(beat)):
            p, _e, status = self.resolve(
                kode, f"rel_blok {k}_ref", rel[k + "_ref"],
                held_test=True)
            path[k] = p
            self._asal(asal, rel[k + "_ref"], p, status,
                       f"rel-blok-{k}")
        path["label_ai"] = self._label_ai(kode, rel["tile_ref"])
        ep = rel_blok.episode_data.cari(self.plan)[0]
        galat = rel_blok.validasi_path(
            rel_blok.nomor_blok(blok, ep), path["timeline"],
            path["tile"], self.plan)
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))
        kepala = self._kepala(kode)
        tetangga = self._kartu_tetangga(
            kode, rel_blok.nomor_blok(blok, ep), ep, asal, rel)
        kepala["episode_id"] = ep["episode_id"]
        if self.plan.get("tahun_episode") is not None:
            kepala["tahun_episode"] = self.plan["tahun_episode"]
        kepala.update({
            "blok": blok, "urutan_blok": list(beat["urutan_blok"]),
            "rel_blok": dict(rel, tetangga=tetangga,
                             tetangga_ai=self.tetangga_ai, **path),
            "durasi_detik": float(beat["durasi_detik"]),
            "asal_aset": asal})
        # Kotak tahun: tidak ada selama timeline (di sana judul episode
        # berada di tempat kotak itu), lalu tahun blok sejak kartu mulai
        # membuka. Tahun = tahun_layar kartu ini; tanpa itu, tahun_layar
        # pertama di plan blok ini.
        tahun = beat.get("tahun_layar")
        if tahun is None:
            tahun = next((b["tahun_layar"]
                          for b in self.plan.get("beats") or []
                          if b.get("tahun_layar") is not None), None)
        kepala["chip"] = [] if tahun is None else [{
            "detik": rel_blok.detik_chip(rel["fase"]),
            "teks": str(tahun), "tahun_berubah": False}]
        return kepala

    def _kartu_tetangga(self, kode, n, ep, asal, rel):
        """{blok: path} still card lain di collage, dari manifest 03.
        Kartu tanpa still tepat satu hanya bisa digambar dari piksel
        collage yang diperbesar: buram, jadi final menolaknya."""
        ada, kurang, belum_kunci = {}, [], 0
        self.tetangga_ai = []  # kartu buatan AI: renderer mencap pelat
        nama = {str(ref): os.path.basename(str(ref))
                for ref in self.assets}
        for m in rel_blok.kartu_lain(n, ep):
            if m == "P" and "world_ref" in rel:
                continue  # kartu prolog = peta dunia beat ini
            # Pembuka tanpa peta dunia tetap menampilkan kartu prolog.
            mengandung, akhir = (rel_blok.PETA_PROLOG, "-uji.png") \
                if m == "P" else (ep["still_card_mengandung"],
                                  "-blok%02d.png" % m)
            cocok = [ref for ref, f in nama.items()
                     if mengandung in f
                     and f.endswith(akhir) and classify_status(
                         self.assets[ref][0].get("status"))
                     not in ("superseded", "unclassified")]
            if len(cocok) != 1:
                kurang.append(m)
                continue
            entry, folder = self.assets[cocok[0]]
            path = entry_path(entry)
            if "name" in entry and "id" not in entry:
                path = os.path.abspath(folder / path)
            status = classify_status(entry.get("status"))
            belum_kunci += status != "locked"
            ada[str(m)] = path
            if still_pakai.gambar_ai(entry):
                self.tetangga_ai.append(str(m))
            self._asal(asal, cocok[0], path, status,
                       "rel-blok-tetangga")
        for jumlah, teks in (
                (len(kurang), "kartu tetangga %s tanpa tepat satu "
                 "still-card di manifest 03: digambar buram dari "
                 "collage" % kurang),
                (belum_kunci, "%d still-card tetangga belum dikunci"
                 % belum_kunci)):
            if not jumlah:
                continue
            self.report["held"].append(
                f"{kode}: {teks}; HELD, bukan FINAL")
            if self.mode != "uji":
                raise TolakBeat(f"{kode}: {teks} — HELD, bukan FINAL")
        return ada

    def beat_still(self, beat):
        """Beat still fullscreen -> beat still renderer."""
        kode = beat.get("kode", "?")
        ref = beat.get("aset_ref")
        if isinstance(ref, list) and len(ref) == 1:
            ref = ref[0]
        path, _e, status = self.resolve(
            kode, "still aset_ref", ref, held_test=True)
        dur = beat.get("durasi_detik")
        if not _num(dur) or dur <= 0:
            raise TolakBeat(f"{kode}: durasi_detik still invalid")
        asal = []
        self._asal(asal, ref, path, status, "still")
        kepala = self._kepala(kode)
        kepala.update({"still": {"aset": path, "aset_ref": ref,
                                 "label_ai": self._label_ai(kode, ref),
                                 "durasi_detik": float(dur)},
                       "asal_aset": asal})
        bidik = (beat.get("still") or {}).get("bidik")
        if bidik is not None:   # titik tujuan kamera, bawaan tengah
            if not (isinstance(bidik, (list, tuple)) and len(bidik) == 2
                    and all(_num(v) and 0 <= v <= 1 for v in bidik)):
                raise TolakBeat(f"{kode}: still.bidik {bidik!r} wajib "
                                "[x, y] 0..1")
            kepala["still"]["bidik"] = list(bidik)
            persen = beat["still"].get("persen")
            if persen is not None:   # [UJI] kamera mendekat ke sasaran
                if not (_num(persen) and 0 < persen <= 15):
                    raise TolakBeat(f"{kode}: still.persen {persen!r} "
                                    "wajib lebih dari 0, paling besar 15")
                kepala["still"]["persen"] = persen
        if beat.get("tahun_layar") is not None:
            self.tahun_prev = beat["tahun_layar"]
        return kepala

    def beat_data(self, beat):
        """Beat data (kartu tokoh, scroll, lembar jadi) -> beat
        renderer. Bentuk dan daftar varian: data_pakai.py (03)."""
        kode = beat.get("kode", "?")
        jenis = data_pakai.jenis_data(beat)
        varian = (beat.get("kartu") or {}).get("varian")
        if jenis is None:
            raise TolakBeat(f"{kode}: kartu.varian {varian!r} belum "
                            "punya render (data_pakai.VARIAN)")
        dur = beat.get("durasi_detik")
        if not _num(dur) or dur <= 0:
            raise TolakBeat(f"{kode}: durasi_detik data invalid")
        asal, data = [], {"jenis": jenis, "varian": varian,
                          "durasi_detik": float(dur)}

        def ambil(label, ref):
            if isinstance(ref, list) and len(ref) == 1:
                ref = ref[0]
            path, entri, status = self.resolve(kode, label, ref,
                                               held_test=True)
            self._asal(asal, ref, path, status, "data-sheets")
            lab = self._label_ai(kode, ref)
            if lab:
                data["label_ai"] = lab
            if entri.get("akan_diganti"):
                self.report["held"].append(
                    f"{kode}: {ref} {entri['akan_diganti']}; HELD, "
                    "bukan FINAL")
                if self.mode != "uji":
                    raise TolakBeat(f"{kode}: {ref} "
                                    f"{entri['akan_diganti']}")
            return path

        if jenis == "tokoh":
            galat = data_pakai.kurang_data(beat)
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
            data["aset"] = ambil("kartu_ref tokoh "
                                 f"{beat.get('tokoh_id')!r}",
                                 beat.get("kartu_ref"))
            tr = beat["kartu"].get("transisi")
            if tr:
                data["transisi"] = tr
            if (tr or {}).get("bentuk") == "mendatar":
                # kartu jadi: letak nama dan deskripsinya dari MANIFEST
                isi = self.assets[beat["kartu_ref"]][0].get("kotak_kartu")
                if not isi:
                    raise TolakBeat(f"{kode}: kotak_kartu {beat['kartu_ref']}"
                                    " belum dicatat di MANIFEST 03")
                from PIL import Image
                try:
                    with Image.open(data["aset"]) as im:
                        lebar = im.width
                except OSError as e:
                    raise TolakBeat(f"{kode}: {e}")
                galat = kartu_tokoh.cek_mendatar(
                    tr, float(dur), isi, beat.get("subtitle_kartu"), lebar)
                if galat:
                    raise TolakBeat(f"{kode}: " + "; ".join(galat))
                data["kotak_kartu"] = isi
            else:
                data["latar"] = ambil("latar kartu", data_pakai.LATAR)
            try:
                from PIL import Image
                with Image.open(data["aset"]) as im:
                    ukuran = im.size
            except OSError:
                ukuran = None       # berkas belum ada: renderer menolak
            galat = data_pakai.cek_nama_subtitle(
                ukuran, float(dur), beat.get("subtitle_kartu")) \
                if ukuran and not (beat.get("kartu") or {}).get(
                    "transisi") else []
            if galat:
                self.report["held"].append(
                    f"{kode}: {galat[0]}; HELD, bukan FINAL")
                if self.mode != "uji":
                    raise TolakBeat(f"{kode}: {galat[0]}")
        elif jenis == "quote":
            galat = data_pakai.kurang_data(beat)
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
            q = beat["kutipan"]
            # catatan untuk gate 07: hanya yang dinyatakan di plan
            if "verified" in q:
                data["quote_verified"] = q["verified"] is True
            data.update({k: q[k] is True for k in
                         ("act_boundary", "heaviest") if k in q})
            data.update(teks=q["teks"], sumber=q["sumber"],
                        hening_detik=float(q.get("hening_detik", 0)),
                        latar=ambil("latar quote", data_pakai.LATAR))
        elif jenis == "scroll":
            kartu = beat["kartu"]
            try:
                base, border = data_pakai.ref_scroll(kartu.get("border"))
            except ValueError as e:
                raise TolakBeat(f"{kode}: {e}")
            data["teks"] = " ".join(
                x for x in beat.get("teks_layar") or []
                if isinstance(x, str)).strip()
            if not data["teks"]:
                raise TolakBeat(f"{kode}: teks_layar scroll kosong")
            galat = data_pakai.kurang_deskripsi(beat)
            if galat:
                self.report["held"].append(
                    f"{kode}: {'; '.join(galat)}; HELD, bukan FINAL")
                if self.mode != "uji":
                    raise TolakBeat(f"{kode}: " + "; ".join(galat))
            data["deskripsi"] = ((kartu.get("deskripsi") or {}).get(
                "teks") or "").strip()
            data["lapis"] = {
                "base": ambil("base scroll", base),
                "border": ambil("border scroll", border),
                "still": ambil("kartu.still_ref scroll",
                               kartu.get("still_ref"))}
        else:
            data["aset"] = ambil("lembar data aset_ref",
                                 beat.get("aset_ref"))
        kepala = self._kepala(kode)
        kepala.update({"data": data, "asal_aset": asal})
        if beat.get("tahun_layar") is not None:
            self.tahun_prev = beat["tahun_layar"]
        return kepala

    def kartu_peta(self, kode, beat, asal):
        """Kartu tokoh di peta (kartu_tokoh.py, 03) -> field sekuens."""
        kp = beat.get("kartu_peta")
        if kp is None:
            return {}
        if not isinstance(kp, dict) or not kp.get("kartu_ref"):
            raise TolakBeat(f"{kode}: kartu_peta.kartu_ref kosong")
        path, _entri, status = self.resolve(
            kode, "kartu_peta.kartu_ref", kp["kartu_ref"], held_test=True)
        self._asal(asal, kp["kartu_ref"], path, status, "data-sheets")
        if not (_entri or {}).get("tanpa_halo"):
            raise TolakBeat(f"{kode}: kartu_peta.kartu_ref belum ditandai tanpa_halo di MANIFEST 03; "
                            "kartu berhalo dilarang [LOCKED user 2026-12-31]")
        self._label_ai(kode, kp["kartu_ref"])
        try:
            kartu_tokoh.hitung_peta(
                kp, float(beat["durasi_detik"]),
                float(beat["zoom"]["mulai_detik"])
                + float(beat["zoom"]["durasi_detik"]))
        except ValueError as e:
            raise TolakBeat(f"{kode}: {e}")
        # kartu tegak utuh: letak pelat nama dan tulisan AI dari MANIFEST
        isi = {} if kp.get("potong") else {
            k: self.assets[kp["kartu_ref"]][0].get(k)
            for k in ("kotak_kartu", "label_ai")}
        return {"kartu_peta": dict(kp, aset=path, **isi)}

    def _cek_kontak(self, kode, beat):
        """Aturan beat tanda contact (contact_pakai, sama dengan
        gate 04/renderer): ditolak jelas, tidak hilang diam-diam.
        -> (ada_kontak, entri simbol contact)."""
        simbol = beat.get("simbol")
        simbol = simbol if isinstance(simbol, list) else []
        tanda = [s for s in simbol if isinstance(s, dict)
                 and s.get("jenis") == "contact"]
        furn = {f if isinstance(f, str) else f.get("jenis")
                for f in beat.get("furniture") or []
                if isinstance(f, (str, dict))}
        ada_kontak = beat.get("kontak") is True or any(
            isinstance(p, dict) and p.get("kontak") is True
            for p in beat.get("pasukan") or [])
        zoom_jenis = (beat.get("zoom") or {}).get("jenis") \
            if beat.get("peran") == "peta" else None
        galat = validasi_pasangan(
            ada_kontak,
            bool(tanda) or "contact" in furn or "contact" in simbol,
            zoom_jenis)
        if ada_kontak and not galat and not tanda:
            galat = ["contact furniture tanpa simbol contact "
                     "berposisi; posisi tanda tidak dikarang"]
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))
        return ada_kontak, tanda

    def kontak_tanda(self, kode, beat, panel, asal):
        """Simbol contact shot-plan -> beat still kontak_tanda[].
        xy = PUSAT tanda dari lonlat panel pertama."""
        _ada, tanda = self._cek_kontak(kode, beat)
        zoom_jenis = (beat.get("zoom") or {}).get("jenis")
        out = []
        for s in tanda:
            galat = validasi_tanda(
                s, beat.get("vo"), zoom_jenis,
                pihak_pasukan=[p.get("pihak")
                               for p in beat.get("pasukan") or []
                               if isinstance(p, dict)])
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
            path, _e, status = self.resolve(
                kode, "contact aset_ref", s.get("aset_ref"))
            berkas = next(
                (b / path for b in (SKILL.parent, SKILL,
                                    SKILL / "03-raw-asset")
                 if (b / path).is_file()), None)
            salah = ("file tidak ditemukan" if berkas is None else
                     verify_asset_file(str(berkas), entri_manifest()))
            if salah:
                raise TolakBeat(
                    f"{kode}: contact aset_ref {s.get('aset_ref')!r} "
                    f"beda dari MANIFEST panah-contact: {salah}")
            self._asal(asal, s["aset_ref"], path, status,
                       "panah-contact")
            out.append({
                "aset": path, "aset_ref": s["aset_ref"],
                "xy": xy_dari_lonlat_panel(
                    s["lonlat"][0], s["lonlat"][1], panel[0]),
                "lonlat": list(s["lonlat"]),
                "tinggi": s.get("tinggi", UKURAN_DEFAULT),
                "mulai_detik": self.disebut_vo(
                    kode, beat, s["kata_pemicu"])[0]
                if _num(beat.get("durasi_detik")) else 0.0,
                "pihak": list(s["pihak"]),
                "kata_pemicu": s["kata_pemicu"],
                "vo": beat.get("vo") or "",
                "schematic": bool(s.get("schematic")
                                  or s.get("skematik")),
                "zoom_jenis": zoom_jenis})
        return out

    def _tahan(self, kode, pesan):
        """Boleh diuji, belum boleh final."""
        self.report["held"].append(f"{kode}: {pesan}; HELD, bukan FINAL")
        if self.mode != "uji":
            raise TolakBeat(f"{kode}: {pesan}")

    def siapkan_gerak(self, kode, beat):
        """Beat berkolom gerak baru: waktu berkata jadi detik."""
        jadi, galat = gerak_pakai.siapkan(
            beat, lambda k: self.disebut_vo(kode, beat, k)[0])
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))
        for g in gerak_pakai.tertahan(beat):
            self._tahan(kode, g)
        return jadi

    def gerak_peta(self, kode, beat, panel, troop, kontak_tanda):
        """gerak_peta plan -> {bentrok, kota_jatuh} berpiksel."""
        gp = beat.get("gerak_peta") or {}
        out = {"bertahap": True} if gp.get("bertahap") else {}
        if gp.get("bentrok"):
            k = gp["bentrok"]
            galat = gerak_pakai.pasang_bentrok(
                troop, k, kontak_tanda[0]["xy"])
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
            kontak_tanda[0]["muncul_detik"] = k["mulai_detik"]
            out["bentrok"] = {n: k[n] for n in (
                "menang", "kalah", "unit", "mulai_detik",
                "selesai_detik")}
        if gp.get("kota_jatuh"):
            k = gp["kota_jatuh"]
            tembok, gerbang = self._denah(kode, panel[0])
            out["kota_jatuh"] = {
                **{n: k[n] for n in (
                    "pihak", "warna_rgb", "gerbang", "mulai_detik",
                    "selesai_detik", "sumber")},
                "tembok_xy": tembok,
                "gerbang_xy": [self._gerbang(kode, gerbang, g)
                               for g in k["gerbang"]]}
            galat = gerak_pakai.pasang_kota(troop, out["kota_jatuh"])
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
        self._pasang_hadap(kode, beat, panel[0], troop)
        d = self._entri_denah(panel[0])
        if d and any(isinstance(s, dict) and s.get("jenis")
                     == "mesin-kepung" for s in beat.get("simbol") or []):
            out["tembok_xy"] = self._denah(kode, panel[0])[0]
        if d.get("sungai_px"):
            px, k = self._px_denah(d, panel[0])
            out["sungai"] = {"garis_xy": [[px(q) for q in g]
                                          for g in d["sungai_px"]],
                             "lebar_px": round(d["sungai_lebar_px"] * k, 1)}
        elif (beat.get("zoom") or {}).get("jenis") == "micro":
            self.report["not_measured"].append(
                f"{kode}: base micro tanpa denah.sungai_px; pasukan di "
                "sungai tidak diperiksa")
        return out

    def _entri_denah(self, panel):
        return self.assets[panel["base_ref"]][0].get("denah") or {}

    @staticmethod
    def _px_denah(d, panel):
        """-> (piksel gambar ke piksel layar, perbesarannya)."""
        x0, y0, x1, y1 = panel.get("bingkai_px") or (
            0, 0, *d["ukuran_px"])
        kx, ky = UKURAN_FRAME[0] / (x1 - x0), UKURAN_FRAME[1] / (y1 - y0)
        return (lambda p: [round((p[0] - x0) * kx, 2),
                           round((p[1] - y0) * ky, 2)]), kx

    def _pasang_hadap(self, kode, beat, panel, troop):
        """Barisan menghadap kota, lawan, atau arah jalannya."""
        def ke_px(q):
            return xy_dari_lonlat_panel(q[0], q[1], panel)
        tembok = None
        if self._entri_denah(panel):
            tembok = self._denah(kode, panel)[0]
            kota = [sum(v) / len(v) for v in zip(*tembok)]
        else:
            q = (beat.get("kepung") or {}).get("lonlat") \
                or panel.get("anchor_lonlat")
            kota = ke_px(q) if q else None
        galat = gerak_pakai.pasang_hadap(beat, troop, ke_px, kota, tembok)
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))

    def _denah(self, kode, panel):
        """Tembok dan gerbang kota di gambar denah (MANIFEST `denah`,
        piksel gambar) -> piksel layar sesudah dibingkai."""
        d = self._entri_denah(panel)
        if not d:
            raise TolakBeat(
                f"{kode}: {panel['base_ref']!r} belum punya `denah` "
                "(tembok_px, gerbang_px) di MANIFEST; letak gerbang tidak "
                "dikarang")
        px, _ = self._px_denah(d, panel)
        return [px(p) for p in d["tembok_px"]], {
            n: px(p) for n, p in d["gerbang_px"].items()}

    @staticmethod
    def _gerbang(kode, gerbang, nama):
        if nama not in gerbang:
            raise TolakBeat(f"{kode}: gerbang {nama!r} tidak ada di denah; "
                            f"ada {sorted(gerbang)}")
        return gerbang[nama]

    def _cek_layar_gerak(self, kode, hasil):
        """Pemeriksa yang butuh gambar base; tanpa gambar = tidak
        diukur di sini, renderer tetap memeriksanya."""
        try:
            from render_frame_peta import cek_gerak
            galat = cek_gerak(hasil)
        except (ImportError, OSError) as e:
            self.report["not_measured"].append(
                f"{kode}: letak gerak di layar tidak diukur: {e}")
            return
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))

    def troop(self, kode, beat, panel, asal):
        """Blok pasukan war/micro -> item troop_pakai.gambar_blok."""
        wash_rgb = {w.get("negara"): w.get("rgb") for w in
                    (beat.get("deklarasi_warna") or {}).get(
                        "wash") or [] if isinstance(w, dict)}
        out = []
        for p in beat.get("pasukan") or []:
            if p.get("wujud") != "blok":
                continue
            galat = troop_pakai.kurang_blok(p, wash_rgb)
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
            ll = p["posisi"]["lonlat"]
            out.append({
                "pihak": p.get("pihak"), "varian": p["varian"],
                "warna_rgb": list(troop_pakai.warna_blok(p, wash_rgb)),
                "lonlat": list(ll),
                **troop_pakai.tampilan(p, rel_blok.blok_prolog(
                    self.plan.get("blok"))),
                "label_asal": p.get("label_asal"),
                "xy": list(xy_dari_lonlat_panel(ll[0], ll[1], panel[0]))})
            galat = troop_pakai.cek_masuk(p, beat.get("durasi_detik"))
            if galat:
                raise TolakBeat(f"{kode}: " + "; ".join(galat))
            if gerak_pakai.punya(beat):
                out[-1].update(
                    unit_id=p.get("unit_id") or p.get("pihak"),
                    menyeberang=p.get("menyeberang"))
            if p.get("langkah"):
                def ke_px(q):
                    return xy_dari_lonlat_panel(q[0], q[1], panel[0])
                gerbang = self._denah(kode, panel[0])[1] if any(
                    isinstance(q, str) for L in p["langkah"]
                    for q in L.get("lewat") or []) else {}
                gerak_pakai.item(p, out[-1], ke_px, lambda n:
                                 self._gerbang(kode, gerbang, n))
            if p.get("masuk"):
                d = p["posisi"]["dari_lonlat"]
                out[-1].update(
                    dari_xy=list(xy_dari_lonlat_panel(
                        d[0], d[1], panel[0])),
                    masuk=dict(p["masuk"]))
            # bentuk terkunci yang diikuti blok ini
            ref = ("20261226-umum-icons-tokens-troop-%s-alpha.png"
                   % p["varian"])
            path = str(SKILL / "03-raw-asset" / "troop" / "result" / ref)
            self._asal(asal, ref, path, "locked", "troop")
        if not gerak_pakai.punya(beat):  # yang berputar: sesudah hadap
            self._cek_subtitle_blok(kode, beat, out)
        return out

    def _cek_subtitle_blok(self, kode, beat, out):
        z = beat.get("zoom") or {}
        galat = troop_pakai.cek_subtitle(
            out, beat.get("subtitle_kartu"), z.get("jenis"),
            z.get("skala_akhir", 1.04), beat.get("durasi_detik")) \
            if out else []
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))

    def legend(self, kode, beat, troop):
        """Legend sementara war/micro -> {entri, mulai, lama}."""
        leg = legend_pakai.entri_legend(beat)
        if leg is None:
            return None
        galat = legend_pakai.kurang_legend(beat)
        if galat:
            raise TolakBeat(f"{kode}: " + "; ".join(galat))
        warna = {t["pihak"]: t["warna_rgb"] for t in troop}
        return {"entri": [{"teks": e["teks"].strip(),
                           "warna_rgb": warna[e["pihak"]]}
                          for e in leg["entri"]],
                "mulai_detik": leg.get("mulai_detik", legend_pakai.MULAI),
                "durasi_detik": leg.get("durasi_detik",
                                        legend_pakai.LAMA)}

    def pasukan(self, kode, beat, panel, asal, sekuens):
        """Banner kain pasukan -> beat renderer.

        Sekuens kontinu: banner dua layer UJI + jejak
        dotted (grammar menggambar per frame, B1). Still:
        rename layer*_ref -> layer* + xy panel pertama.
        Checklist CoA + sumber_coa wajib dua-duanya
        (16:44/17:26); tinggi wajib dinyatakan. Banner
        kain dicocokkan PARTIES (Mamluk berlabel coa
        FAIL) + anti-tabrakan warna kain dijalankan di
        adapter atas file layer ter-resolve (England
        bertabrakan FAIL; file tak terukur dinyatakan
        NOT MEASURED, renderer tetap fail-closed),
        bukan hanya build_layers (review ulang Sonnet
        2026-12-28 B2/R5).
        """
        out_banner = []
        wash_rgb = {w.get("negara"): w.get("rgb") for w in
                    (beat.get("deklarasi_warna") or {}).get(
                        "wash") or [] if isinstance(w, dict)}
        for p in beat.get("pasukan") or []:
            if p.get("wujud") == "kapal":
                # Kapal = simbol kapal (single ship), bukan
                # banner kain; tanpa posisi simbol ditolak.
                if not any(isinstance(s, dict)
                           and s.get("jenis") == "kapal"
                           and s.get("pihak") == p.get("pihak")
                           for s in beat.get("simbol") or []):
                    raise TolakBeat(
                        f"{kode}: pasukan {p.get('pihak')!r} wujud "
                        "kapal tanpa simbol kapal pihak itu; posisi "
                        "kapal tidak dikarang")
                continue
            if p.get("wujud") == "blok":
                galat = validasi_blok(p, beat.get("vo"))
                galat += troop_pakai.cek_kepung(beat)
                if p.get("gerak") is not True \
                        and p.get("kontak") is not True \
                        and p.get("mengepung") is not True:
                    galat.append(
                        f"pasukan {p.get('pihak')!r} diam tanpa "
                        "kontak: garnisun diam tidak digambar")
                if galat:
                    raise TolakBeat(f"{kode}: " + "; ".join(galat))
                if sekuens:
                    raise TolakBeat(
                        f"{kode}: blok troop {p.get('pihak')!r} hanya di "
                        "war/micro; di zoom kontinu pakai banner kain")
                continue  # digambar self.troop
            pos = p.get("posisi") or {}
            if not _lonlat_sah(pos.get("lonlat")):
                raise TolakBeat(
                    f"{kode}: pasukan {p.get('pihak')!r} "
                    "posisi.lonlat hilang/invalid; posisi "
                    "banner tidak dikarang")
            if not _num(pos.get("tinggi")) or \
                    pos["tinggi"] <= 0:
                raise TolakBeat(
                    f"{kode}: pasukan {p.get('pihak')!r} "
                    "posisi.tinggi wajib >0 untuk banner "
                    "sekuens/still; ukuran tidak dikarang")
            banner = p.get("banner") or {}
            if not banner.get("coa_id") or \
                    banner.get("checklist_coa") is not True \
                    or banner.get("sumber_coa") not in (
                        "coa", "flag"):
                raise TolakBeat(
                    f"{kode}: pasukan {p.get('pihak')!r} "
                    "banner wajib coa_id + "
                    "checklist_coa:true + sumber_coa "
                    "coa|flag (banner-CoA 2026-12-28 "
                    "16:44 + 17:26)")
            _neg = (p.get("negara") or p.get("induk")
                    or p.get("pihak"))
            _err = validasi_coa_party(
                canonical_negara(_neg) or _neg,
                banner.get("coa_id"),
                banner.get("sumber_coa"),
                coa_id_wajib_cocok=False)
            if _err:
                raise TolakBeat(
                    f"{kode}: pasukan {p.get('pihak')!r} "
                    f"banner {_err} (B4/C1+R5 review Sonnet "
                    "2026-12-28: PARTIES dicocokkan di "
                    "adapter)")
            l1, st1 = self.resolve_banner(
                kode, p.get("pihak"), "layer1_ref",
                banner.get("layer1_ref"))
            l2, st2 = self.resolve_banner(
                kode, p.get("pihak"), "layer2_ref",
                banner.get("layer2_ref"))
            self._asal(asal, banner["layer1_ref"], l1, st1,
                       "banner-layer1")
            self._asal(asal, banner["layer2_ref"], l2, st2,
                       "banner-layer2")
            from banner_layers import cek_tabrakan_file
            _tabrak, _terukur, _alasan = cek_tabrakan_file(
                l1, l2, banner.get("bentuk"),
                basis=(SKILL.parent, SKILL,
                       SKILL / "03-raw-asset"))
            if _tabrak:
                raise TolakBeat(
                    f"{kode}: pasukan {p.get('pihak')!r} "
                    "banner " + "; ".join(_tabrak)
                    + " (B2 review Sonnet 2026-12-28: "
                    "anti-tabrakan kain di adapter)")
            if not _terukur:
                self.report["not_measured"].append(
                    f"{kode}: banner {p.get('pihak')} "
                    f"anti-tabrakan kain NOT MEASURED di "
                    f"adapter: {_alasan}; renderer "
                    "fail-closed saat membuka layer")
            item = {
                "pihak": p.get("pihak"),
                "unit_id": p.get("unit_id") or p.get("unit"),
                "negara": p.get("negara") or p.get("induk")
                or p.get("pihak"),
                "layer1": l1, "layer2": l2,
                "layer1_ref": banner.get("layer1_ref"),
                "layer2_ref": banner.get("layer2_ref"),
                "lonlat": list(pos["lonlat"]),
                "tinggi": pos["tinggi"],
                "coa_centered": banner.get("coa_centered"),
                "margin_px": banner.get("margin_px"),
                "coa_id": banner.get("coa_id"),
                "checklist_coa": True,
                "sumber_coa": banner.get("sumber_coa"),
                "bentuk": banner.get("bentuk"),
                "warna_kain": banner.get("warna_kain"),
                "tekstur": banner.get("tekstur"),
                "status_kunci": BANNER_STATUS_KUNCI}
            if not sekuens:
                if p.get("jejak") is not None:
                    raise TolakBeat(
                        f"{kode}: pasukan "
                        f"{p.get('pihak')!r} jejak dotted "
                        "hanya world map zoom kontinu; "
                        "beat still/war/micro troop + "
                        "leader shield (vonis 2026-12-28 "
                        "16:32)")
                item["xy"] = xy_dari_lonlat_panel(
                    pos["lonlat"][0], pos["lonlat"][1],
                    panel[0])
                out_banner.append(item)
                continue
            item["xy_panel"] = [
                xy_dari_lonlat_panel(pos["lonlat"][0],
                                     pos["lonlat"][1], pn)
                for pn in panel]
            jejak = p.get("jejak")
            if jejak is not None:
                item["jejak"] = self._jejak(
                    kode, beat, panel, p, jejak, wash_rgb)
            out_banner.append(item)
        return out_banner

    def _jejak(self, kode, beat, panel, pasukan, jejak,
               wash_rgb):
        """pasukan[].jejak plan -> jejak beat sekuens.

        Jenis hanya kota-utama/wilayah-naskah (nama
        wilayah wajib di VO), kata_pemicu wajib (timing
        draw-on dari kata_ts, estimated dinyatakan),
        warna_rgb dari jejak/deklarasi wash pihak.
        """
        pihak = pasukan.get("pihak")
        if not isinstance(jejak, dict):
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} jejak bukan "
                "objek {dari,ke,kata_pemicu,warna_rgb}")
        out = {}
        for sisi in ("dari", "ke"):
            t = jejak.get(sisi)
            if not isinstance(t, dict) or t.get(
                    "jenis") not in ("kota-utama",
                                     "wilayah-naskah") \
                    or not t.get("nama") or not _lonlat_sah(
                        t.get("lonlat")):
                raise TolakBeat(
                    f"{kode}: pasukan {pihak!r} "
                    f"jejak.{sisi} wajib {{jenis: "
                    "kota-utama|wilayah-naskah, nama, "
                    "lonlat[2]} (vonis 2026-12-28 16:32)")
            if t["jenis"] == "wilayah-naskah" and str(
                    t["nama"]).lower() not in str(
                        beat.get("vo") or "").lower():
                raise TolakBeat(
                    f"{kode}: pasukan {pihak!r} "
                    f"jejak.{sisi} wilayah-naskah "
                    f"{t['nama']!r} tidak disebut di VO "
                    "beat")
            out[sisi] = {
                "jenis": t["jenis"], "nama": t["nama"],
                "lonlat": list(t["lonlat"]),
                "xy_panel": [
                    xy_dari_lonlat_panel(
                        t["lonlat"][0], t["lonlat"][1], pn)
                    for pn in panel]}
        kata = jejak.get("kata_pemicu")
        if not kata:
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} "
                "jejak.kata_pemicu wajib; timing draw-on "
                "mengikuti kata pemicu VO, tidak dikarang")
        mulai, est = self.disebut_vo(kode, beat, kata)
        if mulai >= float(beat["durasi_detik"]):
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} jejak mulai "
                f"{mulai}s di luar durasi beat "
                f"{beat['durasi_detik']}s")
        warna = jejak.get("warna_rgb") or wash_rgb.get(
            pihak) or wash_rgb.get(pasukan.get("negara"))
        if not (isinstance(warna, (list, tuple))
                and len(warna) == 3 and all(
                    isinstance(c, int)
                    and not isinstance(c, bool)
                    and 0 <= c <= 255 for c in warna)):
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} jejak "
                "warna_rgb wajib [r,g,b] warna pihak "
                "(jejak.warna_rgb atau "
                "deklarasi_warna.wash pihak); warna jejak "
                "tidak dikarang adapter")
        durasi = jejak.get("durasi_detik")
        if durasi is not None and (not _num(durasi)
                                   or durasi <= 0):
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} "
                "jejak.durasi_detik wajib >0 bila "
                "dinyatakan")
        henti = jejak.get("henti", 1.0)
        if not _num(henti) or not 0.3 <= henti <= 1:
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} jejak.henti {henti!r} "
                "wajib 0,3 sampai 1 (bagian rute yang ditempuh)")
        lengkung = jejak.get("lengkung", 0.12)
        if not _num(lengkung) or not 0.12 <= lengkung <= 0.35:
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} jejak.lengkung {lengkung!r} "
                "wajib 0,12 (bawaan terkunci) sampai 0,35")
        laju = jejak.get("laju")
        if laju not in (None, "rata"):
            raise TolakBeat(
                f"{kode}: pasukan {pihak!r} jejak.laju {laju!r} "
                "hanya 'rata' atau kosong")
        a, z = out["dari"]["xy_panel"][-1], out["ke"]["xy_panel"][-1]
        lama = durasi or float(beat["durasi_detik"]) - mulai
        # puncak: laju rata 1/(1-0,15), ease cubic 3 kali rata-rata
        puncak = math.dist(a, z) * henti / lama * (
            1.18 if laju == "rata" else 3.0)
        if laju == "rata" and puncak > gerak_pakai.LAJU_MAKS:
            raise TolakBeat(
                f"{kode}: banner {pasukan.get('unit_id')!r} "
                f"{puncak:.0f} px/detik, batas "
                f"{gerak_pakai.LAJU_MAKS:.0f}")
        out.update({
            "kata_pemicu": kata, "mulai_detik": mulai,
            "mulai_estimated": est,
            **({"laju": laju} if laju else {}),
            **({} if lengkung == 0.12 else {"lengkung": lengkung}),
            **({} if henti == 1 else {"henti": henti}),
            **({"busur_balik": True} if jejak.get("busur_balik")
               is True else {}),
            "durasi_detik": durasi,
            "warna_rgb": list(warna),
            "vo_teks": beat.get("vo") or ""})
        return out

    def _kepala(self, kode):
        return {"kode": kode,
                "episode": self.plan.get("episode", 2),
                "fps": FPS_KANONIK,
                "jalur_renderer": JALUR_RENDERER_SAH_EP2,
                "subtitle_dibakar_di": SUBTITLE_DIBAKAR_DI,
                "subtitle_terbakar": False,
                "mode_uji": self.mode == "uji",
                "mask_status_kunci": MASK_STATUS_KUNCI,
                "banner_status_kunci": BANNER_STATUS_KUNCI}

    def beat_rel(self, beat):
        """Beat rel prolog -> beat rel_prolog renderer.

        Urutan/fase/tile salah atau hilang = TolakBeat FAIL,
        bukan unmapped: bukti prolog yang mulai langsung
        world (cacat Skipper 2026-12-28) tidak boleh lolos
        sebagai beat rel generik. Ref diresolusi manifest 03;
        collage timeline status test = HELD (resolve)."""
        kode = beat.get("kode", "?")
        if beat.get("urutan_prolog") != list(URUTAN_PROLOG):
            raise TolakBeat(
                f"{kode}: beat rel tanpa urutan_prolog persis "
                f"{list(URUTAN_PROLOG)} (dapat "
                f"{beat.get('urutan_prolog')!r}) FAIL: urutan "
                "terkunci Rel Thumbnail -> Rel Timeline -> "
                "match-zoom tile -> world non-wash tidak boleh "
                "hilang/tertukar; rel antarblok wajib rel_blok, bukan jalur "
                "plan_ke_beat (assembly 07)")
        rel = beat.get("rel_prolog")
        if not isinstance(rel, dict):
            raise TolakBeat(
                f"{kode}: rel_prolog{{thumbnail_ref,"
                "timeline_ref,world_ref,tile_prolog,"
                "tile_rect_collage,map_rect_collage,fase} "
                "hilang FAIL")
        if rel.get("tile_prolog") != "world-map":
            raise TolakBeat(
                f"{kode}: tile_prolog {rel.get('tile_prolog')!r} "
                "!= 'world-map' FAIL: tile prolog Rel Timeline "
                "= world map supaya match-zoom natural "
                "(Skipper 2026-12-27 14:19), bukan still")
        gagal_rel = cek_rel_satu_proyeksi(rel)
        if gagal_rel:
            raise TolakBeat(
                f"{kode}: seam proyeksi P-R FAIL: "
                + "; ".join(gagal_rel))
        self.rel_prolog_prev = dict(rel)
        gagal_collage = rel_blok.cek_collage_prolog(
            self.plan, rel.get("timeline_ref"))
        if gagal_collage:
            raise TolakBeat(f"{kode}: " + "; ".join(gagal_collage))
        for nama in ("tile_rect_collage", "map_rect_collage"):
            r = rel.get(nama)
            if not (isinstance(r, list) and len(r) == 4
                    and all(_num(x) for x in r)
                    and r[0] < r[2] and r[1] < r[3]):
                raise TolakBeat(
                    f"{kode}: rel_prolog.{nama} {r!r} bukan "
                    "rect collage [x0,y0,x1,y1] sah FAIL")
        fase = rel.get("fase")
        if not (isinstance(fase, list)
                and [f.get("nama") if isinstance(f, dict)
                     else None for f in fase]
                == list(URUTAN_PROLOG)
                and all(_num(f.get("durasi_detik"))
                        and f["durasi_detik"] > 0
                        for f in fase)):
            raise TolakBeat(
                f"{kode}: rel_prolog.fase wajib urut persis "
                f"{list(URUTAN_PROLOG)} ber-durasi_detik > 0 "
                f"(dapat {fase!r}) FAIL")
        dur = beat.get("durasi_detik")
        if not _num(dur) or abs(
                sum(f["durasi_detik"] for f in fase)
                - dur) > 1e-6:
            raise TolakBeat(
                f"{kode}: jumlah durasi fase "
                f"{sum(f['durasi_detik'] for f in fase)} != "
                f"durasi_detik beat {dur!r} FAIL")
        refs = {}
        for kunci, label in (("thumbnail", "thumbnail_ref"),
                             ("timeline", "timeline_ref"),
                             ("world", "world_ref")):
            refs[kunci] = rel.get(label)
        aset_ref = beat.get("aset_ref")
        aset_ref = [aset_ref] if isinstance(aset_ref, str) \
            else aset_ref or []
        hilang = [r for r in refs.values()
                  if r not in aset_ref]
        if hilang:
            raise TolakBeat(
                f"{kode}: aset_ref tidak memuat ref rel_prolog "
                f"{hilang!r} FAIL: aset_ref wajib ketiga ref "
                "thumbnail/timeline/world")
        asal = []
        path = {}
        for kunci, label in (("thumbnail", "thumbnail_ref"),
                             ("timeline", "timeline_ref"),
                             ("world", "world_ref")):
            p, _e, status = self.resolve(
                kode, f"rel_prolog {label}", refs[kunci],
                held_test=True)
            path[kunci] = p
            self._asal(asal, refs[kunci], p, status,
                       f"rel-prolog-{kunci}")
        kepala = self._kepala(kode)
        kepala["urutan_prolog"] = list(URUTAN_PROLOG)
        kepala["rel_prolog"] = {
            "thumbnail": path["thumbnail"],
            "timeline": path["timeline"],
            "world": path["world"],
            "thumbnail_ref": refs["thumbnail"],
            "timeline_ref": refs["timeline"],
            "world_ref": refs["world"],
            "tile_prolog": "world-map",
            "world_proyeksi": rel.get("world_proyeksi"),
            "world_resep": rel.get("world_resep"),
            "tile_world_ref": rel.get("tile_world_ref"),
            "tile_rect_collage": list(rel["tile_rect_collage"]),
            "map_rect_collage": list(rel["map_rect_collage"]),
            "fase": [{"nama": f["nama"],
                      "durasi_detik": float(f["durasi_detik"])}
                     for f in fase],
            "subtitle": self.subtitle(kode, beat),
            "durasi_detik": float(dur)}
        kepala["asal_aset"] = asal
        if beat.get("tahun_layar") is not None:
            self.tahun_prev = beat["tahun_layar"]
        return kepala

    def beat(self, beat):
        """_beat + daftar izin flag / tolak flag mentah (flag-rules,
        vonis 2026-12-28 20:23): ref flag di plan beat, lalu slot
        tampil beat hasil (path aset sudah ter-resolve)."""
        kode = beat.get("kode", "?")
        gagal = cek_flag_izin(beat)
        if not gagal:
            hasil = self._beat(beat)
            basis = {str(d) for _e, d in self.assets.values()}
            gagal = cek_flag(hasil, sorted(basis)) if hasil else []
        if gagal:
            raise TolakBeat(f"{kode}: " + "; ".join(gagal))
        return hasil

    def _beat(self, beat):
        kode = beat.get("kode", "?")
        # Opus 2026-12-28 rek.2-3: efek[]/popup tidak dibaca
        # renderer sah (kemampuan_renderer, tabel yang sama dengan
        # gate 04). Laporkan bernama, jangan hilang diam-diam.
        for e in beat.get("efek") or []:
            if isinstance(e, dict) and \
                    not _kemampuan.efek_tergambar_di(beat, e.get("jenis")):
                self.report["not_measured"].append(
                    f"{kode}: EFEK-TAK-TERGAMBAR efek "
                    f"{e.get('jenis')!r} tidak digambar renderer sah "
                    "(kemampuan_renderer)")
        _tr = _kemampuan.transisi_tak_tergambar(beat)
        if _tr:
            self.report["not_measured"].append(
                f"{kode}: TRANSISI-TAK-TERGAMBAR transisi_masuk "
                f"{_tr!r} jadi potong langsung (kemampuan_renderer)")
        if beat.get("popup"):
            self.report["not_measured"].append(
                f"{kode}: POPUP-TAK-TERGAMBAR popup tidak digambar "
                "renderer sah (kemampuan_renderer)")
        # Kontak/tanda di rel, kontinu, atau beat non-peta ditolak
        # sebelum jalur mana pun mengembalikan hasil.
        self._cek_kontak(kode, beat)
        if gerak_pakai.punya(beat) and (
                beat.get("peran") != "peta"
                or (beat.get("zoom") or {}).get("jenis")
                not in ("war", "micro")):
            raise TolakBeat(f"{kode}: langkah dan gerak_peta hanya untuk "
                            "war/micro")
        if beat.get("peran") == "rel":
            if "urutan_blok" in beat or "rel_blok" in beat:
                hasil = self.beat_rel_blok(beat)
            else:
                return self.beat_rel(beat)
            return hasil
        if beat.get("peran") == "still" \
                and beat.get("mode_still") == "fullscreen":
            return self.beat_still(beat)
        if beat.get("peran") == "data":
            return self.beat_data(beat)
        if beat.get("peran") != "peta":
            self.report["unmapped"].append(
                f"{kode}: peran {beat.get('peran')!r} bukan "
                "beat renderer; jalur still/data di "
                "luar plan_ke_beat (tidak dikarang)")
            # chip tahun tetap dilacak antar-beat peta.
            if beat.get("tahun_layar") is not None:
                self.tahun_prev = beat["tahun_layar"]
            return None
        z = beat.get("zoom") or {}
        kontinu = z.get("jenis") == "kontinu"
        if kontinu and isinstance(beat.get("simbol"), list) \
                and any(isinstance(s, dict)
                        and s.get("jenis") in JENIS_KEPUNG
                        for s in beat["simbol"]):
            # Kepung war/micro saja (kepung-rules Kapan
            # dipakai, vonis 2026-12-28 19:26): ditolak
            # jelas di sini, bukan hilang diam-diam dari
            # sekuens grammar.
            raise TolakBeat(
                f"{kode}: simbol kepung pada beat kontinu "
                "ditolak: ponton/tanggul/mesin-kepung "
                "war/micro saja bila aksinya dinarasikan VO "
                "(kepung-rules; ford belum ada asetnya)")
        overlay = beat.get("environment_overlay")
        persen, pesan = persen_environment_overlay(overlay)
        if kontinu and persen is None:
            raise TolakBeat(f"{kode}: environment_overlay "
                            f"tidak terukur: {pesan}")
        if persen is not None and persen > 5.0:
            raise TolakBeat(
                f"{kode}: environment_overlay {persen:.2f}% "
                "> 5% FAIL (environment <=5% §1O)")
        asal = []
        panel = self.panel(kode, beat, asal)
        if kontinu and z.get("gerak") == "tahan":
            if any(p != panel[0] for p in panel[1:]):
                raise TolakBeat(
                    f"{kode}: gerak=tahan dengan {len(panel)} panel "
                    "berbeda; peta diam memakai satu panel")
            panel = [panel[0], dict(panel[0])]
        geo = self.geometri(kode, beat, asal)
        labels, pin, jalan = self.labels_pin_jalan(
            kode, beat, geo, panel, asal)
        areas = self.areas(kode, beat, panel, asal)
        chip = self.chip(kode, beat)
        subtitle = self.subtitle(kode, beat)
        kepala = self._kepala(kode)
        # Peta diam (keputusan Skipper 2026-12-29 10:37 WIB): satu
        # panel, kamera tidak bergerak. Grammar membaca panel yang
        # sama dua kali, jadi label, wash, dan chip tetap satu jalur.
        tahan = kontinu and z.get("gerak") == "tahan"
        if tahan:
            z = dict(z, mulai_detik=0.0, durasi_detik=1 / FPS_KANONIK)
        if kontinu:
            if len(panel) < 2:
                raise TolakBeat(
                    f"{kode}: panel {len(panel)} untuk zoom "
                    "kontinu; grammar wajib >=2 panel langkah")
            if not _num(z.get("mulai_detik")) or not _num(
                    z.get("durasi_detik")):
                raise TolakBeat(
                    f"{kode}: zoom.mulai_detik/durasi_detik "
                    "hilang; timing zoom tidak dikarang")
            banner_sekuens = self.pasukan(
                kode, beat, panel, asal, sekuens=True)
            wf_in = beat.get("world_furniture") or {}
            wf = dict(wf_in)
            if wf.get("kompas_ref"):
                kpath, _ke, kstatus = self.resolve(
                    kode, "world_furniture kompas_ref",
                    wf["kompas_ref"], held_test=True)
                self._asal(asal, wf["kompas_ref"], kpath,
                           kstatus, "world-kompas")
                wf["kompas"] = kpath
            # Selalu dicek (R-42): tanpa tanda di plan, mode uji hanya
            # memperingatkan, final menolak.
            gagal = cek_sonnet_1_9(
                labels=labels, pins=pin, panel=panel,
                wash=(beat.get("deklarasi_warna") or {}).get("wash"),
                subtitle_kartu=beat.get("subtitle_kartu"),
                chip=chip, world_furniture=wf,
                wajib_tanggal=bool(beat.get("chip_tanggal_wajib")),
                data_blok=beat.get("data_blok"))
            if gagal and (beat.get("cek_sonnet_1_9")
                          or self.mode != "uji"):
                raise TolakBeat(
                    f"{kode}: Sonnet 1-9 FAIL: "
                    + "; ".join(gagal))
            self.report["warnings"] += [
                f"{kode}: Sonnet 1-9: {g}" for g in gagal]
            ikon = self.ikon(kode, beat, asal)
            kepala["sekuens"] = {
                "ikon": ikon,
                **self.kartu_peta(kode, beat, asal),
                "sungai_sorot": self._sungai_sorot(kode, beat, labels),
                "panel": panel, "areas": areas,
                "labels": labels, "pin": pin, "jalan": jalan,
                "banner": banner_sekuens,
                "vo": beat.get("vo") or "",
                "chip": chip, "subtitle": subtitle,
                "zoom": {"mulai_detik":
                             float(z["mulai_detik"]),
                         "durasi_detik":
                             float(z["durasi_detik"]),
                         **({"gerak": "tahan"} if tahan else {}),
                         **({"hanyut_sampai_detik": float(z["hanyut_sampai_detik"])}
                            if z.get("hanyut_sampai_detik") else {})},
                "durasi_detik": float(beat["durasi_detik"]),
                "world_furniture": wf,
                "cek_sonnet_1_9": not gagal,
                "data_blok": beat.get("data_blok"),
                "chip_tanggal_wajib": bool(
                    beat.get("chip_tanggal_wajib")),
                "subtitle_kartu": beat.get("subtitle_kartu"),
                "pemetaan_span": PEMETAAN_SPAN_SAH,
                "mode_uji": self.mode == "uji",
                "fps": FPS_KANONIK}
            self._cek_sebelum_render(kode, kepala["sekuens"])
        else:
            gerak = gerak_pakai.punya(beat)
            if gerak:
                beat = self.siapkan_gerak(kode, beat)
            if beat.get("kartu_peta"):
                raise TolakBeat(f"{kode}: kartu_peta baru bisa di peta "
                                "zoom kontinu, belum di war/micro")
            banner = self.pasukan(kode, beat, panel, asal,
                                  sekuens=False)
            kepung = self.kepung(kode, beat, panel, asal)
            ikon = self.ikon(kode, beat, asal)
            for it in ikon:
                it["xy_titik"] = [list(xy_dari_lonlat_panel(
                    ll[0], ll[1], panel[0]))
                    for ll in ikon_gambar.titik_ikon(it)]
            kontak_tanda = self.kontak_tanda(kode, beat, panel, asal)
            troop = self.troop(kode, beat, panel, asal)
            kepala.update({
                "troop": troop,
                "legend": self.legend(kode, beat, troop),
                "frame_km": beat.get("frame_km"),
                "base": panel[0]["base"],
                "base_bbox": panel[0]["bbox"],
                **({"bingkai_px": panel[0]["bingkai_px"]}
                   if panel[0].get("bingkai_px") else {}),
                "label_ai": self._label_ai(kode, panel[0]["base_ref"]),
                "areas": [{k: a[k] for k in
                           ("negara", "rgb", "mask", "mask_geo",
                            "status_kunci")} for a in areas],
                "labels": [{"kelas": l["kelas"],
                            "teks": l["teks"],
                            "xy": l["xy_panel"][0]}
                           for l in labels],
                "pin": [{"aset": p["aset"], "xy":
                         p["xy_panel"][0],
                         "tinggi": p["tinggi"]} for p in pin],
                "jalan": ({"aset": jalan["aset"],
                           "bbox": jalan["bbox"]}
                          if jalan else None),
                "banner": banner,
                "kepung": kepung,
                "ikon": ikon,
                "zoom_jenis": z.get("jenis"),
                "durasi_detik": beat.get("durasi_detik"),
                **({"skala_akhir": z["skala_akhir"]}
                   if "skala_akhir" in z else {}),
                "vo": beat.get("vo") or "",
                "kontak": bool(kontak_tanda),
                "kontak_tanda": kontak_tanda,
                # Chip tanggal; dulu hilang diam-diam di war/micro.
                # Prolog terkunci tetap seperti semula, tanpa chip ini.
                **({} if rel_blok.blok_prolog(self.plan.get("blok"))
                   else {"chip": [
                       {"detik": float(c["detik"]),
                        "teks": str(c["teks"]),
                        "tahun_berubah": bool(c.get("tahun_berubah"))}
                       for c in beat.get("chip_tengah") or []]}),
                "transisi": "cut"})
            if gerak:
                kepala["gerak_peta"] = self.gerak_peta(
                    kode, beat, panel, troop, kontak_tanda)
                self._cek_subtitle_blok(kode, beat, troop)
                self._cek_layar_gerak(kode, kepala)
            elif troop and troop[0].get("pekat"):
                from render_frame_peta import kotak_label
                galat = troop_pakai.cek_diam(
                    troop, z.get("jenis"), kotak_label(kepala),
                    beat.get("durasi_detik"))
                if galat:
                    raise TolakBeat(f"{kode}: " + "; ".join(galat))
            if chip or subtitle:
                self.report["not_measured"].append(
                    f"{kode}: chip/subtitle beat still peta "
                    "tidak dibakar renderer still (burn-in "
                    "07); kartu dibawa plan/manifest, bukan "
                    "beat still")
        kepala["asal_aset"] = asal
        return kepala

    def konversi(self):
        plan = self.plan
        if plan.get("episode", 2) < 2:
            raise ValueError("episode 1 legacy schema-2 di luar "
                             "plan_ke_beat (kontrak ep2+)")
        if plan.get("fps", FPS_KANONIK) != FPS_KANONIK:
            raise ValueError(f"fps plan {plan.get('fps')!r} "
                             f"bukan {FPS_KANONIK} terkunci")
        if plan.get("jalur_renderer", JALUR_RENDERER_SAH_EP2) \
                != JALUR_RENDERER_SAH_EP2:
            raise ValueError("jalur_renderer plan bukan "
                             "render_frame_peta.py terkunci")
        if self.mode == "final" \
                and plan.get("mode_uji") is True:
            self.report["held"].append(
                "plan header mode_uji true: HELD FINAL, "
                "output uji berlabel saja")
            return []
        out = []
        for beat in plan.get("beats") or []:
            try:
                hasil = self.beat(beat)
            except TolakBeat as e:
                self.report["ditolak"].append(str(e))
                continue
            if hasil is not None:
                # deklarasi inventaris/SFX 04 ikut ke beat apa
                # adanya: gate 08 menilainya di beat (tanpa ini
                # 6 temuan 2026-12-28); tidak dikarang adapter.
                for k in ("inventaris_aset", "sfx",
                          "sfx_alasan_tanpa"):
                    if beat.get(k) is not None:
                        hasil[k] = beat[k]
                out.append(hasil)
        return out


def konversi(plan, vo_manifest=None, assets=None, mode="final"):
    units = {}
    if vo_manifest:
        for u in vo_manifest.get("unit") or []:
            if isinstance(u, dict) and u.get("id_baris"):
                units[u["id_baris"]] = u
    adapter = Adapter(plan, units, assets, mode)
    beats = adapter.konversi()
    return beats, adapter.report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shot-plan", required=True)
    ap.add_argument("--vo-manifest")
    ap.add_argument("--asset-manifest", action="append",
                    default=[])
    ap.add_argument("--mode", choices=("final", "uji"),
                    default="final")
    ap.add_argument("--gshot-bukti",
                    help="bukti G-SHOT render hash-bound; wajib "
                         "mode final, diverifikasi "
                         "shotplan_check.cek_bukti")
    ap.add_argument("--out", required=True)
    ap.add_argument("--report-out")
    a = ap.parse_args()
    try:
        plan = json.loads(pathlib.Path(a.shot_plan).read_text(
            encoding="utf-8"))
        vo = json.loads(pathlib.Path(a.vo_manifest).read_text(
            encoding="utf-8")) if a.vo_manifest else None
        assets = load_assets(a.asset_manifest)
    except Exception as e:  # noqa: BLE001
        print(f"FAIL plan_ke_beat input tidak terbaca: {e}",
              file=sys.stderr)
        return 1
    if a.mode == "final" and not a.gshot_bukti:
        print("FAIL plan_ke_beat: mode final wajib "
              "--gshot-bukti render (bukti G-SHOT hash-bound); "
              "tanpa bukti hanya mode uji berlabel",
              file=sys.stderr)
        return 1
    if a.gshot_bukti:
        import shotplan_check
        ok, msg = shotplan_check.cek_bukti(
            a.shot_plan, a.gshot_bukti,
            vo_manifest=a.vo_manifest,
            asset_manifests=a.asset_manifest)
        if not ok:
            print(f"FAIL plan_ke_beat bukti G-SHOT ditolak: "
                  f"{msg}", file=sys.stderr)
            return 1
        print(f"bukti G-SHOT: {msg}")
    try:
        beats, report = konversi(plan, vo, assets, a.mode)
    except ValueError as e:
        print(f"FAIL plan_ke_beat: {e}", file=sys.stderr)
        return 1
    hasil = {"schema": "beat-renderer/1", "mode": a.mode,
             "blok": plan.get("blok"), "beats": beats,
             "report": report}
    pathlib.Path(a.out).write_text(
        json.dumps(hasil, indent=1, ensure_ascii=False,
                   sort_keys=True) + "\n", encoding="utf-8")
    if a.report_out:
        pathlib.Path(a.report_out).write_text(
            json.dumps(report, indent=1, ensure_ascii=False,
                       sort_keys=True) + "\n",
            encoding="utf-8")
    for kunci in ("held", "ditolak", "not_measured",
                  "unmapped", "warnings", "catatan"):
        for msg in report[kunci]:
            print(f"{kunci.upper()} {msg}")
    print(f"plan_ke_beat: mode={a.mode} beats={len(beats)} "
          f"held={len(report['held'])} "
          f"ditolak={len(report['ditolak'])} "
          f"not_measured={len(report['not_measured'])} "
          f"unmapped={len(report['unmapped'])} -> {a.out}")
    if report["held"] or report["ditolak"] \
            or report["not_measured"] or report["unmapped"]:
        print("plan_ke_beat: INCOMPLETE/HELD (output ditulis "
              "berlabel; bukan FINAL bersih)")
        return 2
    print("plan_ke_beat: PASS")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
