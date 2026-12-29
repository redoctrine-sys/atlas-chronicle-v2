#!/usr/bin/env python3
"""vo_manifest.py — writes vo-manifest.json, the single downstream timing ruler, from the locked script plus VO files. Deterministic, stdlib only. CLI flags and manifest field names are v1 data-format tokens, unchanged; new flags/fields are additive."""
import argparse, datetime, hashlib, json, math, os, re, struct, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audio_vo  # noqa: E402

WORD = re.compile(r"[^\W_]+(?:['’\-][^\W_]+)*", re.UNICODE)
# Line codes: P01, B1-01, B1-02a, JN1, PA05a, S01 ... (script-forge stage
# format; suffix letters and JN codes are real VO lines, never skipped).
ID_BARIS = re.compile(r"^([A-Z]{1,4}\d+[a-z]*(?:[-·]\d+[a-z]*)?)$")
KODE_AWAL = re.compile(r"^[-*]\s+\*\*[A-Za-z]{1,4}\d")
BARIS_VO = re.compile(
    r"^[-*]\s+\*\*([A-Z]{1,4}\d+[a-z]*(?:[-·]\d+[a-z]*)?)\*\*\s*"
    r"((?:\[[^\]]*\]\s*)*)[—–-]+\s*(.+)$")
PENANDA_BARIS = re.compile(r"^[-*]\s+(?:\*\*)?\[([^\]]+)\](?:\*\*)?\s*(?:\(.*\))?\s*$")
BABAK_JUDUL = re.compile(r"^##\s+(BABAK(?:\s+[IVXLCDM\d]+)?|PROLOG|EPILOG)\b", re.IGNORECASE)
FLAG_REDAKSI = re.compile(r"^[A-Z][A-Z0-9]*(?:[- ][A-Z0-9]+)*$")
FLAG_SAH = {"CHECK-PRONUNCIATION", "UNVERIFIED"}  # editorial flags that may be stripped; gap words (JEDA/HENING/NAPAS/QUOTE) are never flags
KUNCI_CATATAN = {"jeda", "jeda_jenis", "jeda_fungsi", "aksen"}

# Directed-gap vocabulary [TEST 2026-12-25]. Case and Indonesian synonyms
# normalise to these tokens; anything else is reported, never silently
# treated as a different kind/function.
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


def normalisasi_kosakata(nilai, sinonim):
    if nilai is None:
        return None
    v = re.sub(r"[\s\-]+", "_", nilai.strip().lower())
    return sinonim.get(v, v)


def parse_catatan(kelompok, id_baris):
    """Director-note bracket groups -> dict(jeda, kata_aksen, jeda_jenis,
    jeda_fungsi). Syntax (vo-rules 'Manifest and timing'): semicolon-
    separated tokens; a comma separates aksen words or precedes the next
    key=. Unknown key= tokens and free-text tokens fail hard — a director
    note is never silently dropped. ALL-CAPS editorial flags (e.g.
    CHECK-PRONUNCIATION) and TAHUN: markers are recognised and not data.
    """
    hasil = {"jeda": None, "kata_aksen": [], "jeda_jenis": None, "jeda_fungsi": None}
    terlihat = set()
    for grup in kelompok:
        if not grup:
            continue
        # Comma before a known key= is a token separator, not an aksen word.
        grup = re.sub(r",\s*(?=(?:jeda|jeda_jenis|jeda_fungsi|aksen)\s*=)", ";", grup)
        for token in grup.split(";"):
            token = token.strip()
            if not token:
                continue
            if re.match(r"(?i)^TAHUN\s*[:=]", token):
                continue
            if "=" not in token:
                if token.strip().upper() in FLAG_SAH:
                    continue
                sys.exit(f"{id_baris}: catatan sutradara tidak terbaca: [{token}] — "
                         "pakai sintaks kunci=nilai (jeda=, jeda_jenis=, jeda_fungsi=, aksen=) "
                         "atau flag huruf besar; catatan tidak dibuang diam-diam")
            kunci, _, nilai = token.partition("=")
            kunci, nilai = kunci.strip().lower(), nilai.strip()
            if kunci not in KUNCI_CATATAN:
                sys.exit(f"{id_baris}: kunci catatan sutradara tidak dikenal: {kunci}= — "
                         f"kunci sah: {', '.join(sorted(KUNCI_CATATAN))} (TAHUN: juga sah)")
            if kunci in terlihat:
                sys.exit(f"{id_baris}: kunci catatan sutradara ganda: {kunci}= — satu nilai per baris")
            terlihat.add(kunci)
            if kunci == "jeda":
                if not re.fullmatch(r"\d+(?:[.,]\d+)?", nilai):
                    sys.exit(f"{id_baris}: jeda= tidak numerik: {nilai!r}")
                hasil["jeda"] = float(nilai.replace(",", "."))
            elif kunci == "aksen":
                kata = [w.strip() for w in nilai.split(",") if w.strip()]
                if not kata:
                    sys.exit(f"{id_baris}: aksen= kosong")
                hasil["kata_aksen"] = kata
            elif kunci == "jeda_jenis":
                hasil["jeda_jenis"] = normalisasi_kosakata(nilai, SINONIM_JENIS)
            elif kunci == "jeda_fungsi":
                hasil["jeda_fungsi"] = normalisasi_kosakata(nilai, SINONIM_FUNGSI)
    return hasil


