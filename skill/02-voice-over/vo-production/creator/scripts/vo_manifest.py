#!/usr/bin/env python3
"""vo_manifest.py — writes vo-manifest.json, the single downstream timing ruler, from the locked script plus VO files. Deterministic, stdlib only. CLI flags and manifest field names are v1 data-format tokens, unchanged."""
import argparse, datetime, hashlib, json, math, os, re, struct, sys, wave

WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)
ID_BARIS = re.compile(r"^([SDNV]\d{2,3}[a-z]?|P\d{2}|B\d+-\d{2})$")  # + kode produksi (audit Duet 2026-12-15)   # kontrak ID script-forge §10 (rev. 2026-12-10: + N/V)
JEDA = re.compile(r"jeda\s*=\s*(\d+(?:[.,]\d+)?)")
AKSEN = re.compile(r"aksen\s*=\s*([^;|\]]+)")
JEDA_JENIS = re.compile(r"jeda_jenis\s*=\s*([^;|\]]+)")
JEDA_FUNGSI = re.compile(r"jeda_fungsi\s*=\s*([^;|\]]+)")


def parse_catatan(catatan):
    """Director note -> (jeda|None, kata_aksen[], jeda_jenis|None, jeda_fungsi|None).

    Tokens: jeda=<s>, aksen=word1,word2, jeda_jenis=<kind>,
    jeda_fungsi=<function> [TEST 2026-12-25, beegnyc trial proposal].
    """
    catatan = catatan or ""
    m = JEDA.search(catatan)
    jeda = float(m.group(1).replace(",", ".")) if m else None
    ma = AKSEN.search(catatan)
    aksen = [w.strip() for w in ma.group(1).split(",") if w.strip()] if ma else []
    mj = JEDA_JENIS.search(catatan)
    mf = JEDA_FUNGSI.search(catatan)
    return (jeda, aksen,
            mj.group(1).strip() if mj else None,
            mf.group(1).strip() if mf else None)
AMBANG_DBFS = -50.0
LARI_MIN_DTK = 0.3


def hitung_kata(teks):
    return len(WORD.findall(teks))


def parse_naskah(path):
    """Baca tabel baris script-forge -> [(id_baris, teks_kanon, jeda_rancang|None)]."""
    lines = open(path, encoding="utf-8").read().splitlines()
    cols = None
    rows = []
    for line in lines:
        mb = re.match(r"^[-*]\s+\*\*(P\d{2}|B\d+-\d{2})\*\*\s*(?:\[([^\]]*)\]\s*)?[—-]\s*(.+)$", line.strip())
        if mb:
            rows.append((mb.group(1), mb.group(3).strip(), parse_catatan(mb.group(2))))
            continue
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if "Narasi / Dialog" in cells:
            cols = {name: i for i, name in enumerate(cells)}
            continue
        if cols is None or not cells or not ID_BARIS.match(cells[0]):
            continue
        def g(name):
            i = cols.get(name)
            return cells[i] if i is not None and i < len(cells) else ""
        teks = g("Narasi / Dialog").strip().replace("\\|", "|")
        if len(teks) > 1 and teks[0] in '"“' and teks[-1] in '"”':
            teks = teks[1:-1]
        rows.append((cells[0], teks, parse_catatan(g("Catatan sutradara"))))
    if not rows:
        sys.exit("tidak ada baris S<nn>/D<nn>/P<nn>/B<n>-<nn> terbaca dari tabel naskah (kolom 'Narasi / Dialog' tidak ditemukan?)")
    return rows


