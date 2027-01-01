#!/usr/bin/env python3
"""gvo_check.py — automatic items of gate G-VO over vo-manifest.json plus the VO folder. Manual items (pronunciation ASR, Skipper listening test) are never marked passed by this script; [TEST] items 11-14 do not hold G-VO pending Skipper's verdict, item 15 is DEFERRED to 08-qc. CLI flags are v1 tokens, unchanged; new flags are additive."""
import argparse, hashlib, json, math, os, re, statistics, struct, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "creator", "scripts"))
import audio_vo  # noqa: E402
from vo_manifest import parse_naskah  # noqa: E402

GAGAL = []

# Directed-gap vocabulary [TEST 2026-12-25]; same normalisation as
# vo_manifest.py so older manifests with 'napas'/'Breathing' read true.
JENIS_SAH = {"breath", "silence", "curtain", "quote"}
FUNGSI_SAH = {"rest", "punch", "transition", "act_boundary"}
SINONIM_JENIS = {
    "napas": "breath", "nafas": "breath", "breathing": "breath",
    "hening": "silence", "diam": "silence", "senyap": "silence",
    "tirai": "curtain", "layar_gelap": "curtain", "blackout": "curtain",
    "kutipan": "quote", "quotation": "quote",
}
SINONIM_FUNGSI = {
    "istirahat": "rest",
    "pukulan": "punch",
    "transisi": "transition", "peralihan": "transition",
    "batas_babak": "act_boundary", "babak": "act_boundary",
}
WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)


