#!/usr/bin/env python3
"""Filler for shot-manifest contract fields (stage 04).

Production data (data-shot / beat-map) does not carry the newer
contract fields (efek keadaan_akhir, jangkar_lokasi, fungsi_kalimat,
keluarga_data, lag_cut_detik, negara_vo/mask, jenis_base,
furniture[]). This filler derives what is derivable from data
already in the manifest and reports the rest as BELUM TERISI —
it never invents timing, geography, or history:

- fungsi_kalimat <- peran (+ keluarga_data / popup) reverse table
- keluarga_data  <- fungsi_kalimat table
- negara_vo[]    <- alias scan of the beat VO (tier_render table)
- mask[]         <- [] only with --mask-kosong (planner asserts no
                    wash drawn); otherwise left unfilled
- jangkar_lokasi <- pusat + declared label furniture / label_baca;
                    jenis kota-berlabel only when a city label is
                    declared, else left unfilled (jenis is a choice)
- furniture[]    <- minimal §1A set per zoom jenis, only with
                    --furniture-baku (a declaration, planner-owned)
- jenis_base     <- asset-manifest entry jenis_base, or known
                    composite world PNG name -> komposit
- efek keadaan_akhir / target / redup[]: redup [] explicit when
  absent; keadaan_akhir mechanical "<target> tampil penuh" only
  with --keadaan-akhir-mekanis, marked in the report
- lag_cut_detik / lag_detik: NOT derivable without timing data;
  reported BELUM TERISI, never faked. The gate HELDs/WARNs them.

Usage: isi_field_shotplan.py MANIFEST.json [--asset-manifest A.json]
       [--mask-kosong] [--furniture-baku] [--keadaan-akhir-mekanis]
       [--tulis]   (default: print report + filled JSON to stdout)
"""
import argparse
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4]
                       / "03-raw-asset" / "environment" / "creator"
                       / "scripts"))
from tier_render import pihak_disebut

FUNGSI_DARI_KELUARGA = {"tokoh": "siapa", "relasi": "hubungan-keluarga",
                        "klaim-banding": "angka-diperselisihkan",
                        "rantai": "sebab-akibat", "peristiwa": "peristiwa"}
KELUARGA_DARI_FUNGSI = {v: k for k, v in FUNGSI_DARI_KELUARGA.items()}
FURNITURE_BAKU = {
    "kontinu": ["label-kota", "tahun", "subtitle", "border"],
    "war": ["pasukan", "shield", "kartu-tanggal", "subtitle", "border"],
    "micro": ["pasukan", "shield", "kartu-tanggal", "subtitle", "border"],
}
# palet v4 sheet/frame = composite reference (§1L); deleted old
# names stay as denylist (prevention, Skipper 2026-12-27).
BASE_KOMPOSIT = ("base-map-palet-v4-sheet.png",
                 "base-map-palet-v4-world.png",
                 "world-map-base-3840.png", "world-map-base-dasar-3840.png",
                 "base-map-opsi-b-region.png",
                 "base-map-opsi-b-tactical.png",
                 "base-map-rapat-sheet.png")


def word_in(phrase, text):
    return bool(phrase) and re.search(
        r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", text or "",
        re.IGNORECASE) is not None