def ukur_wav(path):
    """-> dict durasi/hening ekor/onset/offset/rms_dbfs/peak_dbfs/format.

    Onset/offset: first/last frame above AMBANG_DBFS. rms_dbfs is the
    per-unit loudness-lane proxy (not integrated LUFS; assembly owns the
    master loudnorm). 16-bit WAV only; other widths measure duration only.
    """
    w = wave.open(path, "rb")
    rate, kanal, lebar = w.getframerate(), w.getnchannels(), w.getsampwidth()
    n = w.getnframes()
    raw = w.readframes(n) if lebar == 2 else b""
    w.close()
    durasi = n / rate
    hasil = {"durasi_dtk": round(durasi, 3), "hening_ekor_dtk": None,
             "onset_dtk": None, "offset_dtk": None,
             "rms_dbfs": None, "peak_dbfs": None, "format": (rate, kanal, lebar)}
    if lebar == 2 and n:
        semua = struct.unpack(f"<{n * kanal}h", raw)
        if kanal == 1:
            sampel = [abs(x) for x in semua]
        else:
            sampel = [max(abs(semua[i * kanal + c]) for c in range(kanal)) for i in range(n)]
        ambang = 32768 * 10 ** (AMBANG_DBFS / 20.0)
        ekor = 0
        for x in reversed(sampel):
            if x <= ambang:
                ekor += 1
            else:
                break
        hasil["hening_ekor_dtk"] = round(ekor / rate, 3) if ekor / rate >= LARI_MIN_DTK else 0.0
        bersuara = [i for i, x in enumerate(sampel) if x > ambang]
        if bersuara:
            hasil["onset_dtk"] = round(bersuara[0] / rate, 3)
            hasil["offset_dtk"] = round((bersuara[-1] + 1) / rate, 3)
        rms = math.sqrt(sum(x * x for x in semua) / len(semua)) / 32768.0
        peak = max(sampel) / 32768.0
        hasil["rms_dbfs"] = round(20 * math.log10(rms), 2) if rms else None
        hasil["peak_dbfs"] = round(20 * math.log10(peak), 2) if peak else None
    return hasil


