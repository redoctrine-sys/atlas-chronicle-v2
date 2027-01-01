#!/usr/bin/env python3
"""Tulis gate_inputs `manifest_check --final` dari hasil pipeline.

Sumber: manifest assembly susunan susun_manifest.py (baris VO terukur,
segmen ffprobe), deklarasi render 05 tiap segmen, dan frame mp4-nya.
Berkas yang satu field wajibnya tidak tercatat di sumber itu TIDAK
ditulis; alasannya dicetak dan gate tetap "belum lengkap".

  states.json    (state_check)    jenis dari deklarasi, blok dari manifest.
                 Kartu kutipan butuh plan `kutipan.verified` (dan
                 act_boundary/heaviest) yang direkam render; tanpa
                 itu tidak ditulis.
  effects.json   (effect_check)   efek_tergambar deklarasi (wash, jejak,
                 sorot, padam) beserta kata pemicunya.
  sync.json      (sync_check)     onset visual = frame pertama tergambar;
                 onset kata HANYA dari kata_ts ts_sumber "asr" (kata_ts
                 "estimated" dari jeda rekaman bukan ukuran kata).
  rects-NNN.json (layout_check)   metadata_piksel tiap frame yang berubah;
                 level dari frame_km terukur (350 km war, 20 km micro).
                 Satu segmen saja tanpa kotak terukur: tidak ditulis.
  frame-manifest.json + frame/ + sheet.png (manifest_audit)
                 frame diambil dari mp4 di tengah tiap baris VO. claim,
                 fact_refs, important_names tidak diisi (pemeriksa WARN);
                 cek mata sheet tetap wajib.

Tidak pernah ditulis: shots.json (garrison, vassal, vo_named,
exits_castle dst. tidak bisa diukur dari gambar).
Yang tidak ditulis bisa diberikan lewat susun_manifest --gate-input.

  python3 buat_gate_inputs.py --manifest asm.json

susun_manifest.py --kind FINAL memanggilnya sendiri; keluaran di
<manifest>.gate/.
"""
import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys

# zoom terkunci war 350 km, micro 20 km, toleransi 5% (preflight 08)
BATAS_KM = (("micro", 20 * 1.05), ("war", 350 * 1.05))
KOLOM, LEBAR_PANEL, TINGGI_PANEL, TINGGI_LABEL = 4, 480, 270, 30
TIDAK_ADA = {
    "constraint_check": "shots.json: flag pihak/shot (garrison, vassal, "
                        "vo_named, labelled, exits_castle, script_exit, "
                        "kontak, siege, encircled, contact_shot, route, "
                        "schematic) tidak tercatat di render. Nyatakan di "
                        "shot plan 04, jalankan adapter_04_05.py, beri "
                        "--gate-input constraint_check=shots.json"}


class TakTerukur(Exception):
    pass


def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()


def tulis(p, isi):
    p.write_text(json.dumps(isi, indent=1, ensure_ascii=False) + "\n",
                 encoding="utf-8")
    return p


def jenis_state(dek):
    if dek.get("urutan_prolog") or dek.get("urutan_blok"):
        return "rel"
    if dek.get("mode_data"):
        return "quote" if dek["mode_data"] == "quote" else "data-sheet"
    if dek.get("mode_still"):
        return "still"
    return "map" if "wash" in dek else None


def blok_pada(man, t):
    """Id blok terakhir yang sudah mulai pada detik t."""
    hasil = None
    for act in man["acts"]:
        for b in act["blocks"]:
            if b["onset_s"] <= t + 1e-3:
                hasil = b["id"]
    return hasil


def buat_states(man, segmen, folder):
    states = []
    for s, dek in segmen:
        kind, blok = jenis_state(dek), blok_pada(man, s["onset_s"])
        if kind is None or blok is None:
            raise TakTerukur("%s: jenis atau blok segmen tidak tercatat"
                             % s["id"])
        state = {"id": s["id"], "kind": kind, "block": str(blok)}
        if kind == "quote":
            tahan = [j["selesai_detik"] - j["mulai_detik"]
                     for j in dek.get("fase_jeda") or []
                     if j.get("jenis") == "quote"]
            if "quote_verified" not in dek or not tahan:
                raise TakTerukur(
                    "%s: kartu kutipan tanpa catatan verifikasi. Cek "
                    "sumbernya, isi kutipan.verified (serta act_boundary/"
                    "heaviest) di shot plan lalu render ulang, atau beri "
                    "--gate-input state_check=states.json" % s["id"])
            state["quote_hold_s"] = round(tahan[0], 3)
            state.update({k: dek[k] for k in (
                "quote_verified", "act_boundary", "heaviest", "kutipan")
                if k in dek})
        states.append(state)
    return [tulis(folder / "states.json", {"states": states})]


