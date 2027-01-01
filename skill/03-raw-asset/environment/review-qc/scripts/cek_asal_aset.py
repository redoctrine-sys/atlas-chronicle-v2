#!/usr/bin/env python3
"""Cek manifest asal-aset untuk frame/bukti yang ditunjukkan ke Skipper.

Aturan: environment creator/environment-rules.md §1J (preventif
plain-tier, Skipper 2026-12-27; diperketat review Opus
2026-12-27 P0-1/P1-5/P1-6). Setiap frame/bukti wajib disertai
manifest JSON daftar asal aset; checker ini memvalidasinya sebelum
frame ditunjukkan (dipanggil preflight 08-qc --asal-aset-manifest).
Gagal (exit 1) bila:

- field wajib kosong/hilang/salah tipe (frame, caption, base, wash,
  aset, cek_acuan_terkunci{warna_base,wash,font},
  perbedaan_dari_acuan string yang tertulis di caption,
  api_dipakai false);
- status aset bukan persis "terkunci" atau "uji" — daftar izin,
  bukan daftar larangan: "[TEST]", "uji pending Skipper",
  "[UNSELECTED]", "superseded", "candidate", list, dll FAIL;
- nama aset cocok dengan entri result/MANIFEST.json (dinyatakan
  lewat field `manifest`, atau ditemukan di
  03-raw-asset/*/result/MANIFEST.json) tetapi status deklarasi
  tidak sama dengan classify_status entri itu (locked=terkunci,
  test/unselected=uji, superseded/unclassified FAIL selalu);
  `manifest` dinyatakan tetapi nama tidak ada di dalamnya FAIL;
  sha256 dinyatakan tetapi tidak sama dengan entri MANIFEST FAIL;
- status "terkunci" TANPA bukti yang bisa dicek FAIL (review
  Opus 2026-12-27 ulang P0-1): setiap terkunci wajib salah satu
  dari (a) entri MANIFEST locked yang cocok nama DAN sha256
  dinyatakan sama dengan entri itu, atau (b) `acuan_terkunci`
  {berkas, kutipan}: berkas ada (relatif folder manifest/cwd/
  akar repo), kutipan persis ada di berkas itu, kutipan memuat
  penanda LOCKED/terkunci, dan setiap kata bermakna (>=4 huruf)
  nama aset muncul di kutipan — nama samaran/pengakuan saja
  ("world map polos" terkunci tanpa bukti) FAIL. Pengecualian
  plain tier: diklaim terkunci tanpa bukti MANIFEST locked (a)
  FAIL walau ada acuan (plain tier §1D BELUM ADA/[TEST]);
- aset uji masuk frame tanpa label uji terlihat DAN izin Skipper
  per aset itu sendiri (izin tingkat atas tidak menutupi aset uji;
  izin wajib string afirmatif memuat "ya"/"tercatat", bukan
  "belum"/"tidak");
- cek acuan tidak afirmatif (font/warna_base wajib "cocok"/"sesuai",
  wash "cocok"/"sesuai"/"tidak-ada"; "tidak cocok" FAIL);
- berkas frame tidak ada (relatif folder manifest asal / cwd),
  atau frame_sha256 dinyatakan tetapi tidak cocok;
- api dipakai (api_dipakai bukan false, atau entri aset
  pin-api/api-berdenyut/kota-terbakar/terbakar/flame/fire) —
  api dihapus semua termasuk Baghdad [LOCKED Skipper
  2026-12-27]. Frasa negasi ("tanpa api", "api dihapus") lolos.

Manifest kosong/rusak/tidak terbaca FAIL, tidak pernah skip.
Sheet banyak frame: field `frames` = daftar objek per frame
{caption, base, wash, aset, cek_acuan_terkunci,
perbedaan_dari_acuan}, masing-masing divalidasi sama persis;
frame/frame_sha256/api_dipakai tetap di tingkat atas.
Usage: cek_asal_aset.py manifest-asal-aset.json
"""
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", ".."))
from asset_manifest import classify_status  # noqa: E402

STATUS_SAH = {"terkunci", "uji"}
# Negasi dibuang dulu supaya "base tanpa api" / "api dihapus" lolos,
# sedangkan nama aset api sungguhan tetap tertolak (P1-6 dua arah).
NEGASI_API = re.compile(
    r"(tanpa|no|bukan|non)[-_ ]?(api|flame|fire|terbakar)\b|"
    r"(?<![a-z])cease[-_ ]?fire(?![a-z])|"  # gencatan senjata
    r"\b(api|flame|fire)[-_ ]?(dihapus|dilarang|removed|superseded)\b",
    re.I)