def pisah_flag_ujung(teks, id_baris):
    """Strip trailing editorial brackets from canonical text; a trailing
    bracket carrying director-note tokens is parsed as a note group.
    Returns (clean_text, note_groups). Unknown trailing brackets fail
    hard instead of entering teks_kanon/TTS text."""
    kelompok = []
    while True:
        m = re.match(r"^(.*?)\s*\[([^\]]*)\]\s*$", teks)
        if not m or not m.group(1).strip():
            break
        isi = m.group(2).strip()
        if re.search(r"(?i)(?:^|;)\s*(?:jeda|jeda_jenis|jeda_fungsi|aksen)\s*=", isi) \
                or re.match(r"(?i)^TAHUN\s*[:=]", isi):
            kelompok.insert(0, isi)
        elif isi.upper() in FLAG_SAH:
            pass  # editorial flag, e.g. [CHECK-PRONUNCIATION]: never spoken
        else:
            sys.exit(f"{id_baris}: kurung di ujung baris tidak terbaca: [{isi}] — "
                     "pindahkan ke catatan sutradara sebelum tanda pisah, atau hapus; "
                     "kurung tidak masuk teks_kanon diam-diam")
        teks = m.group(1).strip()
    # Leading bracket in the spoken text: flag stripped, note = misplaced.
    m = re.match(r"^\[([^\]]*)\]\s*(.+)$", teks)
    if m:
        isi = m.group(1).strip()
        if isi.upper() in FLAG_SAH:
            teks = m.group(2).strip()
        else:
            sys.exit(f"{id_baris}: kurung di awal teks tidak terbaca: [{isi}] — "
                     "catatan sutradara ditulis sebelum tanda pisah")
    return teks, kelompok


def baca_penanda(isi, napas_dtk):
    """Marker line content -> (duration_s, jeda_jenis) or None for the
    [Layar gelap] end marker. Unknown markers fail hard."""
    s = isi.strip()
    m = re.match(r"(?i)^NAPAS\s*(?:[—–-]\s*hening\s+(\d+(?:[.,]\d+)?)\s*(?:s|dtk|detik)\b.*)?$", s)
    if m:
        if m.group(1) is not None:
            return float(m.group(1).replace(",", ".")), "silence"
        if napas_dtk is None:
            sys.exit("[NAPAS] polos tanpa --napas-dtk: durasi napas polos tidak punya default "
                     "(2,5 dtk hanya milik episode 1) — tetapkan --napas-dtk eksplisit [TEST pending Skipper]")
        return napas_dtk, "breath"
    if re.match(r"(?i)^NAPAS\b", s):
        sys.exit(f"penanda tidak terbaca: [{s}] — bentuk sah: [NAPAS] atau [NAPAS — hening <n> s]")
    m = re.match(r"(?i)^QUOTE\s+(\d+(?:[.,]\d+)?)\s*(?:s|dtk|detik)\b", s)
    if m:
        return float(m.group(1).replace(",", ".")), "quote"
    if re.match(r"(?i)^QUOTE\b", s):
        sys.exit(f"penanda tidak terbaca: [{s}] — bentuk sah: [QUOTE <n> s — <sumber>: \"<kutipan>\"]")
    if re.match(r"(?i)^Layar\s+gelap$", s):
        return None
    sys.exit(f"penanda tidak dikenal: [{s}] — penanda sah: [NAPAS], "
             "[NAPAS — hening <n> s], [QUOTE <n> s — ...], [Layar gelap]")


