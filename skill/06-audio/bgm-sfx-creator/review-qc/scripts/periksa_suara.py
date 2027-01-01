#!/usr/bin/env python3
"""Periksa rekaman VO kiriman luar terhadap lembar rekam, per folder blok.

  python3 -I periksa_suara.py LEMBAR.json ACUAN_DIR[,ACUAN_DIR] FOLDER [FOLDER ...] [--json KELUAR.json [--timpa]]

LEMBAR.json : {"baris": [{"blok", "kode", "berkas", "teks_kanon", "teks_tts"}]}
ACUAN_DIR   : folder rekaman yang sudah diterima telinga pemilik; model durasi dan kenyaringan diambil dari sini
FOLDER      : folder berisi <KODE>.mp3 dan satu manifest .json berisi {"baris": [{kode, teks_tts, durasi, file, sha256}]}

Semua ambang berstatus TEST: belum pernah disetujui pemilik.
Berlaku untuk episode mana pun; data episode hanya dari argumen.
Beda dari vo-production gvo_check.py: yang diperiksa di sini folder kiriman
luar terhadap lembar rekam, sebelum ada vo-manifest.
Keluar 0 bersih, 1 ada ULANG/berkas asing, 2 masukan kurang.

ULANG = cacat terukur; DENGAR = perlu telinga. Skrip ini TIDAK membuktikan kata yang diucapkan; itu butuh ASR atau telinga.
Butuh ffmpeg dan numpy.
"""
import argparse, glob, hashlib, json, os, re, shutil, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HZ = 24000
# semua ambang di bawah: TEST
HENING_DB = -45.0      # di bawah ini dianggap hening
SELA_MAKS = 1.2        # detik hening di tengah baris
KEKERASAN_LU = 2.0     # selisih dari median acuan
SISA_ULANG, SISA_DENGAR = 25.0, 15.0   # persen selisih durasi dari ramalan


def buka(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(HZ), "-"],
                       capture_output=True)
    if r.returncode or not r.stdout or r.stderr:
        return None, r.stderr.decode("utf-8", "replace").strip()[-160:] or "kosong"
    return np.frombuffer(r.stdout, "<i2").astype(np.float64) / 32768, None


def info(p):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,sample_rate,channels,bit_rate",
                        "-of", "csv=p=0", p], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.stdout.strip()


def lufs(p):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-i", p, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def db(x):
    return 20 * np.log10(max(x, 1e-6))


def ukur(p):
    x, salah = buka(p)
    if x is None:
        return {"salah": salah}
    n = HZ // 100
    f = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1))
    d = 20 * np.log10(np.maximum(f, 1e-6))
    ada = np.where(d > HENING_DB)[0]
    if not len(ada):
        return {"salah": "seluruh berkas hening"}
    a, b = ada[0], ada[-1]
    sela, lari = [], 0
    for i in range(a, b + 1):
        if d[i] <= HENING_DB:
            lari += 1
        else:
            if lari >= 15:
                sela.append((round((i - lari) / 100, 2), lari / 100))
            lari = 0
    return {"durasi": len(x) / HZ, "mulai": a / 100, "ekor": len(d) / 100 - (b + 1) / 100, "bicara": (b + 1 - a) / 100,
            "awal_db": db(f[0]), "akhir_db": db(f[-3:].max()), "sela": sela, "puncak": db(np.abs(x).max()),
            "jepit": int((np.abs(x) > 0.999).sum()), "lufs": lufs(p), "sha256": hashlib.sha256(open(p, "rb").read()).hexdigest(),
            "format": info(p)}


def suku(t):
    n = 0
    for w in re.findall(r"[^\W\d_]+", t.lower()):
        w = re.sub(r"(?<=[^aeiouy])e(?:s|d)?$", "", w) or w
        n += max(1, len(re.findall(r"[aeiouyöăéüà]+", w)))
    return n


