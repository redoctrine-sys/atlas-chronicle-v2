#!/usr/bin/env python3
"""Cek kesiapan lalu render semua beat satu, beberapa, atau semua blok.

Tidak ada nama blok, waktu, atau wilayah yang tertulis di sini: blok dan
baris dari naskah terkunci, durasi dari vo-manifest 02, beat dari shot
plan 04 yang sha naskahnya sama, aset dari MANIFEST 03. Yang kurang
disebut per blok lalu berhenti; tidak ada pengganti diam-diam.

  # apa yang kurang, tanpa merender
  python3 render_blok.py --naskah <naskah.md> --vo-dir <rekaman> \\
      --kerja <folder kerja> --cek
  # render blok 5 dan 6; jalankan perintah yang sama untuk melanjutkan
  python3 render_blok.py --naskah <naskah.md> --vo-dir <rekaman> \\
      --kerja <folder kerja> --blok 5 --blok 6

--blok boleh nomor, `prolog`, `epilog`; tanpa --blok = semua blok.
Hasil: <kerja>/seg/<KODE>.mp4 + .deklarasi.json. Segmen yang beat, aset,
dan kodenya tidak berubah tidak dirender ulang.
<kerja>/catatan-render.json bertambah satu catatan tiap kali merender:
siapa (--oleh), perintah persis, commit, mesin, naskah, dan sha256 tiap
segmen.

Mode uji bawaan = lembar kontak per shot (lembar_uji.py) ke
<kerja>/lembar; segmen video hanya dengan --video atau --mode final.

Keluar 0 = semua blok yang diminta lengkap; 1 = ada yang kurang atau
gagal (disebut satu per satu); 2 = mesin/argumen belum memenuhi syarat.
"""
import argparse
import concurrent.futures as cf
import datetime
import hashlib
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parents[3]
RAW = SKILL / "03-raw-asset"
GATE = SKILL / "04-shot-plan/story-and-shots/review-qc/scripts/" \
               "shotplan_check.py"
PLAN_DIR = SKILL / "04-shot-plan/story-and-shots/result/shot-manifest"
VO_DIR = SKILL / "02-voice-over/vo-production/result"
FONT = RAW / "typography/result/font"
ASM = SKILL / "07-assembly/assembly-and-delivery"
FONT_WAJIB = ("alegreya/Alegreya.ttf", "alegreya-sans/*.ttf",
              "cormorant-sc/CormorantSC-SemiBold.ttf", "italianno/*.ttf")
BATAS_BEAT_DETIK = 3600
sys.path.insert(0, str(ASM / "review-qc" / "scripts"))
sys.path.append(str(SKILL / "02-voice-over" / "vo-production"
                    / "creator" / "scripts"))
sys.path.append(str(RAW))
import asset_manifest  # noqa: E402  siapa mengerjakan apa
import vo_manifest  # noqa: E402  waktu kata dari jeda rekaman


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def pointer(p):
    """True bila file masih penunjuk Git LFS, bukan isinya."""
    try:
        with open(p, "rb") as f:
            return f.read(40).startswith(b"version https://git-lfs")
    except OSError:
        return False