def normalisasi_kosakata(nilai, sinonim):
    if nilai is None:
        return None
    v = re.sub(r"[\s\-]+", "_", str(nilai).strip().lower())
    return sinonim.get(v, v)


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
    ap.add_argument("--uji-dengar", help="listening-tested line ids, at least 3 incl. first and last, e.g. P01,B1-01,JN1")
    ap.add_argument("--pendengar", help="who listened: user or skipper (nobody else passes item 7)")
    ap.add_argument("--naskah", help="locked script path; its sha256 must match manifest naskah_sha256")
    ap.add_argument("--uji-pace", action="store_true",
                    help="pace-test run: item 3 without a target pace is recorded, not failed (never a full G-VO pass)")
    a = ap.parse_args()

    m = json.load(open(a.manifest, encoding="utf-8"))
    # Old production schema baris[] {id,file,teks,...}: FAIL, never a
    # silent pass. Units are still adapted below so the rest of the
    # report stays readable, but the gate exits 1.
    skema_lama = "unit" not in m and isinstance(m.get("baris"), list)
    if skema_lama:
        m = dict(m)
        m["unit"] = [{"id_baris": b.get("id"), "berkas": b.get("file"),
                      "teks_kanon": b.get("teks", ""), "durasi_dtk": b.get("durasi_dtk"),
                      "onset_dtk": b.get("onset_dtk"),
                      "jeda_sesudah_terukur": b.get("jeda_sesudah_terukur"),
                      "jeda_sesudah_rancang": b.get("jeda_sesudah_rancang"),
                      "laju_naskah": b.get("laju_naskah")} for b in m["baris"]]
    units = m.get("unit") or []
    ag = m.get("agregat", {})
    print(f"G-VO over {a.manifest}: {len(units)} unit")
    if skema_lama:
        baris("GAGAL", "manifest skema lama baris[] — tulis ulang dengan vo_manifest.py (unit[] + sha256 + batch)")
    if not units:
        baris("GAGAL", "manifest tanpa unit — gerbang tidak bisa hijau atas nol unit")
        print()
        print(f"G-VO: FAIL on {len(GAGAL)} automatic items.")
        return 1
    if a.naskah:
        import hashlib as _h
        sha_naskah = _h.sha256(open(a.naskah, "rb").read()).hexdigest()
        if m.get("naskah_sha256") and sha_naskah != m["naskah_sha256"]:
            baris("GAGAL", "naskah tidak cocok dengan naskah_sha256 manifest — manifest dari naskah lain/versi lain")
        elif not m.get("naskah_sha256"):
            baris("GAGAL", "manifest tanpa naskah_sha256 — tulis ulang dengan vo_manifest.py")
        else:
            baris("LOLOS", "naskah cocok dengan naskah_sha256 manifest")
    ids = [u["id_baris"] for u in units]
    if a.naskah:
        try:
            wajib = [r["id_baris"] for r in parse_naskah(a.naskah, 2.5)]
        except (Exception, SystemExit) as e:
            wajib = None
            baris("GAGAL", f"kelengkapan baris TIDAK DIUKUR: naskah tak terbaca ({e})")
        kurang = [i for i in wajib or [] if i not in ids]
        if kurang and not a.uji_pace:
            baris("GAGAL", f"{len(kurang)} baris naskah tidak ada di manifest: " + ", ".join(kurang[:20]))
        elif wajib == []:
            baris("GAGAL", "kelengkapan baris TIDAK DIUKUR: 0 baris terbaca dari naskah")
    elif not a.uji_pace:
        baris("GAGAL", "kelengkapan baris TIDAK DIUKUR: --naskah tidak diberikan")
    ganda = sorted({i for i in ids if ids.count(i) > 1})
    if ganda:
        baris("GAGAL", "id_baris ganda di manifest: " + ", ".join(ganda))
    if m.get("hanya_id"):
        if a.uji_pace:
            print(f"  [WARNING] manifest parsial --hanya-id ({len(units)} unit, uji pace) — bukan gerbang episode penuh")
        else:
            baris("GAGAL", "manifest parsial --hanya-id tanpa --uji-pace — manifest parsial tidak pernah lolos G-VO penuh")

    # 1. Kelengkapan + sha256 (sha kosong = GAGAL, bukan cocok)
    cocok = 0
    for u in units:
        p = os.path.join(a.vo_dir, u["berkas"]) if u.get("berkas") else None
        if not p or not os.path.exists(p):
            baris("GAGAL", f"kelengkapan: berkas hilang {u.get('berkas')}")
            continue
        if not u.get("sha256"):
            baris("GAGAL", f"sha256 kosong di manifest: {u['berkas']} — tulis ulang dengan vo_manifest.py")
            continue
        if hashlib.sha256(open(p, "rb").read()).hexdigest() != u["sha256"]:
            baris("GAGAL", f"sha256 tidak cocok: {u['berkas']}")
            continue
        cocok += 1
    if cocok == len(units):
        baris("LOLOS", f"kelengkapan & sha256: {cocok}/{len(units)} berkas cocok dengan manifest")

    # 2. Keseragaman format rekaman sumber
    fmt = set()
    for u in units:
        p = os.path.join(a.vo_dir, u["berkas"]) if u.get("berkas") else None
        if p and os.path.exists(p):
            w = audio_vo.buka(p)
            fmt.add((w.getframerate(), w.getnchannels(), w.getsampwidth()))
            w.close()
    if len(fmt) == 1:
        r, k, l = next(iter(fmt))
        baris("LOLOS", f"format seragam: {r} Hz, {k} kanal, {l * 8}-bit pada semua berkas")
    elif fmt:
        baris("GAGAL", f"format tidak seragam: {sorted(fmt)}")
    else:
        baris("GAGAL", "format rekaman tidak terbaca pada unit mana pun")

    # 3. Pace terhadap target (agregat laju_naskah; per-unit hanya peringatan)
    # Basis DIUBAH Skipper 2026-12-11 (vo-rules 'Pace'):
    # yang diuji laju_naskah_agregat (kata_kanon ÷ durasi), BUKAN pace_agregat
    # (teks_tts) — tahun yang dieja mengembang kata_tts ~6%.
    # Tanpa target pace butir ini GAGAL, kecuali run uji pace eksplisit
    # (--uji-pace); hijau tanpa target adalah hijau palsu.
    laju_ag = ag.get("laju_naskah_agregat")
    pace_ag = ag.get("pace_agregat")
    target = (m.get("target_pace") or {}).get("nilai")
    pita = (m.get("target_pace") or {}).get("pita", 0.05)
    if laju_ag is None:
        baris("GAGAL", "laju_naskah_agregat tidak ada di manifest — manifest lama; tulis ulang dengan vo_manifest.py")
    elif target is None:
        if a.uji_pace:
            baris("TERCATAT", f"laju_naskah agregat {laju_ag} kata/dtk (basis teks_kanon) — run uji pace (--uji-pace), "
                              f"belum ada target; ini bukan lolos G-VO penuh")
        else:
            baris("GAGAL", f"laju_naskah agregat {laju_ag} kata/dtk tanpa target pace — tetapkan --target-pace "
                           f"di vo_manifest.py, atau jalankan sebagai uji pace dengan --uji-pace")
    elif pita is None or pita <= 0 or pita > 0.05:
        baris("GAGAL", f"pita target pace tidak sah ({pita}) — pita terkunci ±5%; pita lebar karangan tidak meloloskan pace")
    elif not str((m.get("target_pace") or {}).get("asal") or "").strip():
        baris("GAGAL", "target pace tanpa asal (target_asal kosong) — target tanpa sumber vonis tidak dinilai")
    else:
        dev = abs(laju_ag - target) / target
        status = "TERCATAT" if a.uji_pace else ("LOLOS" if dev <= pita else "GAGAL")
        baris(status, f"laju_naskah agregat {laju_ag} vs target {target} kata/dtk (deviasi {dev * 100:.1f}%, pita ±{pita * 100:.0f}%) "
                      f"[pace agregat {pace_ag} basis teks_tts hanya informatif]")
    if laju_ag:
        for u in units:
            if u.get("laju_naskah") and abs(u["laju_naskah"] - laju_ag) / laju_ag > 0.15:
                print(f"  [WARNING] laju_naskah unit {u['id_baris']} {u['laju_naskah']} deviates >15% from aggregate (natural variation possible; check mixed batch)")

    # 4. Gerbang durasi total
    tot_bicara = ag.get("total_durasi_dtk")
    tot_jeda = ag.get("total_jeda_rancang_dtk", 0.0)
    minimum = ag.get("estimasi_durasi_film_minimum_dtk")
    if minimum is None:
        baris("GAGAL", "estimasi durasi film minimum tidak ada di manifest — manifest lama; tulis ulang dengan vo_manifest.py")
    elif a.jendela_film:
        try:
            lo, hi = (float(x) for x in a.jendela_film.split(","))
        except ValueError:
            sys.exit(f"--jendela-film harus 'min,max' angka, bukan {a.jendela_film!r}")
        anggaran = (round(lo - minimum, 1), round(hi - minimum, 1))
        if anggaran[1] < 0:
            baris("GAGAL", f"durasi total: bicara {tot_bicara} + jeda rancang {tot_jeda} + jeda antarunit {ag.get('total_jeda_antarunit_dtk', 0)} = {minimum} dtk sudah melewati jendela film {lo}-{hi} dtk "
                           f"sebelum waktu non-bicara apa pun — target durasi tidak tercapai pada pace terukur (laporkan; teks tidak diubah)")
        else:
            baris("LOLOS", f"durasi total: bicara {tot_bicara} + jeda rancang {tot_jeda} + jeda antarunit {ag.get('total_jeda_antarunit_dtk', 0)} = {minimum} dtk; jendela film {lo}-{hi} dtk "
                           f"menyisakan anggaran non-bicara {anggaran[0]} s/d {anggaran[1]} dtk")
    else:
        baris("TERCATAT", f"durasi total: bicara {tot_bicara} + jeda rancang {tot_jeda} + jeda antarunit {ag.get('total_jeda_antarunit_dtk', 0)} = {minimum} dtk (durasi film minimum); "
                          f"wpm_film batas atas {ag.get('estimasi_wpm_film_batas_atas')} — tanpa --jendela-film gerbang durasi tidak dinilai")

    # 5. Jeda tertulis tercatat dua sisi. Penanda jeda ([NAPAS] dsb) yang
    # menghasilkan jeda rancang 0 adalah GAGAL (vo-rules), bukan hening.
    berpausa = [u for u in units if (u.get("jeda_sesudah_rancang") or 0) > 0]
    penanda_nol = [u["id_baris"] for u in units
                   if u.get("penanda_jeda") and not (u.get("jeda_sesudah_rancang") or 0) > 0]
    jenis_tanpa_jeda = [u["id_baris"] for u in units
                        if (u.get("jeda_jenis") or u.get("jeda_fungsi"))
                        and not (u.get("jeda_sesudah_rancang") or 0) > 0]
    if penanda_nol:
        baris("GAGAL", "penanda jeda menghasilkan jeda rancang 0 dtk pada: " + ", ".join(penanda_nol) +
              " — perbaiki penanda/--napas-dtk, tulis ulang manifest")
    if jenis_tanpa_jeda:
        baris("GAGAL", "jeda_jenis/jeda_fungsi tercatat tetapi jeda rancang 0 dtk pada: " +
              ", ".join(jenis_tanpa_jeda))
    senyap = [u["id_baris"] for u in units
              if (u.get("teks_kanon") or "").strip() and u.get("onset_dtk") is None]
    if senyap:
        baris("GAGAL", "WAV senyap/tanpa onset pada unit berteks: " + ", ".join(senyap))
    if all(u.get("jeda_sesudah_terukur") is not None for u in units):
        if not penanda_nol and not jenis_tanpa_jeda:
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
        kena = [u["id_baris"] for u in units if any(e.lower() in (u.get("teks_kanon") or "").lower() for e in entri)]
        baris("MANUAL", f"leksikon: {len(entri)} entri; unit memuat entri: {', '.join(kena) if kena else 'tidak ada'} — "
                        f"verifikasi lafal = ASR tingkat kata pada unit itu + konfirmasi; catat hasilnya di log produksi (target 0 salah lafal)")
    else:
        baris("MANUAL", "leksikon: tidak ada berkas leksikon diteruskan — bila seri ini punya leksikon, jalankan ulang dengan --leksikon; verifikasi lafal tidak dinilai di sini")

    # 7. Uji dengar user — butir manusia. Pendengar hanya user/skipper;
    # sampel >=3 (awal, tengah/klimaks, akhir, plus what-if bila ada).
    status_dengar = "MENUNGGU"
    if a.pendengar and a.pendengar.strip().lower() not in ("user", "skipper"):
        baris("GAGAL", f"pendengar tidak sah: {a.pendengar!r} — uji dengar hanya oleh user/skipper, agent tidak mendengar")
        status_dengar = "GAGAL"
    elif a.uji_dengar and a.pendengar:
        sampel = [s.strip() for s in a.uji_dengar.split(",") if s.strip()]
        tak_dikenal = [s for s in sampel if s not in ids]
        if len(sampel) >= 3 and len(set(sampel)) == len(sampel) \
                and sampel[0] == ids[0] and sampel[-1] == ids[-1] and not tak_dikenal:
            baris("LOLOS", f"uji dengar oleh {a.pendengar}: {', '.join(sampel)} "
                           "(awal + akhir termasuk; klimaks/what-if tidak diklaim dari jumlah sampel)")
            status_dengar = "LOLOS"
        else:
            baris("GAGAL", f"uji dengar tidak sah: harus >=3 unit unik termasuk unit pertama ({ids[0]}) dan terakhir ({ids[-1]}); diterima: {sampel}")
            status_dengar = "GAGAL"
    else:
        berpausa_sorted = sorted(berpausa, key=lambda u: (-u["jeda_sesudah_rancang"], ids.index(u["id_baris"])))
        klimaks = next((u["id_baris"] for u in berpausa_sorted if u["id_baris"] != ids[-1]), ids[len(ids) // 2])
        baris("MENUNGGU", f"uji dengar user pada >=3 unit BELUM tercatat — saran sampel: {ids[0]} (awal), {klimaks} (klimaks/jeda terbesar), {ids[-1]} (akhir). "
                          f"Setelah user mendengar, jalankan ulang dengan --uji-dengar {ids[0]},{klimaks},{ids[-1]} --pendengar user")

    # 8. Identitas batch + log retake (rekomendasi pengayaan 2026-12-25, TEST)
    batch = m.get("batch") or {}
    unit_batches = {u.get("batch_id") for u in units if u.get("batch_id")}
    if not batch.get("batch_id"):
        baris("GAGAL", "batch: manifest tanpa identitas batch (manifest lama) — tulis ulang dengan vo_manifest.py --batch-id")
    elif len(unit_batches) > 1:
        baris("GAGAL", f"batch campuran: unit dari batch {sorted(unit_batches)} dalam satu manifest")
    elif unit_batches and unit_batches != {batch["batch_id"]}:
        baris("GAGAL", f"batch campuran/mislabeled: unit batch {sorted(unit_batches)} != header batch {batch['batch_id']}")
    elif any(not str(r.get("alasan") or "").strip() for r in (batch.get("retake_log") or [])):
        baris("GAGAL", "retake_log memuat retake tanpa alasan — retake wajib beralasan")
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
        if rms is None and u.get("berkas"):
            p = os.path.join(a.vo_dir, u["berkas"])
            if os.path.exists(p):
                w = audio_vo.buka(p)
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
        panjang = [u["id_baris"] for u in units
                   if u.get("jeda_sesudah_terukur") is not None and u["jeda_sesudah_terukur"] >= 1.5]
        rasio = (f"; rasio bicara {100 * sum(s for s, _ in spans) / sum(d for _, d in spans):.0f}%"
                 if spans else "")
        baris("TERCATAT", f"statistik jeda ekor terukur: n={len(tails)} median {statistics.median(tails):.3f} dtk "
                          f"maks {max(tails):.3f} dtk; ekor ≥1,5 dtk: {', '.join(panjang) if panjang else 'tidak ada'}{rasio}")

    # 12. Laporan denyut per babak [TEST 2026-12-25, beegnyc trial
    # proposal]: laju agregat babak (kata_kanon ÷ durasi), jumlah jeda
    # terarah, median jeda terarah dan median laju unit. Laporan, bukan
    # gerbang; [TEST] 11-14 tidak menahan G-VO menunggu vonis Skipper.
    babak_urutan = []
    for u in units:
        b = u.get("babak")
        if b not in babak_urutan:
            babak_urutan.append(b)
    if all(b is None for b in babak_urutan):
        baris("TERCATAT", "laporan per babak [TEST]: field babak tidak ada di manifest — "
                          "tulis ulang dengan vo_manifest.py agar babak dari judul ## BABAK tercatat")
    else:
        for b in babak_urutan:
            grup = [u for u in units if u.get("babak") == b]
            kata = sum(u.get("kata_kanon") or 0 for u in grup)
            dur = sum(u.get("durasi_dtk") or 0 for u in grup)
            laju_babak = round(kata / dur, 3) if kata and dur else None
            jeda_grup = [u["jeda_sesudah_rancang"] for u in grup
                         if (u.get("jeda_sesudah_rancang") or 0) > 0]
            laju_unit = [u["laju_naskah"] for u in grup if u.get("laju_naskah")]
            baris("TERCATAT",
                  f"babak {b or '(tanpa babak)'} [TEST]: {len(grup)} unit · laju agregat {laju_babak} kata/dtk "
                  f"(basis teks_kanon) · median laju unit "
                  f"{round(statistics.median(laju_unit), 3) if laju_unit else None} · "
                  f"jeda terarah {len(jeda_grup)} (total {round(sum(jeda_grup), 2)} dtk, "
                  f"median {round(statistics.median(jeda_grup), 2) if jeda_grup else None} dtk)")

    # 13. Audit hening sejenis berurutan + kosakata jeda + kata_aksen
    # [TEST 2026-12-25, beegnyc trial proposal]: >=3 jeda terarah
    # berurutan satu jeda_jenis = WARNING. Unit tanpa jeda tidak memutus
    # rangkaian (jeda nyata dipisah beberapa baris); jeda terarah tanpa
    # jenis tercatat memutusnya. Nilai di luar kosakata dilaporkan.
    run_jenis, run_ids = None, []
    def tutup_run():
        if run_jenis and len(run_ids) >= 3:
            print(f"  [WARNING] hening sejenis berurutan: {len(run_ids)} jeda '{run_jenis}' "
                  f"pada {', '.join(run_ids)} (audit ritme, bukan gerbang)")
    for u in units:
        if not (u.get("jeda_sesudah_rancang") or 0) > 0:
            continue  # tanpa jeda: rangkaian tidak putus, tidak bertambah
        jenis = normalisasi_kosakata(u.get("jeda_jenis"), SINONIM_JENIS)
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
    for label, kunci, sinonim, sah in (
            ("jeda_jenis", "jeda_jenis", SINONIM_JENIS, JENIS_SAH),
            ("jeda_fungsi", "jeda_fungsi", SINONIM_FUNGSI, FUNGSI_SAH)):
        asing = [(u["id_baris"], u[kunci]) for u in units
                 if u.get(kunci) is not None
                 and normalisasi_kosakata(u[kunci], sinonim) not in sah]
        if asing:
            print(f"  [WARNING] {label} di luar kosakata ({'|'.join(sorted(sah))}): "
                  + ", ".join(f"{i}={v!r}" for i, v in asing))
    tanpa_ts = [u["id_baris"] for u in units if u.get("kata_aksen") and not u.get("kata_ts")]
    baris("TERCATAT", f"kata_ts: {sum(1 for u in units if u.get('kata_ts'))}/{len(units)} unit punya kata_ts; "
                      f"unit beraksen tanpa kata_ts: {', '.join(tanpa_ts) if tanpa_ts else 'tidak ada'} "
                      "(wajib sebelum render final untuk kata pemicu — laporan, bukan gerbang di sini)")
    beraksen = [u for u in units if u.get("kata_aksen")]
    baris("TERCATAT", f"kata_aksen [TEST]: {len(beraksen)} unit beraksen dari {len(units)} unit")
    for u in beraksen:
        kanon = (u.get("teks_kanon") or "").lower()
        token_kanon = {t.lower() for t in WORD.findall(u.get("teks_kanon") or "")}
        for kata in u["kata_aksen"]:
            if kata.lower() not in token_kanon and kata.lower() not in kanon:
                print(f"  [WARNING] kata_aksen {u['id_baris']}: {kata!r} tidak ada di teks_kanon")

    # Ringkasan butir manual/deferred: tiap butir dicetak, tidak ada yang
    # disembunyikan di balik "items above".
    print()
    print("Ringkasan butir manual/deferred:")
    print("  [MANUAL] 6. leksikon/lafal (ASR + konfirmasi) — lihat baris MANUAL di atas")
    print(f"  [{status_dengar}] 7. uji dengar Skipper (>=3 unit, pendengar user/skipper)")
    print("  [MANUAL] 10. gerbang ASR [TEST]: asr_diff.py + telinga Skipper membersihkan daftar dengar ulang")
    print("  [MANUAL] 11. dengar audio-saja per babak [TEST] — tidak menahan G-VO, menunggu vonis Skipper")
    print("  [MANUAL] 12. laporan denyut per babak [TEST] — laporan di atas; pembacaan manual, tidak menahan G-VO")
    print("  [MANUAL] 14. kejelasan speaker kecil [TEST] — tidak menahan G-VO, menunggu vonis Skipper")
    print("  [DEFERRED] 15. cross-check label layar = teks terucap — DEFERRED to 08-qc, not part of G-VO")
    print()
    if GAGAL:
        print(f"G-VO: FAIL on {len(GAGAL)} automatic items.")
        return 1
    print("G-VO: all AUTOMATIC items pass/recorded. Full G-VO still waits on the MANUAL items above "
          "(6, 7, 10; Skipper ear decides). [TEST] items 11-14 do not hold G-VO pending Skipper's verdict; "
          "item 15 is DEFERRED to 08-qc.")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