def tempel_penanda(row, isi, napas_dtk):
    """Attach a gap marker to the unit it follows. A marker duration that
    conflicts with an explicit jeda= note fails hard. Sequential markers
    (the 01 template's act-boundary [NAPAS — hening 3 s] followed by
    [QUOTE 7 s — ...]) accumulate into the total designed gap, but each
    marker keeps its own kind and duration in penanda_jeda_rinci, in
    script order — downstream fase checks judge the 3 s silence and the
    7 s quote separately, never as one 10 s silence. jeda_jenis names
    the kind only when every marker shares it; a mixed sequence leaves
    jeda_jenis null rather than mislabelling the whole gap."""
    baca = baca_penanda(isi, napas_dtk)
    if baca is None:
        return False  # [Layar gelap]
    durasi, jenis = baca
    row["penanda_total"] = row.get("penanda_total", 0.0) + durasi
    label = f"[{isi.strip()}]"
    row["penanda_jeda"] = label if not row.get("penanda_jeda") \
        else row["penanda_jeda"] + " + " + label
    row.setdefault("penanda_jeda_rinci", []).append(
        {"jenis": jenis, "durasi_dtk": durasi, "label": label})
    if row.get("jeda_jenis") is None and \
            len({p["jenis"] for p in row["penanda_jeda_rinci"]}) == 1:
        row["jeda_jenis"] = jenis
    elif row.get("jeda_jenis") not in (None, jenis):
        row["jeda_jenis"] = None  # mixed kinds: rinci is the truth
    return True