def cek_mesin(kerja):
    """[pesan] syarat mesin yang belum terpenuhi."""
    out = []
    if sys.version_info < (3, 9):
        out.append("Python %d.%d; perlu 3.9 ke atas"
                   % sys.version_info[:2])
    for m, paket in (("numpy", "numpy"), ("PIL", "Pillow")):
        try:
            __import__(m)
        except ImportError:
            out.append("pustaka Python %s belum terpasang" % paket)
    for alat in ("ffmpeg", "ffprobe"):
        if not shutil.which(alat):
            out.append("%s tidak ada di PATH" % alat)
    if shutil.which("ffmpeg"):
        for opsi, wajib in (("-filters", ("ass", "drawtext", "amix")),
                            ("-encoders", ("libx264", "aac"))):
            t = subprocess.run(["ffmpeg", "-hide_banner", opsi],
                               capture_output=True, text=True, encoding="utf-8").stdout
            ada = set(re.findall(r"^\s*\S+\s+(\S+)", t, re.M))
            out += ["ffmpeg tanpa %s %s" % (opsi.strip("-")[:-1], w)
                    for w in wajib if w not in ada]
    for pola in FONT_WAJIB:
        f = sorted(FONT.glob(pola))
        if not f:
            out.append("font %s tidak ada" % pola)
        for p in f:
            if pointer(p):
                out.append("font %s masih penunjuk LFS; jalankan "
                           "`git lfs pull`" % p.name)
                break
            try:
                from PIL import ImageFont
                ImageFont.truetype(str(p), 20)
            except ImportError:
                break
            except OSError as e:
                out.append("font %s tidak terbaca: %s" % (p.name, e))
    os.makedirs(kerja, exist_ok=True)
    bebas = shutil.disk_usage(kerja).free / 1e9
    if bebas < 5:
        out.append("ruang kosong %.1f GB di folder kerja; perlu 5 GB "
                   "atau lebih" % bebas)
    return out


def versi(p):
    m = re.search(r"v(\d+)\.(\d+)\.(\d+)", p.name)
    return tuple(int(x) for x in m.groups()) if m else (0, 0, 0)


def nomor(judul):
    """Kunci blok: angka, 'prolog', atau 'epilog'."""
    s = str(judul or "").strip().lower()
    m = re.match(r"^(?:blok\s*|b0*)?(\d+)\b", s)
    return int(m.group(1)) if m else s.split(" ")[0]


def kode_blok(n):
    return "B%02d" % n if isinstance(n, int) else n


def cari_json(berkas, naskah_sha, isi):
    """JSON ber-field `isi` yang dibuat dari naskah ini, tanggal lalu versi
    naik (manifest baru v0.1.0 tidak kalah oleh manifest lama v1.x)."""
    out = []
    for p in sorted(set(berkas), key=lambda p: (
            p.name[:8] if p.name[:8].isdigit() else "", versi(p), p.name)):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(d, dict) and d.get(isi) \
                and d.get("naskah_sha256") == naskah_sha:
            out.append((p, d))
    return out


def tolak_ambigu(lama, baru):
    """Tanggal sama, satu seri 0.x dan satu seri 1.x+: nama berkas tidak bisa
    menentukan mana yang baru, jadi tidak ditebak."""
    if lama.name[:8] == baru.name[:8] and (versi(lama)[0] == 0) != (versi(baru)[0] == 0):
        raise ValueError("dua shot-manifest untuk blok yang sama: %s dan %s; "
                         "pilih dengan --plan" % (lama.name, baru.name))


