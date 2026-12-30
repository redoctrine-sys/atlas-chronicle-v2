#!/usr/bin/env python3
"""[BUKAN PRODUSEN SEGMEN/CONFIG EP2+ — paket 1 Lane C 2026-12-28]
Config satu-kali Baghdad v2.9 dari path workspace lokal; jalur
ep2+ tidak memakai config (manifest input render tunggal,
assemble_ep2.py). Ditandai, tidak dihapus; port vs pensiun =
keputusan Skipper tertunda.

Buat config Rel Fullscreen Baghdad v2.9 (23 blok, B7/B9 kosong).

Sumber: naskah kandidat v2.9 (kata VO tidak diubah), VO JN terukur
ffprobe dari vo-v29/*.wav, still-rel per blok, frame pertama tiap blok
dari manifest-frame render-malam (frame pendaratan "masuk peta" =
frame pertama blok tujuan di rakitan draf, supaya sambungan mulus;
jenis frame dicatat apa adanya di peta_jenis, peta_level hanya bila
frame pertama memang peta).

Jalankan: python3 buat_config_baghdad_v29.py
Keluaran: config-baghdad-v29-rel.json di folder ini.
"""
import json
import pathlib
import subprocess

SINI = pathlib.Path(__file__).resolve().parent
WS = pathlib.Path.home() / "workspace"
NASKAH = WS / "your_files/naskah-kandidat-v2.9-baghdad-20261225.md"
VO = WS / "produksi-1258/render-malam/vo-v29"
FRAME_MANIFEST = WS / "produksi-1258/render-malam/frame-panel/manifest-frame.json"

ARC = [
    {"nama": "mongol-house", "label": "MONGOL HOUSE", "warna": [110, 116, 62]},
    {"nama": "islamic-world", "label": "ISLAMIC WORLD", "warna": [150, 44, 36]},
    {"nama": "latin-west", "label": "LATIN WEST & MAGHREB", "warna": [74, 102, 140]},
    {"nama": "east-south-asia", "label": "EAST & SOUTH ASIA", "warna": [160, 110, 40]},
    {"nama": "rus-baltic", "label": "RUS & THE BALTIC", "warna": [90, 130, 150]},
    {"nama": "byzantium", "label": "BYZANTIUM & CAUCASUS", "warna": [130, 70, 120]},
    {"nama": "the-world", "label": "THE WORLD", "warna": [100, 100, 100]},
]

# kode blok v2.9: (label, arc, tahun, deskripsi verbatim dari baris VO v2.9)
BLOK = {
    1: ("The Feast of 1251", "mongol-house", "1251–1257", "Nothing had broken yet."),
    2: ("Dali", "mongol-house", "1253–1256", "Dali was a mountain kingdom"),
    3: ("The Mountain Castles", "islamic-world", "1256–1257", "Al-Tusi lived."),
    4: ("Baghdad Besieged", "islamic-world", "1257–1258",
        "And the next morning, the sun came up."),
    5: ("Baghdad, After", "islamic-world", "1258–1260",
        "Baghdad's markets reopened in 1258"),
    6: ("Europe, 1258", "latin-west", "1258", "They were swollen with hunger"),
    8: ("Dai Viet and Goryeo", "east-south-asia", "1257–1259",
        "a road through the kingdom"),
    10: ("Delhi", "east-south-asia", "1254–1258", "He had come there as a slave"),
    11: ("Novgorod", "rus-baltic", "1257–1259",
         "The Mongol tax list had reached Novgorod"),
    12: ("Crowns from Rome", "rus-baltic", "1253–1260",
         "Both of them needed help."),
    13: ("Diaoyu", "mongol-house", "1259",
         "largest empire on earth"),
    14: ("Two Khans", "mongol-house", "1259–1260",
         "The Mongol empire now had two Great Khans."),
    15: ("Aleppo and Damascus", "islamic-world", "1258–1260",
         "the man who could not choose"),
    16: ("Ain Jalut", "islamic-world", "1260",
         "submit to Hulagu, or share Baghdad's fate."),
    17: ("Constantinople", "byzantium", "1258–1261",
         "Michael had John the Fourth blinded"),
    18: ("A Caliph in Cairo", "islamic-world", "1260–1262",
         "He needed somebody holy"),
    19: ("Almaliq Grain", "mongol-house", "1260–1264",
         "Kublai stopped the food carts"),
    20: ("Berke against Hulagu", "mongol-house", "1260–1263",
         "Berke the Muslim went to war"),
    21: ("Georgia and Rum", "byzantium", "1247–1265",
         "had counted Georgia too"),
    22: ("Montaperti", "latin-west", "1260–1264",
         "decided by one man's hand"),
    23: ("Samogitia and Iceland", "rus-baltic", "1253–1264",
         "Iceland had never had a king."),
    24: ("The Tent Door", "mongol-house", "1264",
         "never sat down together again"),
    25: ("Epilogue", "the-world", "1251–1264",
         "Look at the map one last time."),
}

