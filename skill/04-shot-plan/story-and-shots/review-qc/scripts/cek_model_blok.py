#!/usr/bin/env python3
"""Cek shot manifest satu blok terhadap model blok (../../model-blok.md).

  python -X utf8 cek_model_blok.py PLAN.json [...]

Satu baris per pelanggaran: KODE [aturan] sebab. Keluar 1 bila ada pelanggaran.
Pengecualian yang disengaja dicatat di beat: "pengecualian_model": {"aturan": "alasan"}.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from aturan_episode import aturan_episode  # noqa: E402

# dipasang builder sendiri (buat_blok); hanya sah bila base peta memang
# berganti, dan pemeriksa ini yang mengukurnya
ALASAN_TRANSISI_OTOMATIS = "tempat baru di luar bingkai sebelumnya, atau zoom masuk ke tempat lain"
KOTA_MIN = 12              # peta regional (span <= 24 derajat)
SPAN_REGIONAL = 24
SUNGAI = ("Tigris", "Euphrates", "Karkheh", "Nile", "Volga", "Danube", "Yangtze",
          "Yellow River", "Red River", "Indus", "Ganges", "Oxus", "Don", "Vistula")
KATA_AIR = r"\b(water|river|canals?|banks?|flood(?:ed)?)\b"
KATA_GERAK = r"\b(march(?:ed|ing)?|rode|army|armies|advanced|invaded|moved (?:east|west|north|south))\b"


def _sungai_di(teks):
    return [n for n in SUNGAI if re.search(r"\b%s\b" % n, teks or "")]


def peta_dasar(b):
    return b.get("peran") == "peta" and bool(b.get("panel")) \
        and (b.get("zoom") or {}).get("jenis", "kontinu") == "kontinu"


def periksa_beat(b, sebelum=None, cek=None):
    """[(aturan, sebab)] untuk satu beat; `sebelum` = beat sebelumnya,
    `cek` = aturan khusus episode (bawaan: episode 2)."""
    cek = aturan_episode({}) if cek is None else cek
    bbox_jalan = cek.get("bbox_jalan")  # cakupan lapis jalan yang ada
    out = []
    ada = lambda a, s: out.append((a, s))
    vo = b.get("vo") or ""
    ref = str(b.get("aset_ref") or "")
    if b.get("peran") == "still" and "kartu-mendatar" in ref:
        ada("kartu-bergerak", "kartu tokoh dipasang sebagai still diam; pakai kartu.transisi")
    kp = b.get("kartu_peta")
    if kp and kp.get("kota") and not (b.get("jalan") or {}).get("sorot"):
        ada("sorot", "kartu di peta di %s tanpa jalan yang disorot" % kp["kota"])
    if (b.get("kartu") or {}).get("varian") == "scroll" \
            and not (b["kartu"].get("deskripsi") or {}).get("sumber"):
        ada("data-bersumber", "gulungan data tanpa sumber")
    if not peta_dasar(b):
        return out
    spans = [p.get("span_deg") for p in b.get("panel") or [] if p.get("span_deg")]
    ke = (b.get("zoom") or {}).get("ke") or (min(spans) if spans else None)
    pins = b.get("pin") or []
    labels = b.get("labels") or []
    if ke and ke <= SPAN_REGIONAL and len(pins) < KOTA_MIN:
        ada("kota", "%d kota, minimal %d" % (len(pins), KOTA_MIN))
    pusat = next((p for p in pins if p.get("teks") == (b.get("data_blok") or {}).get("subjek_kota")), None)
    if ke and ke <= 40 and pusat and bbox_jalan and not b.get("jalan"):
        x, y = pusat["lonlat"]
        w, s, e, n = bbox_jalan
        if w <= x <= e and s <= y <= n:
            ada("jalan", "peta di wilayah berdata jalan tanpa lapis jalan")
    nama = " ".join(str(l.get("teks")) for l in labels if l.get("kelas") == "sungai")
    if _sungai_di(vo) and not (b.get("data_blok") or {}).get("label_alam"):
        ada("sungai-menyala", "sungai disebut tetapi label_alam mati, jadi tidak menyala")
    for n in _sungai_di(vo):
        if n not in nama:
            ada("sungai", "%s disebut narasi, tidak dinamai di peta" % n)
    wil_sungai = (b.get("data_blok") or {}).get("sungai_wajib")
    if re.search(KATA_AIR, vo, re.I) and wil_sungai and not _sungai_di(vo) \
            and not (b.get("sungai_sorot") or b.get("sungai_padam")):
        ada("sungai-menyala", "narasi bicara air, tidak ada sungai_sorot/sungai_padam")
    for l in labels:
        bn = l.get("banner_nama") or {}
        pihak = (cek.get("banner_nama_wajib") or {}).get(l.get("teks"))
        if pihak and bn.get("party") != pihak:
            ada("banner-nama", "%s tanpa lambang" % l.get("teks"))
    if ke and ke >= 40 and re.search(KATA_GERAK, vo, re.I) and not (b.get("jejak") or any(p.get("jejak") for p in b.get("pasukan") or [])):
        ada("banner-kain", "pasukan bergerak di peta lebar tanpa banner kain (jejak)")
    wf = b.get("world_furniture") or {}
    if wf.get("label-samudra") and not wf.get("label_samudra"):
        ada("samudra", "label_samudra kosong")
    if sebelum is not None and peta_dasar(sebelum) \
            and (b.get("transisi_masuk") or {}).get("jenis") != "zoom-kontinu":
        ada("transisi", "peta sesudah peta masuk dengan cut, bukan zoom-kontinu")
    return out


def dikecualikan(plan):
    """[(kode, aturan, alasan)] pengecualian beralasan: dilaporkan, bukan disembunyikan."""
    return [(b.get("kode"), a, s) for b in plan.get("beats") or []
            for a, s in (b.get("pengecualian_model") or {}).items() if s]


def periksa(plan):
    """[(kode, aturan, sebab)] untuk satu plan, pengecualian beralasan dibuang."""
    out, sebelum, cek = [], None, aturan_episode(plan)
    for b in plan.get("beats") or []:
        kecuali = b.get("pengecualian_model") or {}
        if kecuali.get("transisi") == ALASAN_TRANSISI_OTOMATIS and sebelum is not None \
                and sebelum.get("panel") and b.get("panel") \
                and b["panel"][0].get("base_ref") == sebelum["panel"][-1].get("base_ref"):
            kecuali = dict(kecuali, transisi=None)  # alasannya tidak benar
        out += [(b.get("kode"), a, s) for a, s in periksa_beat(b, sebelum, cek) if not kecuali.get(a)]
        sebelum = b
    return out


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    total = 0
    for f in argv:
        plan = json.loads(Path(f).read_text(encoding="utf-8"))
        hasil, kecuali = periksa(plan), dikecualikan(plan)
        total += len(hasil)
        print("== %s: %d pelanggaran, %d dikecualikan" % (Path(f).name, len(hasil), len(kecuali)))
        for k, a, s in kecuali:
            print("%s (dikecualikan %s) %s" % (k, a, s))
        for k, a, s in hasil:
            print("%s [%s] %s" % (k, a, s))
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