class Episode:
    def __init__(self, a):
        import manifest_check as mc
        self.a, self.naskah = a, pathlib.Path(a.naskah).resolve()
        self.sha = sha(self.naskah)
        self.rows = mc.parse_locked_rows(self.naskah, 1.0)
        self.segs, salah = mc.script_segments(self.naskah, self.rows)
        if salah or not self.segs:
            raise ValueError(salah or "naskah tanpa judul blok")
        self.vo, self.vo_berkas = {}, []
        for p, d in cari_json(
                [pathlib.Path(x) for x in a.vo_manifest]
                or VO_DIR.glob("*vo-manifest*.json"), self.sha, "unit"):
            self.vo_berkas.append(p)
            self.vo.update({u["id_baris"]: u for u in d["unit"]})
        self.plan = {}
        for p, d in cari_json(
                list(PLAN_DIR.glob("*.json"))
                if not a.plan else map(pathlib.Path, a.plan),
                self.sha, "beats"):
            n = nomor(d.get("blok"))
            if not a.plan and n in self.plan:
                tolak_ambigu(self.plan[n][0], p)
            self.plan[n] = (p.resolve(), d)
        self.aset = [p for p in sorted(RAW.glob("*/result/MANIFEST.json"))
                     ] + [pathlib.Path(x).resolve()
                          for x in a.asset_manifest]
        self.kerja = pathlib.Path(a.kerja).resolve()

    def argumen_aset(self):
        return [x for p in self.aset for x in ("--asset-manifest", str(p))]

    def vo_gabungan(self):
        """Satu vo-manifest untuk gate dan adapter."""
        p = self.kerja / "vo-manifest.json"
        kepala = {}
        if self.vo_berkas:
            kepala = json.loads(self.vo_berkas[-1].read_text("utf-8"))
        # Waktu kata yang belum ada diukur dari rekamannya sendiri.
        for u in self.vo.values():
            f = pathlib.Path(self.a.vo_dir) / \
                pathlib.PurePosixPath(u["berkas"]).name
            if not u.get("kata_ts") and f.is_file() \
                    and sha(f) == u["sha256"]:
                u["kata_ts"] = vo_manifest.kata_dari_jeda(
                    str(f), u["teks_kanon"], u.get("teks_tts"))
        kepala.update(unit=[self.vo[r["id_baris"]] for r in self.rows
                            if r["id_baris"] in self.vo],
                      naskah_sha256=self.sha)
        p.write_text(json.dumps(kepala, indent=1, ensure_ascii=False)
                     + "\n", encoding="utf-8")
        return p

    # --- satu blok ---
    def baris_blok(self, i):
        """Baris yang diucapkan di segmen blok ini: JN penutup blok
        sebelumnya naik ke pembuka blok ini, JN penutupnya sendiri
        turun ke pembuka blok sesudahnya."""
        jn = re.compile(r"JN\d+[a-z]*$")
        ids = list(self.segs[i]["line_ids"])
        if i + 1 < len(self.segs) and jn.match(ids[-1]):
            ids = ids[:-1]
        if i and jn.match(self.segs[i - 1]["line_ids"][-1]):
            ids = [self.segs[i - 1]["line_ids"][-1]] + ids
        return ids

    def cek_suara(self, ids):
        kurang = [i for i in ids if i not in self.vo]
        out = ["VO: %d dari %d baris belum ada di vo-manifest (%s)"
               % (len(kurang), len(ids), ringkas(kurang))] \
            if kurang else []
        for i in ids:
            u = self.vo.get(i)
            if not u:
                continue
            f = pathlib.Path(self.a.vo_dir) / \
                pathlib.PurePosixPath(u["berkas"]).name
            if not f.is_file():
                out.append("VO: rekaman %s tidak ada di --vo-dir"
                           % f.name)
            elif sha(f) != u["sha256"]:
                out.append("VO: rekaman %s bukan yang tercatat di "
                           "vo-manifest (sha256 beda)" % f.name)
        return out

    def cek(self, i):
        """-> (kurang[], tertahan[], beat.json | None)"""
        n = nomor(self.segs[i]["heading"])
        ids = self.baris_blok(i)
        kurang = self.cek_suara(ids)
        jeda = [m for r in self.rows
                if i and r["id_baris"] == self.segs[i - 1]["line_ids"][-1]
                for m in r.get("penanda_jeda_rinci") or []
                if m.get("jenis") in ("silence", "quote")]
        plan_p, plan = self.plan.get(n, (None, {"beats": []}))
        if any(m["jenis"] == "quote" for m in jeda) and not any((b.get("kartu") or {}).get("varian") == "quote"
                            for b in plan["beats"]):
            kurang.append("batas babak: naskah meminta %s sebelum blok "
                          "ini, belum ada beatnya" % ", ".join(
                              "%s %g dtk" % (m["jenis"], m["durasi_dtk"])
                              for m in jeda))
        if plan_p is None:
            kurang.append("shot plan: belum ada untuk naskah ini di %s"
                          % PLAN_DIR.relative_to(SKILL.parent))
            return kurang, [], None
        ada = {x for b in plan["beats"] for x in b.get("baris") or []}
        hilang = [x for x in ids if x not in ada]
        if hilang:
            kurang.append("shot plan: baris tanpa beat (%s)"
                          % ringkas(hilang))
        d = self.kerja / kode_blok(n)
        d.mkdir(parents=True, exist_ok=True)
        vo = self.kerja / "vo-manifest.json"
        gate = [sys.executable, "-X", "utf8", str(GATE), "--manifest",
                str(plan_p), "--stage", "render", "--script",
                str(self.naskah), "--vo-manifest", str(vo)] \
            + self.argumen_aset()
        if self.a.mode == "final":
            gate += ["--tulis-bukti", str(d / "bukti-gshot.json")]
        r = subprocess.run(gate, capture_output=True, text=True, encoding="utf-8")
        (d / "gate-04.txt").write_text(r.stdout + r.stderr, "utf-8")
        baris = r.stdout.splitlines()
        # kalimat status penutup gate tidak menyebut beat, dilewati
        gagal = [x[5:] for x in baris if x.startswith("FAIL ")]
        tertahan = [x[5:] for x in baris if x.startswith("HELD ")]
        if r.returncode and not (gagal or tertahan):
            gagal = ["gate 04 berhenti: %s" % (
                (r.stderr or r.stdout).strip().splitlines() or ["?"])[-1]]
        kurang += ["gate 04: " + x for x in gagal]
        beat, lapor = d / "beat.json", d / "laporan-adapter.json"
        for f in (beat, lapor):
            if f.exists():
                f.unlink()
        ad = [sys.executable, "-X", "utf8", str(HERE / "plan_ke_beat.py"),
              "--shot-plan", str(plan_p), "--vo-manifest", str(vo),
              "--mode", self.a.mode, "--out", str(beat),
              "--report-out", str(lapor)] + self.argumen_aset()
        if self.a.mode == "final":
            ad += ["--gshot-bukti", str(d / "bukti-gshot.json")]
        r = subprocess.run(ad, capture_output=True, text=True, encoding="utf-8")
        if not beat.is_file():
            kurang.append("adapter 05: %s" % (
                (r.stderr or r.stdout).strip().splitlines() or ["?"])[-1])
            return kurang, tertahan, None
        rep = json.loads(lapor.read_text(encoding="utf-8")) \
            if lapor.is_file() else {}
        kurang += ["adapter 05: " + x for x in
                   list(rep.get("ditolak") or [])
                   + list(rep.get("unmapped") or [])]
        for x in peringatan_wash(rep):
            print("  ! %s adapter 05: %s" % (kode_blok(n), x))
        for b in json.loads(beat.read_text(encoding="utf-8"))["beats"]:
            for f in sorted(berkas_beat(b)):
                if pointer(f):
                    kurang.append("%s: %s masih penunjuk LFS; jalankan "
                                  "`git lfs pull`" % (
                                      b["kode"], pathlib.Path(f).name))
        return kurang, tertahan, beat