URUTAN = list(BLOK)  # urutan naskah v2.9: 1..6,8,10..25 (23 blok)

# Jenis transisi per JN asal (vonis 17:40 + daftar pukulan story-and-shots:
# JN3, JN4, JN13, JN17, JN18; batas babak JN3/JN13/JN18 + prolog->blok1).
BATAS_BABAK = {
    "prolog->blok1": "ACT I · 1251–1257 · CRACKS IN THE FAMILY",
    "blok3->blok4": "ACT II · 1258–1259 · FIRE AFTER FIRE",
    "blok13->blok14": "ACT III · 1260–1261 · WHO RISES",
    "blok18->blok19": "ACT IV · 1262–1264 · THE EMPIRE COMES APART",
}
PUKULAN = {"blok4->blok5", "blok17->blok18", "blok24->blok25"}
QUOTE_JUWAYNI = {
    "teks": "\"They came, they sapped, they burnt, they slew, they "
            "plundered and they departed.\"",
    "atribusi": "— Juwayni, on the earlier invasion, 1219–22 · not Baghdad",
    "terverifikasi": True,
}


def durasi_wav(path):
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)], text=True, encoding="utf-8")
    return round(float(out.strip()), 3)


def frame_pertama():
    """Frame pertama tiap blok dari manifest-frame render-malam."""
    data = json.loads(FRAME_MANIFEST.read_text(encoding="utf-8"))["frame"]
    pertama = {}
    for f in data:
        if f.get("file") and f["blok"] not in pertama:
            pertama[f["blok"]] = f
    return pertama


def path_frame(f):
    rel = f["file"]
    if rel.startswith("frame-panel/"):
        return f"~/workspace/produksi-1258/render-malam/{rel}"
    return f"~/workspace/produksi-1258/assets-ep2-20261223/{rel}"


def level_dari_jenis(jenis):
    for level in ("WORLD", "REGION", "TACTICAL", "WAR", "MICRO"):
        if jenis.startswith(f"PETA {level}"):
            return level.lower()
    return None


