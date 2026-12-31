#!/usr/bin/env python3
"""Kredit musik dan efek dari berkas yang benar-benar dipakai.

    python3 kredit_suara.py --campur <folder campur_suara> \\
        --aset-dir <musik-dan-efek> --out <folder kredit>

Membaca `laporan-campur.json` (aset_dipakai) dan `asset-catalog.json`,
lalu menulis:
- credits-manifest.json   ledger credits-manifest/1, satu entri per aset
- kredit-deskripsi.txt    siap tempel ke deskripsi YouTube
- kredit-kartu.txt        teks yang sama untuk kartu kredit penutup
- aset/                   salinan berkas yang dipakai, untuk dicek sha256

Sesudah itu `ledger_check.py` dijalankan atas hasilnya: berkas tanpa
kredit, kredit tanpa berkas, sha beda, lisensi NC/ND/SA, atau teks
atribusi yang tidak persis = FAIL. Kredit yang benar memenuhi lisensi;
ia TIDAK mencegah klaim Content ID otomatis, jadi jangan pernah ditulis
"bebas klaim". Exit 0 lulus, 1 FAIL.
"""
import argparse, hashlib, json, pathlib, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
JENIS = {"BGM": "musik", "SFX": "sfx", "AMBIENCE": "ambience"}
UBAHAN = ("Changes: the music was shortened, its volume was adjusted, "
          "and it was mixed with narration and sound effects.")
UBAHAN_SUARA = ("Changes: the sounds were shortened, their volume was "
                "adjusted, and they were mixed with narration and music.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--campur", required=True, action="append",
                    help="boleh diulang, satu per blok")
    ap.add_argument("--aset-dir", required=True)
    ap.add_argument("--katalog", default=str(HERE.parent / "assets"
                                             / "asset-catalog.json"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--tambah", action="append", default=[], metavar="ID",
                    help="aset yang masuk lewat jalur perakit (room tone, "
                         "bed, SFX jembatan), bukan lewat campur_suara")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    (out / "aset").mkdir(parents=True, exist_ok=True)
    kat = {e["id"]: e for e in json.loads(pathlib.Path(
        a.katalog).read_text("utf-8"))["assets"]}
    pakai = {}
    for c in a.campur:
        L = json.loads((pathlib.Path(c) / "laporan-campur.json")
                       .read_text("utf-8"))
        for i in L["aset_dipakai"]:
            pakai.setdefault(i, []).append(L.get("hasil") or c)
    for i in a.tambah:
        pakai.setdefault(i, []).append("perakit")
    tak = [i for i in pakai if i not in kat]
    if tak:
        print("FAIL aset dipakai tanpa entri katalog:", ", ".join(tak))
        return 1
    aset, musik, suara = [], [], []
    nama_ada = set()
    for i in sorted(pakai):
        e = kat[i]
        f = pathlib.Path(a.aset_dir) / e["local_file"]
        if not f.exists():
            f = pathlib.Path(a.aset_dir) / pathlib.Path(e["local_file"]).name
        if not f.exists():
            print(f"FAIL berkas {i} tidak ada di {a.aset_dir}")
            return 1
        shutil.copyfile(f, out / "aset" / f.name)
        nama_ada.add(f.name)
        sha = hashlib.sha256(f.read_bytes()).hexdigest()
        if sha != e["sha256"]:
            print(f"FAIL {i}: sha256 berkas beda dengan katalog")
            return 1
        jenis = JENIS[e["kind"]]
        aset.append({
            "id": i, "jenis": jenis, "nama": e["name"],
            "sumber": e["source"], "lisensi": e["license"],
            "lisensi_url": e["lisensi_url"], "atribusi": e["attribution"],
            "dipakai_di": "; ".join(sorted({pathlib.Path(p).name
                                            for p in pakai[i]})),
            "status": "jelas" if e["status"].startswith(
                "verified-provenance") else "belum-jelas",
            "catatan": f"file={f.name} sha256={sha}"})
        if e["attribution"]:
            (musik if jenis == "musik" else suara).append(e["attribution"])
    for f in (out / "aset").iterdir():      # sisa jalan sebelumnya
        if f.name not in nama_ada:
            f.unlink()
    (out / "credits-manifest.json").write_text(json.dumps(
        {"skema": "credits-manifest/1", "aset": aset}, indent=1,
        ensure_ascii=False) + "\n", "utf-8")
    bagian = []
    if musik:
        bagian.append("MUSIC\n\n" + "\n\n".join(musik) + "\n\n" + (
            UBAHAN if any(q["jenis"] != "musik" for q in aset)
            else UBAHAN.replace(" and sound effects", "")))
    if suara:
        bagian.append("SOUND EFFECTS\n\n" + "\n\n".join(suara) + "\n\n"
                      + UBAHAN_SUARA)
    tanpa = sorted({kat[i]["source"].split()[0] for i in pakai
                    if not kat[i]["attribution"]})
    if tanpa:
        bagian.append("Additional sound effects: " + ", ".join(tanpa) + ".")
    teks = "\n\n".join(bagian) + "\n"
    if "<" in teks or ">" in teks or len(teks) > 4500:
        print("FAIL teks kredit memuat < atau >, atau lebih dari 4500 "
              "huruf (batas deskripsi YouTube 5000)")
        return 1
    for n in ("kredit-deskripsi.txt", "kredit-kartu.txt"):
        (out / n).write_text(teks, "utf-8")
    r = subprocess.run(
        [sys.executable, "-X", "utf8", "-I", str(HERE.parents[1] / "review-qc" / "scripts"
                                   / "ledger_check.py"),
         "--manifest", str(out / "credits-manifest.json"),
         "--assets-dir", str(out / "aset"),
         "--description", str(out / "kredit-deskripsi.txt"),
         "--credit-card", str(out / "kredit-kartu.txt")],
        capture_output=True, text=True, encoding="utf-8")
    print(r.stdout + r.stderr, end="")
    return r.returncode


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
