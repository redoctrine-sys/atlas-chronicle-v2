"""Uji terkecil data-sheet 2026-12-26 (Opus+Gemini, Skipper order):
3 beat A3 korban Baghdad (kosong -> terisi -> redup/terisi, sorot
satu, sumber menempel angka), pohon dasar dengan Tolui, dan
Aleppo-Damascus dua kolom (mesin Klaim & banding D-09).
Menulis PNG bukti ke result/ + contact sheet; salinan your_files
dibuat pemanggil. Angka korban ber-hedge: 200,000 laporan Hulagu,
800,000 kronik al-Hawadith al-jami'a — bukan hitungan pasti."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import lembar_klaim as lk
import pohon_keluarga as pk

A3_KORBAN = {
    "chip": "BAGHDAD · 1258", "mode": "klaim",
    "judul": ["How many died", "in Baghdad?"],
    "klaim": [
        {"tempat": "200,000",
         "kalimat": "Hulagu himself reported 200,000 dead.",
         "sorot": "200,000", "sumber": "Hulagu, his own report",
         "baris": [["claim", "200,000", "Hulagu's report"]]},
        {"tempat": "800,000",
         "kalimat": "A Baghdad chronicle said more than 800,000.",
         "sorot": "800,000", "sumber": "al-Hawadith al-jami'a",
         "baris": [["claim", "800,000+", "Baghdad chronicle"]]},
    ]}
ALEPO_DAMASKUS = {
    "chip": "SYRIA · 1260", "mode": "banding",
    "judul": ["Two cities,", "two answers"],
    "klaim": [
        {"tempat": "Aleppo",
         "kalimat": "Refused, then stormed in a week.",
         "sorot": "stormed", "sumber": "Rashid al-Din, Jami' al-Tawarikh",
         "baris": [["fell", "Jan 1260", "date disputed in sources"],
                   ["citadel", "held longer"]]},
        {"tempat": "Damascus",
         "kalimat": "Opened its gates, without a siege.",
         "sorot": "without a siege",
         "sumber": "Rashid al-Din, Jami' al-Tawarikh",
         "baris": [["entered", "1 Mar 1260", "Kitbuqa, amnesty granted"]]},
    ]}


def render_semua(akar_result):
    keluar = {}
    pohon_dasar, galat = pk.render_pohon("dasar-1257")
    pohon_retak, galat2 = pk.render_pohon("retak-1264")
    if galat or galat2:
        raise ValueError("pohon galat: %s %s" % (galat, galat2))
    berkas = {
        "pohon_dasar": ("family-tree/20261226-umum-data-sheets-"
                        "family-tree-pohon-mongol-dasar.png", pohon_dasar),
        "pohon_retak": ("family-tree/20261226-umum-data-sheets-"
                        "family-tree-pohon-mongol-retak.png", pohon_retak),
        "alepo": ("claim-sheet/20261226-baghdad-data-sheets-"
                  "claim-sheet-aleppo-damascus.png",
                  lk.gambar(ALEPO_DAMASKUS, ["redup", "terisi"])),
        "a3": ("a3/20261226-baghdad-data-sheets-a3-korban-baghdad-uji.png",
               lk.gambar(A3_KORBAN, ["redup", "terisi"])),
    }
    for nama, (rel, img) in berkas.items():
        path = os.path.join(akar_result, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        img.save(path)
        keluar[nama] = path
    # contact sheet: 3 beat A3 + pohon Tolui + Aleppo-Damascus
    beat = [lk.gambar(A3_KORBAN, k) for k in
            (["kosong", "kosong"], ["terisi", "kosong"],
             ["redup", "terisi"])]
    sel = [(beat[0], "A3 beat 1 · kosong/kosong"),
           (beat[1], "A3 beat 2 · sorot 200,000"),
           (beat[2], "A3 beat 3 · redup / sorot 800,000"),
           (pohon_dasar, "Pohon dasar 1257 · Tolui menyambung"),
           (berkas["alepo"][1], "Aleppo-Damascus · dua kolom D-09")]
    W, H, cw, ch, lab = 1920, 1320, 616, 347, 44
    sheet = Image.new("RGB", (W, H), (239, 227, 194))
    d = ImageDraw.Draw(sheet)
    d.text((40, 26), "Uji terkecil data-sheet · 2026-12-26 · "
           "Cormorant SC + Italianno · [TEST pending Skipper]",
           font=lk.font(40, sc=True), fill=(52, 38, 24))
    posisi = [(24, 96), (652, 96), (1280, 96), (24, 540), (652, 540)]
    # sel ke-5 lebar dua kolom bawah
    for i, ((img, label), (x, y)) in enumerate(zip(sel, posisi)):
        w = cw * 2 + 12 if i == 4 else cw
        h = ch * 2 + lab if i == 3 else ch
        if i == 4:
            h = ch * 2 + lab
            thumb = img.resize((w, int(w * 1080 / 1920)), Image.LANCZOS)
            thumb = thumb.crop((0, 0, w, h - lab))
        elif i == 3:
            thumb = img.resize((cw, int(cw * 1080 / 1920)), Image.LANCZOS)
        else:
            thumb = img.resize((cw, ch), Image.LANCZOS)
        sheet.paste(thumb, (x, y))
        d.rectangle([x, y, x + thumb.width, y + thumb.height],
                    outline=(122, 90, 52), width=3)
        d.text((x + 6, y + thumb.height + 6), label,
               font=lk.font(30, sc=True), fill=(154, 44, 36))
    path = os.path.join(
        akar_result,
        "contact-sheet/20261226-baghdad-data-sheets-contact-sheet-"
        "uji-terkecil.png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    sheet.save(path)
    keluar["contact"] = path
    return keluar


RANTAI_KHALIFAH = {
    "chip": "CALIPHATE · 1258-1261",
    "judul": ["Baghdad falls,", "Cairo answers"],
    "simpul": [
        {"judul": "Baghdad 1258", "teks": "Al-Musta'sim killed; the Abbasid caliphate in Baghdad ends.",
         "sumber": "Rashid al-Din"},
        {"judul": "No caliph", "teks": "Three years with no Abbasid caliph anywhere.",
         "sumber": "chronicle consensus"},
        {"judul": "Cairo 1261", "teks": "Baybars installs al-Mustansir as caliph in Cairo.",
         "sumber": "al-Maqrizi"},
    ]}

def render_lima_keluarga(akar_result, akar_raw):
    """Contact sheet bukti: lima keluarga + token baru [TEST]."""
    rantai = lk.gambar_rantai(RANTAI_KHALIFAH, aktif=2)
    path_r = os.path.join(akar_result, "claim-sheet/20261226-baghdad-"
                          "data-sheets-claim-sheet-rantai-khalifah.png")
    rantai.save(path_r)
    def buka(rel):
        return Image.open(os.path.join(akar_raw, rel)).convert("RGB")
    pohon, _ = pk.render_pohon("retak-1264")
    sel = [
        (buka("data-sheets/result/t3/20261225-baghdad-data-sheets-t3-qutuz.png"),
         "1 Tokoh · T3 Qutuz (calon; Hulagu BELUM ADA)"),
        (buka("data-sheets/result/p3/20261225-baghdad-data-sheets-p3-baghdad.png"),
         "2 Peristiwa · P3 Baghdad (+C3c, quote Juwayni)"),
        (lk.gambar(A3_KORBAN, ["redup", "terisi"]),
         "3 Klaim & banding · A3 korban, sumber menempel"),
        (pohon, "4 Relasi · pohon retak 1264, warna netral"),
        (rantai, "5 Rantai · khalifah Baghdad ke Kairo (D-08)"),
    ]
    W, H, cw, ch, lab = 1920, 1560, 616, 347, 44
    sheet = Image.new("RGB", (W, H), (239, 227, 194))
    d = ImageDraw.Draw(sheet)
    d.text((40, 26), "Lima keluarga data-sheet + token baru · 2026-12-26 · "
           "[TEST pending Skipper]", font=lk.font(40, sc=True), fill=(52, 38, 24))
    posisi = [(24, 96), (652, 96), (1280, 96), (24, 540), (652, 540)]
    for (img, label), (x, y) in zip(sel, posisi):
        w = cw * 2 + 12 if x == 652 and y == 540 else cw
        thumb = img.resize((w, int(w * img.height / img.width)), Image.LANCZOS)
        if thumb.height > ch:  # sel lebar: muat utuh, jangan potong isi
            thumb = img.resize((int(ch * img.width / img.height), ch), Image.LANCZOS)
            latar = Image.new("RGB", (w, ch), (239, 227, 194))
            latar.paste(thumb, ((w - thumb.width) // 2, 0)); thumb = latar
        sheet.paste(thumb, (x, y))
        d.rectangle([x, y, x + w, y + ch], outline=(122, 90, 52), width=3)
        d.text((x + 6, y + ch + 6), label, font=lk.font(28, sc=True),
               fill=(154, 44, 36))
    # strip token: kepung + panah-contact + furniture di atas parchment
    d.text((24, 972), "Token baru alpha (code painterly, bukan generatif): "
           "ponton · tanggul · mesin kepung · panah-contact · kompas",
           font=lk.font(30, sc=True), fill=(52, 38, 24))
    token = ["kepung/result/20261226-umum-kepung-ponton-alpha.png",
             "kepung/result/20261226-umum-kepung-tanggul-alpha.png",
             "kepung/result/20261226-umum-kepung-mesin-kepung-alpha.png",
             "panah-contact/result/20261226-umum-panah-contact-pedang-silang-alpha.png",
             # scale-bar alpha was deleted with the §1A scale-bar
             # removal (Skipper 2026-12-26); do not reference it
             # (lane D2). Compass stays: world zoom only, then fade.
             "environment/result/furniture/20261226-umum-environment-furniture-kompas-alpha.png"]
    x = 24
    for rel in token:
        t = Image.open(os.path.join(akar_raw, rel)).convert("RGBA")
        t.thumbnail((290, 300), Image.LANCZOS)
        sheet.paste(t, (x, 1030 + (300 - t.height) // 2), t)
        x += 308
    d.text((24, 1370), "Border sobekan alpha terpisah (1920x1080) di "
           "environment/result/furniture/ · mask batas + M1/M2 BELUM ADA "
           "(tanpa sumber, tidak dikarang)",
           font=lk.font(28, sc=True), fill=(154, 44, 36))
    path = os.path.join(akar_result, "contact-sheet/20261226-umum-"
                        "data-sheets-contact-sheet-lima-keluarga-token.png")
    sheet.save(path)
    return {"rantai": path_r, "lima_keluarga": path}


if __name__ == "__main__":
    sini = os.path.dirname(os.path.abspath(__file__))
    akar = os.path.normpath(os.path.join(sini, "..", "..", "result"))
    for nama, path in render_semua(akar).items():
        print(nama, path)
    raw = os.path.normpath(os.path.join(sini, "..", "..", ".."))
    for nama, path in render_lima_keluarga(akar, raw).items():
        print(nama, path)
