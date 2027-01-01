#!/usr/bin/env python3
"""Campur musik, suara ruang, dan efek dari peta suara [TEST 2026-12-29].

Masukan utama `peta-suara.json` (bentuk: 06 output-contract bagian 5):
adegan -> emosi -> cue musik/ambience/sfx/hening, semuanya berjangkar
ke id baris naskah, tidak pernah ke detik. Detik dihitung di sini dari
onset suara narator yang terukur.

Cara kerjanya:
- Keras musik `bawah_vo_lu` di bawah narator, naik pelan ke `celah_lu`
  di jeda panjang. Bentuk emosinya digambar lewat `lengkung`: titik
  jangkar dan LU, disambung landai selama beberapa detik.
- Gerak volume dihaluskan `HALUS_S`, jadi tidak memompa. Dinamika asli
  lagunya dibiarkan: hanya diratakan pelan (jendela `RATA_JENDELA_S`).
- Pita 1-4 kHz musik diturunkan sedikit selama narator bicara, supaya
  kata-katanya tetap jelas walau musiknya terasa.
- Musik masuk dan keluar dengan fade detik-an di batas frasa lagunya
  (`06 ukur_lagu.py`). Tanpa gema buatan: hening datang dari akor yang
  meluruh sendiri.
- Suara narator tidak disentuh: hanya diletakkan pada onsetnya.

Keluaran di --out: vo_stem, bed_stem, room_stem (ruang + ambience),
sfx_stem (WAV 48 kHz stereo float) dan laporan-campur.json. Dipakai dua
cara: dipanggil `assemble_ep2.py` lewat `audio.peta_suara`, atau
langsung untuk mengganti audio klip yang gambarnya sudah jadi:

    python3 campur_suara.py --peta peta-suara.json \\
        --vo-manifest vo-manifest.json --vo-dir <rekaman> \\
        --onset onset.json --aset-dir <musik-dan-efek> \\
        --video klip.mp4 --out <folder>

`onset.json`: {"<id_baris>": detik mulai berkas rekaman di klip}. Tanpa
--onset, --cari-onset mencocokkan rekaman dengan audio klip.

Angka di bawah [TEST]: telinga Skipper yang memutuskan.
Exit 0 jadi, 1 peta/aset ditolak, 2 tidak bisa jalan.
"""
import argparse, json, math, pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3] / "03-raw-asset" / "environment"
                       / "creator" / "scripts"))
from model_30s import (  # noqa: E402
    ASSEMBLY_AAC_BITRATE_EXISTING as AAC_BITRATE,
    ASSEMBLY_LIMITER as LIMITER, ASSEMBLY_SAMPLE_RATE as SR,
    ASSEMBLY_TARGET_LUFS as TARGET_LUFS)

SKEMA = "peta-suara/1"
# Jarak musik ke narator, LU [LOCKED Skipper 2026-12-29 17:31, gaya A2].
MUSIK_BAWAH_VO, MUSIK_CELAH = 13.0, 10.0
RUANG_BAWAH_VO, RUANG_CELAH = 18.0, 13.0
SFX_BAWAH_VO = 12.0
# Musik lebih dekat dari ini ke narator diturunkan otomatis [TEST];
# batas keras 10 LU ada di 06 audio-rules dan diperiksa suara_check.py.
MUSIK_MIN_LU = 10.0
CELAH_MIN_S = 1.5      # jeda lebih pendek tidak menaikkan musik
HALUS_S = 3.0          # gerak volume dihaluskan sepanjang ini
RATA, RATA_JENDELA_S = 0.5, 10.0   # 1 = keras lagu diratakan penuh
MASUK_S, KELUAR_S = 2.0, 3.0       # fade bawaan musik
PITA_HZ, PITA_DB = (1000.0, 4000.0), -4.0
FRASA_JEDA_S = 0.20    # jeda antarkata yang memisahkan frasa
RUANG_TONE_DB = -60.0  # LUFS relatif 0; ruang sintetis hanya untuk UJI