def isi(manifest, assets=None, mask_kosong=False, furniture_baku=False,
        keadaan_mekanis=False):
    """-> (filled_manifest, report_lines). Input is not mutated."""
    m = json.loads(json.dumps(manifest))
    report = []
    for b in m.get("beats") or []:
        if not isinstance(b, dict):
            continue
        k = b.get("kode", "?")
        peran = b.get("peran")
        if peran != "rel" and not b.get("fungsi_kalimat"):
            if peran == "peta" and b.get("popup"):
                b["fungsi_kalimat"] = "siapa"
            elif peran == "peta":
                b["fungsi_kalimat"] = "di-mana-ke-mana"
            elif peran == "still":
                b["fungsi_kalimat"] = "dampak-manusia"
            elif peran == "data" and b.get("keluarga_data") in FUNGSI_DARI_KELUARGA:
                b["fungsi_kalimat"] = FUNGSI_DARI_KELUARGA[b["keluarga_data"]]
            if b.get("fungsi_kalimat"):
                report.append(f"{k}: fungsi_kalimat <- peran "
                              f"({b['fungsi_kalimat']})")
            else:
                report.append(f"{k}: fungsi_kalimat BELUM TERISI "
                              "(peran data tanpa keluarga_data)")
        if peran == "data" and not b.get("keluarga_data"):
            keluarga = KELUARGA_DARI_FUNGSI.get(b.get("fungsi_kalimat"))
            if keluarga:
                b["keluarga_data"] = keluarga
                report.append(f"{k}: keluarga_data <- fungsi_kalimat "
                              f"({keluarga})")
            else:
                report.append(f"{k}: keluarga_data BELUM TERISI")
        for e in b.get("efek") or []:
            if not isinstance(e, dict):
                continue
            if e.get("redup") is None:
                e["redup"] = []
                report.append(f"{k}: efek {e.get('jenis')!r} redup [] eksplisit")
            if not e.get("keadaan_akhir"):
                if keadaan_mekanis and e.get("target"):
                    e["keadaan_akhir"] = f"{e['target']} tampil penuh"
                    report.append(f"{k}: efek {e.get('jenis')!r} "
                                  "keadaan_akhir mekanis dari target "
                                  "(periksa manusia)")
                else:
                    report.append(f"{k}: efek {e.get('jenis')!r} "
                                  "keadaan_akhir BELUM TERISI")
        if peran != "peta":
            if peran in ("still", "data") and not isinstance(
                    b.get("lag_detik"), (int, float)):
                report.append(f"{k}: lag_detik BELUM TERISI (ST-37; "
                              "butuh data timing, tidak dikarang)")
            if peran != "rel" and not isinstance(
                    b.get("lag_cut_detik"), (int, float)):
                report.append(f"{k}: lag_cut_detik BELUM TERISI "
                              "(butuh data timing, tidak dikarang)")
            continue
        zoom_jenis = (b.get("zoom") or {}).get("jenis") \
            if isinstance(b.get("zoom"), dict) else None
        if furniture_baku and b.get("furniture") is None \
                and zoom_jenis in FURNITURE_BAKU:
            b["furniture"] = list(FURNITURE_BAKU[zoom_jenis])
            report.append(f"{k}: furniture[] baku §1A {zoom_jenis} "
                          "(deklarasi perencana, periksa)")
        if b.get("jangkar_lokasi") is None:
            furn = [f if isinstance(f, str) else f.get("jenis")
                    for f in b.get("furniture") or []
                    if isinstance(f, (str, dict))]
            if b.get("pusat") and "label-kota" in furn:
                b["jangkar_lokasi"] = {"nama": b["pusat"],
                                       "jenis": "kota-berlabel",
                                       "cara_baca": "berlabel"}
                report.append(f"{k}: jangkar_lokasi <- pusat + label-kota "
                              f"({b['pusat']})")
            else:
                report.append(f"{k}: jangkar_lokasi BELUM TERISI "
                              "(jenis jangkar pilihan perencana §1B)")
        if b.get("negara_vo") is None:
            found = pihak_disebut(b.get("vo"), b.get("tahun_layar"))
            b["negara_vo"] = found
            report.append(f"{k}: negara_vo <- pindai alias VO ({found})")
        if b.get("mask") is None:
            if mask_kosong:
                b["mask"] = []
                report.append(f"{k}: mask [] (--mask-kosong: perencana "
                              "menyatakan tidak ada wash digambar)")
            else:
                report.append(f"{k}: mask BELUM TERISI (wash yang "
                              "digambar hanya perencana yang tahu §1D)")
        if b.get("jenis_base") is None:
            refs = b.get("aset_ref")
            refs = refs if isinstance(refs, list) else [refs] if refs else []
            for ref in refs:
                entry = (assets or {}).get(ref)
                if isinstance(entry, dict) \
                        and entry.get("jenis_base") in ("komposit", "polos"):
                    b["jenis_base"] = entry["jenis_base"]
                    report.append(f"{k}: jenis_base <- manifest aset "
                                  f"({entry['jenis_base']})")
                    break
                if isinstance(ref, str) and any(ref.endswith(n)
                                                for n in BASE_KOMPOSIT):
                    b["jenis_base"] = "komposit"
                    report.append(f"{k}: jenis_base komposit (PNG world "
                                  "terkunci = komposit §1D)")
                    break
            else:
                report.append(f"{k}: jenis_base BELUM TERISI "
                              "(plain base tiers BELUM ADA §1D)")
        if not isinstance(b.get("lag_cut_detik"), (int, float)):
            report.append(f"{k}: lag_cut_detik BELUM TERISI "
                          "(butuh data timing, tidak dikarang)")
    return m, report


def nama_utuh(teks):
    """Nama diri lebih dari satu kata (mis. "Nasir al-Din Tusi") yang tidak
    boleh terpotong antar kartu subtitle."""
    kapital = r"(?:al-)?[A-Z][\w'\u2019-]*"
    awal = {"A", "An", "The", "Then", "But", "And", "So", "In", "At", "On", "When",
            "After", "Before", "Now", "That", "This", "His", "Her", "Their", "By"}
    nama = []
    for f in re.findall(r"\b%s(?:\s+(?:al-\s*)?%s)+" % (kapital, kapital), teks):
        kata = f.split()
        while kata and kata[0] in awal:
            kata = kata[1:]
        if len(kata) > 1:
            nama.append(" ".join(kata))
    return nama


