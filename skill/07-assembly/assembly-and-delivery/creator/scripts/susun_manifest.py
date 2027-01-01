#!/usr/bin/env python3
"""Susun manifest assembly ep2+ dari naskah, VO, shot plan, dan segmen.

Tidak ada yang diketik: babak dan judul blok dari naskah terkunci,
durasi dan jeda dari vo-manifest 02, urutan beat dan kartu subtitle
dari shot plan 04, ukuran/durasi/status segmen dari file dan deklarasi
render 05. Yang kurang disebut satu per satu lalu berhenti (exit 1);
hasil dinilai manifest_check.py, bukan di sini.

  python3 susun_manifest.py --naskah naskah.md \\
      --vo-manifest vo-manifest.json --vo-dir <folder rekaman> \\
      --plan plan-blok-a.json --plan plan-blok-b.json \\
      --segmen-dir seg --audio audio.json --out asm.json

audio.json = isi objek `audio` manifest (contoh lengkap di
creator/support/manifest-and-ffmpeg.md), jalur relatif ke file itu.
Bed babak yang bloknya tidak dirakit dilewati.
Semua blok naskah ada = cakupan episode-penuh; kalau tidak, klip-uji.
--blok (dengan --kind FINAL, tepat satu blok) = cakupan "blok".
--kind FINAL menulis gate_inputs yang bisa diturunkan dari render
(buat_gate_inputs.py); --gate-input menggantikan yang senama.
"""
import argparse
import hashlib
import json
import os
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parents[1]
ENV = SKILL.parents[1] / "03-raw-asset/environment/creator/scripts"
for _p in (HERE, SKILL / "review-qc" / "scripts", ENV):
    sys.path.insert(0, str(_p))
import buat_gate_inputs as bg  # noqa: E402
import manifest_check as mc  # noqa: E402
import model_30s as M  # noqa: E402
import tulis_segments as ts  # noqa: E402

FONT = SKILL.parents[1] / "03-raw-asset/typography/result/font/alegreya"
BERKAS_AUDIO = ("room_tone", "sfx_cues", "cues", "assets_dir",
                "credits_manifest", "description", "credit_card")


class Kurang(Exception):
    pass


def gaya_subtitle():
    """Gaya terkunci dari rumahnya (model_30s), bukan disalin."""
    return {"subtitles": {
        "font": "Alegreya", "font_size": M.ASS_FONTSIZE_ALEGREYA_28PX,
        "text_color": "#262626", "plaque_color": "#E8DCC0",
        "outline_px": 6, "margin_lr_px": 40, "margin_v_px": 51,
        "alignment": 2, "card": M.SONNET_SUBTITLE_KARTU,
        "border_color": "#8A6A3B", "shadow_color": "#3E2C1C"}}


def babak_naskah(path):
    """{judul blok: (id babak, judul babak)} dari `## BABAK` naskah."""
    out, babak, n = {}, None, 0
    for s in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        s = s.strip()
        if re.match(r"^##\s+Lampiran", s):
            break
        m = re.match(r"^##\s+(PROLOG|EPILOG)\b", s, re.I)
        if m:
            babak = (m.group(1).lower(), m.group(1).upper())
            out[m.group(1).upper()] = babak
        elif re.match(r"^##\s+BABAK\b", s, re.I):
            n += 1
            babak = ("act-%d" % n, s.lstrip("# ").strip())
        m = re.match(r"^###\s+(Blok\s+\d+\b.*)$", s)
        if m:
            out[re.sub(r"\s+", " ", m.group(1)).strip()] = \
                babak or ("act-1", "")
    return out


def _nomor(judul):
    m = re.search(r"\d+", judul or "")
    return int(m.group()) if m and judul.lower().startswith("blok") \
        else (judul or "").lower()


