#!/usr/bin/env python3
"""Periksa campuran musik dan efek dari angka, bukan dari telinga.

Dua cara pakai:

    # klip apa pun: hening digital = klip belum bersuara lengkap
    python3 suara_check.py --klip klip.mp4

    # hasil campur_suara.py / assemble_ep2.py, lengkap per frasa
    python3 suara_check.py --klip klip.mp4 --campur <folder stem> \\
        --peta peta-suara.json [--baris 28] [--laporan hasil.json]

FAIL:
- tidak ada musik padahal tidak ada keputusan Gate 0 tertulis di peta
  ("tanpa_musik": "<alasan>");
- hening digital (di bawah -80 dBFS) 0,5 detik atau lebih [LOCKED:
  hening digital dilarang; ambang 0,5 detik TEST];
- narator kurang dari 6 LU di atas musik+ruang di satu frasa [LOCKED];
- musik masih terdengar di cue hening (kurang dari 25 LU di bawah
  suara narator) [TEST];
- bunyi klik di tepi cue [TEST];
- keras suara akhir di luar -16 +/- 0,5 LUFS atau puncak di atas
  -1,0 dBTP [LOCKED, milik 07];
- baris tabel narasi yang tidak punya adegan, atau cue musik tanpa
  adegan;
- musik tidak mengalir [TEST 2026-12-29]: lebih dari 2 lagu per blok,
  lebih dari 1 potongan per menit (paling sedikit boleh 2), dua potongan
  berdekatan tanpa silang 3 detik, fade masuk di bawah 1,5 atau keluar
  di bawah 2 detik, tepi potongan lebih dari 1 detik dari batas frasa
  lagunya, atau volume digerakkan lebih dari 4 dB per detik;
- efek tanpa `pemicu` tertulis, yaitu sumbernya di gambar atau cerita.
WARN: narator kurang dari 10 LU di atas musik (usulan batas nyaman).

Yang TIDAK dibuktikan: rasa. Lulus di sini bukan izin pakai; uji dengar
Skipper (G-HUMAN) tetap wajib. Exit 0 lulus, 1 FAIL, 2 tidak bisa jalan.
"""
import argparse, json, pathlib, sys

import numpy as np

SKILL = pathlib.Path(__file__).resolve().parents[4]
sys.path.insert(0, str(SKILL / "07-assembly" / "assembly-and-delivery"
                       / "creator" / "scripts"))
import campur_suara as cs  # noqa: E402

HENING_DBFS, HENING_S = -80.0, 0.5
KERAS_LU, NYAMAN_LU = 6.0, 10.0
HENING_LU = 25.0
# Musik mengalir [TEST, menunggu telinga Skipper]
LAGU_MAKS, SILANG_S, BERDEKATAN_S = 2, 3.0, 2.0
MASUK_MIN_S, KELUAR_MIN_S, FRASA_S, GERAK_DB = 1.5, 2.0, 1.0, 4.0


def hening_digital(x):
    """[(mulai, selesai)] detik, semua kanal di bawah ambang."""
    k = 480
    m = len(x) // k
    p = np.abs(x[:m * k]).reshape(m, -1).max(1) < 10 ** (HENING_DBFS / 20)
    hasil, i = [], 0
    while i < m:
        if p[i]:
            j = i
            while j < m and p[j]:
                j += 1
            if (j - i) / 100 >= HENING_S:
                hasil.append((round(i / 100, 2), round(j / 100, 2)))
            i = j
        else:
            i += 1
    return hasil


def klik(x, t):
    """Lonjakan antarsampel di tepi cue dibanding sekitarnya."""
    d = np.abs(np.diff(x.mean(1), 2))
    i = int(t * cs.SR)
    tepi = d[max(0, i - 240):i + 240]
    dekat = d[max(0, i - 9600):i + 9600]
    if not len(tepi) or not len(dekat):
        return 0.0
    biasa = np.percentile(dekat, 99.5) + 10 ** (-70 / 20)
    return float(tepi.max() / biasa)