def main():
    ap = argparse.ArgumentParser(description="Penulis vo-manifest.json (produksi-vo)")
    ap.add_argument("--naskah", required=True)
    ap.add_argument("--vo-dir", required=True)
    ap.add_argument("--tts-texts", help="TTS texts actually sent (line n = unit n); default: canonical text")
    ap.add_argument("--penyedia", default="helio")
    ap.add_argument("--suara-id", default="avocado_v2:MAI_03")
    ap.add_argument("--bahasa", default="id")
    ap.add_argument("--speed", type=int, default=100, help="tts CLI scale 1-200 (default 100)")
    ap.add_argument("--take", type=int, default=1)
    ap.add_argument("--batch-id", help="batch identity recorded in header and per unit; default batch-<tanggal>-s<speed>")
    ap.add_argument("--tanggal", default=datetime.date.today().isoformat(), help="batch date YYYY-MM-DD (default today)")
    ap.add_argument("--retake", action="append", default=[], metavar="ID:ALASAN",
                    help="single-line retake in this batch, repeatable; logged in header retake_log, unit take +1")
    ap.add_argument("--target-pace", type=float)
    ap.add_argument("--target-asal", default="")
    ap.add_argument("--pita", type=float, default=0.05)
    ap.add_argument("--keluar", required=True)
    a = ap.parse_args()
    if not 1 <= a.speed <= 200:
        sys.exit("--speed di luar skala CLI tts (1-200)")

    rows = parse_naskah(a.naskah)
    tts_lines = None
    if a.tts_texts:
        tts_lines = open(a.tts_texts, encoding="utf-8").read().rstrip("\n").split("\n")
        if len(tts_lines) != len(rows):
            sys.exit(f"tts-texts ({len(tts_lines)} baris) tidak cocok dengan naskah ({len(rows)} baris)")

    batch_id = a.batch_id or f"batch-{a.tanggal}-s{a.speed}"
    retake_log = []
    for r in a.retake:
        rid, _, alasan = r.partition(":")
        retake_log.append({"id_baris": rid.strip(), "alasan": alasan.strip(),
                           "tanggal": a.tanggal, "batch_id": batch_id})
    retake_ids = {r["id_baris"] for r in retake_log}

    units, hilang, format_set = [], [], set()
    tot_kanon = tot_tts = 0
    tot_dur = 0.0
    tot_jeda = 0.0
    for i, (id_baris, teks_kanon, (jeda, kata_aksen, jeda_jenis, jeda_fungsi)) in enumerate(rows):
        nama = id_baris + ".wav"
        path = os.path.join(a.vo_dir, nama)
        if not os.path.exists(path):
            hilang.append(nama)
            continue
        teks_tts = tts_lines[i] if tts_lines else teks_kanon
        ukur = ukur_wav(path)
        durasi, hening = ukur["durasi_dtk"], ukur["hening_ekor_dtk"]
        format_set.add(ukur["format"])
        sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
        kk, kt = hitung_kata(teks_kanon), hitung_kata(teks_tts)
        tot_kanon += kk; tot_tts += kt; tot_dur += durasi
        jr = jeda if jeda is not None else 0.0
        tot_jeda += jr
        units.append({
            "id_unit": f"u{i + 1:03d}", "id_baris": id_baris,
            "teks_kanon": teks_kanon, "teks_tts": teks_tts,
            "suara": {"penyedia": a.penyedia, "id": a.suara_id, "versi": "-"},
            "param": {"speed": a.speed, "pitch": None, "gaya": None},
            "batch_id": batch_id,
            "take": a.take + 1 if id_baris in retake_ids else a.take,
            "berkas": nama, "sha256": sha,
            "durasi_dtk": durasi, "onset_dtk": ukur["onset_dtk"],
            "offset_dtk": ukur["offset_dtk"],
            "rms_dbfs": ukur["rms_dbfs"], "peak_dbfs": ukur["peak_dbfs"],
            "kata_kanon": kk, "kata_tts": kt,
            "pace": round(kt / durasi, 3) if durasi else None,
            "laju_naskah": round(kk / durasi, 3) if durasi else None,
            "jeda_sesudah_rancang": jr, "jeda_sesudah_terukur": hening,
            "kata_aksen": kata_aksen, "jeda_jenis": jeda_jenis,
            "jeda_fungsi": jeda_fungsi,
            "kata_ts": None,
        })
    if hilang:
        sys.exit("berkas VO hilang: " + ", ".join(hilang))

    tot_dur = round(tot_dur, 3)
    minimum_film = round(tot_dur + tot_jeda, 3)
    manifest = {
        "versi_manifest": "1.0",
        "batch": {"batch_id": batch_id, "tanggal": a.tanggal,
                  "suara": {"penyedia": a.penyedia, "id": a.suara_id, "versi": "-"},
                  "speed": a.speed, "bahasa": a.bahasa,
                  "retake_log": retake_log},
        "bahasa": a.bahasa,
        "folder_vo": a.vo_dir,
        "suara": {"penyedia": a.penyedia, "id": a.suara_id, "versi": "-"},
        "target_pace": {
            "nilai": a.target_pace,
            "asal": a.target_asal or ("belum ditetapkan — pace terukur manifest ini menjadi kunci awal suara ini"
                                      if a.target_pace is None else ""),
            "pita": a.pita, "satuan": "kata/dtk, basis teks_kanon (laju_naskah; G-VO item 3)",
        },
        "agregat": {
            "n_unit": len(units),
            "total_kata_kanon": tot_kanon, "total_kata_tts": tot_tts,
            "total_durasi_dtk": tot_dur,
            "pace_agregat": round(tot_tts / tot_dur, 3) if tot_dur else None,
            "laju_naskah_agregat": round(tot_kanon / tot_dur, 3) if tot_dur else None,
            "total_jeda_rancang_dtk": round(tot_jeda, 3),
            "estimasi_durasi_film_minimum_dtk": minimum_film,
            "estimasi_wpm_film_batas_atas": round(tot_kanon / (minimum_film / 60.0), 1) if minimum_film else None,
            "format_wav": [list(f) for f in sorted(format_set)],
        },
        "catatan": [
            "kata_ts null: ASR per kata belum dijalankan pada set ini.",
            "jeda_sesudah_terukur = hening ekor berkas (ambang -50 dBFS, lari minimum 0,3 dtk); jeda tertulis yang disisipkan pada rakitan diukur di tahap rakitan, bukan di berkas unit.",
        ],
        "unit": units,
    }
    with open(a.keluar, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
    ag = manifest["agregat"]
    print(f"manifest written: {a.keluar}")
    print(f"unit {ag['n_unit']} · canonical words {ag['total_kata_kanon']} · tts words {ag['total_kata_tts']} · "
          f"durasi {ag['total_durasi_dtk']} dtk · pace {ag['pace_agregat']} · laju_naskah {ag['laju_naskah_agregat']} kata/dtk")


if __name__ == "__main__":
    main()