def kotak(rid, jenis, r, **lain):
    return dict(id=rid, kind=jenis, x=r[0], y=r[1], w=r[2] - r[0],
                h=r[3] - r[1], **lain)


def rect_frame(sid, t, info):
    """-> (level, rects) satu frame terukur."""
    md, km = info.get("metadata_piksel"), info.get("frame_km")
    if not md or "label_rects" not in md or not km:
        raise TakTerukur("%s t=%s: label_rects/frame_km tidak lengkap"
                         % (sid, t))
    level = next((n for n, batas in BATAS_KM if km <= batas), "world")
    awal = "%s@%s" % (sid, t)
    rects = [kotak("%s:label%d:%s" % (awal, i, r["nama"]), "label", r["rect"])
             for i, r in enumerate(md["label_rects"])]
    rects += [kotak("%s:banner%d" % (awal, i), "banner", r)
              for i, r in enumerate(md.get("banner_rects") or [])]
    for nama, jenis in (("tahun_pojok", "date-card"),
                        ("subtitle", "subtitle"), ("atribusi", "other")):
        r = (md.get("furniture") or {}).get(nama)
        if r:
            rects.append(kotak("%s:%s" % (awal, nama), jenis, r))
    r = (md.get("elemen") or {}).get("kompas")
    if r:
        rects.append(kotak(awal + ":kompas", "compass", r,
                           alpha=info.get("alpha_world_furniture")))
    return level, rects


def buat_rects(man, segmen, folder):
    frames, lihat = [], set()
    for s, dek in segmen:
        if not dek.get("info_perubahan"):
            raise TakTerukur("%s: deklarasi tanpa metadata_piksel (hanya "
                             "render sekuens yang mencatat kotak)" % s["id"])
        for t, info in dek["info_perubahan"]:
            level, rects = rect_frame(s["id"], t, info)
            kunci = json.dumps([level, [dict(r, id=r["id"].split(":", 1)[1])
                                        for r in rects]], sort_keys=True)
            if rects and kunci not in lihat:
                lihat.add(kunci)
                frames.append({"frame": [s["width"], s["height"]],
                               "level": level, "rects": rects})
    if not frames:
        raise TakTerukur("tidak ada satu pun kotak tergambar")
    return [tulis(folder / ("rects-%03d.json" % i), f)
            for i, f in enumerate(frames, 1)]


def ambil_frame(mp4, n, out):
    r = subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(mp4), "-vf",
         "select=eq(n\\,%d)" % n, "-frames:v", "1", str(out)],
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0 or not out.is_file():
        raise TakTerukur("frame %d %s gagal diambil: %s"
                         % (n, mp4.name, r.stderr.strip()[-200:]))


def label_pada(dek, t):
    md = {}
    for mulai, info in dek.get("info_perubahan") or []:
        if mulai <= t + 1e-3:
            md = info.get("metadata_piksel") or {}
    return [{"text": r["nama"], "kind":
             "city" if r.get("jenis") == "kota" else "other"}
            for r in md.get("label_rects") or []]