POLA_API = re.compile(
    r"(pin[-_ ]?api|api[-_ ]?berdenyut|kota[-_ ]?terbakar|terbakar|"
    r"(?<![a-z])(?:flame|fire|burning)(?![a-z])|api[-_ ](generatif|kota|terbakar)|"
    r"(^|[-_/ ])api($|[-_/ ]))", re.I)
NEGASI_IZIN = re.compile(r"\b(belum|tidak|tanpa|no|pending)\b", re.I)
IZIN_OK = re.compile(r"\b(ya|tercatat)\b", re.I)
CEK_OK = re.compile(r"\b(cocok|sesuai)\b", re.I)
CEK_NEGASI = re.compile(r"(tidak|belum|bukan)\s+(cocok|sesuai)|"
                        r"\b(salah|beda|menyimpang)\b", re.I)

_RAW_ASSET = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
_REPO = os.path.normpath(os.path.join(_RAW_ASSET, "..", ".."))
_cache_manifest = {}


def kosong(v):
    return v is None or v == "" or v == [] or v == {} or \
        (isinstance(v, str) and not v.strip())


def ada_api(teks):
    return bool(POLA_API.search(NEGASI_API.sub(" ", teks)))


def _baca_manifest(path):
    if path not in _cache_manifest:
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
            _cache_manifest[path] = data if isinstance(data, list) else None
        except Exception:
            _cache_manifest[path] = None
    return _cache_manifest[path]


def _cocok_entri(entries, aset):
    """Entri MANIFEST yang name/id/slot_id == aset (atau basename)."""
    out = []
    for e in entries or []:
        if not isinstance(e, dict):
            continue
        for key in ("name", "id", "slot_id", "path"):
            v = e.get(key)
            if isinstance(v, str) and (v == aset or
                                       os.path.basename(v) == aset):
                out.append(e)
                break
    return out


def _cari_di_repo(aset):
    """Semua entri result/MANIFEST.json 03-raw-asset bernama aset."""
    out = []
    try:
        folders = sorted(os.listdir(_RAW_ASSET))
    except OSError:
        return out
    for folder in folders:
        path = os.path.join(_RAW_ASSET, folder, "result",
                            "MANIFEST.json")
        if os.path.isfile(path):
            out += _cocok_entri(_baca_manifest(path), aset)
    return out


def cek_manifest_entri(nama, entri, status, manifest_dir, fails):
    """Cocokkan nama+sha256 ke MANIFEST/classify_status bila ada.

    Mengembalikan (bukti_locked, sudah_fail): bukti_locked True
    hanya bila entri MANIFEST locked cocok nama DAN sha256 yang
    dinyatakan sama dengan entri itu.
    """
    aset = entri.get("aset")
    if not isinstance(aset, str):
        return False, False
    dinyatakan = entri.get("manifest")
    if dinyatakan is not None:
        if not isinstance(dinyatakan, str) or not dinyatakan.strip():
            fails.append(f"{nama}.manifest bukan path string")
            return False, True
        path = dinyatakan
        if not os.path.isabs(path):
            for basis in (manifest_dir, os.getcwd()):
                calon = os.path.join(basis, path)
                if os.path.isfile(calon):
                    path = calon
                    break
        entries = _baca_manifest(path)
        if entries is None:
            fails.append(f"{nama}.manifest {dinyatakan!r} tidak "
                         "terbaca/bukan daftar MANIFEST")
            return False, True
        cocok = _cocok_entri(entries, aset)
        if not cocok:
            fails.append(f"{nama} aset {aset!r} tidak ada di MANIFEST "
                         f"{dinyatakan!r}: status {status!r} hanya "
                         "pengakuan pembuat manifest")
            return False, True
    else:
        cocok = _cari_di_repo(aset)
        if not cocok:
            return False, False
    kelas = {classify_status(e.get("status")) for e in cocok}
    if len(kelas) > 1 and dinyatakan is None:
        fails.append(f"{nama} aset {aset!r} cocok ke beberapa entri "
                     f"MANIFEST berstatus beda {sorted(kelas)}: "
                     "nyatakan field manifest untuk membedakan")
        return False, True
    # beberapa kelas (manifest dinyatakan): ambil yang paling ketat,
    # bukan set.pop() yang berubah antar run
    kelas = min(kelas, key=lambda k: (
        ("superseded", "unclassified").index(k)
        if k in ("superseded", "unclassified")
        else 3 if k == "locked" else 2, k))
    if kelas in ("superseded", "unclassified"):
        fails.append(f"{nama} aset {aset!r} status MANIFEST "
                     f"{kelas}: aset superseded/tak terklasifikasi "
                     "tidak boleh masuk frame")
        return False, True
    sudah_fail = False
    wajib = "terkunci" if kelas == "locked" else "uji"
    if status != wajib:
        sudah_fail = True
        fails.append(f"{nama} aset {aset!r} dideklarasikan "
                     f"{status!r} tetapi MANIFEST classify_status="
                     f"{kelas} (wajib {wajib!r})")
    sha = entri.get("sha256")
    sha_cocok = sha is not None and any(
        e.get("sha256") == sha for e in cocok)
    if sha is not None and not sha_cocok:
        sudah_fail = True
        fails.append(f"{nama}.sha256 tidak sama dengan sha256 "
                     f"entri MANIFEST aset {aset!r}")
    elif sha is None and (dinyatakan is not None
                          or status == "terkunci"):
        sudah_fail = True
        fails.append(f"{nama}.sha256 wajib dinyatakan bila manifest "
                     "dinyatakan atau status terkunci (nama+hash "
                     "terikat ke MANIFEST, bukan nama saja)")
    return (kelas == "locked" and status == "terkunci"
            and sha_cocok), sudah_fail


