#!/usr/bin/env python3
"""gvo_check.py — automatic items of gate G-VO over vo-manifest.json plus the VO folder. Manual items (pronunciation ASR, Skipper listening test) are never marked passed by this script. CLI flags are v1 tokens, unchanged."""
import argparse, hashlib, json, math, os, statistics, struct, sys, wave

GAGAL = []


def baris(status, teks):
    print(f"[{status}] {teks}")
    if status == "GAGAL":
        GAGAL.append(teks)


def main():
    ap = argparse.ArgumentParser(description="Pemeriksa G-VO over vo-manifest.json (produksi-vo)")
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--vo-dir", required=True)
    ap.add_argument("--jendela-film", help="target film duration window, seconds: 'min,max' (from script target ± tolerance)")
    ap.add_argument("--leksikon", help="lexicon-<series>.tsv file (canonical<TAB>tts_text<TAB>note)")
    ap.add_argument("--uji-dengar", help="3 line ids already listening-tested, e.g. S01,S24,S44")
    ap.add_argument("--pendengar", help="who listened (e.g. user)")
    a = ap.parse_args()

    m = json.load(open(a.manifest, encoding="utf-8"))
    # Adapter skema produksi (audit Duet 2026-12-15): manifest produksi memakai
    # baris[] {id,file,teks,durasi_dtk,onset_dtk}; skill memakai unit[].
    if "unit" not in m and isinstance(m.get("baris"), list):
        m = dict(m)
        m["unit"] = [{"id_baris": b.get("id"), "berkas": b.get("file"),
                      "teks_kanon": b.get("teks", ""), "durasi_dtk": b.get("durasi_dtk"),
                      "onset_dtk": b.get("onset_dtk"),
                      "jeda_sesudah_terukur": b.get("jeda_sesudah_terukur"),
                      "jeda_sesudah_rancang": b.get("jeda_sesudah_rancang"),
                      "laju_naskah": b.get("laju_naskah")} for b in m["baris"]]
    units = m["unit"]
    ag = m.get("agregat", {})
    ids = [u["id_baris"] for u in units]
    print(f"G-VO over {a.manifest}: {len(units)} unit")

    # 1. Kelengkapan + sha256
    cocok = 0
    for u in units:
        p = os.path.join(a.vo_dir, u["berkas"])
        if not os.path.exists(p):
            baris("GAGAL", f"kelengkapan: berkas hilang {u['berkas']}")
            continue
        if u.get("sha256") and hashlib.sha256(open(p, "rb").read()).hexdigest() != u["sha256"]:
            baris("GAGAL", f"sha256 tidak cocok: {u['berkas']}")
            continue
        cocok += 1
    if cocok == len(units):
        baris("LOLOS", f"kelengkapan & sha256: {cocok}/{len(units)} berkas cocok dengan manifest")

    # 2. Keseragaman format WAV
    fmt = set()
    for u in units:
        p = os.path.join(a.vo_dir, u["berkas"])
        if os.path.exists(p):
            w = wave.open(p, "rb")
            fmt.add((w.getframerate(), w.getnchannels(), w.getsampwidth()))
            w.close()
    if len(fmt) == 1:
        r, k, l = next(iter(fmt))
        baris("LOLOS", f"format seragam: {r} Hz, {k} kanal, {l * 8}-bit pada semua berkas")
    elif fmt:
        baris("GAGAL", f"format tidak seragam: {sorted(fmt)}")

    # 3. Pace terhadap target (agregat laju_naskah; per-unit hanya peringatan)
    # Basis DIUBAH Skipper 2026-12-11 08:27 (produksi-vo §9 butir 3 + §12):
    # yang diuji laju_naskah_agregat (kata_kanon ÷ durasi), BUKAN pace_agregat
    # (teks_tts) — tahun yang dieja mengembang kata_tts ~6%.
    laju_ag = ag.get("laju_naskah_agregat")
    pace_ag = ag.get("pace_agregat")
    target = (m.get("target_pace") or {}).get("nilai")
    pita = (m.get("target_pace") or {}).get("pita", 0.05)
    if laju_ag is not None:
        if target is None:
            baris("TERCATAT", f"laju_naskah agregat {laju_ag} kata/dtk (basis teks_kanon) — belum ada target; "
                              f"pace agregat {pace_ag} kata/dtk (basis teks_tts) hanya informatif")
        else:
            dev = abs(laju_ag - target) / target
            status = "LOLOS" if dev <= pita else "GAGAL"
            baris(status, f"laju_naskah agregat {laju_ag} vs target {target} kata/dtk (deviasi {dev * 100:.1f}%, pita ±{pita * 100:.0f}%) "
                          f"[pace agregat {pace_ag} basis teks_tts hanya informatif]")
        for u in units:
            if u.get("laju_naskah") and laju_ag and abs(u["laju_naskah"] - laju_ag) / laju_ag > 0.15:
                print(f"  [WARNING] laju_naskah unit {u['id_baris']} {u['laju_naskah']} deviates >15% from aggregate (natural variation possible; check mixed batch)")
    elif pace_ag is not None:
        baris("GAGAL", "laju_naskah_agregat tidak ada di manifest — manifest lama; tulis ulang dengan vo_manifest.py")

    # 4. Gerbang durasi total
    tot_bicara = ag.get("total_durasi_dtk")
    tot_jeda = ag.get("total_jeda_rancang_dtk", 0.0)
    minimum = ag.get("estimasi_durasi_film_minimum_dtk")
    if minimum is not None:
        if a.jendela_film:
            lo, hi = (float(x) for x in a.jendela_film.split(","))
            anggaran = (round(lo - minimum, 1), round(hi - minimum, 1))
            if anggaran[1] < 0:
                baris("GAGAL", f"durasi total: bicara {tot_bicara} + jeda rancang {tot_jeda} = {minimum} dtk sudah melewati jendela film {lo}-{hi} dtk "
                               f"sebelum waktu non-bicara apa pun — target durasi tidak tercapai pada pace terukur (laporkan; teks tidak diubah)")
            else:
                baris("LOLOS", f"durasi total: bicara {tot_bicara} + jeda rancang {tot_jeda} = {minimum} dtk; jendela film {lo}-{hi} dtk "
                               f"menyisakan anggaran non-bicara {anggaran[0]} s/d {anggaran[1]} dtk")
        else:
            baris("TERCATAT", f"durasi total: bicara {tot_bicara} + jeda rancang {tot_jeda} = {minimum} dtk (durasi film minimum); "
                              f"wpm_film batas atas {ag.get('estimasi_wpm_film_batas_atas')} — tanpa --jendela-film gerbang durasi tidak dinilai")

    # 5. Jeda tertulis tercatat dua sisi
    berpausa = [u for u in units if (u.get("jeda_sesudah_rancang") or 0) > 0]
    if all(u.get("jeda_sesudah_terukur") is not None for u in units):
        baris("LOLOS", f"jeda: {len(berpausa)} unit ber-jeda tertulis ({', '.join(u['id_baris'] + '=' + str(u['jeda_sesudah_rancang']) for u in berpausa)}); "
                       f"jeda_sesudah_terukur terisi pada semua unit (pengukuran rakitan menyusul di tahap rakitan)")
    else:
        baris("GAGAL", "jeda: ada unit tanpa jeda_sesudah_terukur")

    # 6. Leksikon — butir ASR, tidak pernah lolos otomatis
    if a.leksikon:
        entri = []
        for line in open(a.leksikon, encoding="utf-8"):
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and parts[0].strip():
                entri.append(parts[0].strip())
        kena = [u["id_baris"] for u in units if any(e.lower() in u["teks_kanon"].lower() for e in entri)]
        baris("MANUAL", f"leksikon: {len(entri)} entri; unit memuat entri: {', '.join(kena) if kena else 'tidak ada'} — "
                        f"verifikasi lafal = ASR tingkat kata pada unit itu + konfirmasi; catat hasilnya di log produksi (target 0 salah lafal)")
    else:
        baris("MANUAL", "leksikon: tidak ada berkas leksikon diteruskan — bila seri ini punya leksikon, jalankan ulang dengan --leksikon; verifikasi lafal tidak dinilai di sini")

    # 7. Uji dengar user — butir manusia
    if a.uji_dengar and a.pendengar:
        sampel = [s.strip() for s in a.uji_dengar.split(",") if s.strip()]
        if len(sampel) == 3 and sampel[0] == ids[0] and sampel[-1] == ids[-1]:
            baris("LOLOS", f"uji dengar oleh {a.pendengar}: {', '.join(sampel)} (awal, tengah/klimaks, akhir)")
        else:
            baris("GAGAL", f"uji dengar tidak sah: harus 3 unit termasuk unit pertama ({ids[0]}) dan terakhir ({ids[-1]}); diterima: {sampel}")
    else:
        berpausa_sorted = sorted(berpausa, key=lambda u: (-u["jeda_sesudah_rancang"], ids.index(u["id_baris"])))
        klimaks = next((u["id_baris"] for u in berpausa_sorted if u["id_baris"] != ids[-1]), ids[len(ids) // 2])
        baris("MENUNGGU", f"uji dengar user pada 3 unit BELUM tercatat — saran sampel: {ids[0]} (awal), {klimaks} (klimaks/jeda terbesar), {ids[-1]} (akhir). "
                          f"Setelah user mendengar, jalankan ulang dengan --uji-dengar {ids[0]},{klimaks},{ids[-1]} --pendengar user")

    # 8. Identitas batch + log retake (rekomendasi pengayaan 2026-12-25, TEST)
    batch = m.get("batch") or {}
    unit_batches = {u.get("batch_id") for u in units if u.get("batch_id")}
    if not batch.get("batch_id"):
        baris("TERCATAT", "batch: manifest tanpa identitas batch (manifest lama) — tulis ulang dengan vo_manifest.py --batch-id")
    elif len(unit_batches) > 1:
        baris("GAGAL", f"batch campuran: unit dari batch {sorted(unit_batches)} dalam satu manifest")
    else:
        retakes = batch.get("retake_log") or []
        baris("LOLOS", f"batch {batch['batch_id']} ({batch.get('tanggal')}, speed {batch.get('speed')}); "
                       f"retake tercatat: {len(retakes)}"
                       + (f" ({', '.join(r.get('id_baris', '?') for r in retakes)})" if retakes else ""))

    # 9. Lajur normalisasi per unit + statistik jeda/onset (TEST 2026-12-25).
    # rms_dbfs = proksi lajur, bukan LUFS terintegrasi; master loudnorm milik
    # assembly. Di luar ±0,5 dB dari median batch = WARNING, bukan FAIL.
    rms_units = []
    for u in units:
        rms = u.get("rms_dbfs")
        if rms is None:
            p = os.path.join(a.vo_dir, u["berkas"])
            if os.path.exists(p):
                w = wave.open(p, "rb")
                n, kanal, lebar = w.getnframes(), w.getnchannels(), w.getsampwidth()
                raw = w.readframes(n) if lebar == 2 else b""
                w.close()
                if lebar == 2 and n:
                    semua = struct.unpack(f"<{n * kanal}h", raw)
                    r = math.sqrt(sum(x * x for x in semua) / len(semua)) / 32768.0
                    rms = round(20 * math.log10(r), 2) if r else None
        if rms is not None:
            rms_units.append((u["id_baris"], rms))
    if rms_units:
        median_rms = statistics.median(r for _, r in rms_units)
        luar = [(i, r) for i, r in rms_units if abs(r - median_rms) > 0.5]
        baris("TERCATAT", f"lajur normalisasi [TEST]: median rms {median_rms:.2f} dBFS, "
                          f"{len(rms_units) - len(luar)}/{len(rms_units)} unit dalam ±0,5 dB")
        for i, r in luar:
            print(f"  [WARNING] unit {i} rms {r:.2f} dBFS menyimpang {r - median_rms:+.2f} dB dari median batch (cek batch campuran/retake)")
    tails = [u["jeda_sesudah_terukur"] for u in units if u.get("jeda_sesudah_terukur") is not None]
    spans = [(u["offset_dtk"] - u["onset_dtk"], u["durasi_dtk"]) for u in units
             if u.get("onset_dtk") is not None and u.get("offset_dtk") is not None and u.get("durasi_dtk")]
    if tails:
        panjang = [units[i]["id_baris"] for i, t in enumerate(
            [u.get("jeda_sesudah_terukur") for u in units]) if t is not None and t >= 1.5]
        rasio = (f"; rasio bicara {100 * sum(s for s, _ in spans) / sum(d for _, d in spans):.0f}%"
                 if spans else "")
        baris("TERCATAT", f"statistik jeda ekor terukur: n={len(tails)} median {statistics.median(tails):.3f} dtk "
                          f"maks {max(tails):.3f} dtk; ekor ≥1,5 dtk: {', '.join(panjang) if panjang else 'tidak ada'}{rasio}")

    # 13. Audit hening sejenis berurutan [TEST 2026-12-25, beegnyc trial
    # proposal]: >=3 jeda terarah berurutan satu jeda_jenis = WARNING;
    # jeda terarah tanpa jenis/fungsi tercatat = WARNING, bukan FAIL.
    run_jenis, run_ids = None, []
    def tutup_run():
        if run_jenis and len(run_ids) >= 3:
            print(f"  [WARNING] hening sejenis berurutan: {len(run_ids)} jeda '{run_jenis}' "
                  f"pada {', '.join(run_ids)} (audit ritme, bukan gerbang)")
    for u in units:
        jenis = u.get("jeda_jenis") if (u.get("jeda_sesudah_rancang") or 0) > 0 else None
        if jenis and jenis == run_jenis:
            run_ids.append(u["id_baris"])
        else:
            tutup_run()
            run_jenis, run_ids = jenis, [u["id_baris"]] if jenis else []
    tutup_run()
    tak_tercatat = [u["id_baris"] for u in units
                    if (u.get("jeda_sesudah_rancang") or 0) > 0
                    and not (u.get("jeda_jenis") and u.get("jeda_fungsi"))]
    if berpausa:
        baris("TERCATAT", "jeda terarah jenis/fungsi [TEST]: "
              + (f"belum tercatat pada {', '.join(tak_tercatat)}" if tak_tercatat
                 else "tercatat pada semua unit ber-jeda"))

    print()
    if GAGAL:
        print(f"G-VO: FAIL on {len(GAGAL)} automatic items.")
        return 1
    print("G-VO: all AUTOMATIC items pass/recorded. Full G-VO still waits on the MANUAL/PENDING items above (Skipper ear decides).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
