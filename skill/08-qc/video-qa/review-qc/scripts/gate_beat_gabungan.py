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
from gate_aturan import cek_beat_aturan, _frame_km  # noqa: E402
sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
    "03-raw-asset", "environment", "creator", "scripts")))
from model_30s import (FRAME_KM_KAYA,  # noqa: E402
                       WASH_TAMPIL_PENUH_MIN_DETIK, cek_sorot_kota)

DIBAWA_ADAPTER = ("inventaris_aset", "sfx", "sfx_alasan_tanpa")


# Kunci deklarasi_model_30s yang diganti/diperiksa dengan ukuran render.
TERUKUR = ("jalan_tampil", "jumlah_label", "wash_reveal",
           "hold_nonwash_sebelum_reveal_detik",
           "hold_wash_sesudah_reveal_detik", "marker_kota")
HOLD_NONWASH_MIN, HOLD_WASH_MIN = 0.4, 0.4  # batas bawah model_30s
SATU_FRAME = 1 / 24 + 0.001


def ukur(m, deklarasi):
    """(nilai, temuan, tak): nilai deklarasi_model_30s hasil ukur,
    [(gate, pesan)] pelanggaran dari render, dan yang tidak terukur."""
    nilai, temuan, tak = {}, [], []
    info = (deklarasi or {}).get("info_perubahan") or []
    if not info:
        return nilai, temuan, tak

    # subtitle: kotak yang benar-benar digambar
    piksel = [i.get("metadata_piksel") for _t, i in info]
    if any(p and (p.get("elemen") or {}).get("subtitle")
           and not i.get("mode_uji") for p, (_t, i) in zip(piksel, info)):
        temuan.append(("lima_vonis", "subtitle tergambar terbakar di "
                       "segmen 05 tanpa mode_uji"))
    elif not all(piksel):
        tak.append("subtitle terbakar")

    _wash(m, info, temuan, tak)

    dm = m.get("deklarasi_model_30s")
    if not isinstance(dm, dict):
        return nilai, temuan, tak
    km = _frame_km(m, {})
    diam = [i for _t, i in info if i.get("bergerak") is False]
    if km is not None:
        kelas = [i for i in diam if i.get("frame_km_nominal") is not None
                 and (i["frame_km_nominal"] < FRAME_KM_KAYA)
                 == (km < FRAME_KM_KAYA)]
    else:
        kelas = []
    if kelas and all("jalan_piksel" in i for i in kelas):
        nilai["jalan_tampil"] = any(i["jalan_piksel"] > 0 for i in kelas)
    else:
        tak.append("jalan_tampil")
    if km is None or km < FRAME_KM_KAYA:
        if kelas and all("jumlah_label_digambar" in i for i in kelas):
            nilai["jumlah_label"] = min(
                i["jumlah_label_digambar"] for i in kelas)
        else:
            tak.append("jumlah_label")
    kota = [i for i in diam if i.get("label_kota")]
    if not diam or any("jumlah_pin" not in i for i in kota):
        tak.append("pin kota")
    elif kota and not any(i["jumlah_pin"] for i in kota):
        temuan.append(("model_30s", "nama kota tergambar tetapi nol pin "
                       "kota di seluruh frame diam"))
    return nilai, temuan, tak


def _wash(m, info, temuan, tak):
    """Waktu tahan wash dari alpha_wash per perubahan frame."""
    negara = list(dict.fromkeys(
        n for _t, i in info for n in (i.get("alpha_wash") or {})))
    if m.get("areas") and not negara:
        tak.append("lama tahan wash")
    hanyut = (m.get("zoom") or {}).get("hanyut_sampai_detik")
    gerak = [n for n, (_t, i) in enumerate(info) if i.get("bergerak")]
    # settle = frame pertama e=1 sesudah kamera mulai bergerak
    settle = next((t for t, i in info[gerak[0]:]
                   if i.get("e", 0) >= 1.0), None) if gerak else None
    for n in negara:
        deret = [(t, (i.get("alpha_wash") or {}).get(n, 0.0), i)
                 for t, i in info]
        muncul = next((k for k, x in enumerate(deret) if x[1] > 0), None)
        penuh = next((k for k, x in enumerate(deret) if x[1] >= 0.999),
                     None)
        if muncul:  # 0/None: sambungan beat lalu atau tidak tampil
            t, _a, i = deret[muncul]
            if gerak and not hanyut and i.get("bergerak"):
                temuan.append(("model_30s", "wash %s muncul detik %.2f "
                               "saat kamera masih bergerak" % (n, t)))
            elif settle is None or hanyut:
                tak.append("tahan non-wash %s" % n)
            elif t - settle < HOLD_NONWASH_MIN - SATU_FRAME:
                temuan.append(("model_30s", "tahan non-wash sebelum wash "
                               "%s hanya %.2f dtk (minimum %g)"
                               % (n, t - settle, HOLD_NONWASH_MIN)))
        else:
            tak.append("tahan non-wash %s" % n)
        turun = None if penuh is None else next(
            (x[0] for x in deret[penuh:] if x[1] < 0.999), None)
        if not muncul or turun is None:
            tak.append("tahan wash %s" % n)
            continue
        lama = turun - deret[penuh][0]
        minimum = max(HOLD_WASH_MIN, WASH_TAMPIL_PENUH_MIN_DETIK)
        if lama < minimum - SATU_FRAME:
            temuan.append(("lima_vonis", "wash %s penuh hanya %.2f dtk "
                           "(minimum %g)" % (n, lama, minimum)))