def waktu_baris(beats, awal, vo):
    """Onset tiap baris VO dan kartu subtitle dalam detik episode.

    Baris pertama beat mulai di `vo_mulai_detik` atau kartu pertama;
    baris berikutnya menyusul sesudah durasi + jeda rancangnya. Satu
    baris yang tampil di beberapa beat berurutan dihitung sekali."""
    baris, urut = {}, []
    for b in beats:
        t0 = awal[b["kode"]]
        kartu = [dict(k) for k in b.get("subtitle_kartu") or []]
        t = b.get("vo_mulai_detik")
        if t is None:
            t = kartu[0]["mulai_detik"] if kartu else 0.0
        for i, lid in enumerate(b.get("baris") or []):
            if lid not in vo:
                raise Kurang("%s: baris %s tidak ada di vo-manifest"
                             % (b["kode"], lid))
            u = vo[lid]
            if lid not in baris:
                baris[lid] = {"onset": t0 + t, "kartu": [], "beat": []}
                urut.append(lid)
            d = baris[lid]
            d["beat"].append(b["kode"])
            akhir = d["onset"] + u["durasi_dtk"]
            lagi = i + 1 < len(b["baris"])
            batas = akhir - t0 + (u.get("jeda_sesudah_rancang") or 0) \
                if lagi else float("inf")
            while kartu and kartu[0]["mulai_detik"] < batas - 1e-6:
                k = kartu.pop(0)
                d["kartu"].append({
                    "teks": k["teks"],
                    "mulai_detik": round(max(
                        d["onset"], t0 + k["mulai_detik"]), 6),
                    "selesai_detik": round(min(
                        akhir, t0 + k["selesai_detik"]), 6)})
            t = akhir - t0 + (u.get("jeda_sesudah_rancang") or 0.0)
    return urut, baris


def cakupan_rakit(satu_blok, kind, n_blok, n_naskah):
    if not satu_blok:
        return "episode-penuh" if n_blok == n_naskah else "klip-uji"
    if kind != "FINAL" or n_blok != 1:
        raise Kurang("--blok butuh --kind FINAL dan plan tepat satu blok "
                     "(kind %s, %d blok)" % (kind, n_blok))
    return "blok"