def peringatan_wash(rep):
    """Peringatan adapter soal wash yang tidak akan digambar."""
    return [x for x in rep.get("warnings") or []
            if "tidak digambar: mask[]" in x]


def ringkas(x, n=6):
    return ", ".join(x[:n]) + (" … +%d" % (len(x) - n)
                               if len(x) > n else "")


def berkas_beat(b):
    """Semua file yang dirujuk satu beat renderer."""
    out, antre = set(), [b]
    while antre:
        v = antre.pop()
        if isinstance(v, dict):
            antre += v.values()
        elif isinstance(v, list):
            antre += v
        elif isinstance(v, str) and len(v) < 600 and "/" in v \
                and os.path.isfile(v):
            out.add(v)
    return out


def sidik_kode():
    """Sidik kode yang menentukan piksel: renderer 05 dan pembuat 03."""
    h = hashlib.sha256()
    for p in sorted([*HERE.glob("*.py"), *RAW.glob("*.py"),
                     *RAW.glob("*/creator/scripts/*.py")]):
        if p != pathlib.Path(__file__).resolve() \
                and p.name != "pratinjau.py":  # tidak mengubah piksel
            h.update(p.name.encode() + p.read_bytes())
    return h.hexdigest()


def render_beat(beat_json, b, seg, sidik, tambahan):
    """-> (kode, 'ada'|'jadi'|pesan gagal)"""
    kode, tmp = b["kode"], seg / "sedang"
    akhir = seg / (kode + ".mp4")
    catat = seg / (kode + ".sidik")
    dek = seg / (kode + ".deklarasi.json")
    if akhir.is_file() and dek.is_file() and catat.is_file() \
            and catat.read_text(encoding="utf-8") == sidik:
        return kode, "ada"
    tmp.mkdir(exist_ok=True)
    out = tmp / (kode + ".mp4")
    log = seg / (kode + ".log")
    try:
        with open(log, "w", encoding="utf-8") as f:
            rc = subprocess.run(
                [sys.executable, "-X", "utf8",
                 str(HERE / "render_frame_peta.py"), "--beat",
                 str(beat_json), "--kode", kode, "--out", str(out)]
                + tambahan, stdout=f, stderr=subprocess.STDOUT,
                timeout=BATAS_BEAT_DETIK).returncode
    except subprocess.TimeoutExpired:
        return kode, "GAGAL lewat %d detik, lihat %s" % (
            BATAS_BEAT_DETIK, log)
    d2 = tmp / (kode + ".deklarasi.json")
    if rc or not out.is_file() or not d2.is_file():
        isi = log.read_text(encoding="utf-8", errors="replace").strip()
        return kode, "GAGAL " + (isi.splitlines() or ["tanpa pesan"])[-1]
    os.replace(d2, dek)
    os.replace(out, akhir)
    catat.write_text(sidik, encoding="utf-8")
    return kode, "jadi"