def parse_naskah(path, napas_dtk):
    """Baca naskah format panggung script-forge (atau tabel lama) ->
    [dict(id_baris, teks_kanon, jeda, kata_aksen, jeda_jenis,
    jeda_fungsi, babak, penanda_jeda, penanda_jeda_rinci)]. Unreadable VO lines fail hard;
    nothing is skipped silently. Body stops at ## Lampiran."""
    lines = open(path, encoding="utf-8").read().splitlines()
    cols = None
    rows = []
    babak = None
    layar_gelap = False
    for line in lines:
        s = line.strip()
        if re.match(r"^##\s+Lampiran", s):
            break
        mbabak = BABAK_JUDUL.match(s)
        if mbabak:
            babak = re.sub(r"\s+", " ", mbabak.group(1)).upper()
            continue
        mpenanda = PENANDA_BARIS.match(s)
        if mpenanda and not BARIS_VO.match(s):
            if not rows:
                sys.exit(f"penanda jeda sebelum baris VO pertama: {s[:80]}")
            if not tempel_penanda(rows[-1], mpenanda.group(1), napas_dtk):
                layar_gelap = True
            continue
        mb = BARIS_VO.match(s)
        if mb:
            if layar_gelap:
                sys.exit(f"baris VO sesudah [Layar gelap]: {s[:80]}")
            id_baris = mb.group(1)
            kelompok = re.findall(r"\[([^\]]*)\]", mb.group(2))
            teks, kelompok_ujung = pisah_flag_ujung(mb.group(3).strip(), id_baris)
            if not teks:
                sys.exit(f"{id_baris}: teks VO kosong sesudah flag ujung dibuang")
            if "[" in teks or "]" in teks:
                sys.exit(f"{id_baris}: kurung tersisa di teks VO: {teks[:80]} — "
                         "penanda/flag tidak masuk teks_kanon/TTS")
            catatan = parse_catatan(kelompok + kelompok_ujung, id_baris)
            rows.append({"id_baris": id_baris, "teks_kanon": teks, "babak": babak,
                         "penanda_jeda": None, "penanda_jeda_rinci": [],
                         "penanda_total": 0.0, **catatan})
            continue
        if re.match(r"^(?:[-*]\s+)?\*{0,2}\[(?:NAPAS|HENING|QUOTE|JEDA|LAYAR)", s, re.I) \
                or re.match(r"^[-*]\s+\*{0,2}\[", s):
            sys.exit(f"penanda tidak terbaca (berekor teks / bentuk tak dikenal): {s[:80]} — "
                     "bentuk sah: - **[NAPAS]**, - **[NAPAS — hening <n> s]**, "
                     "- **[QUOTE <n> s — ...]**, - **[Layar gelap]**; penanda tidak dibuang diam-diam")
        if KODE_AWAL.match(s):
            sys.exit(f"baris VO tidak terbaca: {s[:80]}")
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if "Narasi / Dialog" in cells:
            cols = {name: i for i, name in enumerate(cells)}
            continue
        if cols is None or not cells:
            continue
        if not ID_BARIS.match(cells[0]):
            if re.match(r"^[A-Za-z]{1,4}\d", cells[0]):
                sys.exit(f"baris VO tabel tidak terbaca: {s[:80]}")
            continue
        def g(name):
            i = cols.get(name)
            return cells[i] if i is not None and i < len(cells) else ""
        id_baris = cells[0]
        teks = g("Narasi / Dialog").strip().replace("\\|", "|")
        if len(teks) > 1 and teks[0] in '"“' and teks[-1] in '"”':
            teks = teks[1:-1]
        teks, kelompok_ujung = pisah_flag_ujung(teks, id_baris)
        catatan_teks = g("Catatan sutradara")
        penanda_isi = None
        mpen = re.search(r"\[((?:NAPAS|QUOTE)[^\]]*)\]", catatan_teks, re.IGNORECASE)
        if mpen:
            penanda_isi = mpen.group(1)
            catatan_teks = (catatan_teks[:mpen.start()] + catatan_teks[mpen.end():]).strip(" ;")
        catatan = parse_catatan([catatan_teks] + kelompok_ujung, id_baris)
        row = {"id_baris": id_baris, "teks_kanon": teks, "babak": babak,
               "penanda_jeda": None, "penanda_jeda_rinci": [],
               "penanda_total": 0.0, **catatan}
        if penanda_isi:
            tempel_penanda(row, penanda_isi, napas_dtk)
        rows.append(row)
    if not rows:
        sys.exit("tidak ada baris VO terbaca dari naskah (format panggung '- **B1-01** [TAHUN: ...] — teks' atau tabel 'Narasi / Dialog' tidak ditemukan?)")
    ids = [r["id_baris"] for r in rows]
    ganda = sorted({i for i in ids if ids.count(i) > 1})
    if ganda:
        sys.exit("id_baris ganda di naskah (satu kode = satu baris): " + ", ".join(ganda))
    for r in rows:
        if r["penanda_jeda"] is not None:
            if r["jeda"] is not None and abs(r["jeda"] - r["penanda_total"]) > 1e-9:
                sys.exit(f"{r['id_baris']}: jeda= {r['jeda']} bertabrakan dengan penanda "
                         f"{r['penanda_jeda']} ({r['penanda_total']} dtk) — tulis satu saja")
            r["jeda"] = r["penanda_total"]
        del r["penanda_total"]
    return rows


AMBANG_DBFS = -50.0
LARI_MIN_DTK = 0.3


def hitung_kata(teks):
    return len(WORD.findall(teks))


def ukur_wav(path):
    """-> dict durasi/hening ekor/onset/offset/rms_dbfs/peak_dbfs/format.

    Onset/offset: first/last frame above AMBANG_DBFS. rms_dbfs is the
    per-unit loudness-lane proxy (not integrated LUFS; assembly owns the
    master loudnorm). 16-bit WAV only; other widths measure duration only.
    """
    w = audio_vo.buka(path)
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


