#!/usr/bin/env python3
"""Shot plan generik: RENCANA-VISUAL.json + VO -> shot manifest satu blok.

  python -X utf8 buat_blok.py N [--kerja FOLDER] [--titipan REPO-TITIPAN] [--mode klip|uji] [--unduh]

Bawaan dari env: ATLAS_PROFIL, ATLAS_KERJA, ATLAS_TITIPAN (lalu kunci profil
"titipan_repo"). Data episode: result/episode/README.md.

FOLDER berisi naskah (kunci profil "naskah"), clio/cliopatria.geojson, peta/ (Natural Earth), dan
menampung tiles/, vo/, gambar/, kerja-blok/. Aturan hasil: ../../model-blok.md.
Catatan: adegan perang blok 4 (PERANG) masih khusus episode 2.

mode klip = VO asli wajib, semua still wajib ada (tidak ada pengganti).
mode uji  = VO hening perkiraan dan still pengganti diizinkan, HANYA untuk
            folder uji; tidak pernah masuk folder klip.
Keluar 0 = shot manifest ditulis; 1 = ada yang kurang (disebut satu per satu).
Semua tebakan dicatat ke kerja-blok/BNN/tebakan.txt.
"""
import contextlib, time
import argparse, glob, hashlib, json, math, os, pathlib, re, shutil, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "review-qc/scripts"))
from cek_model_blok import ALASAN_TRANSISI_OTOMATIS  # noqa: E402
from fakta_kota import tambah_kota  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("blok", help="nomor blok atau prolog")
ap.add_argument("--mode", choices=("klip", "uji"), default="klip")
ap.add_argument("--rencana")
ap.add_argument("--profil", help="JSON profil episode (result/episode/); bawaan: env ATLAS_PROFIL, lalu Baghdad")
ap.add_argument("--kerja", help="folder kerja; bawaan: env ATLAS_KERJA")
ap.add_argument("--titipan", help="clone repo titipan; bawaan: env ATLAS_TITIPAN, lalu profil titipan_repo")
ap.add_argument("--repo", help="akar repo atlas yang ditulisi; bawaan: repo tempat skrip ini")
ap.add_argument("--naskah")
ap.add_argument("--audio", help="folder berisi senyap.wav dan masuk/")
ap.add_argument("--unduh", action="store_true", help="unduh tile DEM yang kurang (AWS Terrain Tiles)")
ap.add_argument("--tanpa-fetch", action="store_true")
a = ap.parse_args()

P = json.loads(pathlib.Path(a.profil or os.environ.get("ATLAS_PROFIL") or pathlib.Path(__file__).resolve().parents[2]
                            / "result/episode/baghdad-1251-1264.json").read_text(encoding="utf-8"))
REPO = pathlib.Path(a.repo).resolve() if a.repo else pathlib.Path(__file__).resolve().parents[5]
_kerja = a.kerja or os.environ.get("ATLAS_KERJA")
_titipan = a.titipan or os.environ.get("ATLAS_TITIPAN") or P.get("titipan_repo")
if not _kerja or not _titipan:
    ap.error("butuh --kerja (atau env ATLAS_KERJA) dan --titipan (atau env ATLAS_TITIPAN / profil titipan_repo)")
M = pathlib.Path(_kerja).resolve()
TITIPAN = (REPO / _titipan).resolve() if not a.titipan and not os.environ.get("ATLAS_TITIPAN") else pathlib.Path(_titipan).resolve()
ASET = P["aset"]  # nama berkas aset dan data fakta
KHUSUS = P.get("khusus") == "ep2-baghdad"  # adegan perang di kode ini hanya sah untuk episode 2
SERAH = TITIPAN / P["titipan_serah"]
NASKAH = pathlib.Path(a.naskah).resolve() if a.naskah else M / P["naskah"]
TGL = P["tanggal_berkas"]
SK = REPO / "skill"
RAW = SK / "03-raw-asset"
ENV = RAW / "environment/result"
SM = SK / "04-shot-plan/story-and-shots/result/shot-manifest"
PROLOG = str(a.blok).lower() == "prolog"
N = 0 if PROLOG else int(a.blok)
KB = M / ("kerja-blok" if a.mode == "klip" else "kerja-uji") / ("B%02d" % N)
for d in (KB, KB / "rekaman", M / "vo", M / "gambar"):
    d.mkdir(parents=True, exist_ok=True)
TEBAK, KURANG = [], []
def tebak(s):
    if s not in TEBAK:
        TEBAK.append(s)

sys.path.insert(0, str(SK / "07-assembly/assembly-and-delivery/review-qc/scripts"))
sys.path.insert(0, str(RAW / "environment/creator/scripts"))
sys.path.insert(0, str(RAW / "shield/creator/scripts"))
import manifest_check as mc  # noqa: E402
from shield_flag_coa import PARTIES  # noqa: E402
import render_panel_dem as rpd  # noqa: E402
from buat_mask_wilayah import PETA_NAMA  # noqa: E402
from tier_render import NEGARA_ALIAS, canonical_negara, pemicu_pihak, pemicu_rujukan  # noqa: E402
import wilayah_perkiraan  # noqa: E402
from tier_render import BERDIRI  # noqa: E402
# luas perkiraan hanya dari file episode ini
WILAYAH = wilayah_perkiraan.pilih({"episode_id": P["episode_id"]})
import fakta_peta  # noqa: E402
from wash_warna import WASH_BORDER_DUNIA, border_untuk_frame_km, garis_temu_untuk_frame_km  # noqa: E402
from model_30s import SPAN_WORLD_FURNITURE_HILANG  # noqa: E402
sys.path += [str(RAW / "environment/creator/scripts"), str(RAW / "ship/creator/scripts")]

def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)

def git(*x, binary=False):
    return subprocess.run(["git", "-C", str(TITIPAN), *x], capture_output=True, check=True).stdout

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

# ---------- naskah ----------
rows = mc.parse_locked_rows(NASKAH, 1.0)
ROW = {r["id_baris"]: r for r in rows}
segs, salah = mc.script_segments(NASKAH, rows)
assert not salah, salah
def nomor(h):
    m = re.match(r"(?i)blok\s+(\d+)", h)
    return int(m.group(1)) if m else h.split()[0].lower()
IDX = [nomor(s["heading"]) for s in segs]
if PROLOG:
    if "prolog" not in IDX:
        sys.exit("prolog tidak ada di naskah; ada: %s" % IDX)
    I = IDX.index("prolog")
elif N not in IDX:
    sys.exit("blok %d tidak ada di naskah; ada: %s" % (N, IDX))
else:
    I = IDX.index(N)
JN = re.compile(r"JN\d+[a-z]*$")
ids = list(segs[I]["line_ids"])
if I + 1 < len(segs) and JN.match(ids[-1]):
    ids = ids[:-1]
prev_last = segs[I - 1]["line_ids"][-1] if I else None
if prev_last and JN.match(prev_last):
    ids = [prev_last] + ids
T = {i: ROW[i]["teks_kanon"] for i in ids}
JEDA = [m for m in (ROW[prev_last].get("penanda_jeda_rinci") or [] if prev_last else [])
        if m.get("jenis") in ("silence", "quote")]

# ---------- ambil VO dan gambar dari titipan (origin/main) ----------
if not a.tanpa_fetch:
    _f = subprocess.run(["git", "-C", str(TITIPAN), "fetch", "-q", "origin", "main"], capture_output=True)
    if _f.returncode:
        sys.exit("KURANG fetch titipan gagal (data bisa basi): %s\n  pakai --tanpa-fetch bila sengaja"
                 % _f.stderr.decode("utf-8", "replace").strip()[-300:])
_ls = git("ls-tree", "-r", "origin/main", "--",
          *P["titipan_vo"], *P["titipan_gambar"]).decode("utf-8").splitlines()
BLOB = {x.split("\t", 1)[1]: x.split()[2] for x in _ls}
pohon = list(BLOB)
def _sama(ke, blob):
    d = ke.read_bytes()
    return hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest() == blob
def ambil(path, ke):
    if not ke.exists() or (path in BLOB and not _sama(ke, BLOB[path])):
        ke.parent.mkdir(parents=True, exist_ok=True)
        ke.write_bytes(git("show", "origin/main:" + path))
    return ke

vo_src = {}
VO_DIR = tuple(d + "/" for d in P["titipan_vo"])  # yang belakang menang (rekaman ralat)
for akar in VO_DIR:
    for p in pohon:
        if p.startswith(akar) and p.endswith((".mp3", ".wav")):
            vo_src[pathlib.PurePosixPath(p).stem] = p
vo_teks = {}
for akar in VO_DIR:
    for p in (p for p in pohon if p.startswith(akar) and p.endswith(".json")):
        try:
            for x in json.loads(git("show", "origin/main:" + p)).get("baris", []):
                vo_teks[x["kode"]] = x.get("teks")
        except ValueError:
            pass
rekam = KB / "rekaman"
for i in ids:
    basi = i in vo_src and vo_teks.get(i) not in (None, T[i])
    if basi and a.mode != "uji":
        KURANG.append("VO %s: teks rekaman beda dari naskah" % i)
    elif basi:
        tebak("PERINGATAN VO %s: rekaman masih teks lama, dipakai desis pengganti sampai rekaman baru ada" % i)
    if i in vo_src and not basi:
        ext = pathlib.PurePosixPath(vo_src[i]).suffix
        akar = pathlib.PurePosixPath(vo_src[i]).parts[1]  # folder versi (vo-v3.0.x), bukan folder blok: ralat tidak tertutup cache lama
        src = ambil(vo_src[i], M / "vo" / ("" if akar == pathlib.PurePosixPath(P["titipan_vo"][0]).name else akar) / (i + ext))
        shutil.copy(src, rekam / (i + ext))
    elif basi and a.mode != "uji":
        pass  # sudah dicatat KURANG di atas
    elif a.mode == "uji":
        d = round(len(T[i].split()) / 2.35, 2)
        run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i",
             "anoisesrc=r=24000:a=0.004:d=%s" % d, "-ac", "1", "-b:a", "128k", str(rekam / (i + ".mp3"))])
        tebak("VO %s: PENGGANTI hening/desis %s dtk (uji)" % (i, d))
    else:
        KURANG.append("VO %s belum ada di %s" % (i, P["titipan_vo"][0]))

# ---------- rencana visual ----------
# "skill/..." = berkas di repo ini; selain itu di folder serah titipan
_rv = P["rencana_visual"]
RP = pathlib.Path(a.rencana) if a.rencana else (
    REPO if _rv.startswith("skill/") else SERAH) / _rv
if not RP.is_file():
    KURANG.append("RENCANA-VISUAL.json belum ada: %s" % RP)
if KURANG:
    print("\n".join("KURANG " + k for k in KURANG)); sys.exit(1)
_rencana = json.loads(RP.read_text(encoding="utf-8"))
RENC = _rencana["blok"]
ENT = _rencana.get("prolog") if PROLOG else (RENC.get(str(N)) or RENC.get("%02d" % N))
if not ENT:
    print("KURANG rencana visual blok %d belum ada" % N); sys.exit(1)
def baris_dari(kode):
    if kode in ROW:
        return kode
    m = re.match(r"(.*?\d)[a-z]+$", kode)
    return m.group(1) if m and m.group(1) in ROW else None
# kartu data yang hanya mengulang narasi ditolak gate. Penggantinya HARUS dipilih
# di sini (cocok dengan kalimatnya); alat tidak pernah mengambil still sisa.
TAMBALAN = json.loads((REPO / P["tambalan"]).read_text(encoding="utf-8")) if P.get("tambalan") else {}
def tambal(e):
    t = TAMBALAN.get(e["kode"])
    if not t:
        return e
    out = dict(e, **{k: v for k, v in t.items() if k != "peta"})
    if "data" not in t and t.get("tampil") == "still":
        out.pop("data", None)
    if t.get("peta"):
        out["peta"] = dict(e.get("peta") or {}, **t["peta"])
    return out
ENT = [tambal(e) for e in ENT]
# sisipan rencana dari profil, urutannya tetap: wash, salin peta, ganti entri, salin entri
SIS = P.get("sisipan") or {}
for _k, _w in (SIS.get("wash_tambah") or {}).items():
    ENT = [dict(e, peta=dict(e["peta"], wash=e["peta"]["wash"] + _w)) if e["kode"] == _k else e for e in ENT]
for _s in SIS.get("salin_peta") or []:  # entri peta baru memakai peta entri lain
    for _i, _e in enumerate(ENT):
        if _e["kode"] == _s["sesudah"] and any(x["kode"] == _s["dari"] for x in ENT):
            _p = next(x for x in ENT if x["kode"] == _s["dari"])["peta"]
            ENT[_i+1:_i+1] = [{"kode": _s["kode"], "tampil": "peta", "tahun": _s["tahun"], "peta": dict(_p, wash=list(_s["wash"]))}]
            break
for _k, _baru in (SIS.get("ganti_entri") or {}).items():
    ENT = [y for e in ENT for y in (json.loads(json.dumps(_baru)) if e["kode"] == _k else [e])]
for _s in SIS.get("salin_entri") or []:
    ENT = [y for e in ENT for y in ([e, dict(next(x for x in ENT if x["kode"] == _s["dari"]), kode=_s["kode"])] if e["kode"] == _s["sesudah"] and any(x["kode"] == _s["dari"] for x in ENT) else [e])]
per = {}
for e in ENT:
    k = baris_dari(e["kode"])
    if k is None:
        tebak("rencana: kode %s tidak ada di naskah, diabaikan" % e["kode"])
    else:
        per.setdefault(k, []).append(e)

# ---------- vo-manifest resmi ----------
vom = KB / "vo-manifest.json"
if vom.exists():
    vom.unlink()