def pratinjau_beat(beat_json, b, out_dir):
    """-> (kode, None bila lolos | pesan FAIL), pratinjau beat peta."""
    r = subprocess.run(
        [sys.executable, "-X", "utf8", str(HERE / "pratinjau.py"), "--beat",
         str(beat_json), "--kode", b["kode"], "--out", str(out_dir)],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
        timeout=BATAS_BEAT_DETIK)
    baris = (r.stdout + r.stderr).strip().splitlines()
    for x in baris:
        if x.startswith("WARN "):
            print("  %s %s" % (b["kode"], x))
    if not r.returncode:
        return b["kode"], None
    salah = [x for x in baris if x.startswith("FAIL")] or baris[-1:]
    return b["kode"], "; ".join(salah) or "tanpa pesan"


def cek_peta(kerjaan, kerja, serentak):
    """Jumlah beat peta yang FAIL cek pratinjau (dicetak)."""
    import pratinjau
    cek = [k for k in kerjaan if pratinjau.beat_peta(k[1])]
    gagal = 0
    with cf.ThreadPoolExecutor(serentak) as ex:
        for kode, salah in ex.map(lambda k: pratinjau_beat(
                k[0], k[1], kerja / "pratinjau"), cek):
            if salah:
                gagal += 1
                print("  %s GAGAL pratinjau: %s" % (kode, salah[:400]))
    return gagal


def sudah_dirender(seg, kode, sidik):
    catat = seg / (kode + ".sidik")
    return (seg / (kode + ".mp4")).is_file() and catat.is_file() \
        and catat.read_text(encoding="utf-8") == sidik


def keadaan_repo():
    """(commit, berkas terlacak yang berubah). Dibaca sebelum merender:
    repo bisa berubah selama render berjam-jam."""
    berubah = subprocess.run(
        ["git", "-C", str(SKILL.parent), "status", "--porcelain",
         "--untracked-files=no"], capture_output=True, text=True, encoding="utf-8").stdout
    return (asset_manifest.commit_repo()
            or "tidak diketahui: bukan clone git",
            [x[3:] for x in berubah.splitlines()])