JANGKAR = re.compile(
    r"^(?P<id>[A-Z]{1,4}\d*[a-z]*(?:[-·]\d+[a-z]*)?)"
    r"(?:@(?P<kata>[^+#-]+)(?:#(?P<ke>\d+))?)?(?P<geser>[+-]\d+(?:\.\d+)?)?$")


class Tolak(Exception):
    pass


# ---------------------------------------------------------------- audio
def muat(path, ch=2):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f",
                        "f32le", "-ac", str(ch), "-ar", str(SR), "-"],
                       capture_output=True)
    if r.returncode or not r.stdout:
        raise Tolak(f"audio tidak terbaca: {path}: "
                    f"{r.stderr.decode(errors='replace')[-300:]}")
    return np.frombuffer(r.stdout, np.float32).reshape(-1, ch).copy()


def tulis(path, x):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le",
                        "-ac", str(x.shape[1]), "-ar", str(SR), "-i", "-",
                        "-c:a", "pcm_f32le", str(path)],
                       input=x.astype(np.float32).tobytes(),
                       capture_output=True)
    if r.returncode:
        raise Tolak(r.stderr.decode(errors="replace")[-300:])


def _biquad(f, b, a):
    z = np.exp(-2j * np.pi * f / 48000.0)
    return (b[0] + b[1] * z + b[2] * z * z) / (1 + a[0] * z + a[1] * z * z)