def cek_acuan_terkunci(nama, entri, manifest_dir, fails):
    """Bukti acuan terkunci yang bisa dicek (P0-1 ulang).

    acuan_terkunci = {berkas, kutipan}: berkas ada, kutipan persis
    ada di dalamnya, kutipan memuat penanda LOCKED/terkunci, dan
    setiap kata bermakna nama aset muncul di kutipan (aset dinamai
    menurut acuan terkuncinya, bukan nama samaran). Mengembalikan
    True hanya bila semua itu terbukti; field absen = False tanpa
    FAIL (pemanggil yang memutuskan), field ada tapi tak terbukti
    = FAIL spesifik di sini.
    """
    acuan = entri.get("acuan_terkunci")
    if acuan is None:
        return False
    if not isinstance(acuan, dict):
        fails.append(f"{nama}.acuan_terkunci bukan objek "
                     "{berkas, kutipan}")
        return False
    berkas, kutipan = acuan.get("berkas"), acuan.get("kutipan")
    if not isinstance(berkas, str) or not berkas.strip() or \
            not isinstance(kutipan, str) or not kutipan.strip():
        fails.append(f"{nama}.acuan_terkunci wajib {{berkas, "
                     "kutipan}} string tak kosong")
        return False
    path = berkas
    if not os.path.isabs(path):
        for basis in (manifest_dir, os.getcwd(), _REPO, _RAW_ASSET):
            calon = os.path.join(basis, berkas)
            if os.path.isfile(calon):
                path = calon
                break
    if not os.path.isfile(path):
        fails.append(f"{nama}.acuan_terkunci.berkas {berkas!r} "
                     "tidak ada: rujukan acuan tidak bisa dicek")
        return False
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            isi = fh.read()
    except OSError as e:
        fails.append(f"{nama}.acuan_terkunci.berkas tidak terbaca: {e}")
        return False
    if kutipan not in isi:
        fails.append(f"{nama}.acuan_terkunci.kutipan tidak ditemukan "
                     f"persis di {berkas!r}: rujukan acuan tidak "
                     "terbukti")
        return False
    if not re.search(r"LOCKED|terkunci", kutipan, re.I):
        fails.append(f"{nama}.acuan_terkunci.kutipan tidak memuat "
                     "penanda LOCKED/terkunci")
        return False
    kata = [k for k in re.findall(r"[a-z0-9]+",
                                  str(entri.get("aset", "")).lower())
            if len(k) >= 4 and k not in ("terkunci", "locked",
                                         "aset", "frame")]
    if not kata:
        fails.append(f"{nama} nama aset terlalu samar untuk diikat "
                     "ke acuan terkunci")
        return False
    hilang = [k for k in kata if k not in kutipan.lower()]
    if hilang:
        fails.append(f"{nama} kata nama aset {hilang} tidak muncul "
                     "di kutipan acuan terkunci: nama samaran "
                     "tidak terikat ke acuan itu")
        return False
    return True