def catat_render(a, ep, siap, hasil, belum, argv, repo):
    """Tambah satu catatan ke <kerja>/catatan-render.json."""
    from importlib.metadata import PackageNotFoundError, version

    def pustaka(n):
        try:
            return version(n)
        except PackageNotFoundError:
            return "?"
    p = ep.kerja / "catatan-render.json"
    lama = []
    if p.is_file():
        try:
            lama = json.loads(p.read_text(encoding="utf-8"))
        except ValueError:      # rusak: disisihkan, tidak ditimpa
            os.replace(p, p.with_suffix(".rusak.json"))
    ff = subprocess.run(["ffmpeg", "-version"], capture_output=True,
                        text=True, encoding="utf-8").stdout.split("\n")[0][:60]
    seg = ep.kerja / "seg"
    lama.append({
        "siapa": a.oleh or "tidak diketahui: --oleh tidak diisi",
        "tanggal": datetime.datetime.now().astimezone().isoformat(
            timespec="seconds"),
        "cara": shlex.join(["python3", pathlib.Path(__file__).as_posix()]
                           + list(argv)),
        "dari_folder": os.getcwd(),
        "versi_repo": repo[0], "berkas_repo_berubah": repo[1],
        "mesin": "%s, Python %d.%d.%d, numpy %s, Pillow %s, %s" % (
            (sys.platform,) + sys.version_info[:3]
            + (pustaka("numpy"), pustaka("Pillow"), ff)),
        "mode": a.mode, "naskah_sha256": ep.sha,
        "shot_plan": {ep.plan[n][0].name: sha(ep.plan[n][0])
                      for n, _ in siap},
        "blok_belum_lengkap": belum,
        "segmen": {k: {"status": v, "sha256": sha(seg / (k + ".mp4"))}
                   if not v.startswith("GAGAL") else {"status": v[:400]}
                   for k, v in sorted(hasil.items())}})
    p.write_text(json.dumps(lama, indent=1, ensure_ascii=False) + "\n",
                 encoding="utf-8")
    return p


# satu beat peta (python + ffmpeg) memakai lebih dari 1 GB; 9 beat
# serentak menghabiskan 17 GB bebas (render blok 6, 2026-12-30)
GB_PER_BEAT = 2.5


def memori_bebas_gb():
    """RAM tersedia dalam GB, None bila tidak bisa dibaca."""
    try:
        if os.name == "nt":
            import ctypes

            class Status(ctypes.Structure):
                _fields_ = [("panjang", ctypes.c_ulong),
                            ("beban", ctypes.c_ulong)] + [
                    (n, ctypes.c_ulonglong) for n in (
                        "total", "bebas", "total_halaman", "bebas_halaman",
                        "total_virtual", "bebas_virtual", "ekstensi")]
            s = Status(panjang=ctypes.sizeof(Status))
            if not ctypes.windll.kernel32.GlobalMemoryStatusEx(
                    ctypes.byref(s)):
                return None
            return s.bebas / 2 ** 30
        for baris in pathlib.Path("/proc/meminfo").read_text(encoding="utf-8").splitlines():
            if baris.startswith("MemAvailable:"):
                return int(baris.split()[1]) / 2 ** 20
    except OSError:
        return None
    return None