def fitur(t):
    isi = t.strip()[:-1]
    return [suku(t), len(re.findall(r"[,;:]", isi)), len(re.findall(r"[.!?](?=\s)", isi)), 1.0]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lembar"); ap.add_argument("acuan"); ap.add_argument("folder", nargs="+"); ap.add_argument("--json"); ap.add_argument("--timpa", action="store_true")
    a = ap.parse_args()
    def batal(pesan):
        print("FAIL periksa_suara:", pesan, file=sys.stderr)
        raise SystemExit(2)

    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"):
        batal("ffmpeg/ffprobe tidak ada di PATH")
    if not os.path.isfile(a.lembar):
        batal("lembar rekam tidak ada: " + a.lembar)
    for d in a.acuan.split(",") + a.folder:
        if not os.path.isdir(d):
            batal("folder tidak ada: " + d)
    if a.json and os.path.exists(a.json) and not a.timpa:
        batal(a.json + " sudah ada (pakai --timpa)")

    def baca_json(p):
        try:
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        except (OSError, ValueError) as e:
            batal("JSON tidak terbaca: %s: %s" % (p, e))

    lembar = baca_json(a.lembar)
    wajib = ("blok", "kode", "teks_kanon", "teks_tts")
    if not isinstance(lembar, dict) or not lembar.get("baris") or any(
            k not in b for b in lembar["baris"] for k in wajib):
        batal("lembar wajib {\"baris\": [{%s}]}: %s" % (", ".join(wajib), a.lembar))
    L, mau_speed = lembar["baris"], lembar.get("setelan", {}).get("speed")
    kerja = ThreadPoolExecutor(os.cpu_count())

    def manifest(d):
        out = {}
        for p in sorted(glob.glob(os.path.join(d, "*.json"))):
            j = baca_json(p)
            sp = j.get("setelan", {}).get("speed") if isinstance(j, dict) else None
            for b in (j.get("baris", []) if isinstance(j, dict) else j):
                if isinstance(b, dict) and "kode" in b:
                    if b["kode"] in out:
                        out[b["kode"]]["dobel"] = True
                    out.setdefault(b["kode"], {"speed_batch": sp, **b})
        return out

    # model durasi dari rekaman acuan
    X, y, keras = [], [], []
    for d in a.acuan.split(","):
        m = manifest(d)
        ks = [k for k in m if "teks_tts" in m[k] and os.path.exists(os.path.join(d, k + ".mp3"))]
        for k, u in zip(ks, kerja.map(lambda k: ukur(os.path.join(d, k + ".mp3")), ks)):
            if u.get("salah") or u["lufs"] is None:
                batal("rekaman acuan tidak terukur: %s/%s.mp3" % (d, k))
            X.append(fitur(m[k]["teks_tts"])); y.append(u["bicara"]); keras.append(u["lufs"])
    if len(y) < 5:
        batal("acuan butuh minimal 5 rekaman .mp3 ber-manifest (kode, teks_tts); ada %d" % len(y))
    X, y = np.array(X), np.array(y)
    koef, *_ = np.linalg.lstsq(X, y, rcond=None)
    lo = []
    for i in range(len(y)):
        c, *_ = np.linalg.lstsq(np.delete(X, i, 0), np.delete(y, i), rcond=None)
        lo.append((y[i] - X[i] @ c) / (X[i] @ c) * 100)
    med = float(np.median(keras))
    print("ambang TEST (belum disetujui pemilik)")
    print(f"acuan: {len(y)} baris, galat ramalan durasi {np.std(lo):.1f}% (terburuk {max(map(abs, lo)):.1f}%), "
          f"kenyaringan {med:.1f} LUFS ({min(keras):.1f} sampai {max(keras):.1f})")
    semua, gagal = {}, 0
    for d in a.folder:
        m = manifest(d)
        ada = sorted(os.path.splitext(f)[0] for f in os.listdir(d) if f.lower().endswith((".mp3", ".wav")))
        blok = {l["blok"] for l in L if l["kode"] in ada}
        utama = max(blok, key=lambda b: sum(l["blok"] == b and l["kode"] in ada for l in L)) if blok else None
        mau = [l for l in L if l["blok"] == utama or l["kode"] in ada]
        hasil = {}
        ukuran = dict(zip(ada, kerja.map(lambda k: ukur(glob.glob(os.path.join(d, glob.escape(k) + ".[mw][pa][3v]"))[0]), ada)))
        for l in mau:
            k, ul, dg = l["kode"], [], []
            u = ukuran.get(k)
            if u is None:
                hasil[k] = {"ulang": ["berkas tidak ada"], "dengar": []}; continue
            if u.get("salah"):
                hasil[k] = {"ulang": ["tidak terbaca: " + u["salah"]], "dengar": []}; continue
            b = m.get(k)
            if not b:
                dg.append("tidak ada di manifest")
            else:
                t = b.get("teks_tts") or b.get("teks_terkirim")
                if t != l["teks_tts"]:
                    (dg if t == l["teks_kanon"] else ul).append(
                        "tahun dikirim sebagai angka, bukan ejaan" if t == l["teks_kanon"] else f"teks beda dari lembar: {t!r}")
                if b.get("sha256") != u["sha256"]:
                    ul.append("sha256 tidak cocok dengan manifest")
                if abs(float(b.get("durasi", 0)) - u["durasi"]) > 0.15:
                    dg.append(f"durasi manifest {b.get('durasi')} beda dari berkas {u['durasi']:.2f}")
                sp = b.get("speed", b.get("speed_batch"))
                if mau_speed and sp != mau_speed:
                    (ul if sp else dg).append(f"speed tercatat {sp}, diminta {mau_speed}")
                if b.get("dobel"):
                    dg.append("tercatat dua kali di manifest")
            ram = float(np.array(fitur(l["teks_tts"])) @ koef)
            u["sisa"] = (u["bicara"] - ram) / ram * 100
            if abs(u["sisa"]) > SISA_ULANG:
                ul.append(f"durasi {u['sisa']:+.0f}% dari ramalan")
            elif abs(u["sisa"]) > SISA_DENGAR:
                dg.append(f"durasi {u['sisa']:+.0f}% dari ramalan")
            if u["awal_db"] > -30:
                ul.append("suara langsung penuh di sampel pertama, mungkin terpotong di awal")
            if u["akhir_db"] > -30:
                ul.append("suara masih keras di sampel terakhir, mungkin terpotong di akhir")
            for s, p in u["sela"]:
                if p > SELA_MAKS:
                    ul.append(f"hening {p:.2f} dtk di detik {s}")
            kal = fitur(l["teks_tts"])[2]
            if sum(p >= 0.2 for _, p in u["sela"]) < kal:
                dg.append("jeda antar kalimat tidak terdengar")
            if u["lufs"] is not None and abs(u["lufs"] - med) > KEKERASAN_LU:
                dg.append(f"kenyaringan {u['lufs']:.1f} LUFS, acuan {med:.1f}")
            if u["jepit"] > 3:
                dg.append(f"{u['jepit']} sampel terjepit")
            if "24000,1" not in u["format"]:
                dg.append("format lain: " + u["format"])
            hasil[k] = {"ulang": ul, "dengar": dg, **{q: u[q] for q in ("durasi", "bicara", "sisa", "lufs", "puncak", "sha256")}}
        asing = [k for k in ada if k not in {l["kode"] for l in L}]
        kurang = [k for k, h in hasil.items() if h["ulang"]]
        gagal += len(kurang) + len(asing)
        ok = [h for h in hasil.values() if "durasi" in h]
        laju = sum(len(re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*", l["teks_tts"])) for l in mau if "durasi" in hasil[l["kode"]]) / max(sum(h["durasi"] for h in ok), .1)
        print(f"\n== {os.path.basename(os.path.normpath(d))}: {len(ada)} berkas, {len(mau)} baris diminta, {sum(h['durasi'] for h in ok):.1f} dtk, "
              f"laju {laju:.2f} kata/dtk, kenyaringan {np.median([h['lufs'] for h in ok if h['lufs'] is not None] or [float('nan')]):.1f} LUFS, ULANG {len(kurang)}, DENGAR {sum(bool(h['dengar']) for h in hasil.values())}")
        if asing:
            print("  berkas di luar lembar:", ", ".join(asing))
        for k, h in hasil.items():
            for t in h["ulang"]:
                print(f"  ULANG  {k}: {t}")
            for t in h["dengar"]:
                print(f"  DENGAR {k}: {t}")
        semua[os.path.basename(os.path.normpath(d))] = hasil
    if a.json:
        json.dump(semua, open(a.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return 1 if gagal else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    for _s in (sys.stdout, sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