def baca_manifest_lama(path):
    """Previous manifest at the output path, for carry-over and mixed-
    batch detection. None when absent; unreadable/old-schema fails hard
    (move it aside deliberately — a new batch gets a new manifest path)."""
    if not os.path.exists(path):
        return None
    try:
        lama = json.load(open(path, encoding="utf-8"))
    except Exception as e:
        sys.exit(f"manifest lama di {path} tidak terbaca ({e}) — pindahkan dengan sengaja sebelum menulis ulang")
    if not isinstance(lama.get("unit"), list):
        sys.exit(f"manifest lama di {path} skema lama (tanpa unit[]) — pindahkan dengan sengaja; "
                 "batch baru menulis manifest di path/folder baru")
    return lama


def naskah_terkunci(status):
    """Dua bentuk baris STATUS yang dipakai naskah: Inggris (templat
    01) dan Indonesia (naskah v2.10). Kata "terkunci" tanpa "dikunci
    Skipper" bukan bukti."""
    s = (status or "").strip().upper()
    return s.startswith("LOCKED BY SKIPPER") or bool(
        re.match(r"TERKUNCI\b.*\bDIKUNCI SKIPPER\b", s))


def main():
    ap = argparse.ArgumentParser(description="Penulis vo-manifest.json (produksi-vo)")
    ap.add_argument("--naskah", required=True)
    ap.add_argument("--vo-dir", required=True)
    ap.add_argument("--tts-texts", help="TTS texts actually sent (line n = unit n; with --hanya-id, line n = selected unit n); default: canonical text")
    ap.add_argument("--penyedia", default="helio")
    ap.add_argument("--suara-id", default="avocado_v2:MAI_03")
    ap.add_argument("--bahasa", required=True, help="episode language, explicit (e.g. en); no default")
    ap.add_argument("--speed", type=int, required=True, help="locked speed on the tts CLI scale 1-200; explicit, no default")
    ap.add_argument("--napas-dtk", type=float,
                    help="duration of a plain [NAPAS] marker, seconds; NO default (2.5 was episode 1 only) — required when plain [NAPAS] appears [TEST pending Skipper]")
    ap.add_argument("--jeda-antarunit", type=float,
                    help="designed gap between units, seconds [TEST pending Skipper, e.g. 0.50 candidate]; no default — unset means no inter-unit gap in the timing ruler")
    ap.add_argument("--jeda-antarunit-asal", default="")
    ap.add_argument("--hanya-id", help="comma-separated line ids to include (pace test subset); manifest is marked partial")
    ap.add_argument("--take", type=int, default=1)
    ap.add_argument("--batch-id", help="batch identity recorded in header and per unit; default batch-<tanggal>-s<speed>")
    ap.add_argument("--tanggal", default=datetime.date.today().isoformat(), help="batch date YYYY-MM-DD (default today)")
    ap.add_argument("--retake", action="append", default=[], metavar="ID:ALASAN",
                    help="single-line retake in this batch, repeatable; logged in header retake_log, unit take +1; required when a WAV changed since the previous manifest")
    ap.add_argument("--target-pace", type=float)
    ap.add_argument("--target-asal", default="")
    ap.add_argument("--pita", type=float, default=0.05)
    ap.add_argument("--keluar", required=True)
    a = ap.parse_args()
    if not 1 <= a.speed <= 200:
        sys.exit("--speed di luar skala CLI tts (1-200)")
    napas_default = a.napas_dtk is None
    napas_dtk = a.napas_dtk
    if napas_dtk is not None and napas_dtk <= 0:
        sys.exit("--napas-dtk harus > 0 (penanda jeda 0 detik adalah FAIL, bukan hening)")
    if a.target_pace is not None and not a.target_asal.strip():
        sys.exit("--target-pace tanpa --target-asal: target tanpa sumber vonis tidak ditulis")
    if a.jeda_antarunit is not None and a.jeda_antarunit < 0:
        sys.exit("--jeda-antarunit tidak boleh negatif")
    naskah_bytes = open(a.naskah, "rb").read()
    naskah_sha256 = hashlib.sha256(naskah_bytes).hexdigest()
    m_status = re.search(r"(?m)^STATUS:\s*(.+)$", naskah_bytes.decode("utf-8", "replace"))
    naskah_status = m_status.group(1).strip() if m_status else None

    rows = parse_naskah(a.naskah, napas_dtk)
    if not a.hanya_id and not naskah_terkunci(naskah_status):
        sys.exit(f"naskah belum terkunci (STATUS: {naskah_status!r}) — batch VO penuh hanya dari "
                 "naskah LOCKED BY SKIPPER / TERKUNCI ... dikunci Skipper; uji pace memakai --hanya-id")
    hanya_id = None
    if a.hanya_id:
        hanya_id = [s.strip() for s in a.hanya_id.split(",") if s.strip()]
        dikenal = {r["id_baris"] for r in rows}
        tak_dikenal = [i for i in hanya_id if i not in dikenal]
        if tak_dikenal:
            sys.exit("--hanya-id tidak ada di naskah: " + ", ".join(tak_dikenal))
        rows = [r for r in rows if r["id_baris"] in set(hanya_id)]
    tts_lines = None
    if a.tts_texts:
        tts_lines = open(a.tts_texts, encoding="utf-8").read().rstrip("\n").split("\n")
        if len(tts_lines) != len(rows):
            sys.exit(f"tts-texts ({len(tts_lines)} baris) tidak cocok dengan naskah ({len(rows)} baris)")

    batch_id = a.batch_id  # resolved after reading previous manifest
    retake_baru = []
    for r in a.retake:
        rid, _, alasan = r.partition(":")
        if not alasan.strip():
            sys.exit(f"--retake {rid.strip()} tanpa alasan — retake wajib beralasan (--retake <ID>:<alasan>)")
        retake_baru.append({"id_baris": rid.strip(), "alasan": alasan.strip(),
                            "tanggal": a.tanggal, "batch_id": batch_id})
    retake_ids = {r["id_baris"] for r in retake_baru}
    tak_dikenal = sorted(retake_ids - {r["id_baris"] for r in rows})
    if tak_dikenal:
        sys.exit("--retake untuk id yang tidak ada di naskah: " + ", ".join(tak_dikenal))

    lama = baca_manifest_lama(a.keluar)
    if batch_id is None:
        batch_id = (lama.get("batch") or {}).get("batch_id") if lama else None
        batch_id = batch_id or f"batch-{a.tanggal}-s{a.speed}"
    for r in retake_baru:
        r["batch_id"] = batch_id
    if lama and a.hanya_id and not lama.get("hanya_id"):
        sys.exit("manifest parsial --hanya-id tidak boleh menimpa manifest penuh di path yang sama — "
                 "tulis uji pace ke path lain")
    if lama and (lama.get("batch") or {}).get("batch_id") and \
            (lama.get("batch") or {})["batch_id"] != batch_id:
        sys.exit(f"batch_id berubah {(lama.get('batch') or {})['batch_id']} -> {batch_id} di manifest yang sama — "
                 "WAV lama tidak dilabeli ulang; batch baru menulis manifest di path/folder baru")
    lama_by_id = {u.get("id_baris"): u for u in lama["unit"]} if lama else {}
    if lama:
        batch_lama = lama.get("batch") or {}
        if batch_lama.get("batch_id"):
            beda = []
            if batch_lama.get("speed") is not None and batch_lama["speed"] != a.speed:
                beda.append(f"speed {batch_lama['speed']} -> {a.speed}")
            if batch_lama.get("bahasa") and batch_lama["bahasa"] != a.bahasa:
                beda.append(f"bahasa {batch_lama['bahasa']} -> {a.bahasa}")
            suara_lama = (batch_lama.get("suara") or {}).get("id")
            if suara_lama and suara_lama != a.suara_id:
                beda.append(f"suara {suara_lama} -> {a.suara_id}")
            if beda:
                sys.exit("batch campuran/mislabeled: manifest lama " + "; ".join(beda) +
                         " — retake memakai setting batch yang sama; batch baru menulis manifest di path/folder baru")
        else:
            print("[WARNING] manifest lama tanpa identitas batch — perbandingan sha tetap jalan, "
                  "setting batch lama tidak bisa diverifikasi", file=sys.stderr)
    retake_log = list((lama.get("batch") or {}).get("retake_log") or []) if lama else []
    for r in retake_baru:
        if r not in retake_log:
            retake_log.append(r)

    units, hilang, berubah, format_set = [], [], [], set()
    tot_kanon = tot_tts = 0
    tot_dur = 0.0
    tot_jeda = 0.0
    kata_ts_dibawa = 0
    napas_polos = 0
    for i, row in enumerate(rows):
        id_baris, teks_kanon = row["id_baris"], row["teks_kanon"]
        try:
            path = audio_vo.cari(a.vo_dir, id_baris)
        except ValueError as e:
            sys.exit(str(e))
        if path is None:
            hilang.append(id_baris + " (.wav/.mp3)")
            continue
        nama = os.path.basename(path)
        teks_tts = tts_lines[i] if tts_lines else teks_kanon
        if tts_lines and re.search(r"\[[^\]]*\]", teks_tts):
            print(f"[WARNING] {id_baris}: teks_tts memuat kurung [...] — flag redaksi ikut terkirim ke TTS?",
                  file=sys.stderr)
        try:
            ukur = ukur_wav(path)
        except (OSError, ValueError, EOFError) as e:
            sys.exit(f"{id_baris}: rekaman tidak terbaca: {e}")
        durasi, hening = ukur["durasi_dtk"], ukur["hening_ekor_dtk"]
        format_set.add(ukur["format"])
        sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
        lama_u = lama_by_id.get(id_baris)
        sha_sama = bool(lama_u) and lama_u.get("sha256") == sha
        teks_sama = bool(lama_u) and lama_u.get("teks_kanon") == teks_kanon \
            and lama_u.get("teks_tts") == teks_tts
        if lama_u and lama_u.get("sha256") and not sha_sama and id_baris not in retake_ids:
            berubah.append(id_baris)
        if lama_u and sha_sama and teks_sama and id_baris in retake_ids:
            berubah.append(id_baris + " (retake dinyatakan tetapi WAV tidak berubah)")
        if lama_u and sha_sama and not teks_sama:
            berubah.append(id_baris + " (teks naskah berubah, WAV lama — rekam ulang)")
        kata_ts = lama_u.get("kata_ts") if (sha_sama and teks_sama and lama_u.get("kata_ts")) else None
        if kata_ts:
            kata_ts_dibawa += 1
        if lama_u and isinstance(lama_u.get("take"), int):
            take = lama_u["take"] + 1 if id_baris in retake_ids else lama_u["take"]
        else:
            take = a.take + 1 if id_baris in retake_ids else a.take
        if row["penanda_jeda"] == "[NAPAS]":
            napas_polos += 1
        for label, nilai, sah in (("jeda_jenis", row["jeda_jenis"], JENIS_SAH),
                                  ("jeda_fungsi", row["jeda_fungsi"], FUNGSI_SAH)):
            if nilai is not None and nilai not in sah:
                print(f"[WARNING] {id_baris}: {label}={nilai!r} di luar kosakata "
                      f"({'|'.join(sorted(sah))}) — dilaporkan di G-VO, perbaiki catatan sutradara",
                      file=sys.stderr)
        kk, kt = hitung_kata(teks_kanon), hitung_kata(teks_tts)
        tot_kanon += kk; tot_tts += kt; tot_dur += durasi
        jr = row["jeda"] if row["jeda"] is not None else 0.0
        tot_jeda += jr
        # candidate model: pad ordinary units only — never after a JN
        # summary (Rel transition) or a unit already carrying a
        # directed gap, so directed durations stay exact
        antar = (a.jeda_antarunit or 0.0) if (
            i < len(rows) - 1 and not id_baris.startswith("JN")
            and not row["penanda_jeda"] and not row["jeda"]) else 0.0
        units.append({
            "id_unit": f"u{i + 1:03d}", "id_baris": id_baris,
            "babak": row["babak"],
            "teks_kanon": teks_kanon, "teks_tts": teks_tts,
            "suara": {"penyedia": a.penyedia, "id": a.suara_id, "versi": "-"},
            "param": {"speed": a.speed, "pitch": None, "gaya": None},
            "batch_id": batch_id,
            "take": take,
            "berkas": nama, "sha256": sha,
            "durasi_dtk": durasi, "onset_dtk": ukur["onset_dtk"],
            "offset_dtk": ukur["offset_dtk"],
            "rms_dbfs": ukur["rms_dbfs"], "peak_dbfs": ukur["peak_dbfs"],
            "kata_kanon": kk, "kata_tts": kt,
            "pace": round(kt / durasi, 3) if durasi else None,
            "laju_naskah": round(kk / durasi, 3) if durasi else None,
            "jeda_sesudah_rancang": jr, "jeda_antarunit_dtk": antar,
            "jeda_sesudah_terukur": hening,
            "penanda_jeda": row["penanda_jeda"],
            "penanda_jeda_rinci": row["penanda_jeda_rinci"],
            "kata_aksen": row["kata_aksen"], "jeda_jenis": row["jeda_jenis"],
            "jeda_fungsi": row["jeda_fungsi"],
            "kata_ts": kata_ts,
        })
    masalah = []
    if hilang:
        masalah.append("berkas VO hilang: " + ", ".join(hilang))
    if berubah:
        masalah.append("WAV berubah sejak manifest lama tanpa --retake (batch campuran?): "
                       + ", ".join(berubah) +
                       " — nyatakan --retake <ID>:<alasan> per unit, atau batch baru di folder/manifest baru")
    if masalah:
        sys.exit("; ".join(masalah))
    tot_antar = round(sum(u["jeda_antarunit_dtk"] for u in units), 3)
    if kata_ts_dibawa:
        print(f"kata_ts dibawa dari manifest lama: {kata_ts_dibawa} unit (sha256 sama)")

    tot_dur = round(tot_dur, 3)
    minimum_film = round(tot_dur + tot_jeda + tot_antar, 3)
    catatan = [
        "jeda_sesudah_terukur = hening ekor berkas (ambang -50 dBFS, lari minimum 0,3 dtk); jeda tertulis yang disisipkan pada rakitan diukur di tahap rakitan, bukan di berkas unit.",
    ]
    if any(u["kata_ts"] is None for u in units):
        catatan.insert(0, "kata_ts null pada unit tanpa cap waktu kata (ASR per kata belum dijalankan, atau WAV berubah).")
    if a.jeda_antarunit is None:
        catatan.append("jeda antarunit tidak ditetapkan: tidak ada jeda antarunit di penggaris waktu "
                       "(kandidat 0,50 dtk [TEST pending Skipper] hanya masuk lewat --jeda-antarunit).")
    if hanya_id:
        catatan.append("Manifest parsial --hanya-id (uji pace), bukan manifest episode penuh.")
    manifest = {
        "versi_manifest": "1.0",
        "batch": {"batch_id": batch_id, "tanggal": a.tanggal,
                  "suara": {"penyedia": a.penyedia, "id": a.suara_id, "versi": "-"},
                  "speed": a.speed, "bahasa": a.bahasa,
                  "retake_log": retake_log},
        "bahasa": a.bahasa,
        "folder_vo": a.vo_dir,
        "suara": {"penyedia": a.penyedia, "id": a.suara_id, "versi": "-"},
        "naskah_sha256": naskah_sha256,
        "naskah_status": naskah_status,
        "jeda_antarunit": {"nilai": a.jeda_antarunit,
                           "asal": a.jeda_antarunit_asal or ("[TEST pending Skipper] argumen --jeda-antarunit"
                                                             if a.jeda_antarunit is not None
                                                             else "belum ditetapkan — tanpa jeda antarunit")},
        "napas_dtk": {"nilai": napas_dtk,
                      "asal": "tidak ditetapkan (tanpa [NAPAS] polos, atau belum dipilih) [TEST pending Skipper]"
                              if napas_default else "argumen --napas-dtk [TEST pending Skipper]"},
        "hanya_id": hanya_id,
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
            "total_jeda_antarunit_dtk": tot_antar,
            "estimasi_durasi_film_minimum_dtk": minimum_film,
            "estimasi_wpm_film_batas_atas": round(tot_kanon / (minimum_film / 60.0), 1) if minimum_film else None,
            "format_wav": [list(f) for f in sorted(format_set)],
        },
        "catatan": catatan,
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
