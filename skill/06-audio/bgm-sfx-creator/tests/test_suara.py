#!/usr/bin/env python3
"""Tes campur_suara (07), suara_check, dan kredit_suara. Semua bahan
sintetis di folder sementara. Exit 0 lulus, 1 gagal, 3 ffmpeg absen."""
import hashlib, json, pathlib, shutil, subprocess, sys, tempfile

import numpy as np

SKILL = pathlib.Path(__file__).resolve().parents[3]
A06 = SKILL / "06-audio" / "bgm-sfx-creator"
CAMPUR = (SKILL / "07-assembly" / "assembly-and-delivery" / "creator"
          / "scripts" / "campur_suara.py")
CEK = A06 / "review-qc" / "scripts" / "suara_check.py"
KREDIT = A06 / "creator" / "scripts" / "kredit_suara.py"
sys.path.insert(0, str(CAMPUR.parent))
import campur_suara as cs  # noqa: E402

GAGAL, JUMLAH = [], [0]
BY = "https://creativecommons.org/licenses/by/4.0/"


def cek(nama, ok, detail=""):
    JUMLAH[0] += 1
    print("PASS" if ok else "FAIL", nama, "" if ok else str(detail)[-900:])
    if not ok:
        GAGAL.append(nama)


def jalan(skrip, *a):
    r = subprocess.run([sys.executable, "-X", "utf8", "-I", str(skrip), *map(str, a)],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, r.stdout + r.stderr


def nada(path, dur, f, amp, sapu=0.0):
    t = np.arange(int(dur * cs.SR)) / cs.SR
    x = amp * np.sin(2 * np.pi * (f + sapu * t) * t)
    cs.tulis(path, np.stack([x, x], 1))


def main():
    if not shutil.which("ffmpeg"):
        print("INCOMPLETE ffmpeg absen (NOT MEASURED)")
        return 3
    with tempfile.TemporaryDirectory() as tmp:
        td = pathlib.Path(tmp)
        (td / "vo").mkdir(); (td / "aset").mkdir()
        # meter bobot K sama dengan ffmpeg ebur128
        nada(td / "m.wav", 4, 997, 0.1)
        beda = abs(cs.lufs_terpadu(cs.daya_k(cs.muat(td / "m.wav")))
                   - cs.ukur(td / "m.wav")[0])
        cek("meter K cocok dengan ffmpeg (0,2 LU)", beda <= 0.2, beda)
        unit = []
        for k, i in enumerate(("B1-01", "B1-02")):
            nada(td / f"vo/{i}.wav", 3, 300 + 150 * k, 0.1, 90)
            unit.append({"id_baris": i, "berkas": f"{i}.wav", "kata_ts": [
                {"kata": "Water", "mulai_s": 0.0, "selesai_s": 1.4},
                {"kata": "was", "mulai_s": 1.4, "selesai_s": 2.0},
                {"kata": "water.", "mulai_s": 2.0, "selesai_s": 3.0}]})
        (td / "vm.json").write_text(json.dumps({"unit": unit}), encoding="utf-8", newline="\n")
        nada(td / "aset/lagu.wav", 14, 200, 0.3)
        x = cs.muat(td / "aset/lagu.wav")       # napas di 4 dan 8,5 detik
        w = np.arange(len(x)) / cs.SR
        cs.tulis(td / "aset/lagu.wav", x * (1 - 0.8 * np.exp(
            -((w - 4) / 0.4) ** 2) - 0.8 * np.exp(
            -((w - 8.5) / 0.4) ** 2))[:, None])
        nada(td / "aset/klik.wav", 0.4, 900, 0.3)

        def entri(i, kind, f, src, lic, url, at):
            return {"id": i, "name": i, "kind": kind, "source": src,
                    "license": lic, "lisensi_url": url, "attribution": at,
                    "local_file": f, "status": "verified-provenance",
                    "sha256": hashlib.sha256(
                        (td / "aset" / f).read_bytes()).hexdigest()}
        kat = {"assets": [
            entri("lagu", "BGM", "lagu.wav", "Incompetech", "CC BY 4.0",
                  BY, "\"lagu\" Kevin MacLeod (incompetech.com)"),
            entri("klik", "SFX", "klik.wav", "Mixkit SFX",
                  "Mixkit Sound Effects Free License",
                  "https://mixkit.co/license/", "")]}
        (td / "kat.json").write_text(json.dumps(kat), encoding="utf-8", newline="\n")
        subprocess.run(
            ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
             "color=c=gray:s=320x180:r=24:d=12", "-i", td / "vo/B1-01.wav",
             "-i", td / "vo/B1-02.wav", "-filter_complex",
             "[1:a]adelay=1500:all=1[a];[2:a]adelay=7000:all=1[b];"
             "[a][b]amix=inputs=2:normalize=0,apad[c]", "-map", "0:v",
             "-map", "[c]", "-t", "12", "-pix_fmt", "yuv420p",
             td / "klip.mp4"], check=True)
        peta = {"skema": "peta-suara/1", "status": "UJI",
                "ruang": "sintetis-uji",
                "adegan": [{"id": "E1", "baris": [1, 2]}],
                "musik": [{"id": "M1", "aset": "lagu", "adegan": ["E1"],
                           "mulai": "BLOK", "selesai": "B1-02@akhir-1.5",
                           "keluar_s": 2.0}],
                "sfx": [{"id": "S1", "aset": "klik",
                         "titik": "B1-02@water#2",
                         "pemicu": "gerbang tertutup"}],
                "hening": [{"id": "H1", "mulai": "B1-02@akhir-1.3",
                            "selesai": "B1-02@akhir"}]}

        def campur(p, out):
            (td / "peta.json").write_text(json.dumps(p), encoding="utf-8", newline="\n")
            return jalan(CAMPUR, "--peta", td / "peta.json",
                         "--vo-manifest", td / "vm.json", "--vo-dir",
                         td / "vo", "--cari-onset", "--aset-dir",
                         td / "aset", "--katalog", td / "kat.json",
                         "--video", td / "klip.mp4", "--nama", "h.mp4",
                         "--out", out)
        kode, out = campur(peta, td / "o")
        cek("campur jadi", kode == 0, out)
        on = json.loads((td / "o/onset.json").read_text(encoding="utf-8"))
        cek("onset dicari sendiri", abs(on["B1-01"] - 1.5) < 0.03
            and abs(on["B1-02"] - 7.0) < 0.03, on)
        kode, out = jalan(CEK, "--klip", td / "o/h.mp4", "--campur",
                          td / "o", "--peta", td / "peta.json",
                          "--baris", 2, "--laporan", td / "l.json")
        L = json.loads((td / "l.json").read_text(encoding="utf-8"))
        cek("campuran lulus angka", kode == 0, out)
        cek("musik naik saat narator berhenti",
            L["celah"][0]["musik_dari_narator_lu"]
            > -L["jarak_ringkas"]["median"] + 0.5, L["celah"])
        cek("batas frasa lagu terbaca",
            max(L2 := json.loads((td / "o/laporan-campur.json")
                                 .read_text(encoding="utf-8"))["cue"][0]
                ["ke_batas_frasa_s"]) <= 0.3, L2)
        kode, out = jalan(A06 / "creator/scripts/ukur_lagu.py",
                          td / "aset/lagu.wav")
        cek("ukur_lagu jalan", kode == 0 and "batas frasa: 0.0 4.0 8.5"
            in out, out)
        import importlib.util
        sp = importlib.util.spec_from_file_location("sc", CEK)
        sc = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(sc)
        c = json.loads((td / "o/laporan-campur.json").read_text(encoding="utf-8"))["cue"]
        c = next(q for q in c if q["jenis"] == "musik")
        for nama, cue, pesan in (
                ("tiga lagu", [c | {"aset": q, "mulai_s": 20 * i,
                                    "selesai_s": 20 * i + 9}
                               for i, q in enumerate("abc")], "3 lagu"),
                ("silang pendek", [c, c | {"id": "M2", "mulai_s": 8.2,
                                           "selesai_s": 12}], "silang 0.3"),
                ("keluar mendadak", [c | {"keluar_s": 0.3}], "keluar 0.3"),
                ("masuk mendadak", [c | {"mulai_s": 3, "masuk_s": 0.1}],
                 "masuk 0.1"),
                ("tengah frasa", [c | {"ke_batas_frasa_s": [0, 2.5]}],
                 "batas frasa"),
                ("volume memompa", [c | {"gain_db": [0] * 6 + [9] * 6}],
                 "bergerak 9.0")):
            g = sc.mengalir(cue, 1.0)[0]
            cek(f"{nama} ditolak", any(pesan in q for q in g), g)
        kode, out = jalan(CEK, "--klip", td / "klip.mp4")
        cek("klip tanpa musik ditolak (hening digital)",
            kode == 1 and "hening digital" in out, out)
        kode, out = jalan(CEK, "--klip", td / "o/h.mp4", "--campur",
                          td / "o", "--peta", td / "peta.json",
                          "--baris", 3)
        cek("baris tanpa adegan ditolak",
            kode == 1 and "baris tanpa adegan: [3]" in out, out)
        bed = cs.muat(td / "o/bed_stem.wav")
        cs.tulis(td / "o/bed_stem.wav", bed * 4)
        kode, out = jalan(CEK, "--klip", td / "o/h.mp4", "--campur",
                          td / "o", "--peta", td / "peta.json")
        cek("musik terlalu keras ditolak", kode == 1 and "hanya" in out, out)
        cs.tulis(td / "o/bed_stem.wav", bed * 1.8)     # sekitar 8 LU
        kode, out = jalan(CEK, "--klip", td / "o/h.mp4", "--campur",
                          td / "o", "--peta", td / "peta.json")
        cek("narator 6-10 LU ditolak", kode == 1 and "hanya" in out, out)
        cs.tulis(td / "o/bed_stem.wav", bed)
        for nama, ubah, pesan in (
                ("jangkar mati", ("mulai", "B7-01"), "B7-01"),
                ("kata dobel tanpa nomor", ("selesai", "B1-02@water"),
                 "2 kali"),
                ("gema buatan", ("ekor_s", 1), "dibuang"),
                ("berkas habis", ("dari_s", 12), "berkas habis")):
            p = json.loads(json.dumps(peta))
            p["musik"][0][ubah[0]] = ubah[1]
            kode, out = campur(p, td / "x")
            cek(f"{nama} ditolak", kode == 1 and pesan in out, out)
        p = json.loads(json.dumps(peta))
        p["musik"][0] |= {"selaras": {"detik_lagu": 8.5,
                                      "titik": "B1-02@akhir-1.5"},
                          "mulai": "B1-01"}
        kode, out = campur(p, td / "s")
        q = json.loads((td / "s/laporan-campur.json").read_text(encoding="utf-8"))["cue"]
        cek("selaras menaruh detik lagu di jangkar", kode == 0 and abs(
            next(z for z in q if z["id"] == "M1")["sampai_berkas_s"]
            - 8.5) < 0.05, out)
        # kredit
        kode, out = jalan(KREDIT, "--campur", td / "o", "--aset-dir",
                          td / "aset", "--katalog", td / "kat.json",
                          "--out", td / "k0")
        cek("kredit tanpa manifest rakit = TIDAK DIUKUR (exit 3)",
            kode == 3 and "TIDAK DIUKUR" in out, out)
        (td / "rakit.json").write_text('{"audio": {}}', encoding="utf-8")
        (td / "asing.wav").write_bytes(b"suara tak terdaftar")
        (td / "rakit-asing.json").write_text(
            '{"audio": {"room_tone": "asing.wav"}}', encoding="utf-8")
        kode, out = jalan(KREDIT, "--campur", td / "o", "--aset-dir",
                          td / "aset", "--katalog", td / "kat.json",
                          "--out", td / "k1", "--manifest-rakit",
                          td / "rakit-asing.json")
        cek("kredit: room tone tak terkatalog ditolak",
            kode == 1 and "asing.wav" in out, out)
        kode, out = jalan(KREDIT, "--campur", td / "o", "--aset-dir",
                          td / "aset", "--katalog", td / "kat.json",
                          "--out", td / "k", "--manifest-rakit",
                          td / "rakit.json")
        teks = (td / "k/kredit-deskripsi.txt").read_text(encoding="utf-8")
        cek("kredit lulus ledger dan menyebut perubahan",
            kode == 0 and "Changes: the music was shortened" in teks, out)
        for nama, medan, nilai, pesan in (
                ("lisensi NC", "license", "CC BY-NC 4.0", "FAIL"),
                ("sha beda", "sha256", "0" * 64, "sha256"),
                ("atribusi kosong", "attribution", "", "FAIL")):
            k = json.loads(json.dumps(kat))
            k["assets"][0][medan] = nilai
            (td / "kat2.json").write_text(json.dumps(k), encoding="utf-8", newline="\n")
            kode, out = jalan(KREDIT, "--campur", td / "o", "--aset-dir",
                              td / "aset", "--katalog", td / "kat2.json",
                              "--out", td / "k2", "--manifest-rakit",
                              td / "rakit.json")
            cek(f"kredit: {nama} ditolak", kode == 1 and pesan in out, out)
    print(f"{'FAIL' if GAGAL else 'PASS'} test_suara ({JUMLAH[0]} cek)",
          ", ".join(GAGAL))
    return 1 if GAGAL else 0


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