def cek_entri(nama, entri, manifest, manifest_dir, fails):
    """Satu entri asal aset: {aset, status, manifest?, sha256?,
    label_uji_terlihat?, izin_skipper?}"""
    if not isinstance(entri, dict):
        fails.append(f"{nama} bukan objek {{aset, status}}")
        return
    aset = entri.get("aset")
    if not isinstance(aset, str) or not aset.strip():
        fails.append(f"{nama}.aset kosong/bukan string")
    status = entri.get("status")
    if not isinstance(status, str) or \
            status.strip().lower() not in STATUS_SAH:
        fails.append(f"{nama}.status {status!r} tidak sah: hanya "
                     "'terkunci' atau 'uji' yang diizinkan")
        status = None
    else:
        status = status.strip().lower()
    teks = " ".join(str(entri.get(k, "")) for k in
                    ("aset", "jenis", "kind"))
    if ada_api(teks):
        fails.append(f"{nama} memakai api ({teks.strip()!r}): api "
                     "dihapus semua termasuk Baghdad [LOCKED "
                     "Skipper 2026-12-27]")
    bukti_locked, sudah_fail = False, False
    if status is not None:
        bukti_locked, sudah_fail = cek_manifest_entri(
            nama, entri, status, manifest_dir, fails)
    if status == "terkunci" and not bukti_locked:
        # P0-1 ulang: terkunci bukan pengakuan. Wajib bukti
        # MANIFEST locked+sha (di atas) atau acuan terkunci yang
        # bisa dicek; plain tier hanya MANIFEST locked.
        if isinstance(aset, str) and \
                re.search(r"plain[-_ ]tier", aset, re.I):
            if not sudah_fail:
                fails.append(f"{nama} plain tier diklaim terkunci "
                             "tanpa bukti entri MANIFEST locked: "
                             "plain tier §1D BELUM ADA/[TEST], "
                             "statusnya uji")
        elif not cek_acuan_terkunci(nama, entri, manifest_dir,
                                    fails) and not sudah_fail \
                and entri.get("acuan_terkunci") is None:
            fails.append(f"{nama} aset {aset!r} diklaim terkunci "
                         "tanpa bukti yang bisa dicek: wajib entri "
                         "MANIFEST locked (manifest+sha256 cocok) "
                         "atau acuan_terkunci {berkas, kutipan} "
                         "terverifikasi; nama samaran/pengakuan "
                         "saja FAIL")
    if status == "uji":
        label = entri.get("label_uji_terlihat",
                          manifest.get("label_uji_terlihat"))
        if label is not True:
            fails.append(f"{nama} berstatus uji tanpa label uji "
                         "terlihat di frame")
        izin = entri.get("izin_skipper")
        if not isinstance(izin, str) or not izin.strip():
            fails.append(f"{nama} berstatus uji tanpa izin Skipper "
                         "per aset tercatat (izin tingkat atas "
                         "tidak menutupi aset uji)")
        elif NEGASI_IZIN.search(izin) or not IZIN_OK.search(izin):
            fails.append(f"{nama}.izin_skipper {izin!r} bukan izin "
                         "afirmatif: wajib memuat 'ya'/'tercatat' "
                         "tanpa 'belum'/'tidak'")



