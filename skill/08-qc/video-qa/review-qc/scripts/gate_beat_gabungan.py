#!/usr/bin/env python3
"""Gate 08 atas beat LENGKAP: plan 04 + sekuens adapter + deklarasi render.

Beat keluaran adapter saja tidak membawa visual/frame_km, sehingga
sebagian besar cek_beat_aturan tidak berjalan (lulus kosong). Gate
dijalankan atas gabungan ketiganya; inventaris_aset/sfx wajib juga
ada di beat adapter (tidak hilang di jalan).

Pakai: gate_beat_gabungan.py --plan plan.json --beat beat-X.json
       [--deklarasi segmen-X.deklarasi.json] ... (pasangan per kode)

--beat menerima satu beat atau keluaran adapter {"beats": [...]}.
Beat tanpa deklarasi render, atau beat plan yang tidak diberikan
lewat --beat, = TIDAK DIUKUR (dilaporkan, bukan
lulus): exit 2 bila tidak ada temuan lain.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..",
    "creator", "scripts")))
from gate_aturan import cek_beat_aturan  # noqa: E402
sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
    "03-raw-asset", "environment", "creator", "scripts")))
from model_30s import cek_sorot_kota  # noqa: E402

DIBAWA_ADAPTER = ("inventaris_aset", "sfx", "sfx_alasan_tanpa")


def gabung(plan_beat, beat_adapter, deklarasi=None):
    m = dict(plan_beat)
    sek = beat_adapter.get("sekuens") or {}
    for k in ("panel", "labels", "pin", "pemetaan_span",
              "world_furniture", "subtitle_kartu", "data_blok"):
        if k in sek:
            m[k] = sek[k]
    info = (deklarasi or {}).get("info_perubahan") or []
    tepi = [i[1]["tepi_panel"] for i in info if i[1].get("tepi_panel")]
    if tepi:
        buruk = max(tepi, key=lambda t: t["maks_gradien_coverage"])
        m["tepi_panel"] = {k: buruk[k] for k in (
            "maks_gradien_coverage", "ambang_gradien_coverage", "status")}
    return m


def jalur_kamera_terukur(deklarasi, toleransi=2.0):
    """[pesan] dari posisi anchor yang benar-benar dipakai renderer
    (info_perubahan[].anchor_layar): jarak ke posisi akhir tidak boleh
    membesar. Tanpa deret = tidak ada yang bisa diukur."""
    deret = [(t, i["anchor_layar"]) for t, i in
             (deklarasi or {}).get("info_perubahan") or []
             if i.get("anchor_layar")]
    if len(deret) < 3:
        return []
    ax, ay = deret[-1][1]
    terdekat = None
    for t, (x, y) in deret:
        d = ((x - ax) ** 2 + (y - ay) ** 2) ** 0.5
        if terdekat is not None and d > terdekat + toleransi:
            return ["jalur kamera detik %.2f menjauh dari posisi tujuan "
                    "(%.0f px sesudah sempat %.0f px)" % (t, d, terdekat)]
        terdekat = d if terdekat is None else min(terdekat, d)
    return []


def periksa(plan_beat, beat_adapter, deklarasi=None):
    """[(gate, pesan)] temuan; kosong = lulus."""
    out = []
    for k in DIBAWA_ADAPTER:
        if k in plan_beat and plan_beat[k] != beat_adapter.get(k):
            out.append(("inventaris_aset" if k == "inventaris_aset"
                        else "sfx_terpasang",
                        "%s: %s plan tidak dibawa adapter ke beat"
                        % (plan_beat.get("kode"), k)))
    # cue plan wajib benar-benar ada di deklarasi render (bila dirender)
    cue_render = (deklarasi or {}).get("cue_sfx")
    for cue in ((plan_beat.get("sfx") or {}).get("direncanakan")
                or []) if cue_render is not None else []:
        if not any(c["jenis"] == cue.get("cue")
                   and abs(c["detik"] - cue.get("detik", -9)) <= 0.05
                   for c in cue_render):
            out.append(("sfx_terpasang",
                        "%s: cue %r detik %r tidak ada di deklarasi "
                        "render" % (plan_beat.get("kode"), cue.get("cue"),
                                    cue.get("detik"))))
    # highlighter kota besar diperiksa dari frame yang dirender
    labels = (beat_adapter.get("sekuens") or {}).get("labels")
    if deklarasi is not None and not deklarasi.get("info_perubahan") and any(
            str(x.get("kelas", "")).startswith("kota-") for x in labels or []):
        out.append(("sorot_kota", "%s: deklarasi render tanpa info_perubahan; "
                    "sorot kota dan tepi panel tidak terukur"
                    % plan_beat.get("kode")))
    for t, inf in (deklarasi or {}).get("info_perubahan") or []:
        _db = (beat_adapter.get("sekuens") or {}).get(
            "data_blok") or plan_beat.get("data_blok") or {}
        for pesan in cek_sorot_kota(
                labels, inf.get("label_kota"),
                inf.get("label_sorot"), _db.get("subjek_kota")):
            out.append(("sorot_kota", "%s: %s"
                        % (plan_beat.get("kode"), pesan)))
    out += [("jalur_kamera", "%s: %s" % (plan_beat.get("kode"), p))
            for p in jalur_kamera_terukur(deklarasi)]
    out += cek_beat_aturan(beat_adapter)
    out += cek_beat_aturan(gabung(plan_beat, beat_adapter, deklarasi))
    return list(dict.fromkeys(out))


def tak_diukur(plan_beat, deklarasi):
    """Alasan cek berbasis render tidak bisa dijalankan; None bila bisa."""
    if deklarasi is None:
        return "tanpa deklarasi render (cue SFX, sorot kota, tepi panel)"
    if ((plan_beat.get("sfx") or {}).get("direncanakan")
            and deklarasi.get("cue_sfx") is None):
        return "deklarasi render tanpa cue_sfx (cue SFX plan)"
    return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True)
    ap.add_argument("--beat", action="append", required=True)
    ap.add_argument("--deklarasi", action="append", default=[])
    a = ap.parse_args(argv)
    plan = {b["kode"]: b for b in json.load(open(a.plan, encoding="utf-8"))["beats"]}
    dek = {}
    for p in a.deklarasi:
        d = json.load(open(p, encoding="utf-8"))
        dek[d["kode"]] = d
    total, tak = 0, 0
    beats = []
    for p in a.beat:
        isi = json.load(open(p, encoding="utf-8"))
        beats += isi["beats"] if "beats" in isi else [isi]
    for b in beats:
        kode = b.get("kode")
        if kode not in plan:
            print("FAIL %s: beat tidak ada di plan" % kode)
            total += 1
            continue
        temuan = periksa(plan[kode], b, dek.get(kode))
        total += len(temuan)
        print("%s temuan %d" % (kode, len(temuan)))
        for g, m in temuan:
            print("  - %s: %s" % (g, m))
        alasan = tak_diukur(plan[kode], dek.get(kode))
        if alasan:
            tak += 1
            print("  TIDAK DIUKUR %s: %s" % (kode, alasan))
    # Beat plan yang tidak diberikan lewat --beat tidak boleh hilang
    # dari hitungan (R-41): laporan parsial bukan lulus.
    ada = {b.get("kode") for b in beats}
    for kode in plan:
        if kode not in ada:
            tak += 1
            print("TIDAK DIUKUR %s: beat plan tidak diberikan lewat "
                  "--beat" % kode)
    print("TOTAL %d TIDAK-DIUKUR %d" % (total, tak))
    return 1 if total else (2 if tak else 0)


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