def bobot_k(x):
    """Bobot K (BS.1770) lewat FFT; energinya sama dengan filter aslinya."""
    n = len(x)
    N = 1 << int(math.ceil(math.log2(max(n, 2) + SR // 4)))
    f = np.fft.rfftfreq(N, 1 / SR)
    H = _biquad(f, (1.53512485958697, -2.69169618940638, 1.19839281085285),
                (-1.69065929318241, 0.73248077421585)) \
        * _biquad(f, (1.0, -2.0, 1.0),
                  (-1.99004745483398, 0.99007225036621))
    out = np.empty_like(x)
    for c in range(x.shape[1]):
        out[:, c] = np.fft.irfft(np.fft.rfft(x[:, c], N) * H, N)[:n]
    return out


def daya_k(x, langkah=480):
    """Daya terbobot K per 10 ms, dijumlah antar-kanal."""
    k = (bobot_k(x) ** 2).sum(1)
    m = len(k) // langkah
    return k[:m * langkah].reshape(m, langkah).mean(1)


def lufs(daya):
    return -0.691 + 10 * np.log10(np.maximum(daya, 1e-12))


def lufs_terpadu(daya):
    """LUFS terpadu dengan gate absolut dan relatif, blok 400 ms."""
    if len(daya) < 40:
        return float(lufs(daya.mean()))
    c = np.concatenate([[0], np.cumsum(daya)])
    b = (c[40:] - c[:-40])[::10] / 40
    b = b[lufs(b) > -70]
    if not len(b):
        return float("-inf")
    b = b[lufs(b) > lufs(b.mean()) - 10]
    return float(lufs(b.mean()))


def batas_frasa(p):
    """Detik lagu mengambil napas: lembah keras >= 3 LU di sekitar 8 s.
    p = daya_k lagu utuh. Awal dan akhir berkas ikut dihitung."""
    k = np.hanning(43)[1:-1]
    v = lufs(np.convolve(p, k / k.sum(), "same"))[::10]
    hasil = [0.0]
    for i in range(5, len(v) - 5):
        dekat = v[max(0, i - 40):i + 41]
        if v[i] == v[max(0, i - 10):i + 11].min() \
                and np.median(dekat) - v[i] >= 3:
            if hasil[-1] and i / 10 - hasil[-1] < 1:
                continue            # dasar lembah yang rata
            hasil.append(round(i / 10, 1))
    return hasil + [round(len(p) / 100, 1)]


# --------------------------------------------------------------- jangkar
def _polos(k):
    return re.sub(r"[^a-z0-9']", "", k.lower().replace("’", "'"))


class Waktu:
    """id baris -> detik, dari vo-manifest dan onset terukur."""

    def __init__(self, unit, onset, total):
        self.unit, self.onset, self.total = unit, onset, total
        self.frasa = []      # (id_baris, mulai, selesai, teks)
        for u in unit:
            i = u["id_baris"]
            if i not in onset:
                continue
            kel = []
            for k in u["kata_ts"]:
                if kel and k["mulai_s"] - kel[-1][-1]["selesai_s"] \
                        < FRASA_JEDA_S:
                    kel[-1].append(k)
                else:
                    kel.append([k])
            for g in kel:
                self.frasa.append((
                    i, onset[i] + g[0]["mulai_s"],
                    onset[i] + g[-1]["selesai_s"],
                    " ".join(k["kata"] for k in g)))
        self.frasa.sort(key=lambda f: f[1])

    def detik(self, j):
        m = JANGKAR.match(str(j))
        if not m:
            raise Tolak(f"jangkar {j!r} tidak terbaca (bentuk: "
                        "B5-06, B5-06@water, B5-06@akhir+0.2, BLOK, "
                        "BLOK@akhir)")
        g = float(m["geser"] or 0)
        kata = m["kata"]
        if m["id"] == "BLOK":
            return (self.total if kata == "akhir" else 0.0) + g
        u = next((u for u in self.unit if u["id_baris"] == m["id"]), None)
        if u is None or m["id"] not in self.onset:
            raise Tolak(f"jangkar {j!r}: baris {m['id']} tidak ada di "
                        "vo-manifest/onset")
        o, ts = self.onset[m["id"]], u["kata_ts"]
        if kata is None:
            return o + ts[0]["mulai_s"] + g
        if kata == "akhir":
            return o + ts[-1]["selesai_s"] + g
        akhir = kata.endswith(".akhir")
        cari = _polos(kata[:-6] if akhir else kata)
        cocok = [k for k in ts if _polos(k["kata"]) == cari]
        ke = int(m["ke"] or 1)
        if len(cocok) < ke or (len(cocok) > 1 and not m["ke"]):
            raise Tolak(f"jangkar {j!r}: kata {cari!r} ada {len(cocok)} "
                        "kali di baris itu (pakai #1, #2)")
        k = cocok[ke - 1]
        return o + (k["selesai_s"] if akhir else k["mulai_s"]) + g


# ----------------------------------------------------------------- amplop
def _landai(t, titik):
    """Interpolasi kosinus antar titik (detik, dB)."""
    ts = np.array([p[0] for p in titik])
    vs = np.array([p[1] for p in titik], float)
    i = np.clip(np.searchsorted(ts, t, "right") - 1, 0, len(ts) - 2)
    r = np.clip((t - ts[i]) / np.maximum(ts[i + 1] - ts[i], 1e-6), 0, 1)
    r = 0.5 - 0.5 * np.cos(np.pi * r)
    return vs[i] * (1 - r) + vs[i + 1] * r


def target_bawah(t, frasa, bawah, celah, total):
    """Berapa LU di bawah suara narator, per titik waktu."""
    v = np.full_like(t, bawah)
    tepi = [(None, 0.0)] + [(a, b) for _, a, b, _ in frasa] + [(total, None)]
    for (_, b0), (a1, _) in zip(tepi, tepi[1:]):
        if a1 - b0 >= CELAH_MIN_S:
            v[(t >= b0) & (t < a1)] = celah
    return v


def halus(v, detik):
    """Rata-rata bergerak Hann pada kurva 10 ms."""
    n = int(detik * 50) * 2 + 1
    k = np.hanning(n + 2)[1:-1]
    return np.convolve(np.pad(v, n // 2, "edge"), k / k.sum(), "valid")


def bicara(t, frasa):
    """0..1: narator sedang bicara (tepi 80 ms)."""
    v = np.zeros_like(t)
    for _, a, b, _ in frasa:
        v = np.maximum(v, np.clip(np.minimum(t - a, b - t) / 0.08 + 1, 0, 1))
    return v


def ke_sampel(v, n):
    """Kurva 10 ms -> per sampel."""
    return np.interp(np.arange(n) / 480.0, np.arange(len(v)) + 0.5, v)


def pita_tengah(x):
    n = len(x)
    N = 1 << int(math.ceil(math.log2(n + 1)))
    f = np.fft.rfftfreq(N, 1 / SR)
    lo, hi = PITA_HZ
    H = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4)
    return np.stack([np.fft.irfft(np.fft.rfft(x[:, c], N) * H, N)[:n]
                     for c in range(x.shape[1])], 1)


# ------------------------------------------------------------------ mesin
def cari_aset(id_aset, katalog, aset_dir):
    e = next((a for a in katalog if a["id"] == id_aset), None)
    if e is None:
        raise Tolak(f"aset {id_aset!r} tidak ada di katalog")
    p = pathlib.Path(aset_dir) / e["local_file"]
    if not p.exists():
        p = pathlib.Path(aset_dir) / pathlib.Path(e["local_file"]).name
    if not p.exists():
        raise Tolak(f"berkas aset {id_aset} tidak ada di {aset_dir}")
    return p


def lapis(cue, waktu, x, vo_ref, vo_daya, jenis, laporan, silang=(0, 0)):
    """Satu cue musik/ambience -> (sampel mulai, audio). silang: tepi
    awal/akhir yang bertumpuk dengan cue lain (fade daya tetap)."""
    if cue.get("ekor_s") or cue.get("naik"):
        raise Tolak(f"cue {cue['id']}: ekor_s/naik sudah dibuang; pakai "
                    "lengkung dan akhiri di batas frasa lagu")
    a = max(0.0, waktu.detik(cue["mulai"]))
    b = min(waktu.total, waktu.detik(cue["selesai"]))
    if b - a < 0.5:
        raise Tolak(f"cue {cue['id']}: panjangnya {b - a:.2f} detik")
    musik = jenis == "musik"
    lembut = float(cue.get("halus_s", HALUS_S))
    bawah = float(cue.get("bawah_vo_lu",
                          MUSIK_BAWAH_VO if musik else RUANG_BAWAH_VO))
    celah = float(cue.get("celah_lu", MUSIK_CELAH if musik else RUANG_CELAH))
    dari = float(cue.get("dari_s", 0))
    if cue.get("selaras"):      # detik lagu tertentu jatuh di jangkar
        z = cue["selaras"]
        dari = float(z["detik_lagu"]) - (waktu.detik(z["titik"]) - a)
        if dari < 0:
            raise Tolak(f"cue {cue['id']}: selaras butuh lagu mulai "
                        f"{-dari:.1f} detik sebelum awal berkas")
    d0, n = int(dari * SR), int((b - a) * SR)
    frasa_lagu = batas_frasa(daya_k(x))
    s = x[d0:d0 + n]
    if len(s) < n:
        if not cue.get("ulang"):
            raise Tolak(f"cue {cue['id']}: berkas habis {len(s) / SR:.1f} "
                        f"dari {b - a:.1f} detik; ubah dari_s atau tulis "
                        "\"ulang\": true")
        lipat, f = s, int(1.0 * SR)      # sambung dengan crossfade 1 detik
        naik = np.sin(np.linspace(0, np.pi / 2, f))[:, None]
        while len(lipat) < n:
            u = s.copy()
            u[:f] = u[:f] * naik + lipat[-f:] * naik[::-1]
            lipat = np.concatenate([lipat[:-f], u])
        s = lipat[:n]
    s = s.copy()
    T = np.arange(len(s) // 480) / 100.0 + a + 0.005
    p = daya_k(s)
    p = np.pad(p, (0, max(0, len(T) - len(p))), "edge")[:len(T)]
    rata = float(lufs(p.mean()))
    pelan = lufs(halus(p, min(RATA_JENDELA_S, len(T) / 100)))
    raw = np.maximum(rata + RATA * (pelan - rata), rata - 10)
    g = vo_ref - raw - target_bawah(T, waktu.frasa, bawah, celah,
                                    waktu.total)
    if cue.get("lengkung"):
        titik = sorted((waktu.detik(w["titik"]), float(w["lu"]))
                       for w in cue["lengkung"])
        g += _landai(T, [(-1e6, titik[0][1])] + titik
                     + [(1e6, titik[-1][1])])
    g = halus(g, lembut)
    if musik:
        s -= pita_tengah(s) * (ke_sampel(halus(bicara(T, waktu.frasa), 1.0),
                                         len(s))
                               * (1 - 10 ** (PITA_DB / 20)))[:, None]
        p = np.pad(daya_k(s), (0, 9), "edge")[:len(T)]
    # penjaga: per frasa, musik tidak boleh lebih dekat dari MUSIK_MIN_LU
    batas = float(cue.get("min_lu", MUSIK_MIN_LU if musik else 12.0))
    for _ in range(3):
        koreksi = np.zeros_like(T)
        for _, fa, fb, _ in waktu.frasa:
            i = (T >= fa) & (T <= fb)
            if i.sum() < 10:
                continue
            v = float(lufs(vo_daya[int(fa * 100):int(fb * 100) + 1].mean()))
            mm = float(lufs((p[i] * 10 ** (g[i] / 10)).mean()))
            k = batas + 0.2 - (v - mm)
            if k > 0:       # penuh sepanjang frasa sesudah dihaluskan
                tepi = lembut / 2
                koreksi = np.maximum(koreksi, k * (
                    (T >= fa - tepi) & (T <= fb + tepi)))
        if not koreksi.any():
            break
        g -= halus(koreksi, lembut)
    y = s * (10 ** (ke_sampel(g, len(s)) / 20))[:, None]
    fi, fo = float(cue.get("masuk_s", MASUK_S)), \
        float(cue.get("keluar_s", KELUAR_S))
    L = np.arange(len(y)) / SR
    y *= (np.sin(np.pi / 2 * np.clip(L / max(fi, 0.01), 0, 1))
          ** (1 if silang[0] else 2)
          * np.sin(np.pi / 2 * np.clip((L[-1] - L) / max(fo, 0.01), 0, 1))
          ** (1 if silang[1] else 2))[:, None]
    laporan.append({"id": cue["id"], "jenis": jenis, "aset": cue["aset"],
                    "mulai_s": round(a, 2), "selesai_s": round(b, 2),
                    "dari_berkas_s": round(d0 / SR, 2),
                    "sampai_berkas_s": round((d0 + n) / SR, 2),
                    "masuk_s": fi, "keluar_s": fo,
                    "ke_batas_frasa_s": [
                        round(min(abs(z - q) for z in frasa_lagu), 1)
                        for q in (d0 / SR, (d0 + n) / SR)],
                    "gain_db": [round(float(v), 1) for v in g[::20]]})
    return int(a * SR), y


def tempel(dasar, mulai, y):
    e = min(len(dasar), mulai + len(y))
    if e > mulai:
        dasar[mulai:e] += y[:e - mulai]


def ruang_sintetis(n):
    """Dengung ruang pelan, hanya untuk klip UJI [pengganti sementara]."""
    rng = np.random.default_rng(656)
    f = np.fft.rfftfreq(n, 1 / SR)
    H = 1 / np.maximum(f, 40) / (1 + (f / 900) ** 2) * (f > 25)
    x = np.stack([np.fft.irfft(np.fft.rfft(rng.standard_normal(n)) * H, n)
                  for _ in (0, 1)], 1)
    return x * 10 ** ((RUANG_TONE_DB - float(lufs(daya_k(x).mean()))) / 20)


def bangun(peta, unit, onset, vo_file, katalog, aset_dir, total, out):
    """Semua stem. vo_file: id_baris -> path rekaman."""
    if peta.get("skema") != SKEMA:
        raise Tolak(f"peta skema {peta.get('skema')!r} bukan {SKEMA}")
    out = pathlib.Path(out)
    out.mkdir(parents=True, exist_ok=True)
    waktu = Waktu(unit, onset, total)
    # semua jangkar dibaca dulu, supaya salah tulis ketahuan sebelum render
    for bag, kunci in (("musik", ("mulai", "selesai")),
                       ("ambience", ("mulai", "selesai")),
                       ("hening", ("mulai", "selesai")),
                       ("sfx", ("titik",))):
        for c in peta.get(bag, []):
            for k in kunci:
                waktu.detik(c[k])
            for w in c.get("lengkung", []) + (
                    [c["selaras"]] if c.get("selaras") else []):
                waktu.detik(w["titik"])
    n = int(round(total * SR))
    vo = np.zeros((n, 2), np.float32)
    for u in unit:
        i = u["id_baris"]
        if i in onset:
            w = muat(vo_file[i], 1)
            tempel(vo, int(round(onset[i] * SR)), np.repeat(w, 2, 1))
    vo_daya = daya_k(vo)
    vo_ref = lufs_terpadu(vo_daya)
    lap = []
    ids = sorted({c["aset"] for b in ("musik", "ambience", "sfx")
                  for c in peta.get(b, [])})
    jalur = [cari_aset(i, katalog, aset_dir) for i in ids]
    with ThreadPoolExecutor(4) as pool:
        kas = dict(zip(ids, pool.map(muat, jalur)))

    def tumpuk(c, bag):
        a, b = waktu.detik(c["mulai"]), waktu.detik(c["selesai"])
        lain = [(waktu.detik(d["mulai"]), waktu.detik(d["selesai"]))
                for d in peta.get(bag, []) if d is not c]
        return (any(x < a < y for x, y in lain),
                any(x < b < y for x, y in lain))

    bed = np.zeros((n, 2), np.float64)
    room = np.zeros((n, 2), np.float64)
    sfx = np.zeros((n, 2), np.float64)
    for bag, dasar in (("musik", bed), ("ambience", room)):
        with ThreadPoolExecutor(4) as pool:
            for hasil in pool.map(
                    lambda c: lapis(c, waktu, kas[c["aset"]], vo_ref,
                                    vo_daya, bag, lap, tumpuk(c, bag)),
                    peta.get(bag, [])):
                tempel(dasar, *hasil)
    lap.sort(key=lambda c: c["mulai_s"])
    if peta.get("ruang") == "sintetis-uji":
        if peta.get("status") == "FINAL":
            raise Tolak("ruang sintetis hanya untuk UJI; FINAL butuh "
                        "rekaman ruang berlisensi")
        room += ruang_sintetis(n)
    for c in peta.get("sfx", []):
        x = kas[c["aset"]]
        d0 = int(float(c.get("dari_s", 0)) * SR)
        x = x[d0:d0 + int(float(c["lama_s"]) * SR)] if c.get("lama_s") \
            else x[d0:]
        x = x.astype(np.float64)
        f = min(int(0.03 * SR), len(x) // 4)
        x[-f:] *= np.linspace(1, 0, f)[:, None]
        x[:f // 6] *= np.linspace(0, 1, f // 6)[:, None]
        pk = daya_k(np.concatenate([x, np.zeros((SR // 2, 2))]))
        w = 40 if len(x) > 0.4 * SR else 10
        keras = float(lufs(np.convolve(pk, np.ones(w) / w, "valid").max()))
        t = waktu.detik(c["titik"])
        x *= 10 ** ((vo_ref - float(c.get("bawah_vo_lu", SFX_BAWAH_VO))
                     - keras) / 20)
        if t < 0 or t >= total:
            raise Tolak(f"sfx {c['id']}: titik {t:.2f} di luar klip")
        tempel(sfx, int(t * SR), x)
        lap.append({"id": c["id"], "jenis": "sfx", "aset": c["aset"],
                    "mulai_s": round(t, 2),
                    "selesai_s": round(t + len(x) / SR, 2)})
    hening = [{"id": h["id"], "mulai_s": round(waktu.detik(h["mulai"]), 2),
               "selesai_s": round(waktu.detik(h["selesai"]), 2),
               "alasan": h.get("alasan", "")}
              for h in peta.get("hening", [])]
    for nama, x in (("vo_stem", vo), ("bed_stem", bed),
                    ("room_stem", room), ("sfx_stem", sfx)):
        tulis(out / f"{nama}.wav", x)
    laporan = {
        "skema": "laporan-campur/1", "total_s": total,
        "vo_ref_lufs": round(vo_ref, 2), "cue": lap, "hening": hening,
        "ruang": peta.get("ruang"),
        "aset_dipakai": sorted(kas),
        "frasa": [{"baris": i, "mulai_s": round(a, 2),
                   "selesai_s": round(b, 2), "teks": t}
                  for i, a, b, t in waktu.frasa]}
    (out / "laporan-campur.json").write_text(
        json.dumps(laporan, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")
    return laporan


# ------------------------------------------------------- pakai langsung
def ukur(path):
    r = subprocess.run(["ffmpeg", "-nostdin", "-i", str(path), "-vn",
                        "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True, encoding="utf-8").stderr
    r = r[r.rfind("Summary:"):]
    return (float(re.search(r"I:\s*(-?[\d.]+|-inf) LUFS", r)[1]),
            float(re.search(r"Peak:\s*(-?[\d.]+|-inf) dBFS", r)[1]))


def master(out, total):
    """Jumlah stem -> master dengan satu gain, cara assemble_ep2."""
    pre, mas = out / "premaster.wav", out / "master.wav"
    x = sum(muat(out / f"{s}.wav").astype(np.float64) for s in
            ("vo_stem", "bed_stem", "room_stem", "sfx_stem"))
    tulis(pre, x)
    gain = TARGET_LUFS - ukur(out / "vo_stem.wav")[0]
    for _ in range(4):
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", pre, "-af",
             f"volume={gain:.3f}dB,aresample=192000,"
             f"alimiter=limit={LIMITER}:level=false,aresample={SR}",
             "-ar", str(SR), "-ac", "2", mas], check=True)
        i, tp = ukur(mas)
        if abs(TARGET_LUFS - i) <= 0.3:
            break
        gain += TARGET_LUFS - i
    return mas, {"gain_db": round(gain, 2), "master_lufs": i,
                 "master_tp": tp}


def cari_onset(video, unit, vo_file):
    """Letak rekaman di audio klip, lewat korelasi silang."""
    k = muat(video, 1)[:, 0]
    N = 1 << int(math.ceil(math.log2(len(k) * 2)))
    K, hasil = np.fft.rfft(k, N), {}
    for u in unit:
        v = muat(vo_file[u["id_baris"]], 1)[:, 0]
        c = np.fft.irfft(K * np.conj(np.fft.rfft(v, N)), N)[:len(k)]
        i = int(c.argmax())
        s = k[i:i + len(v)]
        v = v[:len(s)]
        g = float(s @ v / (v @ v))
        sisa = 10 * math.log10(float(((s - g * v) ** 2).sum() / (s @ s)))
        if sisa > -8:
            raise Tolak(f"rekaman {u['id_baris']} tidak cocok dengan "
                        f"audio klip (sisa {sisa:.1f} dB)")
        hasil[u["id_baris"]] = round(i / SR, 4)
    return hasil


def periksa(hasil, folder, peta_path):
    """suara_check atas hasil campur: daftar pelanggaran batas keras narator,
    atau None bila tidak terukur (tidak pernah dianggap lulus)."""
    cek = HERE.parents[3] / "06-audio/bgm-sfx-creator/review-qc/scripts/suara_check.py"
    lapcek = pathlib.Path(folder) / "laporan-cek.json"
    lapcek.unlink(missing_ok=True)  # laporan basi tidak boleh terbaca
    subprocess.run([sys.executable, "-X", "utf8", str(cek), "--klip", str(hasil),
                    "--campur", str(folder), "--peta", str(peta_path),
                    "--laporan", str(lapcek)])
    if not lapcek.is_file():
        return None
    return [g for g in json.loads(lapcek.read_text(encoding="utf-8"))["gagal"]
            if g.startswith("narator hanya")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--peta", required=True)
    ap.add_argument("--vo-manifest", required=True)
    ap.add_argument("--vo-dir", required=True)
    ap.add_argument("--onset")
    ap.add_argument("--cari-onset", action="store_true")
    ap.add_argument("--aset-dir", required=True)
    ap.add_argument("--katalog", default=str(
        HERE.parents[3] / "06-audio" / "bgm-sfx-creator" / "creator"
        / "assets" / "asset-catalog.json"))
    ap.add_argument("--video", required=True,
                    help="klip yang gambarnya sudah jadi")
    ap.add_argument("--nama", help="nama MP4 hasil")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    try:
        baca = lambda p: json.loads(  # noqa: E731
            pathlib.Path(p).read_text(encoding="utf-8"))
        peta, vm = baca(a.peta), baca(a.vo_manifest)
        katalog = baca(a.katalog)["assets"]
        unit = vm["unit"]
        vo_file = {u["id_baris"]: pathlib.Path(a.vo_dir) / u["berkas"]
                   for u in unit}
        out.mkdir(parents=True, exist_ok=True)
        if a.onset:
            onset = baca(a.onset)
        elif a.cari_onset:
            onset = cari_onset(a.video, unit, vo_file)
            (out / "onset.json").write_text(json.dumps(onset, indent=1), encoding="utf-8")
        else:
            print("cannot run: --onset atau --cari-onset wajib")
            return 2
        total = float(subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0",
             "-show_entries", "stream=duration", "-of", "csv=p=0",
             a.video], capture_output=True, text=True, encoding="utf-8").stdout.strip())
        lap = bangun(peta, unit, onset, vo_file, katalog, a.aset_dir,
                     total, out)
        mas, ker = master(out, total)
        nama = a.nama or pathlib.Path(a.video).stem + "-bersuara_UJI.mp4"
        hasil = out / nama
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", mas,
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
             "-b:a", AAC_BITRATE, "-ar", str(SR), "-t", f"{total:.3f}",
             "-movflags", "+faststart", hasil], check=True)
        i, tp = ukur(hasil)
        lap["loudness"] = ker | {"akhir_lufs": i, "akhir_tp": tp}
        lap["hasil"] = nama
        (out / "laporan-campur.json").write_text(
            json.dumps(lap, indent=1, ensure_ascii=False) + "\n",
            encoding="utf-8")
    except (Tolak, KeyError, OSError, ValueError) as e:
        print(f"FAIL campur_suara: {type(e).__name__}: {e}")
        return 1
    print(f"jadi {hasil}: {i} LUFS, {tp} dBTP, {len(lap['cue'])} cue, "
          f"aset {', '.join(lap['aset_dipakai'])}")
    # suara_check ikut dijalankan; yang menggagalkan hanya batas keras
    # terkunci 10 LU narator di atas musik, temuan lain dilaporkan
    keras = periksa(hasil, out, a.peta)
    if keras is None:
        print("TIDAK DIUKUR: suara_check tidak menghasilkan laporan")
        return 3
    return 1 if keras else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