def gabung(plan_beat, beat_adapter, deklarasi=None):
    m = dict(plan_beat)
    sek = beat_adapter.get("sekuens") or {}
    for k in ("panel", "labels", "pin", "pemetaan_span",
              "world_furniture", "subtitle_kartu", "data_blok",
              "areas", "zoom"):
        if k in ("areas", "zoom") and k in m:
            continue
        if k in sek:
            m[k] = sek[k]
    info = (deklarasi or {}).get("info_perubahan") or []
    tepi = [i[1]["tepi_panel"] for i in info if i[1].get("tepi_panel")]
    if tepi:
        buruk = max(tepi, key=lambda t: t["maks_gradien_coverage"])
        m["tepi_panel"] = {k: buruk[k] for k in (
            "maks_gradien_coverage", "ambang_gradien_coverage", "status")}
    nilai = ukur(m, deklarasi)[0]
    if nilai:
        m["deklarasi_model_30s"] = dict(m["deklarasi_model_30s"], **nilai)
    return m


def tidak_diperiksa(plan_beat, beat_adapter):
    """Kunci deklarasi_model_30s yang tetap hanya tulisan."""
    dm = dict(plan_beat, **{k: v for k, v in beat_adapter.items()
                            if k == "deklarasi_model_30s"}
              ).get("deklarasi_model_30s")
    return sorted(set(dm) - set(TERUKUR)) if isinstance(dm, dict) else []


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


def periksa(plan_beat, beat_adapter, deklarasi=None, plan=None):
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
    gab = gabung(plan_beat, beat_adapter, deklarasi)
    out += [(g, "%s: %s" % (plan_beat.get("kode"), p))
            for g, p in ukur(gab, deklarasi)[1]]
    # beat adapter ikut memakai nilai terukur, bukan tulisannya
    nilai = ukur(gab, deklarasi)[0]
    adapter = beat_adapter
    if nilai and isinstance(beat_adapter.get("deklarasi_model_30s"), dict):
        adapter = dict(beat_adapter, deklarasi_model_30s=dict(
            beat_adapter["deklarasi_model_30s"], **nilai))
    out += cek_beat_aturan(adapter, plan=plan)
    out += cek_beat_aturan(gab, plan=plan)
    return list(dict.fromkeys(out))


def tak_diukur(plan_beat, deklarasi, beat_adapter=None):
    """Alasan cek berbasis render tidak bisa dijalankan; None bila bisa."""
    if deklarasi is None:
        return "tanpa deklarasi render (cue SFX, sorot kota, tepi panel)"
    if ((plan_beat.get("sfx") or {}).get("direncanakan")
            and deklarasi.get("cue_sfx") is None):
        return "deklarasi render tanpa cue_sfx (cue SFX plan)"
    tak = ukur(gabung(plan_beat, beat_adapter or {}, deklarasi),
               deklarasi)[2]
    if tak:
        return "tidak terukur dari render: " + ", ".join(dict.fromkeys(tak))
    return None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", required=True)
    ap.add_argument("--beat", action="append", required=True)
    ap.add_argument("--deklarasi", action="append", default=[])
    a = ap.parse_args(argv)
    isi_plan = json.load(open(a.plan, encoding="utf-8"))
    plan = {b["kode"]: b for b in isi_plan["beats"]}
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
        temuan = periksa(plan[kode], b, dek.get(kode), isi_plan)
        total += len(temuan)
        print("%s temuan %d" % (kode, len(temuan)))
        for g, m in temuan:
            print("  - %s: %s" % (g, m))
        tulisan = tidak_diperiksa(plan[kode], b)
        if tulisan:
            print("  DEKLARASI, TIDAK DIPERIKSA %s: %s"
                  % (kode, ", ".join(tulisan)))
        alasan = tak_diukur(plan[kode], dek.get(kode), b)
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