r = run([sys.executable, "-X", "utf8", str(SK / "02-voice-over/vo-production/creator/scripts/vo_manifest.py"),
         "--naskah", str(NASKAH), "--vo-dir", str(rekam), "--bahasa", "en", "--speed", "88",
         *(["--napas-dtk", str(P["napas_dtk"])] if P.get("napas_dtk") else []),
         "--hanya-id", ",".join(ids), "--keluar", str(vom)])
if not vom.is_file():
    print("KURANG vo-manifest gagal:", (r.stdout + r.stderr)[-1500:]); sys.exit(1)
VO = json.loads(vom.read_text(encoding="utf-8"))
UNIT = {u["id_baris"]: u for u in VO["unit"]}

# ---------- acuan field kontrak (profil: templat netral atau contoh blok 5 Baghdad) ----------
_acuan = P["acuan_kontrak"]["manifest"]  # "skill/..." = dari akar repo; selain itu dari shot-manifest
ref5 = json.load(open(glob.glob(str((REPO if _acuan.startswith("skill/") else SM) / _acuan))[0], encoding="utf-8"))
MAP5 = {x["kode"]: x for x in ref5["beats"]}[P["acuan_kontrak"]["beat"]]
CAT = sorted(MAP5["inventaris_aset"])
def inventaris(dipakai):
    return {c: dipakai.get(c) or {"status": "tidak-dipakai", "alasan": "tidak ada unsur %s di beat ini" % c}
            for c in CAT}
def pakai(ref, trig, fk=None):
    d = {"status": "dipakai", "ref": ref if isinstance(ref, list) else [ref], "trigger": "beat: " + (trig or "label"),
         "ukuran": "fullscreen", "wash_state": "non-wash", "palet": "palet-v4"}
    if fk:
        d["zoom_frame_km"] = fk
    return d

# ---------- kartu subtitle ----------
def kalimat(t):
    return [s for s in re.split(r"(?<=[.?!])\s+", t) if s]
def potongan(t, maks=62):
    from isi_field_shotplan import nama_utuh
    for nama in nama_utuh(t):  # nama diri tidak dipotong antar kartu
        t = t.replace(nama, nama.replace(" ", "\x00"))
    out = []
    for kal in kalimat(t):
        cur = ""
        for bag in re.split(r"(?<=[,;:])\s+", kal):
            for w_grup in ([bag] if len(bag) <= maks else bag.split()):
                if cur and len(cur) + 1 + len(w_grup) > maks:
                    out.append(cur); cur = w_grup
                else:
                    cur = (cur + " " + w_grup).strip()
        out.append(cur)
    return [c.replace("\x00", " ") for c in out]
def kartu_baris(lid):
    """[(teks, mulai, selesai)] relatif ke awal rekaman baris."""
    u = UNIT[lid]
    kt = u.get("kata_ts") or []
    D = u["durasi_dtk"]
    words = T[lid].split()
    def waktu(i):
        if i < len(kt):
            return kt[i]["mulai_s"]
        return D * i / len(words)
    chunks, idx, n = potongan(T[lid]), [], 0
    for c in chunks:
        idx.append(n); n += len(c.split())
    starts = [waktu(i) for i in idx]
    starts[0] = 0.0
    cards = [[c, s, (starts[j + 1] if j + 1 < len(chunks) else D)] for j, (c, s) in enumerate(zip(chunks, starts))]
    j = 0
    while len(cards) > 1 and j < len(cards):
        c, s, e = cards[j]
        if e - s < 1.05:
            k = j - 1 if j and len(cards[j - 1][0]) + len(c) <= 84 else (j + 1 if j + 1 < len(cards) else j - 1)
            lo, hi = sorted((j, k))
            gab = [cards[lo][0] + " " + cards[hi][0], cards[lo][1], cards[hi][2]]
            if len(gab[0]) <= 90 and gab[2] - gab[1] <= 7.0:
                cards[lo:hi + 1] = [gab]; j = 0; continue
        j += 1
    out = []
    for c, s, e in cards:
        if e - s > 7.0:  # pecah dua di tengah kata
            w = c.split(); h = len(w) // 2; m = s + (e - s) * h / len(w)
            out += [(" ".join(w[:h]), s, m), (" ".join(w[h:]), m, e)]
        else:
            out.append((c, s, e))
    return out

# ---------- kota ----------
FP = ENV / ASET["fakta_peta"]
fakta = json.loads(FP.read_text(encoding="utf-8"))
# nama negeri: label wilayah, tidak pernah pin kota
BUKAN_KOTA = set(P["bukan_kota"])
def kota_terdekat(ll, cerita):
    cerita = cerita.lower()
    calon = [(math.hypot((v["lonlat"][0] - ll[0]) * math.cos(math.radians(ll[1])), v["lonlat"][1] - ll[1]), n)
             for n, v in fakta["kota"].items() if n.lower() not in BUKAN_KOTA
             and re.search(r"\b%s\b" % re.escape(n.lower()), cerita)]
    return min(calon)[1] if calon and min(calon)[0] <= 6 else None