def susun(naskah, vo_manifest, vo_dir, plans, segmen_dir, audio_path,
          out, kind="ANIMATIC", nama=None, satu_blok=False):
    out = pathlib.Path(out).resolve()
    base = out.parent
    rel = lambda p: pathlib.Path(os.path.relpath(pathlib.Path(p).resolve(), base)).as_posix()  # manifest_check membaca nama berkas gaya posix
    kurang = []
    sha = hashlib.sha256(pathlib.Path(naskah).read_bytes()).hexdigest()
    rows = mc.parse_locked_rows(pathlib.Path(naskah), 1.0)
    segs_naskah, salah = mc.script_segments(naskah, rows)
    if salah or not segs_naskah:
        raise Kurang(salah or "naskah tanpa judul blok")
    teks = {r["id_baris"]: r["teks_kanon"] for r in rows}
    vo, napas = {}, None
    for p in vo_manifest:
        d = json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
        if d.get("naskah_sha256") != sha:
            raise Kurang("%s dibuat dari naskah lain" % p)
        n = (d.get("napas_dtk") or {}).get("nilai")
        if None not in (n, napas) and n != napas:
            raise Kurang("vo-manifest memakai durasi [NAPAS] berbeda "
                         "(%s dan %s dtk); samakan di 02" % (napas, n))
        napas = napas if n is None else n
        for u in d["unit"]:
            vo[u["id_baris"]] = u
    blok = {}
    for p in plans:
        d = json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
        if d.get("naskah_sha256") != sha:
            raise Kurang("%s dibuat dari naskah lain" % p)
        blok[_nomor(re.sub(r"^B0*(\d+)$", r"Blok \1",
                           str(d.get("blok"))))] = d
    babak = babak_naskah(naskah)
    # segmen menurut urutan naskah, lalu urutan beat plan
    urut_blok = [s for s in segs_naskah if _nomor(s["heading"]) in blok]
    asing = set(blok) - {_nomor(s["heading"]) for s in segs_naskah}
    if asing:
        raise Kurang("plan untuk blok yang tidak ada di naskah: %s"
                     % sorted(map(str, asing)))
    cakupan = cakupan_rakit(satu_blok, kind, len(urut_blok),
                            len(segs_naskah))
    beats, jalur = [], []
    for s in urut_blok:
        for b in blok[_nomor(s["heading"])]["beats"]:
            f = pathlib.Path(segmen_dir) / (b["kode"] + ".mp4")
            if not f.is_file():
                kurang.append("%s: segmen %s belum dirender (peran %s)"
                              % (b["kode"], f.name, b.get("peran")))
            beats.append(b)
            jalur.append(f)
    if kurang:
        raise Kurang("\n  ".join(kurang))
    segmen = ts.susun(jalur, base)
    awal = {b["kode"]: g["onset_s"] for b, g in zip(beats, segmen)}
    urut, baris = waktu_baris(beats, awal, vo)
    pilih = [g for g in segmen]
    tier = {b["kode"]: b.get("fallback") or 0 for b in beats}

    def entri(lid):
        u, d = vo[lid], baris[lid]
        f = pathlib.Path(vo_dir) / pathlib.PurePosixPath(u["berkas"]).name
        if not f.is_file():
            kurang.append("%s: rekaman %s tidak ada di %s"
                          % (lid, f.name, vo_dir))
        e = {"id": lid, "text": teks[lid], "vo_file": rel(f),
             "onset_s": round(d["onset"], 6),
             "duration_s": u["durasi_dtk"],
             "pause_after_s": u.get("jeda_sesudah_rancang") or 0.0,
             "subtitle_kartu": d["kartu"],
             "images": [{"file": next(g["file"] for g in pilih
                                      if g["id"] == k),
                         "kind": "segmen", "display": "fullscreen",
                         "owner": "05", "potong_kata": None,
                         "fallback_tier": tier.get(k, 0)} for k in d["beat"]]}
        if len(e["images"]) > 1:
            e["potong_alasan"] = "beat berurutan di shot plan 04"
        if u.get("kata_ts"):
            e["kata_ts"] = u["kata_ts"]
        return e

    acts, sudah = [], set()

    def tambah(judul, onset, ids, act):
        if not acts or acts[-1]["id"] != act[0]:
            acts.append({"id": act[0], "title": act[1], "blocks": []})
        n = _nomor(judul)
        acts[-1]["blocks"].append({
            "id": "B%02d" % n if isinstance(n, int) else n,
            "heading": judul, "onset_s": onset,
            "lines": [entri(i) for i in ids]})
        sudah.update(ids)

    for n, s in enumerate(urut_blok):
        d = blok[_nomor(s["heading"])]
        onset = awal[d["beats"][0]["kode"]]
        i = segs_naskah.index(s)
        if n == 0 and i:                      # JN bawaan pembuka
            bawa = segs_naskah[i - 1]["line_ids"][-1]
            if bawa in baris:
                tambah(segs_naskah[i - 1]["heading"], onset, [bawa],
                       babak[s["heading"]])
        ids = [x for x in s["line_ids"] if x in baris]
        hilang = [x for x in s["line_ids"] if x not in baris]
        if hilang and not (n + 1 == len(urut_blok)
                           and hilang == s["line_ids"][-1:]
                           and mc.JN_AKHIR.fullmatch(hilang[0])):
            kurang.append("%s: baris %s tidak ada di beat mana pun"
                          % (s["heading"], ", ".join(hilang)))
        tambah(s["heading"], onset, ids, babak[s["heading"]])
    if kurang:
        raise Kurang("\n  ".join(kurang))
    kepala = blok[_nomor(urut_blok[0]["heading"])]
    a_path = pathlib.Path(audio_path).resolve()
    audio = json.loads(a_path.read_text(encoding="utf-8"))
    ke = lambda f: f if os.path.isabs(f) else rel(a_path.parent / f)

    def pindah(x):
        """Path di dalam bagian audio ikut pindah ke folder manifest."""
        if isinstance(x, str):
            return ke(x)
        if isinstance(x, list):
            return [pindah(y) for y in x]
        if isinstance(x, dict) and isinstance(x.get("file"), str):
            return dict(x, file=ke(x["file"]))
        return x
    ada = {a["id"] for a in acts}
    if audio.get("beds"):
        audio["beds"] = [pindah(b) for b in audio["beds"]
                         if isinstance(b, str) or b.get("act") in ada]
    if audio.get("bed"):
        audio["bed"] = pindah(audio["bed"])
    for k in BERKAS_AUDIO:
        if audio.get(k):
            audio[k] = pindah(audio[k])
    base.mkdir(parents=True, exist_ok=True)
    fmt = out.with_suffix(".format.json")
    fmt.write_text(json.dumps(gaya_subtitle(), indent=1) + "\n", encoding="utf-8")
    vm = out.with_suffix(".vo.json")
    vm.write_text(json.dumps({
        "naskah_sha256": sha, "napas_dtk": {"nilai": napas},
        "sumber": [rel(p) for p in vo_manifest],
        "unit": [vo[i] for i in urut]}, indent=1, ensure_ascii=False)
        + "\n", encoding="utf-8")
    total = sum(g["durasi_s"] for g in segmen)
    return {
        "schema": "assembly-manifest/1", "episode": kepala["episode"],
        "cakupan": cakupan,
        "script_file": rel(naskah), "script_sha256": sha,
        "vo_manifest": vm.name, "format_file": fmt.name,
        "font_dir": rel(FONT),
        "jalur_renderer": kepala["jalur_renderer"],
        "subtitle_dibakar_di": "07-assembly", "subtitle_terbakar": False,
        "status_kunci": kepala.get("status_kunci") or {},
        "output": {"width": segmen[0]["width"],
                   "height": segmen[0]["height"],
                   "fps": segmen[0]["fps"], "kind": kind,
                   "durasi_s": round(total, 6),
                   "nama_file": re.sub(r"\.mp4$", "", nama or out.stem, flags=re.I)},
        "segments": segmen, "acts": acts, "audio": audio,
        "subtitles": {"ass": "subs.ass", "srt": "subs.srt",
                      "burn_in": True}}