def buat_frames(man, segmen, folder, base):
    from PIL import Image, ImageDraw
    (folder / "frame").mkdir(exist_ok=True)
    per_file = {s["file"]: (s, dek) for s, dek in segmen}
    units, panel = [], []
    for line in (x for a in man["acts"] for b in a["blocks"]
                 for x in b["lines"]):
        akhir = line["onset_s"] + line["duration_s"]
        images, labels = [], []
        for i, img in enumerate(line["images"]):
            s, dek = per_file.get(img["file"], (None, None))
            if s is None:
                raise TakTerukur("%s: %s bukan segmen manifest"
                                 % (line["id"], img["file"]))
            a = max(line["onset_s"], s["onset_s"])
            z = min(akhir, s["onset_s"] + s["durasi_s"])
            if z <= a:
                raise TakTerukur("%s: tidak tampil di segmen %s"
                                 % (line["id"], s["id"]))
            t = (a + z) / 2 - s["onset_s"]
            n = min(s["frames"] - 1, int(t * s["fps"]))
            out = folder / "frame" / ("%s-%d.png" % (line["id"], i))
            ambil_frame(base / s["file"], n, out)
            kind = jenis_state(dek)
            images.append({
                "file": "frame/" + out.name, "sha256": sha(out),
                "kind": kind if kind in ("map", "still", "data-sheet", "rel")
                else "other", "display": "fullscreen", "owner": img["owner"],
                "fallback_tier": img["fallback_tier"],
                "potong_kata": img.get("potong_kata")})
            labels += [x for x in label_pada(dek, t) if x not in labels]
            panel.append((line["id"], out, "%s %s n%d" % (
                s["sha256"], s["deklarasi_sha256"], n)))
        units.append({"id": line["id"], "teks_kanon": line["text"],
                      "labels": labels, "images": images,
                      "fingerprint": hashlib.sha256("|".join(
                          p[2] for p in panel if p[0] == line["id"]
                      ).encode()).hexdigest()})
    if not panel:
        raise TakTerukur("manifest tanpa baris")
    tinggi = TINGGI_PANEL + TINGGI_LABEL
    lembar = Image.new("RGB", (KOLOM * LEBAR_PANEL, tinggi * (
        (len(panel) + KOLOM - 1) // KOLOM)), "white")
    d = ImageDraw.Draw(lembar)
    for i, (uid, out, _) in enumerate(panel):
        x, y = i % KOLOM * LEBAR_PANEL, i // KOLOM * tinggi
        lembar.paste(Image.open(out).convert("RGB").resize(
            (LEBAR_PANEL, TINGGI_PANEL), Image.LANCZOS), (x, y))
        d.text((x + 8, y + TINGGI_PANEL + 8), uid, fill="black")
    lembar.save(folder / "sheet.png")
    return [tulis(folder / "frame-manifest.json", {
        "schema": "frame-manifest/1", "episode": man["episode"],
        "script_sha256": man["script_sha256"], "units": units,
        "sheets": [{
            "file": "sheet.png", "sha256": sha(folder / "sheet.png"),
            "complete": True, "columns": KOLOM,
            "panel_width_px": LEBAR_PANEL, "panels": len(panel),
            "filled": len(panel), "panels_detail": [
                {"unit_id": uid, "label": uid} for uid, _, _ in panel]}]})]


def efek_render(segmen):
    """[(segmen, efek)] dari deklarasi sekuens; semua wajib berkata."""
    out = []
    for s, dek in segmen:
        if "info_perubahan" not in dek:
            continue
        if "efek_tergambar" not in dek:
            raise TakTerukur("%s: deklarasi tanpa efek_tergambar (render "
                             "lama), render ulang" % s["id"])
        for e in dek["efek_tergambar"]:
            if not str(e.get("trigger_word") or "").strip():
                raise TakTerukur("%s: %s tergambar tanpa kata pemicu di "
                                 "plan" % (s["id"], e["id"]))
            out.append((s, e))
    if not out:
        raise TakTerukur("tidak ada efek berpemicu tergambar")
    return out


def buat_effects(segmen, folder):
    return [tulis(folder / "effects.json", {"effects": [{
        "id": "%s-%s" % (s["id"], e["id"]), "kind": e["kind"],
        "trigger_word": e["trigger_word"], "duration_s": e["duration_s"],
        "data": e["data"], "beat": s["id"]}
        for s, e in efek_render(segmen)]})]


def onset_kata(line, kata):
    """Detik (relatif berkas) kata pemicu dari kata_ts ASR, atau None."""
    bersih = lambda w: str(w).strip(".,;:!?\"'\u201c\u201d\u2018\u2019").lower()
    ts = line.get("kata_ts") or []
    cari = [bersih(w) for w in str(kata).split()]
    for i in range(len(ts) - len(cari) + 1):
        potong = ts[i:i + len(cari)]
        if [bersih(k.get("kata")) for k in potong] == cari:
            return potong[0]["mulai_s"] \
                if potong[0].get("ts_sumber") == "asr" else None
    return None


def buat_sync(man, segmen, folder):
    lines = [x for a in man["acts"] for b in a["blocks"] for x in b["lines"]]
    bindings, kurang = [], []
    for s, e in efek_render(segmen):
        pola = r"(?<!\w)%s(?!\w)" % re.escape(e["trigger_word"].strip())
        line = next((x for x in lines
                     if any(i["file"] == s["file"] for i in x["images"])
                     and re.search(pola, x["text"], re.I)), None)
        kata = line and onset_kata(line, e["trigger_word"])
        if kata is None:
            kurang.append("%s %r" % (line["id"] if line else s["id"],
                                     e["trigger_word"]))
            continue
        bindings.append({
            "id": "%s-%s" % (s["id"], e["id"]), "line_id": line["id"],
            "trigger_word": e["trigger_word"],
            "visual_onset_s": round(s["onset_s"] + e["mulai_detik"], 3),
            "visual_onset_source": "rendered",
            "word_onset_s": round(line["onset_s"] + kata, 3),
            "estimated": False})
    if kurang:
        raise TakTerukur(
            "tanpa waktu kata terukur: %s. Butuh kata_ts ts_sumber \"asr\" "
            "di vo-manifest 02, atau --gate-input sync_check=sync.json"
            % ", ".join(kurang))
    return [tulis(folder / "sync.json", {
        "vo_lines": [{"id": x["id"], "text": x["text"],
                      "onset_s": x["onset_s"],
                      "end_s": round(x["onset_s"] + x["duration_s"], 6)}
                     for x in lines],
        "bindings": bindings,
        "subtitle_cues": [{
            "id": "cue-%s-%d" % (x["id"], i), "line_id": x["id"],
            "start_s": k["mulai_detik"], "end_s": k["selesai_detik"],
            "text": k["teks"]}
            for x in lines
            for i, k in enumerate(x.get("subtitle_kartu") or [], 1)]})]


def buat(man, out):
    """-> ({gate: [berkas]}, [alasan yang tidak ditulis])."""
    out = pathlib.Path(out).resolve()
    base, folder = out.parent, out.with_suffix(".gate")
    folder.mkdir(parents=True, exist_ok=True)
    hasil, catatan = {}, ["%s: %s" % x for x in TIDAK_ADA.items()]
    try:
        segmen = []
        for s in man["segments"]:
            d = base / s["deklarasi"]
            if sha(d) != s["deklarasi_sha256"] \
                    or sha(base / s["file"]) != s["sha256"]:
                raise TakTerukur("%s: segmen/deklarasi berubah sejak "
                                 "manifest disusun" % s["id"])
            segmen.append((s, json.loads(d.read_text(encoding="utf-8"))))
    except (TakTerukur, OSError, ValueError, KeyError) as e:
        return {}, catatan + ["semua: deklarasi tidak terbaca: %s" % e]
    for nama, fungsi in (
            ("state_check", lambda: buat_states(man, segmen, folder)),
            ("layout_check", lambda: buat_rects(man, segmen, folder)),
            ("effect_check", lambda: buat_effects(segmen, folder)),
            ("sync_check", lambda: buat_sync(man, segmen, folder)),
            ("manifest_audit",
             lambda: buat_frames(man, segmen, folder, base))):
        try:
            hasil[nama] = fungsi()
        except (TakTerukur, OSError, ValueError, KeyError, ImportError) as e:
            catatan.append("%s: %s" % (nama, "field %s hilang" % e
                                       if isinstance(e, KeyError) else e))
    return hasil, catatan


def main(argv=None):
    ap = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", required=True)
    a = ap.parse_args(argv)
    try:
        man = json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        print("FAIL buat_gate_inputs:", e, file=sys.stderr)
        return 2
    hasil, catatan = buat(man, a.manifest)
    for nama, berkas in hasil.items():
        print("ditulis %s: %d berkas, mis. %s" % (nama, len(berkas),
                                                 berkas[0]))
    for x in catatan:
        print("TIDAK DITULIS", x)
    return 3 if catatan else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