def kota_fakta(nama, lonlat, tier):
    if nama not in fakta["kota"]:
        entri = {"lonlat": lonlat, "peran": "cerita",
            "zaman": [{"dari": P["tahun_episode"][0] // 100 * 100,
                      "sampai": P["tahun_episode"][1] // 100 * 100 + 100, "status": "belum-dicek"}],  # rentang sementara: HELD sampai ada sumber
            "sumber": [{"url": "https://en.wikipedia.org/wiki/" + nama.replace(" ", "_"),
                        "isi": "BELUM DIVERIFIKASI: koordinat dari rencana visual"}]}
        fakta["kota"].update(tambah_kota(FP, nama, entri)["kota"])
        tebak("kota baru %s %s ditambah ke fakta-peta lokal, sumber belum diperiksa" % (nama, lonlat))
    return fakta["kota"][nama]
def kelas_kota(nama):
    return {"penting": "kota-penting", "tambahan": "kota-tambahan"}.get(fakta["kota"][nama]["peran"], "kota-cerita")

def isi_kota(kota, wil, bbox, span, tahun):
    """Area kosong diisi kota yang sudah dicek (environment-rules "Cek fakta peta", butir 2)."""
    from fakta_peta import status_kota, DITOLAK
    w_, s_, e_, n_ = bbox
    batas = {12: 18, 24: 18, 40: 8, 64: 5}.get(span, 4)
    rx, ry = (0.035, 0.03) if span <= 12 else (0.055, 0.04) if span <= 24 else (0.11, 0.06)
    dipakai = [q for _, q in kota] + [w[1] for w in wil]
    urut = {"penting": 0, "cerita": 1, "tambahan": 2}
    baru = set()
    lewati = state.get("tanpa_kota") or []
    for nama, v in sorted(fakta["kota"].items(), key=lambda kv: (urut.get(kv[1].get("peran"), 3), kv[0])):
        if len(kota) >= batas:
            break
        q = v["lonlat"]
        if nama.lower() in BUKAN_KOTA or nama in lewati or nama in dict(kota) or status_kota(nama, tahun)[0] in DITOLAK + ("belum-dicek",):
            continue
        x, y = (q[0] - w_) / (e_ - w_), (q[1] - s_) / (n_ - s_)
        if not (0.11 < x < 0.89 and 0.18 < y < 0.84) or (y < 0.28 and 0.25 < x < 0.75):
            continue
        if any(abs(q[0] - r[0]) < rx * span and abs(q[1] - r[1]) < ry * span for r in dipakai):
            continue
        kota.append((nama, q))
        dipakai.append(q)
        baru.add(nama)
    return baru

# ---------- panel ----------
TILES = M / "tiles"
RIVERS = M / "peta/dari-muse/peta-mentah/ne_10m_rivers_lake_centerlines.zip"
MANI_ENV = RAW / "environment/result/MANIFEST.json"
def tile_ada(pusat, span):
    bbox = rpd.bbox_dari_pusat_span(pusat, span, (16, 9))
    z = rpd.zoom_tile(span, 2560)
    return rpd.tile_kurang(str(TILES), z, rpd.daftar_tile(bbox, z))
def panel(pusat, span):
    slug = "v3-%d-%d" % (round(pusat[0] * 100), round(pusat[1] * 100))
    slug = slug.replace("--", "-m")
    out = ENV / "base-map" / ("%s-%s-environment-base-map-panel-dem-span%d-uji.png" % (TGL, slug, span))
    meta = out.with_name(out.name[:-4] + ".meta.json")
    if not meta.is_file():
        kurang = tile_ada(pusat, span)
        if kurang and not a.unduh:
            KURANG.append("panel %s span %d: %d tile DEM tidak ada (contoh %s); pakai --unduh" % (pusat, span, len(kurang), kurang[0]))
            return None
        if kurang:
            sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
            import ubin
            z = rpd.zoom_tile(span, 2560)
            ubin.unduh(rpd, str(TILES), z, rpd.daftar_tile(rpd.bbox_dari_pusat_span(pusat, span, (16, 9)), z))
        cmd = [sys.executable, "-X", "utf8", str(RAW / "environment/creator/scripts/render_panel_dem.py"),
               "--pusat=%s,%s" % tuple(pusat), "--span-deg", str(span), "--nama", "%s-span%d" % (slug, span),
               "--out", str(out), "--tiles-dir", str(TILES), "--rivers-zip", str(RIVERS)]
        if kurang:
            cmd.append("--izinkan-unduh")
            tebak("panel %s span %d: %d tile DEM diunduh dari AWS Terrain Tiles" % (pusat, span, len(kurang)))
        r = run(cmd, env=dict(os.environ, PYTHONUTF8="1"))
        if not meta.is_file():
            KURANG.append("panel %s span %d gagal: %s" % (pusat, span, (r.stderr or r.stdout)[-300:]))
            return None
    daftar(out, MANI_ENV, "Claude Sonnet", "render_panel_dem.py", "AWS Terrain Tiles Terrarium; Natural Earth",
           "Terrarium per-constituent; Natural Earth PD", "test — UJI panel v3, belum vonis", jenis="polos")
    daftar(out.with_name(out.name[:-4] + "-sungai-alpha.png"), MANI_ENV, "Claude Sonnet", "render_panel_dem.py", "Natural Earth rivers",
           "Natural Earth PD", "test — UJI layer sungai v3, belum vonis", jenis="polos")
    m = json.loads(meta.read_text(encoding="utf-8"))
    return {"base_ref": "base-map/" + out.name, "bbox": m["bbox"], "span_deg": span, "frame_km": round(span * 93),
            "anchor_lonlat": pusat, "proyeksi": "mercator", "lebar_px": 2560, "resep": "palet-v4",
            "sungai_ref": "base-map/" + out.name[:-4] + "-sungai-alpha.png"}

@contextlib.contextmanager
def kunci():
    """Satu penulis manifest sekaligus (blok dicek paralel)."""
    d = M / ".kunci-manifest"
    while True:
        try:
            d.mkdir()
            break
        except (FileExistsError, PermissionError):
            try:  # kunci sisa proses yang mati: lewat 30 menit dianggap basi
                if time.time() - d.stat().st_mtime > 1800:
                    d.rmdir()
            except OSError:
                pass
            time.sleep(0.3)
    try:
        yield
    finally:
        d.rmdir()


@kunci()
def daftar(f, manifest, siapa, alat, source, licence, status, jenis=None, gambar_ai=False):
    d = json.loads(manifest.read_text(encoding="utf-8"))
    entries = d if isinstance(d, list) else d.get("aset") or d.get("entries") or d.get("assets")
    nama = f.relative_to(manifest.parent).as_posix()
    for e in entries or []:
        if e.get("name") == nama and e.get("sha256") == sha(f):
            return
    cara = KB / "cara.txt"
    cara.write_text("malam/buat_blok.py blok %d (lihat CATATAN-ALAT.md)" % N, encoding="utf-8")
    cmd = [sys.executable, "-X", "utf8", str(RAW / "asset_manifest.py"), "--daftar", str(f), "--manifest", str(manifest),
           "--siapa", siapa, "--diminta", "render UJI v3 blok %d" % N, "--alat", alat, "--cara-berkas", str(cara),
           "--diperiksa", "belum dilihat saat didaftar", "--source", source, "--licence", licence, "--status", status]
    if jenis:
        cmd += ["--jenis-base", jenis]
    if gambar_ai:
        cmd.append("--gambar-ai")
    r = run(cmd)
    if r.returncode:
        KURANG.append("daftar aset %s gagal: %s" % (f.name, (r.stderr or r.stdout)[-300:]))

# tag "AI generated" bawaan gambar Muse (dilihat per pojok 2026-12-31); tanpa
# deklarasi ini perender mencap pelat kedua di atasnya
BERTAG_LAMA = tuple(P.get("still_bertag_lama") or [])  # still bertag di luar penamaan -v3-
KOTAK_LAMA = [1740, 1085, 2040, 1145]  # terlalu sempit untuk pelat gelap: sisa pelat tertinggal saat gerak
sys.path.insert(0, str(RAW / "still/creator/scripts"))
KOTAK_STILL = P.get("kotak_tag_khusus") or []
def kotak_tag(nama, ukuran):
    for x in KOTAK_STILL:
        if x["nama"] in nama and ukuran == tuple(x["ukuran"]):
            return list(x["kotak"])
    return [1720, 1062, 2040, 1145] if ukuran == (2048, 1152) else None

@kunci()
def tandai_tag(manifest, f):
    from PIL import Image as _I
    im = _I.open(f)
    k = kotak_tag(f.name, im.size)
    if not k:
        return
    baku = k
    if baku not in [x["kotak"] for x in KOTAK_STILL]:  # tag rendah tidak terbaca di kotak tinggi: pakai kotak sempit
        from still_pakai import label_di_gambar
        if label_di_gambar(im, baku):
            k = KOTAK_LAMA
    d = json.loads(manifest.read_text(encoding="utf-8"))
    for e in d:
        if e.get("name") == f.relative_to(manifest.parent).as_posix() and (e.get("label_ai") or {}).get("kotak") in (None, KOTAK_LAMA, baku) and (e.get("label_ai") or {}).get("kotak") != k:
            e["label_ai"] = {"teks": "AI generated", "kotak": k}
            akhir = "\r\n" if b"\r\n" in manifest.read_bytes() else "\n"
            manifest.write_bytes((json.dumps(d, indent=2, ensure_ascii=False) + "\n").replace("\n", akhir).encode("utf-8"))

# ---------- still ----------
SCENE = RAW / "still/result/scene-still"
EXT = (".png", ".webp", ".jpg", ".jpeg")
def norm(s):
    s = pathlib.PurePosixPath(str(s).replace("\\", "/")).name.lower()
    return re.sub(r"\.(png|webp|jpe?g)$", "", s)
def cari_still(nama, kode):
    k = norm(nama) if nama else None
    if nama and str(nama).startswith("scene-still/"):  # pengganti dari stok
        f_ = SCENE / pathlib.PurePosixPath(nama).name
        if f_.is_file():
            return f_
    if nama and str(nama).startswith("dari-"):  # jalur relatif atlas-titipan dari rencana visual
        if (TITIPAN / nama).is_file():
            return TITIPAN / nama
        if subprocess.run(["git", "-C", str(TITIPAN), "cat-file", "-e", "origin/main:" + nama], capture_output=True).returncode == 0:
            return ambil(nama, M / "gambar" / pathlib.PurePosixPath(nama).name)
    KARTU = P["titipan_kartu"]
    # kartu tanpa halo (keputusan 2026-12-31) menang atas kartu lama
    for p in sorted([p for p in pohon if p.startswith(KARTU + "/")], reverse=True):
        s_ = re.sub(r"-?tanpa-?halo", "", norm(p))
        if k and p.lower().endswith(EXT) and (s_ == k or s_.endswith(k) or k in s_):
            return ambil(p, M / "gambar" / ("tanpahalo-" + pathlib.PurePosixPath(p).name))
    urut = [p for d in P["titipan_gambar"] if d != KARTU
            for p in sorted([p for p in pohon if p.startswith(d + "/")
                             and "/raw/" not in p], reverse=True)]
    def lokal_nama(p):  # nama lokal membedakan versi still bernama sama
        m = re.search(r"gambar-v3\.(\d)/", p)
        return ("v3%s-" % m.group(1) if m else "") + pathlib.PurePosixPath(p).name
    lokal = sorted(SCENE.glob("*"), reverse=True)
    for cocok in (lambda s: s == k, lambda s: k and (s.endswith(k) or k in s)):
        for p in urut:
            if p.lower().endswith(EXT) and cocok(norm(p)):
                return ambil(p, M / "gambar" / lokal_nama(p))
        for f in lokal:
            if f.suffix.lower() in EXT and cocok(norm(f.name)):
                return f
    # nama diawali kode baris di folder gambar-v3.x blok ini
    for p in urut:
        if re.search(r"%s/blok%02d/" % (P["titipan_gambar_blok"], N), p) and p.lower().endswith(EXT) and re.match(r"(?i)%s(?![0-9a-z])" % re.escape(kode), norm(p)):
            return ambil(p, M / "gambar" / lokal_nama(p))
    return None
def still_aset(nama, kode):
    f = cari_still(nama, kode)
    if f is None:
        if a.mode != "uji":
            KURANG.append("still %r (%s) belum ada" % (nama, kode))
            return None
        lain = sorted(SCENE.glob("20261225-*.webp"))
        f = lain[int(hashlib.sha256(kode.encode()).hexdigest(), 16) % len(lain)]
        tebak("still %s: PENGGANTI %s (uji saja; diminta %r)" % (kode, f.name, nama))
    if f.parent != SCENE:
        stem = re.sub(r"^\d{8}-", "", f.stem)
        dst = SCENE / ("%s-%s-%s%s" % (TGL, P["slug_still"], stem, f.suffix.lower()))
        if not dst.exists():
            shutil.copy(f, dst)
        daftar(dst, RAW / "still/result/MANIFEST.json", "Muse (gambar); Claude Sonnet (daftar)", "Muse image gen",
               "atlas-titipan main", "AI generated (project)", "UJI: menunggu vonis Skipper", gambar_ai=True)
        f = dst
    baru = SCENE / f.name.replace("-UJI.", "-tanpa-halo-UJI.")
    if baru != f and "tanpa-halo" not in f.name and baru.exists():
        f = baru  # kartu berhalo tidak dipakai lagi (user 2026-12-31)
    if "-v3-" in f.name or any(x in f.name for x in BERTAG_LAMA):
        tandai_tag(RAW / "still/result/MANIFEST.json", f)
    return "scene-still/" + f.name

# ---------- urutan beat ----------
def teks_kartu_beat(bagian, lead=0.3, tail=0.3):
    """bagian = [(lid, frac0, frac1)] -> (dur, kartu, vo_potongan)"""
    t, cards = lead, []
    for n, (lid, t0, t1) in enumerate(bagian):
        D = UNIT[lid]["durasi_dtk"]
        lo, hi = t0, (D if t1 is None else t1)
        for c, s, e in kartu_baris(lid):
            mid = (s + e) / 2
            if lo <= mid < hi or (t1 is None and mid >= hi):
                cards.append({"teks": c, "mulai_detik": round(t + max(s, lo) - lo, 3), "selesai_detik": round(t + min(e, hi) - lo, 3)})
        t += hi - lo
        if n + 1 < len(bagian):
            t += UNIT[lid].get("jeda_sesudah_rancang") or 0.0
    if bagian[-1][2] is None:
        t += UNIT[bagian[-1][0]].get("jeda_sesudah_rancang") or 0.0
    return round(t + tail, 3), cards

def dasar(kode, baris, teks, peran, durasi, cards, **x):
    d = {"kode": kode, "baris": baris, "vo": teks, "peran": peran, "durasi_detik": round(durasi, 3), "fallback": 0,
         "efek": [], "teks_layar": [], "subtitle_kartu": cards,
         "deklarasi_warna": {"subtitle_fill": [250, 242, 222]}, "lag_cut_detik": 0.5, "lag_detik": 0.4}
    d.update(x)
    return d
def cut(hub, alasan="info-baru"):
    return {"transisi_masuk": {"jenis": "cut", "hubungan": hub[:80], "alasan": alasan},
            "jangkar_mata": {"dari": "tengah", "ke": "tengah"}}

SHIP = ASET["kapal"]
LAUT = [tuple(x) for x in P["laut"]]
BJ = P.get("banner_jejak") or {}
SU = P.get("sungai_utama") or {}
def sungai_utama_disebut(teks):
    return re.findall(r"(?i)\b(%s)\b" % "|".join(map(re.escape, SU["nama"])), teks) if SU else []
def laut_dekat(p):
    return min(LAUT, key=lambda l: math.hypot((l[1] - p[0]) * math.cos(math.radians(p[1])), l[2] - p[1]))[0]

def elevasi(lon, lat, z=7):
    from PIL import Image
    n = 2 ** z
    fx = (lon + 180) / 360 * n
    fy = (1 - rpd.merc(lat) / math.pi) / 2 * n
    f = TILES / str(z) / str(int(fx)) / ("%d.png" % int(fy))
    if not f.is_file():
        if not a.unduh:
            return None
        rpd.unduh_tile(str(TILES), z, int(fx), int(fy))
    r, g, b = Image.open(f).convert("RGB").getpixel((int(fx % 1 * 256), int(fy % 1 * 256)))
    return r * 256 + g + b / 256 - 32768
def ke_laut(q):
    e = elevasi(*q)
    if e is None or e <= -5:
        return q
    for rad in [x * 0.15 for x in range(1, 40)]:
        for k in range(24):
            c = [round(q[0] + rad * math.cos(k * math.pi / 12), 2), round(q[1] + rad * math.sin(k * math.pi / 12), 2)]
            sek = [c] + [[c[0] + dx, c[1] + dy] for dx, dy in ((0.15, 0), (-0.15, 0), (0, 0.12), (0, -0.12))]
            ev = [elevasi(*s) for s in sek]
            if all(v is not None and v <= -3 for v in ev):
                tebak("kapal %s ada di darat (elevasi %.0f m), digeser ke laut %s" % (q, e, c))
                return c
    tebak("kapal %s di darat dan tidak ditemukan laut dekat: DIBUANG" % q)
    return None

def kata_pemicu(teks, calon):
    for c in calon:
        if c and re.search(r"(?i)\b%s\b" % re.escape(str(c)), teks):
            return re.search(r"(?i)\b%s\b" % re.escape(str(c)), teks).group(0)
    w = sorted(re.findall(r"[A-Za-z]{4,}", teks), key=len, reverse=True)
    return w[0] if w else teks.split()[0]

WARNA = [[150, 45, 35], [112, 58, 130], [60, 115, 60], [140, 100, 30]]
state = {"tahun": None, "n_still": {}}

# TAHUN per baris naskah: chip tahun tidak boleh keluar dari sini
TAHUN_BARIS = {m.group(1): [int(x) for x in re.findall(r"1\d{3}", m.group(2))]
               for m in re.finditer(r"\*\*([A-Z]+\d+[a-z]*(?:-\d+[a-z]*)?)\*\*\s*\[TAHUN:([^\]]*)\]", NASKAH.read_text(encoding="utf-8"))}
def tahun_beat(e, lid):
    t = e.get("tahun")
    r = TAHUN_BARIS.get(lid)
    if r and not (isinstance(t, int) and min(r) <= t <= max(r)):
        if isinstance(t, int):
            tebak("%s: tahun rencana %d di luar TAHUN naskah %d-%d, dipakai %d" % (lid, t, min(r), max(r), min(r)))
        return min(r)
    if isinstance(t, int):
        return t
    m = re.search(r"(?<!\d)1\d{3}(?!\d)", str(t or "")) or re.search(r"(?<!\d)1\d{3}(?!\d)", json.dumps(ROW[lid], ensure_ascii=False))
    return int(m.group()) if m else (state["tahun"] or P["tahun_baku"])

def beat_still(kode, bagian, teks, e, durasi, cards, hub, ref=None):
    ref = ref or still_aset(e.get("still"), kode) or "scene-still/BELUM"
    if "kartu-mendatar" in ref:  # pusat 0,75: tepi kanan tampil sampai 99% lebar
        e = dict(e, bidik=[0.75, 0.5])
    b = dasar(kode, [x[0] for x in bagian], teks, "still", durasi, cards, aset_ref=ref, mode_still="fullscreen",
              still={"file": None, "asal_popup": False, "bidik": e.get("bidik") or [0.5, 0.5]}, rute_aset="render-data",
              furniture=["label-ai", "subtitle", "border"], fungsi_kalimat="dampak-manusia",
              inventaris_aset=inventaris({"still": pakai(ref, "kalimat ini"), "typography": pakai("subtitle plakat", "subtitle")}),
              catatan=(e.get("alasan") or "")[:300], **cut(hub))
    return b

def beat_data(kode, bagian, teks, e, durasi, cards, hub, lid):
    d = e.get("data") or {}
    judul = str(d.get("judul") or "").strip() or teks.split(".")[0][:40]
    isi = str(d.get("isi") or "").strip() or teks.split(".")[0]
    if len(isi.split()) > 15:
        tebak("data %s: isi %d kata, dipotong ke 15" % (kode, len(isi.split())))
        isi = " ".join(isi.split()[:15]).rstrip(",;:") + "."
    if not d.get("sumber"):
        if KHUSUS:
            tebak("data %s: fakta kartu belum punya sumber; yang dikutip hanya naskahnya sendiri" % kode)
        else:
            KURANG.append("%s: kartu data %r tanpa sumber; isi data.sumber atau jadikan still" % (kode, judul))
    rapi = lambda t: " ".join("".join(c if c.isalnum() else " " for c in str(t).lower()).split())
    if rapi(isi) in rapi(teks):
        # gate: kartu yang hanya mengulang narasi ditolak; fakta baru tidak boleh dikarang -> jadi still
        KURANG.append("%s: kartu data %r hanya mengulang narasi; pilih still/peta yang cocok di PENGGANTI"
                      " atau minta still baru" % (kode, judul))
    border = ["r1c1", "r1c5", "r2c1", "r2c3", "r2c4", "r2c5", "r3c3", "r3c4"][(N + len(kode)) % 8]
    return dasar(kode, [x[0] for x in bagian], teks, "data", durasi, cards, keluarga_data="peristiwa",
        kartu={"varian": "scroll", "border": border, "peletakan": "tengah",
               "deskripsi": {"teks": isi, "sumber": d.get("sumber") or ["skill/01-script/script-forge/result/naskah v%s " % P["versi_naskah"] + lid + " (kalimat naskah terkunci)"]}},
        aset_ref=ASET["gulungan"],
        rute_aset="generate", furniture=["subtitle", "border"], fungsi_kalimat="peristiwa",
        inventaris_aset=inventaris({"data-sheets": pakai("scroll-fact " + border, "isi data"), "typography": pakai("judul+isi+subtitle", "scroll")}),
        catatan=(e.get("alasan") or "")[:300], teks_layar=[judul], **cut(hub))

def tangga(a_, b_):
    hi, lo = max(a_, b_), min(a_, b_)
    steps = [hi]
    while steps[-1] / lo > 2.4:
        steps.append(max(lo, int(round(steps[-1] / 2.2))))
    if steps[-1] != lo:
        steps.append(lo)
    return steps if a_ >= b_ else steps[::-1]

def beat_peta(kode, bagian, teks, e, durasi, cards, hub, lid):
    p = e.get("peta") or {}
    kota, negeri = [], []
    for k in p.get("kota") or []:
        nama, ll, tier = k[0], k[1], (k[2] if len(k) > 2 else "cerita")
        if nama.lower() in BUKAN_KOTA:
            negeri.append([nama, ll])
            tebak("%s: %s adalah negeri, dipasang sebagai label wilayah, bukan pin kota" % (kode, nama))
            continue
        kota_fakta(nama, ll, tier)
        kota.append((nama, fakta["kota"][nama]["lonlat"]))
    from fakta_peta import kota_disebut  # gate: kota yang diucapkan harus ada di peta
    for nama in kota_disebut(teks):
        if nama in fakta["kota"] and nama not in dict(kota) and nama.lower() not in BUKAN_KOTA:
            kota.append((nama, fakta["kota"][nama]["lonlat"]))
            tebak("%s: %s disebut narasi, dipasang walau tidak ada di rencana" % (kode, nama))
    wil, sungai_wajib = [], []
    punya = {str(w[0]).upper() for w in p.get("wilayah") or []}
    for w in (p.get("wilayah") or []) + [n for n in negeri if n[0].upper() not in punya]:
        t = w[0].upper()
        sg = next((n for n in fakta.get("sungai", {}) if n.upper() in (t, t.replace(" RIVER", ""))), None)
        al = next((x["teks"] for x in fakta.get("alam", []) if x["teks"].upper() == t), None)
        if sg:
            sungai_wajib.append(sg)
        elif al or re.search(r"\b(SEA|OCEAN|GULF|RIVER|MOUNTAINS|DESERT|LAKE|STRAIT)\b", t):
            if not al:
                tebak("%s: nama alam %s tidak ada di data fakta peta, tidak digambar" % (kode, t))
        else:
            wil.append((t, w[1]))
    nama_pin = {n.upper() for n, _ in kota}
    for _pakai, _buang in (P.get("wilayah_ganda") or {}).items():
        if any(t == _pakai for t, _ in wil):
            wil = [w for w in wil if w[0] != _buang]
    wil = [w for w in wil if w[0] not in nama_pin]
    pusat_nama = p.get("pusat")
    if pusat_nama and str(pusat_nama).lower() in BUKAN_KOTA:
        pusat_nama = None
    ll = p.get("lonlat")
    if not ll:
        ll = dict(kota).get(pusat_nama) or (kota[0][1] if kota else (p.get("wilayah") or [[0, P["pusat_baku"]]])[0][1])
    if pusat_nama and pusat_nama in fakta["kota"] and pusat_nama not in dict(kota):
        kota.append((pusat_nama, fakta["kota"][pusat_nama]["lonlat"]))
    if not kota:
        nama = str(pusat_nama or (wil[0][0] if wil else "")).title()
        if nama and nama.lower() not in BUKAN_KOTA and not any(w[0] == nama.upper() for w in wil):
            kota_fakta(nama, ll, "cerita")
        else:
            nama = kota_terdekat(ll, teks) or (None if wil else kota_terdekat(ll, " ".join(T.values())))
        if nama:
            kota.append((nama, fakta["kota"][nama]["lonlat"]))
            tebak("%s: peta tanpa kota di rencana; %s dipasang sebagai titik jangkar" % (kode, nama))
        else:
            tebak("%s: tidak ada kota cerita di dekatnya; peta tanpa pin, jangkar label wilayah" % kode)
    tanpa_kota = not kota
    subjek = pusat_nama if pusat_nama in dict(kota) else (kota[0][0] if kota else wil[0][0].title())
    sp = p.get("span") or [40, 24]
    dari, ke = float(sp[0]), float(sp[-1])
    if max(dari, ke) > 120:
        tebak("%s: span %s dibatasi 120" % (kode, sp))
    dari, ke = int(min(120, max(8, dari))), int(min(120, max(8, ke)))
    if dari == ke:
        dari = min(120, int(round(ke * 1.5)))
        tebak("%s: span sama, dibuat %d ke %d supaya bergerak" % (kode, dari, ke))
    ll = [round(float(ll[0]), 3), round(float(ll[1]), 3)]
    # semua kota dan label wilayah harus muat di bingkai TUJUAN (gate: nama wajib tergambar)
    titik = [q for _, q in kota] + [w[1] for w in wil]
    def muat(c, sp_):
        b_ = rpd.bbox_dari_pusat_span(c, sp_, (16, 9))
        dx, dy = (b_[2] - b_[0]) * 0.11, (b_[3] - b_[1]) * 0.16
        return all(b_[0] + dx < q[0] < b_[2] - dx and b_[1] + dy < q[1] < b_[3] - dy for q in titik)
    if titik and not muat(ll, ke):
        lons, lats = [q[0] for q in titik], [q[1] for q in titik]
        tengah = [round((min(lons) + max(lons)) / 2, 3), round((min(lats) + max(lats)) / 2, 3)]
        baru = next((v for v in range(ke, 121) if muat(tengah, v)), 120)
        tebak("%s: bingkai tujuan diperlebar/digeser supaya semua nama muat: pusat %s span %d -> pusat %s span %d" % (kode, ll, ke, tengah, baru))
        if dari > ke:
            dari = min(120, max(dari, int(round(baru * 1.6))))
        else:
            dari = max(8, min(dari, int(round(baru / 1.6))))
        ll, ke = tengah, baru
        if dari == ke:
            dari = max(8, int(round(ke / 1.5)))
    # hanya span baku: crop ubin membulatkan span ganjil (86 jadi 85,98) dan gate menolaknya
    BAKU = (12, 24, 40, 64, 120)
    ke = next(v for v in BAKU if v >= ke)
    dari = min(BAKU, key=lambda v: abs(v - dari))
    if dari == ke:
        dari = BAKU[BAKU.index(ke) - 1] if BAKU.index(ke) else BAKU[1]
    # zoom keluar yang bingkai awalnya tidak memuat semua nama: mulai satu tingkat di
    # bawah tujuan (lama zoom tetap, supaya peta tidak diam)
    if dari < ke and not muat(ll, dari) and BAKU.index(ke) > 0 and BAKU[BAKU.index(ke) - 1] > dari:
        tebak("%s: zoom keluar mulai dari span %d, bukan %d, supaya nama terbaca lebih awal" % (kode, BAKU[BAKU.index(ke) - 1], dari))
        dari = BAKU[BAKU.index(ke) - 1]
    def di_subtitle(c, sp_):  # posisi kota subjek di frame 1920x1080 (cadangan subtitle renderer)
        b_, q = rpd.bbox_dari_pusat_span(c, sp_, (16, 9)), dict(kota)[subjek]
        x = (q[0] - b_[0]) / (b_[2] - b_[0]) * 1920
        y = (rpd.merc(b_[3]) - rpd.merc(q[1])) / (rpd.merc(b_[3]) - rpd.merc(b_[1])) * 1080
        return 450 < x < 1470 and y > 900
    if dari < ke and subjek in dict(kota) and di_subtitle(ll, dari):
        geser = next((c for c in ([ll[0], round(ll[1] - 0.5 * n, 3)] for n in range(1, 9))
                      if not di_subtitle(c, dari) and muat(c, ke)), None)
        if geser:
            tebak("%s: pusat digeser %s -> %s supaya %s tidak di bawah subtitle" % (kode, ll, geser, subjek))
            ll = geser
        elif ke < BAKU[-1]:
            dari = BAKU[BAKU.index(ke) + 1]
            tebak("%s: %s di bawah subtitle pada bingkai awal; zoom dibalik, mulai dari span %d ke %d" % (kode, subjek, dari, ke))
        else:
            tebak("%s: %s di bawah subtitle pada bingkai awal dan tidak bisa digeser" % (kode, subjek))
    sambung = None
    lalu = state.get("akhir")  # bingkai terakhir beat peta tepat sebelum ini
    if lalu and lalu["span_deg"] < ke and abs(ll[0] - (lalu["bbox"][0] + lalu["bbox"][2]) / 2) < 0.25 * (lalu["bbox"][2] - lalu["bbox"][0]) \
            and abs(ll[1] - (lalu["bbox"][1] + lalu["bbox"][3]) / 2) < 0.25 * (lalu["bbox"][3] - lalu["bbox"][1]):  # lebih jauh = jalur kamera hitam
        dari = lalu["span_deg"]
        sambung = dict(lalu, anchor_lonlat=list(ll))
    tangga_ = [v for v in BAKU if min(dari, ke) <= v <= max(dari, ke)]
    panels = [panel(ll, s) for s in (tangga_ if dari < ke else tangga_[::-1])]
    if sambung and panels and all(panels):
        panels = [sambung] + panels[1:]
    if any(x is None for x in panels):
        panels = [x for x in panels if x]
        return dasar(kode, [x[0] for x in bagian], teks, "peta", durasi, cards)
    ke_km, dari_km = round(ke * 93), round(dari * 93)
    # keterlihatan: titik harus masuk bingkai terlebar
    lebar = max(panels, key=lambda x: x["span_deg"])["bbox"]
    for nama, q in kota + wil:
        if not (lebar[0] < q[0] < lebar[2] and lebar[1] < q[1] < lebar[3]):
            tebak("%s: %s di luar bingkai terlebar" % (kode, nama))
    mulai, lama = 0.5, max(2.4, round(durasi - 1.6, 1))
    th_wash = tahun_beat(e, lid)
    washnya, rencana, dibuang, pemicu_wash = [], [], [], {}
    baris_ = T.get(lid, "")
    sebelum = baris_[:baris_.find(teks)].strip() if baris_.find(teks) > 0 else str(
        (ROW[ids[ids.index(lid) - 1]] if lid in ids and ids.index(lid) else ROW.get(prev_last) or {}).get("teks_kanon") or "")
    for w in p.get("wash") or []:
        pid = str(w[0] if isinstance(w, list) else (w.get("pihak") if isinstance(w, dict) else w)).strip().lower().replace(" ", "-")
        pid = (P.get("alias_wash") or {}).get(pid, pid)
        rencana.append(pid)
        kata = pemicu_pihak(pid, teks, th_wash) or pemicu_rujukan(pid, teks, sebelum, th_wash)
        if not (PETA_NAMA.get(pid) or wilayah_perkiraan.fitur(pid, th_wash, WILAYAH)):
            dibuang.append({"pihak": pid, "alasan": "tidak ada poligon atau luas perkiraan untuk %d" % th_wash})
        elif th_wash < BERDIRI.get(pid, th_wash):
            dibuang.append({"pihak": pid, "alasan": "%s belum berdiri pada %d (%d)" % (pid.title(), th_wash, BERDIRI[pid])})
        elif durasi < 4.9:  # zoom 1,5 + tampil penuh 2 detik tidak muat
            dibuang.append({"pihak": pid, "alasan": "beat %.1f detik terlalu pendek untuk wash 2 detik" % durasi})
        elif kata is None:
            dibuang.append({"pihak": pid, "alasan": "pihak/penguasanya pada %d tidak disebut di kalimat" % th_wash})
        elif pid not in washnya:
            washnya.append(pid)
            pemicu_wash[pid] = kata
    if washnya:
        lama = min(lama, max(1.4, round(durasi - 6.2, 1)))  # wash penuh >=2 dtk sesudah settle+hold+reveal (Kowalski auto 2027-01-01)
    teks_l = teks
    lanjut = state.get("peta")
    if lanjut and lanjut[0] == ll:
        kota += [x for x in lanjut[1] if x[0] not in dict(kota)]
    kota[:] = [x for x in kota if x[0] not in (e.get("tanpa_kota") or [])]
    state["tanpa_kota"] = e.get("tanpa_kota")
    isian = isi_kota(kota, wil, next(x["bbox"] for x in panels if x["span_deg"] == ke), ke, th_wash)
    # kota disebut VO wajib menang tempat nama: kelas penting
    # (Kowalski auto 2027-01-01, Jerusalem/Delhi hilang pratinjau)
    labels = [{"kelas": "kota-penting" if n.lower() in teks.lower() else kelas_kota(n), "teks": n, "lonlat": q, "set": "bersama", "gelombang": "regional",
               "sisi_label": "kiri" if q[0] <= ll[0] else "kanan", "bertahan": True} for n, q in kota]
    lambang = []
    for t, q in wil:
        lab = {"kelas": "negara", "teks": t, "lonlat": q, "set": "bersama"}
        slug = t.lower().replace(" ", "-")
        if slug not in PARTIES:  # "SONG CHINA" dan "SULTANATE OF DELHI" tetap pihak berlambang
            slug = next((c_ for c_, al in NEGARA_ALIAS.items() if c_ in PARTIES and any(re.search(r"\b%s\b" % re.escape(x), t.lower()) for x in (c_,) + tuple(al))), slug)
        if slug in PARTIES:
            lab["banner_nama"] = {"party": slug, "coa_id": "shield-" + slug, "checklist_coa": True, "sumber_coa": "coa", "lebar_px": 270}
            lambang.append(slug)
        else:
            lab["banner_nama"] = {"tanpa_lambang": True, "lebar_px": 270}
        labels.append(lab)
    pins = []
    jarang = [x for x in kota if x[0] == subjek]
    # Kota disebut VO dipertahankan dulu; kota pengisi yang berimpit
    # (<190px di span tujuan) dengan kota yang sudah dipertahankan
    # dibuang dari label+pin supaya tidak hilang di frame settle
    # (Kowalski auto 2027-01-01, koreksi Skipper fail pratinjau).
    urut_kota = sorted(kota, key=lambda x: 0 if x[0].lower() in teks.lower() else 1)
    sisa = len(kota)
    for n, q in urut_kota:
        if n == subjek:
            continue
        dekat = any(math.hypot((q[0] - r[0]) * 1920 / ke,
                               (q[1] - r[1]) * 1920 / ke) < 285
                    for _, r in jarang)
        if n.lower() not in teks.lower() and dekat \
                and sisa > (12 if ke <= 24 else 8):
            sisa -= 1
            tebak("%s: %s tidak digambar, berimpit <285px dengan kota lain (tidak disebut kalimat)" % (kode, n))
        else:
            jarang.append((n, q))
    buang = {x[0] for x in kota if x not in jarang}
    kota[:] = [x for x in kota if x in jarang]
    labels[:] = [x for x in labels if x.get("teks") not in buang]
    for n, q in kota:
        uk, tinggi = ("besar", 58) if n == subjek else ("sedang", 30)
        pins.append({"aset_ref": ASET["pin_kota"] % uk, "teks": n, "lonlat": q,
                     "tinggi": tinggi, "kelas": "kota-penting" if n.lower() in teks.lower() else kelas_kota(n), "set": "bersama", "gelombang": "regional", "bertahan": True})
    q_s = dict(kota)[subjek] if subjek in dict(kota) else ll
    lokal = {n for n, q in kota if ke <= 24 and n != subjek and n in isian and math.hypot(q[0] - q_s[0], q[1] - q_s[1]) < 3.2}
    for o in labels + pins:
        if o["teks"] in lokal:
            o["gelombang"] = "lokal"
            if "tinggi" in o:
                o.update(tinggi=28)
        else:
            o["tampil_sejak_span"] = max(dari, ke) + 6
    # "wajib" hanya nama yang muat di SEMUA tingkat zoom (gerak keluar mulai sempit: nama jauh baru muncul)
    def di_semua(q):
        return all(b_["bbox"][0] + (b_["bbox"][2] - b_["bbox"][0]) * 0.11 < q[0] < b_["bbox"][2] - (b_["bbox"][2] - b_["bbox"][0]) * 0.11
                   and b_["bbox"][1] + (b_["bbox"][3] - b_["bbox"][1]) * 0.16 < q[1] < b_["bbox"][3] - (b_["bbox"][3] - b_["bbox"][1]) * 0.16 for b_ in panels)
    plakat = [t for t, q in wil if di_semua(q)]
    if subjek in dict(kota) and not di_semua(dict(kota)[subjek]):
        subjek = next((n for n, q in kota if di_semua(q)), subjek)
    for x in pins:  # tier pin mengikuti subjek akhir (Sonnet 7)
        uk, x["tinggi"] = ("besar", 58) if x["teks"] == subjek else ("sedang", 28) if x["teks"] in lokal else ("kecil", 22) if x["kelas"] == "kota-tambahan" else ("sedang", 30)
        x["aset_ref"] = ASET["pin_kota"] % uk
    furn = ["label-kota", "label-wilayah", "label-sungai", "label-geografi", "city-pin", "tahun", "subtitle", "border"]
    if wil:
        furn.append("banner-nama")
    if tanpa_kota:
        furn = [x for x in furn if x not in ("label-kota", "city-pin")]
    inv = {"environment": dict(pakai([x["base_ref"] + " [UJI]" for x in panels], "base DEM polos", ke_km),
                               sublayer={"kota": {"status": "dipakai", "ref": FP.name},
                                         "label": {"status": "dipakai", "ref": "label kota/wilayah"},
                                         "jalan": {"status": "tidak-dipakai", "alasan": "tidak ada data jalan (MANIFEST-DATA-LUAR 5)"}}),
           "city-pin": pakai("pin kota tier terkunci", "kota disebut", ke_km),
           "typography": pakai("label kota + chip tahun + subtitle", "label", ke_km)}
    if tanpa_kota:
        del inv["city-pin"]
    if wil:
        inv["banner-label"] = pakai("banner-nama: " + ", ".join(t for t, _ in wil), "negara disebut", ke_km)
    if lambang:
        inv["coa"] = pakai("coa/result (PARTIES): " + ", ".join(lambang), "lambang plakat negara", ke_km)
    th = tahun_beat(e, lid)
    berubah = state["tahun"] != th
    pemicu = kata_pemicu(teks_l, [subjek, pusat_nama] + [n for n, _ in kota] + [t.title() for t, _ in wil])
    pn = pusat_nama or subjek
    bbox_akhir = panels[-1]["bbox"]
    for x in sungai_utama_disebut(teks):
        if x.title() in fakta.get("sungai", {}) and x.title() not in sungai_wajib:
            sungai_wajib.append(x.title())
    sungai_wajib += [n_ for n_ in fakta.get("sungai", {}) if n_ not in sungai_wajib and fakta_peta.disebut(n_, teks)]
    if SU and (SU["nama"][0] in sungai_wajib or (abs(ll[0] - SU["pusat"][0]) < SU["radius"] and abs(ll[1] - SU["pusat"][1]) < SU["radius"])):
        for n_ in SU["nama"]:
            if n_ not in sungai_wajib:
                sungai_wajib.append(n_)
    for n_ in sungai_wajib:
        titik = fakta["sungai"][n_]["titik"]
        w_, s_, e_, n2 = bbox_akhir
        dalam = [t for t in titik if w_ + (e_ - w_) * .12 < t[0] < e_ - (e_ - w_) * .12 and s_ + (n2 - s_) * .2 < t[1] < n2 - (n2 - s_) * .15] or titik
        gx, gy = (SU.get("geser_label") or {}).get(n_, (-.2, .08))
        sasaran = (ll[0] + (e_ - w_) * gx, ll[1] + (n2 - s_) * gy)
        q_ = min(dalam, key=lambda t: math.hypot(t[0] - sasaran[0], t[1] - sasaran[1]))
        labels.append({"kelas": "sungai", "teks": n_ + " R.", "lonlat": q_, "set": "bersama"})
    w_, s_, e_, n2 = bbox_akhir
    besar = 0
    for n_, sg in fakta["sungai"].items():  # sungai besar di bingkai diberi nama (user 2026-12-31)
        if not sg.get("besar") or n_ in sungai_wajib or besar >= 3:
            continue
        dalam = [t for t in sg["titik"] if w_ + (e_ - w_) * .12 < t[0] < e_ - (e_ - w_) * .12 and s_ + (n2 - s_) * .2 < t[1] < n2 - (n2 - s_) * .15]
        if len(dalam) >= 6:
            labels.append({"kelas": "sungai", "teks": n_ + " R.", "lonlat": dalam[len(dalam) // 2], "set": "bersama"})
            besar += 1
    state["peta"] = (ll, list(kota))
    for o in labels:
        if o["kelas"] == "sungai":
            o["tampil_sejak_span"] = max(dari, ke) + 6
    disebut = [c for c in NEGARA_ALIAS if pemicu_pihak(c, teks, th_wash) or (c in washnya and pemicu_rujukan(c, teks, sebelum, th_wash))]
    b = dasar(kode, [x[0] for x in bagian], teks, "peta", durasi, cards,
        aset_ref=[x["base_ref"] for x in panels], frame_km=ke_km, kanvas={"id": "v3-" + kode, "frame_km": ke_km},
        zoom={"jenis": "kontinu", "dari": dari, "ke": ke, "gerak": "zoom-in" if ke < dari else "zoom-out", "kata_pemicu": pemicu,
              "dari_km": dari_km, "ke_km": ke_km, "mulai_detik": mulai, "durasi_detik": lama, "selesai_detik": round(mulai + lama, 2)},
        panel=panels, labels=labels, pin=pins,
        data_blok={"subjek_kota": None if tanpa_kota else subjek, "kota_regional": [n for n, q in kota if n != subjek and n not in lokal and di_semua(q)], "kota_lokal": sorted(lokal),
                   # kota disebut VO menang tempat nama (Kowalski auto 2027-01-01)
                   "prioritas_label": {n: (-1 if n == subjek else 0) for n, q in kota if n.lower() in teks.lower()},
                   "label_wilayah_wajib": plakat, "label_wilayah_koordinat": {t: q for t, q in wil if t in plakat}, "sungai_wajib": sungai_wajib,
                   "lingkup": "L", "sungai_lebar": True, "wilayah": "v3-" + re.sub(r"\W+", "-", subjek.lower()), "label_alam": True,
                   "sumber_daftar_kota": FP.relative_to(REPO).as_posix(), "jalan_tidak_ada": "sumber jalan belum ada"},
        cek_sonnet_1_9=True, deklarasi_layer=MAP5["deklarasi_layer"], model_acuan=MAP5["model_acuan"], deklarasi_model_30s=dict(MAP5["deklarasi_model_30s"], **({"jalan_tampil": False} if ke_km >= 8000 else {})), jenis_base="polos", resep_base="palet-v4", negara_vo=disebut, mask=[],
        identitas_pihak=[], kredit_game="keduanya", rute_aset="render-data", furniture=furn,
        jangkar_lokasi={"nama": subjek, "jenis": "wilayah-berlabel" if tanpa_kota else "kota-berlabel", "cara_baca": "berlabel"},
        landmark_terrain=[{"jenis": "laut", "nama": laut_dekat(ll), "cara_baca": "bentuk"}],
        environment_overlay={"frame_px": [1920, 1080], "bbox_terburuk": []}, tahun_layar=th, pusat=subjek,
        fungsi_kalimat="di-mana-ke-mana",
        alasan_peta_lama="satu kalimat satu pertanyaan tempat; kamera bergerak sampai label terbaca",
        label_baca={"teks": subjek, "rumus": "beegnyc", "lantai_detik": 1.33, "tahan_detik": 2.0, "baru": True,
                    "mulai_detik": round(min(mulai + lama, max(0.5, durasi - 2.1)), 2)},
        aksi_cerita={"pelaku": pn, "tindakan": hub[:80], "sasaran": pn, "akibat": hub[:80]},
        inventaris_aset=inventaris(inv), catatan=(e.get("alasan") or "")[:300], **cut(hub, "orientasi"))
    b["vo_sebelum"] = sebelum
    b["deklarasi_warna"].update(tahun_berubah=berubah, wash=[])
    if berubah:
        b["deklarasi_warna"]["tahun_fill"] = [154, 44, 36]
    atribusi = "Map data: Cliopatria (Seshat Global History Databank), CC BY 4.0"
    if max(x["span_deg"] for x in panels) > SPAN_WORLD_FURNITURE_HILANG + 0.5:
        b["world_furniture"] = {"label-samudra": True, "graticule": True, "kompas": True,
            "kompas_ref": ASET["kompas"], "label_samudra": [list(x) for x in P["samudra"]], "atribusi": atribusi}
        b["furniture"] += ["kompas"]
    if washnya:
        penuh = round(mulai + lama + 0.8, 2)
        hilang = round(min(penuh + 3.0, durasi - 0.1), 2)
        b["mask"] = list(washnya)
        b["mask_ref"] = [{"negara": x, "tahun": th, "kata_pemicu_wash": kata_pemicu(teks_l, [pemicu_wash[x]])} for x in washnya]
        for mr in b["mask_ref"]:  # fakta peta: kota yang sudah jatuh ikut wash penguasa barunya
            gab = [{"negara": k["dari"], "tahun": int(k["tanggal"][:4])} for k in fakta_peta.data().get("kekuasaan") or []
                   if k["ke"] == mr["negara"] and th <= k["poligon_sampai"] and (int(k["tanggal"][:4]) < th or
                       (int(k["tanggal"][:4]) == th and k.get("kalimat") and re.search(k["kalimat"], teks)))]
            if gab:
                mr["gabung"] = gab
        b["identitas_pihak"] = [{"pihak": x, "cara": "banner-nama", "alasan": "disebut narasi baris ini"} for x in washnya
                                if not (x == BJ.get("pihak") and e.get("jejak"))]  # sudah dikenali dari banner kainnya
        kira = {x: not PETA_NAMA.get(x) for x in washnya}
        b["deklarasi_warna"]["wash"] = [{"border": WASH_BORDER_DUNIA if kira[x] else border_untuk_frame_km(ke_km),
            "garis_temu": WASH_BORDER_DUNIA if kira[x] else garis_temu_untuk_frame_km(ke_km),
            **({"perkiraan": True} if kira[x] else {}),
            "negara": x, "rgb": WARNA[j % 4], "model": "opsi-c", "tint": 0.2, "reveal": "sesudah-kamera-settle",
            "giliran": "bergantian-sesuai-vo", "penuh_detik": penuh, "hilang_mulai_detik": hilang,
            "hilang_setelah_detik": round(hilang - penuh, 2)} for j, x in enumerate(washnya)]
        b["inventaris_aset"]["environment"]["wash_state"] = "wash"
        b.setdefault("world_furniture", {"atribusi": atribusi})
    if rencana:
        b["wash_rencana"] = rencana
        if dibuang:
            b["wash_dibuang"] = dibuang
    kap = [c for c in (ke_laut([float(q[0]), float(q[1])]) for q in p.get("kapal") or []) if c]
    jauh = 85 / 1920 * max(x["span_deg"] for x in panels)  # derajat: 85 px di bingkai terlebar
    def jarak(a_, b_):  # derajat bujur setara di layar mercator
        return math.hypot(a_[0] - b_[0], (a_[1] - b_[1]) / math.cos(math.radians(b_[1])))
    for i, c in enumerate(kap):
        if all(jarak(c, q) >= jauh for _, q in kota):
            continue
        calon = ([round(q[0] + jauh * f * math.cos(k * math.pi / 12), 2),
                  round(q[1] + jauh * f * math.sin(k * math.pi / 12) * math.cos(math.radians(q[1])), 2)]
                 for _, q in kota for f in (1.05, 1.4, 1.8) for k in range(24))
        calon = sorted((x for x in calon if all(jarak(x, q) >= jauh for _, q in kota)
                        and all(jarak(x, o) >= jauh * 0.4 for j, o in enumerate(kap) if j != i)),
                       key=lambda x: jarak(x, c))
        baru = next((x for x in calon if (elevasi(*x) or 0) <= -3), None)
        if baru:
            tebak("%s: kapal %s menutupi pin, digeser ke %s" % (kode, c, baru))
            kap[i] = baru
        else:
            tebak("%s: kapal %s menutupi pin dan tidak ada tempat di laut" % (kode, c))
    if kap:
        from ship_pakai import KATA_LAUT
        pemicu = kata_pemicu(teks_l, ["ships", "ship", "fleet", "boats", "navy", "galleys", "sailed", "sea", subjek])
        if any(k in str(pemicu).lower() for k in KATA_LAUT):
            b["simbol"] = [{"jenis": "kapal", "aset_ref": SHIP, "kata_pemicu": pemicu,
                            "armada": kap, "tinggi_frac": 0.045, "pihak": "netral"}]
            b["inventaris_aset"]["ship"] = pakai("ship/result/" + SHIP, "armada disebut", ke_km)
        else:
            tebak("%s: kapal di rencana tidak dipasang, narasi beat tidak menyebut armada/pelayaran" % kode)
    # model-blok.md: lapis jalan, sorot, sungai menyala/padam, kartu di peta
    def saat(kata):
        kt = UNIT[lid].get("kata_ts") or []
        semua = [re.sub(r"[^a-z-]", "", w.lower()) for w in T[lid].split()]
        cari = [x for x in (re.sub(r"[^a-z-]", "", w) for w in str(kata).lower().split()) if x]
        i = next((i for i in range(len(semua)) if cari and i + len(cari) <= len(semua)
                  and all(c in semua[i + n] for n, c in enumerate(cari))), None)
        if i is None:
            KURANG.append("%s: kata pemicu %r tidak ada di VO baris %s" % (kode, kata, lid))
            return 0.0
        return round(kt[i]["mulai_s"] if i < len(kt) else UNIT[lid]["durasi_dtk"] * i / len(semua), 2)
    q_s = dict(kota).get(subjek, ll)
    J = P.get("jalan")
    def di_dalam(q, k):
        return k[0] <= q[0] <= k[2] and k[1] <= q[1] <= k[3]
    if J and ke <= J["maks_span"] and di_dalam(q_s, J["cakupan"]):
        lapis, bb = ("dekat", J["dekat"]["bbox"]) if ke <= J["dekat"]["maks_span"] and di_dalam(q_s, J["dekat"]["cakupan"]) else ("luas", J["luas_bbox"])
        v_ = next(v for v in J["versi"] if th >= v["sejak"])  # urut dari yang terbaru
        luas_, dekat_ = (v_["awalan"] + "-environment-road-zoom-%s-alpha.png" % z_ for z_ in ("luas", "dekat"))
        b["jalan"] = {"aset_ref": "road/" + (dekat_ if lapis == "dekat" else luas_), "bbox": bb, "set": "bersama"}
        if p.get("jalan_sorot"):
            b["jalan"]["sorot"] = [{"dari": d_, "ke": k_, "kata_pemicu": w_} for d_, k_, w_ in p["jalan_sorot"]]
        b["furniture"].append("road")
        b["data_blok"].pop("jalan_tidak_ada", None)
        b["data_blok"].update(wilayah=v_["wilayah"], sumber_jalan=[luas_, dekat_])
        b["inventaris_aset"]["environment"].setdefault("sublayer", {})["jalan"] = {"status": "dipakai", "ref": b["jalan"]["aset_ref"]}
    air = re.search(r"(?i)\b(water|canals?|banks?|flood(?:ed)?)\b", teks)
    if e.get("sungai_padam"):
        b["sungai_padam"] = e["sungai_padam"]
    elif air and SU and not sungai_utama_disebut(teks) and SU["nama"][0] in sungai_wajib:
        kata_ = air.group(0)
        if saat(kata_) > b["durasi_detik"] - 1.8:  # sorot harus sempat terlihat: mulai dari kata sebelumnya
            kata_ = next((w_ for w_ in reversed(re.findall(r"[A-Za-z]{5,}", teks)) if saat(w_) <= b["durasi_detik"] - 1.8), kata_)
        b["sungai_sorot"] = [{"sungai": n_, "kata_pemicu": kata_, "durasi_detik": 1.0} for n_ in SU["nama"] if n_ in sungai_wajib]
    if e.get("jejak") and not BJ:
        KURANG.append("%s: rencana memakai jejak tetapi profil tidak punya banner_jejak" % kode)
    elif e.get("jejak"):  # banner-label-rules "Banner kain": pasukan bergerak jauh di peta lebar
        PJ = BJ["pihak"]
        b["pasukan"] = []
        for i_, j_ in enumerate(e["jejak"]):
            titik = {s_: {"jenis": j_[s_][0], "nama": j_[s_][1], "lonlat": j_[s_][2]} for s_ in ("dari", "ke")}
            b["pasukan"].append({"gerak": True, "pihak": PJ, "unit_id": j_.get("unit") or "%s-%d" % (PJ, i_), "wujud": "banner",
                "banner": {"coa_id": BJ["coa_id"], "checklist_coa": True, "sumber_coa": "coa", "bentuk": "swallowtail", "coa_centered": True, "margin_px": 29,
                           "layer1_ref": BJ["layer1_ref"], "layer2_ref": BJ["layer2_ref"]},
                "posisi": {"lonlat": titik["dari"]["lonlat"], "tinggi": 150},
                "jejak": dict(titik, kata_pemicu=j_["kata"], warna_rgb=[150, 45, 35])})
        # lane A §2.6: plakat nama pihak di samping banner kainnya = dobel
        b["labels"] = [x for x in b["labels"] if (x.get("banner_nama") or {}).get("party") != PJ]
        sisa_ = [x["teks"] for x in b["labels"] if x["kelas"] == "negara"]
        b["data_blok"]["label_wilayah_wajib"] = [x for x in b["data_blok"]["label_wilayah_wajib"] if x in sisa_]
        b["data_blok"]["label_wilayah_koordinat"] = {k_: v_ for k_, v_ in b["data_blok"]["label_wilayah_koordinat"].items() if k_ in sisa_}
        b["inventaris_aset"]["banner-label"] = pakai("banner kain %s + jejak" % PJ, "pasukan bergerak", ke_km)
        b["inventaris_aset"]["coa"] = pakai("coa/result (PARTIES): " + PJ, "lambang banner kain", ke_km)
        b["furniture"].append("banner")
    if e.get("kartu_peta"):
        k_ = dict(e["kartu_peta"])
        b["kartu_peta"] = {"model": "kartu-di-peta", "tokoh_id": k_["tokoh_id"], "pemakaian": "pengulangan", "kartu_ref": k_["kartu_ref"],
                           "kota": k_["kota"], "nama_detik": saat(k_["kata_nama"]), "kota_detik": saat(k_["kota"]),
                           "vo_selesai_detik": round(b["durasi_detik"] - 0.6, 2)}
        b["zoom"].update(durasi_detik=3.0, selesai_detik=round(b["zoom"]["mulai_detik"] + 3.0, 2))
    return b

def rapikan_dunia(tanda, ref):
    """Nama wilayah di peta dunia pembuka digeser sampai tidak menimpa nama/pin lain,
    di awal dan akhir gerak kamera (rumus sama dengan RelBlok._siapkan_tanda)."""
    from PIL import Image as _I
    sys.path.insert(0, str(SK / "05-video-creator/motion/creator/scripts"))
    from grammar_temporal_30s import _sprite_label
    for t in tanda:  # "ASSAM (KAMARUPA)" selebar anak benua di skala dunia
        t["teks"] = re.sub(r"\s*\(.*?\)", "", t["teks"])
    f = RAW / "environment/result" / ref
    bb = json.loads(f.with_suffix(".meta.json").read_text(encoding="utf-8"))["bbox_aktual"]
    W, H = _I.open(f).size
    atas, bawah = rpd.merc(bb[3]), rpd.merc(bb[1])
    def px(ll):
        return ((ll[0] - bb[0]) / (bb[2] - bb[0]) * W, (atas - rpd.merc(ll[1])) / (atas - bawah) * H)
    def balik(x, y):
        m = atas - y / H * (atas - bawah)
        return [round(bb[0] + x / W * (bb[2] - bb[0]), 3), round(math.degrees(2 * math.atan(math.exp(m)) - math.pi / 2), 3)]
    xs, ys = zip(*(px(t["lonlat"]) for t in tanda))
    lebar = min(W, max(W / 1.8, (max(xs) - min(xs)) * 1.6, (max(ys) - min(ys)) * 1.6 * W / H))
    tinggi = lebar * H / W
    cx = min(max((min(xs) + max(xs)) / 2, lebar / 2), W - lebar / 2)
    cy = min(max((min(ys) + max(ys)) / 2, tinggi / 2), H - tinggi / 2)
    kamera = [(0, 0, 1920 / W), (cx - lebar / 2, cy - tinggi / 2, 1920 / lebar)]
    def kotak(t, p):
        im = _sprite_label(t["kelas"], t["teks"], 6000)
        out = []
        for x0, y0, sk in kamera:
            x, y = (p[0] - x0) * sk, (p[1] - y0) * sk
            if t["kelas"] == "negara":
                out.append([(x - im.width / 2, y - im.height / 2, x + im.width / 2, y + im.height / 2)])
            else:
                out.append([(x - 20, y - 40, x + 20, y), (x + 20, y - 20 - im.height / 2, x + 24 + im.width, y - 20 + im.height / 2)])
        return out
    def tabrak(a, b):
        return any(p[0] < q[2] and q[0] < p[2] and p[1] < q[3] and q[1] < p[3]
                   for ua, ub in zip(a, b) for p in ua for q in ub)
    kota = [t for t in tanda if t["kelas"] != "negara"]
    hasil, isi = list(kota), [kotak(t, px(t["lonlat"])) for t in kota]
    geser = sorted([(dx, dy) for dx in range(-120, 121, 15) for dy in range(-90, 91, 10)],
                   key=lambda d: abs(d[0]) * 1.5 + abs(d[1]))
    for t in tanda:
        if t["kelas"] != "negara":
            continue
        if any(t["teks"].lower() == k["teks"].lower() for k in kota):
            tebak("peta dunia: %s sudah dinamai titik kotanya, pita wilayah dibuang" % t["teks"])
            continue
        x, y = px(t["lonlat"])
        for dx, dy in geser:  # geseran dalam piksel layar pada skala dunia penuh
            p = (x + dx * W / 1920, y + dy * W / 1920)
            k = kotak(t, p)
            if not any(tabrak(k, o) for o in isi):
                if dx or dy:
                    t = dict(t, lonlat=balik(*p))
                    tebak("peta dunia: %s digeser %d,%d px supaya tidak menimpa" % (t["teks"], dx, dy))
                hasil.append(t); isi.append(k)
                break
        else:
            tebak("peta dunia: %s tidak dapat tempat, dibuang" % t["teks"])
    return hasil

# pembuka Rel Timeline
beats = []
sisa = list(ids)
def teks_tile():
    f = glob.glob(str(RAW / ("rel-timeline/result/still-card/*-still-card-blok%02d.png" % N)))
    return "still-card/" + pathlib.Path(sorted(f)[-1]).name
import importlib.util
sys.path.insert(0, str(RAW / "rel-timeline/creator/scripts"))
import rel_blok, episode_data  # noqa: E402
HEAD = {"blok": "PROLOG" if PROLOG else "B%d" % N, "episode": P["episode"], "episode_id": P["episode_id"], "tahun_episode": P["tahun_episode"]}
if IDX[I - 1] == "prolog":
    tebak("blok sesudah prolog: pembuka Rel Timeline tetap dipakai dengan baris pertama")
TL = P["rel_timeline"]
if PROLOG:
    TILE = None; geo = {"tile": [284, 665, 408, 820]}
else:
    TILE = teks_tile()
    ep, gal = episode_data.cari(HEAD)
    geo = rel_blok.geometri(N, ep)
lid0 = sisa.pop(0)
D0 = UNIT[lid0]["durasi_dtk"]
tetap = ([("rel-thumbnail", 1.0), ("rel-timeline", 0.6),
          ("match-zoom-tile-prolog", 3.2)] if PROLOG else
         [("rel-timeline", 1.3), ("match-zoom-tile-blok", 3.2), ("buka-still-landscape", 1.0), ("still-layar-penuh", 2.0)])
HENING = sum(m_["durasi_dtk"] for m_ in JEDA) if JEDA and not any(m_["jenis"] == "quote" for m_ in JEDA) else 0.0
# jeda sesudah JN harus utuh: kartu pertama beat berikut mulai 0,3 s, jadi ekor JN >= jeda - 0,25
NAPAS = 0.0 if any(m_["jenis"] == "quote" for m_ in JEDA) else (UNIT[lid0].get("jeda_sesudah_rancang") or 0.0)  # jeda quote sudah dipegang beat quote
ADA_QUOTE = any(m_["jenis"] == "quote" for m_ in JEDA)  # kartu quote harus mulai tepat saat VO JN habis (marker hening)
total = max(math.ceil((1.2 + D0) * 24 - 1e-9) / 24, 7.5) if ADA_QUOTE else max(1.2 + D0 + max(0.6, NAPAS - 0.15), 1.2 + D0 + HENING, 7.5)
world = round(total - sum(d for _, d in tetap), 3)
if world >= 0.4:
    fase = tetap + [("world-non-wash", world)]
else:
    fase = tetap
    total = sum(d for _, d in tetap)
if PROLOG:
    refs = ["gabungan/20270101-konstantinopel-rel-thumbnail-gabungan-cover-v0.1.0.png", TL]
    rb = {"thumbnail_ref": refs[0], "timeline_ref": TL,
          "world_ref": P["rel_peta_dunia"],
          "tile_world_ref": P["rel_peta_dunia"],
          "world_proyeksi": "mercator", "world_resep": "palet-v4",
          "tile_prolog": "world-map", "tile_rect_collage": geo["tile"],
          "map_rect_collage": [284, 707, 408, 777]}
    refs.append(P["rel_peta_dunia"])
else:
    refs = [TL, TILE]
    rb = {"timeline_ref": TL, "tile_ref": TILE, "tile_rect_collage": geo["tile"]}
if len(fase) == 5:
    W_REF = P["rel_peta_dunia"]
    refs.append(W_REF)
    tanda, lihat = [], set()
    calon = [e for e in ENT if e.get("tampil") == "peta"][:1]
    prevN = IDX[I - 1]
    calon += [e for e in RENC.get(str(prevN), []) if e.get("tampil") == "peta"][-1:]
    for e in calon:
        p = e.get("peta") or {}
        for w in (p.get("wilayah") or [])[:1]:
            if w[0] not in lihat:
                tanda.append({"teks": w[0].upper(), "kelas": "negara", "lonlat": w[1]}); lihat.add(w[0])
        for k in (p.get("kota") or [])[:1]:
            if k[0] not in lihat and k[0].lower() not in BUKAN_KOTA:
                kota_fakta(k[0], k[1], k[2] if len(k) > 2 else "cerita"); tanda.append({"teks": k[0], "kelas": kelas_kota(k[0]), "lonlat": k[1]}); lihat.add(k[0])
    buang_tanda = P.get("buang_tanda_dunia", {}).get(str(N), [])  # review lembar kedua 31 Des
    tanda = [t for t in tanda if t["teks"] not in buang_tanda]
    if not tanda:
        tanda = [dict(t) for t in P["tanda_dunia_baku"]]
    tanda = rapikan_dunia(tanda, W_REF)
    rb.update(world_ref=W_REF, world_proyeksi="mercator", world_resep="palet-v4", tanda=tanda)
rb["fase"] = [{"nama": n, "durasi_detik": d} for n, d in fase]
dur0 = round(sum(d for _, d in fase), 3)
cards0 = [{"teks": c, "mulai_detik": round(1.2 + s, 3), "selesai_detik": round(min(1.2 + e_, dur0), 3)} for c, s, e_ in kartu_baris(lid0)]
if 1.2 + D0 > dur0:
    tebak("pembuka: VO %s (%.1f dtk) lebih panjang dari pembuka %.1f" % (lid0, D0, dur0))
beats.append(dasar("P-R" if PROLOG else "B%d-R" % N, [lid0], T[lid0], "rel", dur0, cards0, peta_jenis="still", aset_ref=refs,
    **({"urutan_prolog": [n for n, _ in fase], "rel_prolog": rb} if PROLOG else
       {"urutan_blok": [n for n, _ in fase], "rel_blok": rb}),
    furniture=["subtitle", "border"], vo_mulai_detik=1.2,
    **({"tahun_layar": min(TAHUN_BARIS[lid0])} if TAHUN_BARIS.get(lid0) else {}),
    inventaris_aset=inventaris(dict(
        {"rel-thumbnail": pakai(refs[0], "pembuka prolog"),
         "rel-timeline": pakai(refs[1], "pembuka prolog"),
         "environment": pakai(refs[2], "peta dunia pembuka"),
         "typography": pakai("subtitle plakat", "subtitle")} if PROLOG else
        {"rel-timeline": pakai(refs[:2], "pembuka blok"), "typography": pakai("subtitle plakat", "subtitle")},
        **({} if PROLOG else ({"environment": pakai(refs[2], "peta dunia pembuka")} if len(refs) > 2 else {})))),
    catatan="Pembuka %s membawa %s." % ("prolog" if PROLOG else "blok %d" % N, lid0)))
if not JN.match(lid0) and lid0 in per:
    tebak("pembuka membawa %s (tidak ada JN sebelumnya); visual rencana baris itu dilewati" % lid0)

# kutipan batas babak
if JEDA:
    q = next((m for m in JEDA if m["jenis"] == "quote"), None)
    if q:
        m = re.search(r'"([^"]+)"', q["label"])
        teks_q = m.group(1) if m else q["label"]
        sumber_q = next((v for k, v in (P.get("sumber_kutipan") or {}).items() if k in q["label"]), q["label"].split(":")[0].strip("["))
        hening = sum(m_["durasi_dtk"] for m_ in JEDA if m_["jenis"] == "silence")
        # gate menghitung jeda hening+kutipan sebagai bagian durasi baris JN: kartu kutipan ikut memakai baris itu
        beats[0]["vo_potongan"] = True
        beats.append({"kode": "B%d-Q" % N, "baris": [lid0], "vo": T[lid0].split()[-1], "vo_potongan": True, "peran": "data", "keluarga_data": "peristiwa", "kartu": {"varian": "quote"},
            "durasi_detik": hening + q["durasi_dtk"], "kutipan": {"teks": teks_q, "sumber": sumber_q, "hening_detik": hening},
            "aset_ref": ASET["latar_kutipan"], "rute_aset": "pakai-ulang",
            "fallback": 0, "efek": [], "teks_layar": [], "subtitle_kartu": [], "deklarasi_warna": {}, "furniture": ["border"],
            "fungsi_kalimat": "peristiwa", "lag_cut_detik": 0.5, "lag_detik": 0,
            "aksi_cerita": {"pelaku": "saksi", "tindakan": "bersaksi", "sasaran": "serangan", "akibat": "jeda babak"},
            "inventaris_aset": inventaris({"data-sheets": pakai("rel-background parchment (kartu kutipan)", "kutipan babak"),
                "typography": pakai("teks kutipan", "kutipan")}),
            "catatan": "Batas babak, kutipan dari naskah.", **cut("pembuka ke jeda babak", "napas")})
    else:
        tebak("batas babak hanya hening (tanpa kutipan) sebelum blok ini: pembuka diperpanjang")

# daftar unit visual: (lid, entri, rentang waktu)
units = []
for lid in sisa:
    es = per.get(lid)
    if not es:
        KURANG.append("rencana visual: baris %s tanpa entri" % lid); continue
    D = UNIT[lid]["durasi_dtk"]
    if len(es) == 1:
        units.append([es[0]["kode"] if es[0]["kode"] == lid else lid, es[0], [(lid, 0.0, None)]])
        continue
    kal = kalimat(T[lid]); kt = UNIT[lid].get("kata_ts") or []
    n_kata = len(T[lid].split())
    batas = []
    cum = 0
    for k in kal[:-1]:
        cum += len(k.split())
        batas.append(cum)
    while len(batas) < len(es) - 1:  # potong di tanda koma terdekat
        w = T[lid].split()
        koma = [i + 1 for i, x in enumerate(w[:-1]) if x.endswith(",") and i + 1 not in batas]
        if not koma:
            koma = [round(n_kata * (len(batas) + 1) / len(es))]
        batas.append(min(koma, key=lambda c: abs(c - n_kata / 2)))
        batas = sorted(set(batas))
    pilih = sorted(sorted(batas, key=lambda c: min(abs(c - n_kata * j / len(es)) for j in range(1, len(es))))[:len(es) - 1])
    ts = [0.0] + [kt[c]["mulai_s"] if c < len(kt) else D * c / n_kata for c in pilih] + [None]
    for j, e in enumerate(es[:len(ts) - 1]):
        kode = e["kode"] if e["kode"] != lid else lid + ("" if j == 0 else "abcde"[j])
        units.append([kode, e, [(lid, ts[j], ts[j + 1])]])
    tebak("%s: %d visual, dipotong di detik %s" % (lid, len(es), [round(x, 2) for x in ts[1:-1]]))
# still yang sama berurutan digabung (satu still sekali per blok)
gab = []
for u in units:
    if gab and u[1].get("tampil") == "still" and gab[-1][1].get("tampil") == "still" and norm(u[1].get("still") or u[0]) == norm(gab[-1][1].get("still") or gab[-1][0]):
        gab[-1][2] += u[2]
        tebak("%s digabung ke %s (still sama)" % (u[0], gab[-1][0]))
    else:
        gab.append(u)

run_still = 0
for u in gab:
    run_still = run_still + 1 if u[1].get("tampil") == "still" else 0
    if run_still > 3:
        tebak("%s: still ke-%d berturut-turut (batas 3)" % (u[0], run_still))
# adegan perang (user 2026-12-31): denah war/micro + blok pasukan dari manifest lama
WAR = (P.get("perang") or {}) if KHUSUS else {}
PERANG = WAR.get("adegan") or {}
def pakai_perang(baru, lama_kode):
    d = json.loads((SK / WAR["manifest"]).read_text(encoding="utf-8"))
    lama = next((x for x in (d.get("beats") or d.get("beat")) if x["kode"] == lama_kode), None)
    if lama is None:
        sys.exit("KURANG adegan perang %s tidak ada di %s" % (lama_kode, WAR["manifest"]))
    for k in ("kode", "baris", "vo", "vo_potongan", "durasi_detik", "subtitle_kartu", "vo_mulai_detik", "vo_sebelum"):
        if k in baru:
            lama[k] = baru[k]
        elif k == "vo_potongan":
            lama.pop(k, None)
    ganti_kata = WAR["ganti_kata"].get(lama_kode)
    teks_ = json.dumps(lama, ensure_ascii=False).replace("'not Mongol'", "'Christians'").replace('"not Mongol"', '"Christians"')
    if ganti_kata:  # kata pemicu pasukan harus ada di VO naskah v3
        teks_ = teks_.replace('"%s"' % ganti_kata[0], '"%s"' % ganti_kata[1])
    perang_ = WAR["peta_perang"]
    if perang_ + ".webp" in teks_:  # 1920x1088 bukan 16:9: potong 4 px atas-bawah
        hasil_ = ENV / (perang_ + "-169.webp")
        if not hasil_.is_file():
            from PIL import Image as _I
            _I.open(ENV / (perang_ + ".webp")).crop((0, 4, 1920, 1084)).save(hasil_, lossless=True)
        daftar(hasil_, MANI_ENV, "Claude Sonnet", "potong 16:9", WAR["sumber_peta_perang"], "potongan UJI", "test — potongan 16:9, belum vonis", jenis="polos")
        teks_ = teks_.replace(perang_ + ".webp", perang_ + "-169.webp")
    lama = json.loads(teks_.replace('"Georgians and Armenians"', '"Christians"'))  # nama legend harus muat di plakat
    for u in lama.get("pasukan") or []:
        if u["pihak"] == "georgia":
            u.update({k: "Christians" for k, v in u.items() if v == "not Mongol"})
        if u["pihak"] == "abbasid":
            u["warna_rgb"] = [45, 105, 185]  # warna Abbasiyah proyek; abu hampir hitam ditolak
        if lama_kode == "B4-12" and u["posisi"]["lonlat"][1] < 33.319:  # cincin selatan naik dari bawah subtitle
            for k in ("lonlat", "dari_lonlat"):
                if k in u["posisi"]:
                    u["posisi"][k] = [u["posisi"][k][0], round(u["posisi"][k][1] + 0.003, 6)]
    for u in lama.get("pasukan") or []:  # jalur masuk digeser supaya tidak menutupi nama Baghdad
        if u.get("unit_id") == "masuk-timurlaut":
            u["posisi"] = {"lonlat": [44.402, 33.3505], "dari_lonlat": [44.426, 33.3505]}
        if lama_kode == "B4-09b" and u["pihak"] == "abbasid":  # keluar kota dari barat laut, tidak menimpa nama
            u["posisi"] = {"lonlat": [44.02, 33.6], "dari_lonlat": [44.1, 33.54]}
    mikro_ = WAR["denah_mikro"]
    if lama["zoom"]["jenis"] == "micro":  # versi Muse v2: sisi kanan yang ditarik sudah dilukis ulang
        v2_ = ENV / (mikro_ + "-v2.webp")
        if not v2_.is_file():
            from PIL import Image as _I
            _I.open(M / WAR["denah_mikro_v2"]).convert("RGB").save(v2_, lossless=True)
        daftar(v2_, MANI_ENV, "Muse", "media.image_gen", WAR["sumber_denah_mikro"], WAR["asal_denah_mikro"], "test — UJI, belum vonis", jenis="polos")
        lama = json.loads(json.dumps(lama, ensure_ascii=False).replace(mikro_ + ".webp", mikro_ + "-v2.webp"))
    if lama["zoom"]["jenis"] == "war":
        for u in lama.get("pasukan") or []:
            u["skala"] = 1.08  # batas sah: 2x kastil
        for l in lama["labels"] + lama.get("pin", []):
            if l.get("teks") == "Baghdad":
                l["lonlat"] = [44.39, 33.46]  # nama di atas gambar kota, tidak menimpanya
    for u in lama.get("pasukan") or []:
        if lama_kode == "B4-11b" and u["pihak"] == "abbasid":  # berhenti sebelum nama Baghdad
            u["posisi"] = {"lonlat": [43.98, 33.52], "dari_lonlat": [43.86, 33.58]}
        if lama_kode == "B4-11b" and u["pihak"] == "mongol":
            u["posisi"] = {"lonlat": [43.6, 33.72], "dari_lonlat": [43.35, 33.85]}
    if lama_kode == "B4-11b" and lama.get("simbol"):  # panah serang butuh kata gerak serang; VO hanya "destroyed"
        lama["simbol"] = [x for x in lama["simbol"] if "panah" not in json.dumps(x)]
        if not lama["simbol"]:
            del lama["simbol"]
    for u in lama.get("pasukan") or []:  # beat baru lebih pendek dari beat lama: gerak masuk dipadatkan
        m_ = u.get("masuk")
        if m_ and m_["selesai_detik"] > lama["durasi_detik"] - 0.3:
            m_["selesai_detik"] = round(lama["durasi_detik"] - 0.3, 2)
            m_["mulai_detik"] = round(max(0.0, min(m_["mulai_detik"], m_["selesai_detik"] - 1.2)), 2)
    for f_ in lama.get("furniture") or []:
        if isinstance(f_, dict) and f_.get("jenis") == "legend":
            f_["durasi_detik"] = min(f_["durasi_detik"], round(lama["durasi_detik"] - 0.7, 2))
    tebak("%s: diganti adegan %s %s (pasukan dari manifest blok04 lama)" % (baru["kode"], lama["zoom"]["jenis"], lama_kode))
    return lama

gambar_gulung = {}
for j, (kode, e, bagian) in enumerate(gab):
    lid = bagian[0][0]
    utuh = all(t0 == 0.0 and t1 is None for _, t0, t1 in bagian)
    lead = 0.3 if bagian[0][1] == 0.0 else 0.0
    tail = 0.3 if bagian[-1][2] is None else 0.0
    if j == len(gab) - 1:
        tail += 1.0
    durasi, cards = teks_kartu_beat(bagian, lead, tail)
    teks = " ".join(c["teks"] for c in cards) or " ".join(T[x[0]] for x in bagian)
    jenis = e.get("tampil")
    hub = (e.get("alasan") or ("lanjut ke " + lid))[:80]
    args = (kode, bagian, teks, e, durasi, cards, hub)
    if jenis == "peta":
        b = beat_peta(*args, lid)
    elif jenis == "data":
        b = beat_data(*args, lid)
        if e.get("still"):
            gambar_gulung[b["kode"]] = still_aset(e["still"], kode)
    else:
        b = beat_still(*args)
    if not utuh and not (len(bagian) > 1):
        b["vo_potongan"] = True
    # potongan kedua tanpa vo_mulai_detik: gate dan renderer membacanya dari kartu pertama
    if lead != 0.3 and not b.get("vo_potongan"):
        b["vo_mulai_detik"] = 0.0
    if N == WAR.get("blok") and b["kode"] in PERANG:
        b = pakai_perang(b, PERANG[b["kode"]])
    # peta sesudah peta: kamera menyambung bila bingkai awalnya bingkai akhir sebelumnya
    s_ = beats[-1] if beats else None
    if s_ and s_.get("panel") and b.get("panel"):
        if b["panel"][0]["base_ref"] == s_["panel"][-1]["base_ref"]:
            b["transisi_masuk"].update(jenis="zoom-kontinu", alasan="ikut-gerak")
        else:
            b["pengecualian_model"] = {"transisi": ALASAN_TRANSISI_OTOMATIS}
    if e.get("pengecualian_model"):
        b["pengecualian_model"] = dict(b.get("pengecualian_model") or {}, **e["pengecualian_model"])
    state["tahun"] = b.get("tahun_layar") or state["tahun"]
    state["akhir"] = (b.get("panel") or [None])[-1]
    beats.append(b)

# kartu scroll wajib punya lapis still (§6) dan satu still sekali per blok: pilih yang belum dipakai
dipakai = {str(b.get("aset_ref")) for b in beats}
tepi, sebelum = ["r1c1", "r1c5", "r2c1", "r2c3", "r2c4", "r2c5", "r3c3", "r3c4"], None
for b in beats:
    if (b.get("kartu") or {}).get("varian") != "scroll":
        continue
    if b["kartu"].get("border") == sebelum:  # §data-sheets: border berputar, tidak sama dua kali berurutan
        baru = tepi[(tepi.index(sebelum) + 1) % len(tepi)]
        b["inventaris_aset"]["data-sheets"] = pakai("scroll-fact " + baru, "isi data")
        b["kartu"]["border"] = baru
    sebelum = b["kartu"].get("border")
    calon = [f for f in sorted(SCENE.glob("*")) if f.suffix.lower() in EXT and "-b%d-" % N in f.name]
    calon += [f for f in sorted(SCENE.glob("*-p*.webp"))]
    from PIL import Image as _I  # lapis still di scroll harus 2048x1152, ukuran lain ditolak perender
    semua = [f for f in sorted(SCENE.glob("*")) if f.suffix.lower() in EXT]
    # kartu tokoh bukan isi gulungan; still blok ini dulu, lalu still lain
    calon = [f for f in calon + [f for f in semua if "-b%d-" % N in f.name] + semua
             if "kartu" not in f.name and _I.open(f).size == (2048, 1152)]
    f = next((f for f in calon if "scene-still/" + f.name not in dipakai), None)
    ref = gambar_gulung.get(b["kode"])
    if not ref and f is None:
        KURANG.append("%s: tidak ada still 2048x1152 tersisa untuk gulungan" % b["kode"])
        continue
    if ref:
        f = RAW / "still/result" / ref
        # gulungan menggambar tag AI-nya sendiri dan wajib 2048x1152: salinan tanpa sudut bertag
        f2 = f.with_name(f.stem.replace("-v3-", "-gulung-") + ".png")
        with _I.open(f) as im:
            w_, h_ = im.size
            im.convert("RGB").crop((0, 0, round(w_ * 0.89), round(h_ * 0.89))).resize((2048, 1152), _I.LANCZOS).save(f2)
        daftar(f2, RAW / "still/result/MANIFEST.json", "Claude Sonnet", "potong untuk gulungan", f.name, "AI generated (project)", "test — potongan untuk gulungan")
        f = f2
    ref = "scene-still/" + f.name
    dipakai.add(ref)
    b["kartu"]["still_ref"] = ref
    b["inventaris_aset"]["still"] = pakai(ref, "gambar di dalam scroll")
    tebak("%s: gambar di dalam scroll = %s (bila bukan dari rencana)" % (b["kode"], f.name))
for b in beats:  # aturan visual: peta hanyut pelan sepanjang beat, tidak pernah diam
    if isinstance(b.get("zoom"), dict) and b["zoom"].get("jenis") == "kontinu":
        b["zoom"]["hanyut_sampai_detik"] = b["durasi_detik"]
sha_n = sha(NASKAH)
if not beats:
    sys.exit("KURANG blok %d: rencana visual tidak menghasilkan satu beat pun" % N)
beats[0]["peta_jenis"] = beats[min(1, len(beats) - 1)]["peran"]
vom_repo = SK / "02-voice-over/vo-production/result" / ("%s-%s-vo-production-vo-manifest-v3-%s-v0.1.0.json" % (TGL, P["slug"], "prolog" if PROLOG else "blok%02d" % N))
plan = {**HEAD, "fps": 24,
        "jalur_renderer": "render_frame_peta.py", "subtitle_dibakar_di": "07-assembly", "subtitle_terbakar": False, "mode_uji": True,
        "status_kunci": {"mask": "TEST", "banner": "UJI"}, "naskah_sha256": sha_n,
        "vo_manifest": vom_repo.relative_to(REPO).as_posix(), "aset_manifest": ref5["aset_manifest"], "baris_wajib": ids,
        "rel_checklist": dict(ref5["rel_checklist"], **(P.get("rel_checklist") or {}), **({"map": "pending", "pending_skipper": True}
                                                    if any(x.get("peran") == "rel" and x.get("peta_jenis") in ("still", "data") for x in beats)
                                                    else {"map": "pass"})), "jn_hening": [], "catatan": "UJI v%s, dari RENCANA-VISUAL.json" % P["versi_naskah"], "beats": beats}
(KB / "tebakan.txt").write_text("\n".join(TEBAK) + "\n", encoding="utf-8")
for t in TEBAK:
    print("TEBAK", t)
if KURANG:
    print("\n".join("KURANG " + k for k in KURANG)); sys.exit(1)
out = SM / ("%s-%s-story-and-shots-shot-manifest-v3-%s-v0.1.0.json" % (TGL, P["slug"], "prolog" if PROLOG else "blok%02d" % N))
out.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
# wash: mask dari Cliopatria; pihak yang tidak terlihat di panel dibuang (label tetap), bukan menggagalkan blok
while any(b.get("mask_ref") for b in beats):
    with kunci():
     r = run([sys.executable, "-X", "utf8", str(RAW / "environment/creator/scripts/buat_mask_panel.py"), "--plan", str(out),
             "--out-plan", str(out), "--out-dir", str(RAW / "environment/result/mask"), "--cliopatria", str(M / "clio/cliopatria.geojson"),
             "--masuk-manifest", "--episode", P["slug"], "--siapa", "Claude Sonnet", "--diminta", "wash blok %d (rencana visual)" % N, "--diperiksa", "belum dilihat"])
    if not r.returncode:
        break
    m_ = re.search(r"FAIL buat_mask_panel: (?:(B\d+-\w+): )?(\S+) \d{4}", r.stderr + r.stdout)
    x = m_.group(2) if m_ else None
    kena = [y for y in beats if x in y.get("mask", []) and (m_.group(1) in (None, y["kode"]))] if x else []
    if not kena:
        print("KURANG mask wash gagal:", (r.stderr or r.stdout)[-600:]); sys.exit(1)
    for b in kena:
        b.setdefault("wash_dibuang", []).append({"pihak": x, "alasan": "mask gagal: " + (r.stderr or r.stdout).strip()[-160:]})
        b["mask"].remove(x)
        b["mask_ref"] = [y for y in b["mask_ref"] if y["negara"] != x]
        b["identitas_pihak"] = [y for y in b["identitas_pihak"] if y["pihak"] != x]
        b["deklarasi_warna"]["wash"] = [y for y in b["deklarasi_warna"]["wash"] if y["negara"] != x]
        if not b["mask"]:
            b.pop("mask_ref")
            b["inventaris_aset"]["environment"]["wash_state"] = "non-wash"
    out.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
plan = json.loads(out.read_text(encoding="utf-8"))  # ref mask diisi buat_mask_panel di berkas
beats = plan["beats"]
for b in beats:  # luas perkiraan mengikuti mask yang benar-benar dibuat
    for mr in b.get("mask_ref") or []:
        if "-perkiraan-" in str(mr.get("ref")):
            for w in b["deklarasi_warna"]["wash"]:
                if w["negara"] == mr["negara"]:
                    w.update(perkiraan=True, border=WASH_BORDER_DUNIA, garis_temu=WASH_BORDER_DUNIA)
for b in beats:  # wash wajib tampil penuh >= 2 dtk sesudah kamera berhenti: zoom dipercepat
    z = b.get("zoom")
    if b.get("mask") and isinstance(z, dict) and b["durasi_detik"] - (z["mulai_detik"] + z["durasi_detik"]) < 3.6:
        z["durasi_detik"] = round(max(1.5, b["durasi_detik"] - 3.6 - z["mulai_detik"]), 2)
        z["selesai_detik"] = round(z["mulai_detik"] + z["durasi_detik"], 2)
        penuh = round(z["selesai_detik"] + 0.8, 2)
        hilang = round(min(penuh + 3.0, b["durasi_detik"] - 0.1), 2)
        for w in b["deklarasi_warna"]["wash"]:
            w.update(penuh_detik=penuh, hilang_mulai_detik=hilang, hilang_setelah_detik=round(hilang - penuh, 2))
out.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
# wash rencana vs terpasang: kehilangan harus keras, di atas laporan
hilang = ["%s: %s (%s)" % (b["kode"], x["pihak"], x["alasan"]) for b in beats for x in b.get("wash_dibuang") or []]
n_rencana = sum(len(b.get("wash_rencana") or []) for b in beats)
kepala = ["PERINGATAN WASH: %d dari %d wash rencana TIDAK terpasang" % (len(hilang), n_rencana)] + ["  " + h for h in hilang] if hilang else ["WASH: %d dari %d rencana terpasang" % (n_rencana, n_rencana)]
print("\n".join(kepala))
(KB / "tebakan.txt").write_text("\n".join(kepala + TEBAK) + "\n", encoding="utf-8")
(KB / "wash.json").write_text(json.dumps({"rencana": n_rencana, "terpasang": n_rencana - len(hilang), "dibuang": hilang}, ensure_ascii=False, indent=1), encoding="utf-8")
r = run([sys.executable, "-X", "utf8", str(SK / "04-shot-plan/story-and-shots/creator/scripts/isi_field_shotplan.py"), str(out), "--tulis"])
if r.returncode:
    print("WARN isi_field:", (r.stderr or r.stdout)[-600:])
shutil.copy(vom, vom_repo)
# suara [UJI]: satu lagu tenang menutup seluruh blok
idx = list(range(1, len(ids) + 1))
json.dump({"skema": "peta-suara/1", "episode": P["episode"], "blok": N, "versi": "uji-1", "status": "UJI",
    "adegan": [{"id": "E1", "baris": idx, "emosi": "tenang, waspada", "kekuatan": 2, "alasan": "UJI: satu adegan"}],
    "musik": [{"id": "M1", "aset": "bgm07" if N % 2 else "bgm03", "adegan": ["E1"], "mulai": "BLOK", "selesai": "BLOK@akhir",
               "masuk_s": 1.5, "keluar_s": 3.0, "frasa": "dari awal lagu", "lengkung": [{"titik": "BLOK", "lu": 0}, {"titik": "BLOK@akhir", "lu": 0}]}],
    "ambience": [], "ruang": None, "sfx": [], "hening": [], "vonis": "belum ada",
    "catatan_kerja": {"siapa": "Claude Sonnet (uji)", "diminta": "render UJI", "cara": "buat_blok.py"}},
    open(KB / "peta-suara.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
AUD = pathlib.Path(a.audio).resolve() if a.audio else M / "audio"
json.dump({"vo_ref_lufs": -23.0, "room_tone": (AUD / "senyap.wav").as_posix(), "room_tone_volume_db": -90.0,
    "assets_dir": (AUD / "masuk").as_posix(), "peta_suara": (KB / "peta-suara.json").as_posix(),
    "katalog": (SK / "06-audio/bgm-sfx-creator/creator/assets/asset-catalog.json").as_posix(),
    "gate0_decision": "UJI v3: tanpa suara ruang (Skipper: Buang)"}, open(KB / "audio.json", "w", encoding="utf-8"), indent=1)
(KB / "plan.path").write_text(out.as_posix(), encoding="utf-8")
print("PLAN", out.name, len(beats), "beat", round(sum(b["durasi_detik"] for b in beats), 1), "dtk")