def cek_satu_frame(prefix, fr, top, manifest_dir, fails):
    """Validasi satu frame {caption, base, wash, aset,
    cek_acuan_terkunci, perbedaan_dari_acuan}. prefix '' untuk
    manifest satu frame, 'frames[i].' untuk sheet banyak frame;
    label_uji_terlihat boleh di frame ini atau tingkat atas."""
    if not isinstance(fr, dict):
        fails.append(f"{prefix or 'frame'} bukan objek asal-aset")
        return
    konteks = dict(top, **fr)
    for f in ("caption", "base", "wash", "aset",
              "cek_acuan_terkunci", "perbedaan_dari_acuan"):
        if kosong(fr.get(f)):
            fails.append(f"field wajib {prefix}{f} kosong/hilang")
    if not kosong(fr.get("caption")) and \
            not isinstance(fr.get("caption"), str):
        fails.append(f"field {prefix}caption bukan string")
    if not kosong(fr.get("base")):
        cek_entri(f"{prefix}base", fr["base"], konteks,
                  manifest_dir, fails)
    if not kosong(fr.get("wash")):
        # wash boleh string "tidak-ada" (frame non-wash) — itu
        # deklarasi eksplisit, bukan field kosong; selain itu
        # objek {aset, status}.
        if fr["wash"] != "tidak-ada":
            cek_entri(f"{prefix}wash", fr["wash"], konteks,
                      manifest_dir, fails)
    if isinstance(fr.get("aset"), list):
        for i, entri in enumerate(fr["aset"]):
            cek_entri(f"{prefix}aset[{i}]", entri, konteks,
                      manifest_dir, fails)
    elif not kosong(fr.get("aset")):
        fails.append(f"{prefix}aset bukan daftar")
    cek = fr.get("cek_acuan_terkunci")
    if isinstance(cek, dict):
        for f in ("warna_base", "wash", "font"):
            v = cek.get(f)
            if kosong(v) or not isinstance(v, str):
                fails.append(f"{prefix}cek_acuan_terkunci.{f} "
                             "kosong/bukan string: cek lawan acuan "
                             "terkunci wajib sebelum ditunjukkan")
            elif CEK_NEGASI.search(v) or not (
                    CEK_OK.search(v) or
                    (f == "wash" and "tidak-ada" in v.lower())):
                fails.append(f"{prefix}cek_acuan_terkunci.{f} {v!r} "
                             "bukan hasil afirmatif: wajib "
                             "'cocok'/'sesuai'"
                             + (" atau 'tidak-ada'" if f == "wash"
                                else ""))
    elif not kosong(cek):
        fails.append(f"{prefix}cek_acuan_terkunci bukan objek "
                     "{warna_base, wash, font}")
    beda = fr.get("perbedaan_dari_acuan")
    caption = fr.get("caption")
    if not kosong(beda) and not isinstance(beda, str):
        fails.append(f"{prefix}perbedaan_dari_acuan bukan string: "
                     "perbedaan wajib satu string yang tertulis "
                     "di caption")
    elif isinstance(beda, str) and beda.strip() and \
            isinstance(caption, str) and caption.strip():
        if beda.strip().lower() not in caption.lower():
            fails.append(f"{prefix}perbedaan_dari_acuan tidak "
                         "ditulis di caption")


def main(argv):
    if len(argv) != 2:
        print("FAIL usage: cek_asal_aset.py manifest-asal-aset.json")
        return 1
    try:
        with open(argv[1], encoding="utf-8") as fh:
            m = json.load(fh)
    except Exception as e:
        print(f"FAIL manifest tidak terbaca: {e}")
        return 1
    if not isinstance(m, dict) or not m:
        print("FAIL manifest kosong/bukan objek")
        return 1
    manifest_dir = os.path.dirname(os.path.abspath(argv[1]))
    fails = []
    banyak = m.get("frames") is not None
    for f in ("frame", "caption"):
        if kosong(m.get(f)):
            fails.append(f"field wajib {f} kosong/hilang")
        elif not isinstance(m.get(f), str):
            fails.append(f"field {f} bukan string")
    if "api_dipakai" not in m:
        fails.append("field wajib api_dipakai kosong/hilang")
    elif m["api_dipakai"] is not False:
        fails.append("api_dipakai bukan false: api dihapus semua "
                     "termasuk Baghdad [LOCKED Skipper 2026-12-27]")
    # Berkas frame wajib ada; hash wajib cocok bila dinyatakan.
    frame = m.get("frame")
    if isinstance(frame, str) and frame.strip():
        path = frame
        if not os.path.isabs(path):
            for basis in (manifest_dir, os.getcwd()):
                calon = os.path.join(basis, path)
                if os.path.isfile(calon):
                    path = calon
                    break
        if not os.path.isfile(path):
            fails.append(f"berkas frame {frame!r} tidak ada")
        elif m.get("frame_sha256") is not None:
            with open(path, "rb") as fh:
                sha = hashlib.sha256(fh.read()).hexdigest()
            if sha != m["frame_sha256"]:
                fails.append("frame_sha256 tidak sama dengan hash "
                             "berkas frame")
    if banyak:
        if not isinstance(m["frames"], list) or not m["frames"]:
            fails.append("field wajib frames kosong/bukan daftar "
                         "frame")
        else:
            for i, fr in enumerate(m["frames"]):
                cek_satu_frame(f"frames[{i}].", fr, m,
                               manifest_dir, fails)
    else:
        cek_satu_frame("", m, m, manifest_dir, fails)
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS manifest asal-aset lengkap: status hanya "
          "terkunci/uji, terkunci terbukti MANIFEST locked+sha "
          "atau acuan terkunci terverifikasi, cek acuan afirmatif, "
          "frame ada, tanpa api")
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv))