def mengalir(cue, menit):
    """(gagal, ukuran) untuk kehalusan perpindahan musik."""
    g = []
    lagu = {c["aset"] for c in cue}
    boleh = max(2, round(menit))
    if len(lagu) > LAGU_MAKS:
        g.append(f"{len(lagu)} lagu dalam satu blok, paling banyak "
                 f"{LAGU_MAKS}")
    if len(cue) > boleh:
        g.append(f"{len(cue)} potongan musik dalam {menit:.1f} menit, "
                 f"paling banyak {boleh}")
    silang = []
    for c, d in zip(cue, cue[1:]):
        lebih = c["selesai_s"] - d["mulai_s"]
        if lebih > -BERDEKATAN_S:
            silang.append(round(lebih, 1))
            if lebih < SILANG_S:
                g.append(f"{c['id']} ke {d['id']}: silang {lebih:.1f} "
                         f"detik, paling sedikit {SILANG_S:.0f}")
    gerak = 0.0
    for c in cue:
        awal = c["mulai_s"] < 0.1 and c["dari_berkas_s"] < 3
        if c["masuk_s"] < MASUK_MIN_S and not awal:
            g.append(f"{c['id']} masuk {c['masuk_s']} detik, paling "
                     f"sedikit {MASUK_MIN_S}")
        if c["keluar_s"] < KELUAR_MIN_S:
            g.append(f"{c['id']} keluar {c['keluar_s']} detik, paling "
                     f"sedikit {KELUAR_MIN_S}")
        for sisi, q in zip(("awal", "akhir"), c["ke_batas_frasa_s"]):
            tepi_klip = sisi == "akhir" and \
                c["selesai_s"] >= menit * 60 - 0.1
            if sisi == "awal" and c["mulai_s"] < 0.1:
                continue            # awal klip, sama dengan akhir klip
            if q > FRASA_S and not (sisi == "awal" and awal) \
                    and not tepi_klip:
                g.append(f"{c['id']} {sisi}: {q} detik dari batas frasa "
                         "lagunya (06 ukur_lagu.py)")
        v = np.array(c["gain_db"])
        if len(v) > 5:
            m = float(np.abs(v[5:] - v[:-5]).max())
            gerak = max(gerak, m)
            if m > GERAK_DB:
                g.append(f"{c['id']}: volume bergerak {m:.1f} dB per "
                         f"detik, paling banyak {GERAK_DB:.0f}")
    return g, {"lagu": len(lagu), "potongan": len(cue),
               "silang_s": silang, "gerak_maks_db_per_s": round(gerak, 1)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--klip", required=True)
    ap.add_argument("--campur", help="folder stem + laporan-campur.json")
    ap.add_argument("--peta")
    ap.add_argument("--baris", type=int,
                    help="jumlah baris tabel narasi blok ini")
    ap.add_argument("--laporan")
    a = ap.parse_args()
    if bool(a.campur) != bool(a.peta):
        print("cannot run: --campur dan --peta dipakai bersama")
        return 2
    gagal, ingat, lap = [], [], {}
    try:
        akhir = cs.muat(a.klip)
        I, tp = cs.ukur(a.klip)
    except (cs.Tolak, TypeError) as e:
        print(f"FAIL klip tidak punya audio yang terbaca: {e}")
        return 1
    diam = hening_digital(akhir)
    lap.update(lufs=I, dbtp=tp, hening_digital=diam)
    if diam:
        gagal.append(f"hening digital di {len(diam)} tempat, total "
                     f"{sum(b - c for c, b in diam):.1f} detik: "
                     + ", ".join(f"{c}-{b}" for c, b in diam[:6])
                     + "; klip ini belum bersuara lengkap: tutup celahnya "
                     "dengan musik (output-contract bagian 5)")
    if abs(I - cs.TARGET_LUFS) > 0.5:
        gagal.append(f"keras suara {I} LUFS, harus -16 +/- 0,5")
    if tp > -1.0:
        gagal.append(f"puncak {tp} dBTP, paling tinggi -1,0")
    if a.campur:
        d = pathlib.Path(a.campur)
        L = json.loads((d / "laporan-campur.json").read_text("utf-8"))
        peta = json.loads(pathlib.Path(a.peta).read_text("utf-8"))
        vo, bed, room, sfx = (cs.muat(d / f"{s}.wav") for s in
                              ("vo_stem", "bed_stem", "room_stem",
                               "sfx_stem"))
        pv, pb, pa = (cs.daya_k(x) for x in (vo, bed, bed + room))
        ref = cs.lufs_terpadu(pv)
        ada = cs.lufs(pb) > ref - 30
        lap["musik_terdengar_persen"] = round(100 * float(ada.mean()), 1)
        if not peta.get("musik") or not ada.any():
            if len(str(peta.get("tanpa_musik", "")).strip()) < 10:
                gagal.append("tidak ada musik, dan peta tidak menulis "
                             "alasan \"tanpa_musik\" (Gate 0)")
        jarak = []
        for f in L["frasa"]:
            i, j = int(f["mulai_s"] * 100), int(f["selesai_s"] * 100) + 1
            j = min(j, len(pv))
            v = float(cs.lufs(pv[i:j].mean()))
            m = float(cs.lufs(pa[i:j].mean()))
            jarak.append({"baris": f["baris"], "mulai_s": f["mulai_s"],
                          "teks": f["teks"][:60], "vo_lufs": round(v, 1),
                          "musik_lufs": round(m, 1),
                          "jarak_lu": round(v - m, 1)})
        lap["jarak_per_frasa"] = jarak
        xs = np.array([q["jarak_lu"] for q in jarak])
        bunyi = xs[xs < 25]
        if len(bunyi):
            lap["jarak_ringkas"] = {
                "min": float(bunyi.min()),
                "p10": round(float(np.percentile(bunyi, 10)), 1),
                "median": round(float(np.median(bunyi)), 1),
                "frasa_bermusik": len(bunyi), "frasa": len(xs)}
        for q in jarak:
            if q["jarak_lu"] < KERAS_LU:
                gagal.append(f"narator hanya {q['jarak_lu']} LU di atas "
                             f"musik di {q['baris']} \"{q['teks']}\"")
            elif q["jarak_lu"] < NYAMAN_LU - 0.3:
                ingat.append(f"{q['jarak_lu']} LU di {q['baris']} "
                             f"\"{q['teks']}\"")
        celah = []
        for f, g in zip(L["frasa"], L["frasa"][1:]):
            if g["mulai_s"] - f["selesai_s"] >= cs.CELAH_MIN_S:
                i = int(f["selesai_s"] * 100) + 15
                j = int(g["mulai_s"] * 100) - 10
                celah.append({"mulai_s": f["selesai_s"],
                              "lama_s": round(g["mulai_s"]
                                              - f["selesai_s"], 2),
                              "musik_dari_narator_lu": round(float(
                                  cs.lufs(pb[i:j].mean())) - ref, 1)})
        lap["celah"] = celah
        for h in L["hening"]:
            i, j = int(h["mulai_s"] * 100), int(h["selesai_s"] * 100)
            m = float(cs.lufs(pb[i:j].mean())) - ref
            h["musik_dari_narator_lu"] = round(m, 1)
            if m > -HENING_LU:
                gagal.append(f"cue hening {h['id']} masih berisi musik "
                             f"({m:.1f} LU dari narator)")
        lap["hening"] = L["hening"]
        for c in L["cue"]:
            x = {"musik": bed, "ambience": room, "sfx": sfx}[c["jenis"]]
            for t in (c["mulai_s"], c["selesai_s"]):
                r = klik(x, t)
                if r > 12:
                    gagal.append(f"bunyi klik di {c['id']} detik {t} "
                                 f"({r:.0f} kali sekitarnya)")
        g, lap["mengalir"] = mengalir(
            [c for c in L["cue"] if c["jenis"] == "musik"],
            L["total_s"] / 60)
        gagal += g
        for c in peta.get("sfx", []):
            if len(str(c.get("pemicu", "")).strip()) < 5:
                gagal.append(f"efek {c['id']} tanpa pemicu di gambar atau "
                             "cerita")
        ids = {z["id"] for z in peta.get("adegan", [])}
        for c in peta.get("musik", []):
            if not set(c.get("adegan") or []) or \
                    not set(c["adegan"]) <= ids:
                gagal.append(f"cue {c['id']} tidak menunjuk adegan")
        if a.baris:
            isi = {b for z in peta["adegan"] for b in z["baris"]}
            kurang = sorted(set(range(1, a.baris + 1)) - isi)
            if kurang:
                gagal.append(f"baris tanpa adegan: {kurang}")
        ts = sorted(c["mulai_s"] for c in L["cue"] if c["jenis"] == "sfx")
        padat = max((sum(t <= u < t + 60 for u in ts) for t in ts),
                    default=0)
        lap["sfx"] = {"jumlah": len(ts), "terpadat_per_menit": padat}
        if peta.get("ruang") == "sintetis-uji":
            ingat.append("suara ruang masih sintetis: hanya boleh UJI")
    lap.update(gagal=gagal, ingat=ingat)
    if a.laporan:
        pathlib.Path(a.laporan).write_text(
            json.dumps(lap, indent=1, ensure_ascii=False) + "\n", "utf-8")
    for g in gagal:
        print("FAIL", g)
    for w in ingat:
        print("WARN", w)
    print("READ", json.dumps({k: lap[k] for k in
                              ("lufs", "dbtp", "musik_terdengar_persen",
                               "jarak_ringkas", "mengalir", "sfx")
                              if k in lap}))
    print("suara_check:", "FAIL" if gagal else
          "lulus angka; uji dengar Skipper belum")
    return 1 if gagal else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