def serentak_bawaan(inti=None, bebas_gb=None):
    """Jumlah beat serentak: dibatasi inti prosesor DAN memori bebas."""
    inti = inti or os.cpu_count() or 2
    bebas_gb = memori_bebas_gb() if bebas_gb is None else bebas_gb
    batas = max(1, inti - 1)
    if bebas_gb is None:
        return min(batas, 2)
    return max(1, min(batas, int(bebas_gb // GB_PER_BEAT)))


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--naskah", required=True)
    ap.add_argument("--vo-dir", required=True,
                    help="folder rekaman (di luar repo)")
    ap.add_argument("--kerja", required=True,
                    help="folder kerja (di luar repo)")
    ap.add_argument("--blok", action="append", default=[])
    ap.add_argument("--cek", action="store_true",
                    help="hanya cek, tidak merender")
    ap.add_argument("--beat-siap-saja", action="store_true",
                    help="render beat yang sudah bisa walau blok belum "
                         "lengkap; tetap keluar 1 dan menyebut sisanya")
    ap.add_argument("--mode", choices=("uji", "final"), default="uji")
    ap.add_argument("--plan", action="append", default=[],
                    help="shot plan di luar folder result 04")
    ap.add_argument("--vo-manifest", action="append", default=[],
                    help="vo-manifest di luar folder result 02")
    ap.add_argument("--asset-manifest", action="append", default=[],
                    help="MANIFEST tambahan (aset UJI di luar repo)")
    ap.add_argument("--video", action="store_true",
                    help="mode uji: render video (bawaan uji = lembar kontak)")
    ap.add_argument("--pratinjau", action="store_true",
                    help="hanya frame kecil beat peta ke <kerja>/pratinjau")
    ap.add_argument("--tanpa-pratinjau", action="store_true",
                    help="render penuh tanpa pratinjau lebih dulu")
    ap.add_argument("--oleh", default="",
                    help="siapa yang merender, untuk catatan-render.json")
    ap.add_argument("--serentak", type=int,
                    default=serentak_bawaan())
    a = ap.parse_args(argv)
    a.serentak = max(1, a.serentak)
    if a.mode == "final" and a.beat_siap_saja:
        ap.error("--beat-siap-saja hanya untuk --mode uji")
    kerja = pathlib.Path(a.kerja).resolve()
    if SKILL.parent in (kerja, *kerja.parents):
        ap.error("--kerja harus di luar repo")
    mesin = cek_mesin(kerja)
    for m in mesin:
        print("MESIN", m)
    if mesin:
        print("Berhenti: %d syarat mesin belum terpenuhi" % len(mesin))
        return 2
    try:
        ep = Episode(a)
    except (OSError, ValueError, SystemExit) as e:
        print("Berhenti: naskah tidak terbaca:", e)
        return 2
    semua = [nomor(s["heading"]) for s in ep.segs]
    minta = [nomor(b) for b in a.blok] or semua
    asing = [b for b in minta if b not in semua]
    if asing:
        print("Berhenti: blok %s tidak ada di naskah; yang ada: %s" % (
            ", ".join(map(str, asing)), ", ".join(map(str, semua))))
        return 2
    print("naskah %s | %d blok diminta | mode %s" % (
        ep.sha[:12], len(minta), a.mode))
    siap, belum = [], 0
    ep.vo_gabungan()
    with cf.ThreadPoolExecutor(a.serentak) as ex:
        hasil = list(ex.map(ep.cek, [semua.index(n) for n in minta]))
    for n, (kurang, tertahan, beat) in zip(minta, hasil):
        k = kode_blok(n)
        if kurang:
            belum += 1
            print("%s BELUM, %d hal:" % (k, len(kurang)))
            for x in kurang:
                print("  -", x[:400])
        else:
            print("%s SIAP" % k)
        for x in tertahan:
            if "akan diganti" in x or "label_ai" in x:
                print("  ! " + x)
        if tertahan:
            print("  %d hal tertahan untuk FINAL (%s)" % (
                len(tertahan), kerja / k / "gate-04.txt"))
        if beat and (not kurang or a.beat_siap_saja):
            siap.append((n, beat))
    if a.cek or not siap:
        print("HASIL CEK: %d siap, %d belum" % (len(minta) - belum, belum))
        return 1 if belum else 0
    if a.mode == "final":  # model blok menahan final (story-and-shots/model-blok.md)
        sys.path.insert(0, str(HERE.parents[3] / "04-shot-plan/story-and-shots/review-qc/scripts"))
        import cek_model_blok
        salah = [(n, x) for n, _ in siap for x in cek_model_blok.periksa(
            json.loads(ep.plan[n][0].read_text(encoding="utf-8")))]
        for n, (kode, aturan, sebab) in salah:
            print("FAIL MODEL BLOK %s %s [%s] %s" % (kode_blok(n), kode, aturan, sebab))
        if salah:
            return 1
    seg = kerja / "seg"
    seg.mkdir(exist_ok=True)
    kode_sidik, sha_aset, kerjaan = sidik_kode(), {}, []
    for n, bj in siap:
        extra = []
        if a.mode == "final":
            extra = ["--shot-plan", str(ep.plan[n][0]), "--gshot-bukti",
                     str(kerja / kode_blok(n) / "bukti-gshot.json"),
                     "--vo-manifest", str(kerja / "vo-manifest.json")] \
                + ep.argumen_aset()
        for b in json.loads(bj.read_text(encoding="utf-8"))["beats"]:
            h = hashlib.sha256((kode_sidik + a.mode + json.dumps(
                b, sort_keys=True)).encode())
            for f in sorted(berkas_beat(b)):
                if f not in sha_aset:
                    sha_aset[f] = sha(f)
                h.update(sha_aset[f].encode())
            kerjaan.append((bj, b, seg, h.hexdigest(), extra))
    gagal, status_seg, repo = 0, {}, keadaan_repo()
    # [keputusan user 2026-12-31] uji bawaan = lembar kontak per shot
    if a.mode == "uji" and not a.video and not a.pratinjau:
        import lembar_uji
        for n, bj in siap:
            gagal += lembar_uji.main([
                "--beat", str(bj), "--plan", str(ep.plan[n][0]), "--out",
                str(kerja / "lembar"), "--nama", "lembar-" + kode_blok(n)]) != 0
        # lembar bukan cek: gate pratinjau beat peta tetap dijalankan
        if not a.tanpa_pratinjau:
            gagal += cek_peta(kerjaan, kerja, a.serentak)
        print("HASIL LEMBAR: %d blok, %d gagal, %d blok belum lengkap -> %s"
              % (len(siap), gagal, belum, kerja / "lembar"))
        return 1 if gagal or belum else 0
    # pratinjau dulu; beat peta yang FAIL tidak dirender penuh
    if a.pratinjau or not a.tanpa_pratinjau:
        import pratinjau
        cek = [k for k in kerjaan if pratinjau.beat_peta(k[1])
               and (a.pratinjau or not sudah_dirender(
                   seg, k[1]["kode"], k[3]))]
        ditolak = set()
        with cf.ThreadPoolExecutor(a.serentak) as ex:
            for kode, salah in ex.map(lambda k: pratinjau_beat(
                    k[0], k[1], kerja / "pratinjau"), cek):
                if salah:
                    ditolak.add(kode)
                    gagal += 1
                    status_seg[kode] = "GAGAL pratinjau: " + salah
                    print("  %s %s" % (kode, status_seg[kode][:400]))
        print("PRATINJAU %d beat peta, %d gagal -> %s" % (
            len(cek), len(ditolak), kerja / "pratinjau"))
        if a.pratinjau:
            return 1 if ditolak or belum else 0
        kerjaan = [k for k in kerjaan if k[1]["kode"] not in ditolak]
    with cf.ThreadPoolExecutor(a.serentak) as ex:
        for f in cf.as_completed([ex.submit(render_beat, *k)
                                  for k in kerjaan]):
            kode, status = f.result()
            gagal += status.startswith("GAGAL")
            status_seg[kode] = status
            print("  %s %s" % (kode, status[:400]), flush=True)
    print("CATATAN", catat_render(a, ep, siap, status_seg, belum,
                                  sys.argv[1:] if argv is None else argv,
                                  repo))
    print("HASIL RENDER: %d segmen ada, %d gagal, %d blok belum lengkap "
          "-> %s" % (sum(not v.startswith("GAGAL") for v in status_seg.values()),
                        gagal, belum, seg))
    return 1 if gagal or belum else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