def isi_gate_inputs(out, plan, tambahan):
    """gate_inputs untuk `manifest_check --final`: shot plan diisi sendiri,
    sisanya dari --gate-input NAMA=FILE (boleh diulang per nama). Yang tidak
    disebut dilaporkan pemeriksa sebagai "belum lengkap"."""
    dasar = pathlib.Path(out).resolve().parent

    def rel(f):
        f = pathlib.Path(f).resolve()
        if not f.is_file():
            raise ValueError("berkas gate tidak ada: %s" % f)
        try:
            return pathlib.Path(os.path.relpath(f, dasar)).as_posix()
        except ValueError:  # beda drive
            return f.as_posix()

    hasil = {"shotplan_check": [rel(f) for f in plan]}
    for isi in tambahan:
        nama, sama, f = isi.partition("=")
        if not sama:
            raise ValueError("--gate-input harus NAMA=FILE: %s" % isi)
        if nama == "shotplan_check":
            raise ValueError("shotplan_check sudah diisi dari --plan")
        hasil.setdefault(nama, []).append(rel(f))
    return hasil


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--naskah", required=True)
    ap.add_argument("--vo-manifest", action="append", required=True)
    ap.add_argument("--vo-dir", required=True)
    ap.add_argument("--plan", action="append", required=True)
    ap.add_argument("--segmen-dir", required=True)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--kind", choices=("ANIMATIC", "FINAL"),
                    default="ANIMATIC")
    ap.add_argument("--nama", help="nama file video keluaran")
    ap.add_argument("--blok", action="store_true",
                    help="FINAL satu blok lengkap: cakupan \"blok\"")
    ap.add_argument("--gate-input", action="append", default=[],
                    metavar="NAMA=FILE",
                    help="masukan pemeriksa untuk --kind FINAL, mis. "
                         "asset_manifest=aset.json, sync_check=sync.json")
    a = ap.parse_args(argv)
    try:
        man = susun(a.naskah, a.vo_manifest, a.vo_dir, a.plan,
                    a.segmen_dir, a.audio, a.out, a.kind, a.nama,
                    a.blok)
        man["gate_inputs"] = isi_gate_inputs(a.out, a.plan, a.gate_input)
        if a.kind == "FINAL":
            dibuat, catatan = bg.buat(man, a.out)
            dasar = pathlib.Path(a.out).resolve().parent
            for nama, berkas in dibuat.items():
                man["gate_inputs"].setdefault(nama, [
                    f.relative_to(dasar).as_posix() for f in berkas])
            for x in catatan:
                if x.split(":")[0] not in man["gate_inputs"]:
                    print("gate_inputs tidak dibuat -", x)
    except (Kurang, ValueError, OSError, KeyError) as e:
        print("FAIL susun_manifest: belum bisa disusun:\n  %s" % (
            e if not isinstance(e, KeyError) else "field %s hilang" % e),
            file=sys.stderr)
        return 1
    pathlib.Path(a.out).write_text(json.dumps(
        man, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("susun_manifest: %d segmen, %d baris, %.1f s, cakupan %s -> %s "
          "(belum dinilai; jalankan manifest_check.py)" % (
              len(man["segments"]),
              sum(len(b["lines"]) for x in man["acts"]
                  for b in x["blocks"]),
              man["output"]["durasi_s"], man["cakupan"], a.out))
    return 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