def main():
    isi = NASKAH.read_text(encoding="utf-8")
    norm = " ".join(isi.replace("’", "'").split())
    pertama = frame_pertama()
    blok = []
    for i, n in enumerate(URUTAN):
        label, arc, tahun, deskripsi = BLOK[n]
        assert " ".join(deskripsi.split()) in norm, \
            f"deskripsi blok{n} tidak verbatim di naskah v2.9: {deskripsi!r}"
        f = pertama[n]
        entri = {
            "kode": f"blok{n}",
            "label": label,
            "arc": arc,
            "tahun": tahun,
            "deskripsi": deskripsi,
            "posisi": "atas" if i % 2 == 0 else "bawah",
            "still": ("~/workspace/produksi-1258/assets-ep2-20261223/"
                      f"still-rel/blok{n:02d}.png"),
            "peta": path_frame(f),
            "peta_jenis": f["jenis"],
            "peta_kode": f["kode"],
        }
        level = level_dari_jenis(f["jenis"])
        if level:
            entri["peta_level"] = level
        blok.append(entri)

    transisi = {}
    # prolog -> blok1: P12 jembatan masuk, batas Babak I, tanpa quote.
    transisi["prolog->blok1"] = {
        "jenis": "batas_babak",
        "judul_babak": BATAS_BABAK["prolog->blok1"],
        "jn": "P12",
        "audio_jn": "~/workspace/produksi-1258/render-malam/vo-v29/P12.wav",
        "durasi_jn_dtk": durasi_wav(VO / "P12.wav"),
    }
    for asal, tujuan in zip(URUTAN, URUTAN[1:]):
        kunci = f"blok{asal}->blok{tujuan}"
        entri = {}
        if kunci in BATAS_BABAK:
            entri["jenis"] = "batas_babak"
            entri["judul_babak"] = BATAS_BABAK[kunci]
            if kunci == "blok3->blok4":
                entri["quote"] = QUOTE_JUWAYNI
                entri["judul_masuk_dtk"] = 1.5
        elif kunci in PUKULAN:
            entri["jenis"] = "pukulan"
        else:
            entri["jenis"] = "biasa"
        if asal == 24:
            # Tidak ada JN24 di v2.9; [HENING] sesudah B24-14 di naskah.
            entri["jn"] = None
            entri["durasi_jn_dtk"] = 0.0
            entri["catatan"] = ("tanpa JN: hening sesudah B24-14, "
                                "BGM lane audio mengisi")
        else:
            jn = f"JN{asal}"
            assert f"**{jn}**" in isi, f"{jn} tidak ada di naskah v2.9"
            entri["jn"] = jn
            entri["audio_jn"] = (f"~/workspace/produksi-1258/render-malam/"
                                 f"vo-v29/{jn}.wav")
            entri["durasi_jn_dtk"] = durasi_wav(VO / f"{jn}.wav")
        transisi[kunci] = entri

    cfg = {
        "_status": ("Config Rel Fullscreen Baghdad v2.9 2026-12-25 Lane A: "
                    "23 blok (B7/B9 kosong), 23 transisi termasuk "
                    "prolog->blok1; kata VO v2.9 tidak diubah"),
        "judul_episode": "The World When Baghdad Fell (1251–1264)",
        "kicker_background": "A WORLD IN ONE SLICE OF TIME",
        "background": ("engines/rel-fullscreen-engine/contoh/"
                       "background-baghdad-judul-episode.png"),
        "background_judul": "The World When Baghdad Fell (1251–1264)",
        "background_prompt": ("Recreate reference background, title text "
                              "only change: large title 'The World When "
                              "Baghdad Fell', italic subtitle '(1251–1264)', "
                              "ornament compass line, small caps 'A WORLD "
                              "IN ONE SLICE OF TIME'; one parchment sheet, "
                              "faint world map + compass, no rails/stills/"
                              "years, 16:9."),
        "arc": ARC,
        "prolog": {
            "label": "Prologue",
            "still": ("~/workspace/produksi-1258/assets-ep2-20261223/"
                      "prolog-frame-by-frame/frame-sheet-v5/P13.png"),
        },
        "blok": blok,
        "script": {
            "path": "~/workspace/your_files/naskah-kandidat-v2.9-baghdad-20261225.md",
            "penanda": ["P12"] + [f"JN{n}" for n in URUTAN[:-1] if n != 24]
                       + ["QUOTE LAYAR"],
        },
        "model_rel": {
            "jarak_rel": 34, "tebal_rel": 5, "font_arc": 24,
            "radius_node": 7, "radius_node_tujuan": 10, "tebal_leader": 3,
            "kartu_w": 300, "kartu_h": 170, "skala_min": 0.62,
            "skala_maks": 1.38, "gap_min": 55, "gap_maks": 300,
            "font_caption": 26, "font_deskripsi": 22,
        },
        "transisi": transisi,
    }
    out = SINI / "config-baghdad-v29-rel.json"
    out.write_text(json.dumps(cfg, indent=1, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    print(f"{out}: {len(blok)} blok, {len(transisi)} transisi")
    for k, t in transisi.items():
        print(k, t["jenis"], t.get("jn"), t["durasi_jn_dtk"])


if __name__ == "__main__":
    # Windows: keluaran yang dialihkan jangan cp1252
    import sys as _sys
    for _s in (_sys.stdout, _sys.stderr):
        _s.reconfigure(encoding="utf-8", errors="replace")
    main()