def pecah_kartu(manifest, vo):
    """Buat subtitle_kartu dari teks kanon baris VO memakai pemecah
    resmi perakit (build_subtitles.split_cues). Hanya beat satu baris
    yang belum punya kartu dan bukan potongan baris (vo_potongan)."""
    sys.path.insert(0, str(
        pathlib.Path(__file__).resolve().parents[4] / "07-assembly"
        / "assembly-and-delivery" / "creator" / "scripts"))
    from build_subtitles import split_cues
    unit = {u["id_baris"]: u for u in vo["unit"]}
    for b in manifest["beats"]:
        baris = b.get("baris") or []
        teks = (unit.get(baris[0]) or {}).get("teks_kanon") \
            if len(baris) == 1 else None
        if teks and not b.get("subtitle_kartu") and not b.get("vo_potongan"):
            b["subtitle_kartu"] = [
                {"teks": " ".join(c), "mulai_detik": 0.3,
                 "selesai_detik": 0.3} for c in split_cues(teks, nama_utuh(teks))]


def isi_waktu_subtitle(manifest, vo):
    """Waktu kartu subtitle dari waktu kata rekaman (kata_ts 02)."""
    sys.path.insert(0, str(
        pathlib.Path(__file__).resolve().parents[4] / "02-voice-over"
        / "vo-production" / "creator" / "scripts"))
    import vo_manifest
    unit, laporan = {u["id_baris"]: u for u in vo["unit"]}, []
    for b in manifest["beats"]:
        kartu, baris = b.get("subtitle_kartu"), b.get("baris") or []
        if not kartu or len(baris) != 1 \
                or not (unit.get(baris[0]) or {}).get("kata_ts"):
            laporan.append("%s: waktu subtitle BELUM TERISI (tidak ada "
                           "kata_ts satu baris)" % b.get("kode"))
            continue
        for k, (a, z) in zip(kartu, vo_manifest.waktu_kartu(
                kartu, unit[baris[0]]["kata_ts"],
                b.get("vo_mulai_detik"))):
            k["mulai_detik"], k["selesai_detik"] = a, min(
                z, b["durasi_detik"])
    # assembly_qc: kartu terakhir sebuah baris bertahan sampai ujung
    # rekaman, bukan sampai kata terakhir (render blok 6, 2026-12-30)
    terakhir = {b["baris"][0]: b for b in manifest["beats"]
                if b.get("subtitle_kartu") and len(b.get("baris") or []) == 1}
    for baris, b in terakhir.items():
        dur = (unit.get(baris) or {}).get("durasi_dtk")
        if dur is None:
            continue
        mulai = b.get("vo_mulai_detik")
        kartu = b["subtitle_kartu"][-1]
        ujung = round(min((0.3 if mulai is None else mulai) + dur,
                          b["durasi_detik"]), 3)
        if ujung > kartu["selesai_detik"]:
            kartu["selesai_detik"] = ujung
    return laporan


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("manifest")
    ap.add_argument("--asset-manifest", action="append", default=[])
    ap.add_argument("--mask-kosong", action="store_true")
    ap.add_argument("--furniture-baku", action="store_true")
    ap.add_argument("--keadaan-akhir-mekanis", action="store_true")
    ap.add_argument("--waktu-subtitle", metavar="VO_MANIFEST",
                    help="hanya isi waktu subtitle_kartu dari kata_ts")
    ap.add_argument("--pecah-kartu", action="store_true",
                    help="bersama --waktu-subtitle: buat dulu kartu yang belum ada")
    ap.add_argument("--tulis", action="store_true",
                    help="write filled manifest back to MANIFEST path")
    a = ap.parse_args()
    manifest = json.load(open(a.manifest, encoding="utf-8"))
    assets = {}
    for path in a.asset_manifest:
        for entry in json.load(open(path, encoding="utf-8")):
            if isinstance(entry, dict):
                for key in ("id", "slot_id", "name"):
                    if entry.get(key):
                        assets.setdefault(entry[key], entry)
    if a.waktu_subtitle:
        vo = json.load(open(a.waktu_subtitle, encoding="utf-8"))
        if a.pecah_kartu:
            pecah_kartu(manifest, vo)
        report = isi_waktu_subtitle(manifest, vo)
        filled = manifest
    else:
        filled, report = isi(manifest, assets, a.mask_kosong,
                             a.furniture_baku, a.keadaan_akhir_mekanis)
    for line in report:
        print(line, file=sys.stderr)
    belum = sum("BELUM TERISI" in line for line in report)
    print(f"pengisi: {len(report)} catatan, {belum} BELUM TERISI",
          file=sys.stderr)
    if a.tulis:
        pathlib.Path(a.manifest).write_text(
            json.dumps(filled, indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8")
    else:
        print(json.dumps(filled, indent=1, ensure_ascii=False))
    # kartu pecah_kartu yang waktunya belum terisi (0.3-0.3) tidak boleh lolos
    kosong = [b.get("kode") for b in filled.get("beats", [])
              if any(k.get("mulai_detik") == k.get("selesai_detik")
                     for k in b.get("subtitle_kartu") or [])]
    if a.waktu_subtitle and kosong:
        print("FAIL kartu subtitle tanpa waktu: %s" % ", ".join(map(str, kosong)),
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
