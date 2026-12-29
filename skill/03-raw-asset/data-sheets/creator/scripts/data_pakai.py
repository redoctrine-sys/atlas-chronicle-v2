"""Beat data -> frame layar penuh. Satu definisi untuk adapter dan
renderer 05; bentuk asetnya tetap milik data-sheets-rules §6-§11.

  tokoh   kartu potret (§9) di atas perkamen polos terkunci; kartu lebih
          tinggi dari layar, jadi layar turun pelan dari tokoh ke plakat
          nama dan berhenti di atas subtitle [TEST pending Skipper]
  scroll  empat lapis peletakan 1 (§6): base + still + border + font;
          font dibuat di sini dari teks_layar dan dipusatkan ke border
  lembar  gambar jadi 16:9 (family tree §10, lembar klaim)
  quote   perkamen polos: hening dulu, lalu kutipan naskah + sumbernya
          (batas babak) [tampilan TEST pending Skipper]

Tidak ada teks, gambar, atau border pengganti: yang kurang ditolak.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "still",
                                "creator", "scripts"))
try:
    from PIL import Image, ImageDraw, ImageFont
    import scroll_peletakan1 as sp  # noqa: E402
except ImportError:      # gate 04 cukup memakai kurang_data()
    sp = None

RESULT = os.path.normpath(os.path.join(HERE, "..", "..", "result"))
_FONT = os.path.normpath(os.path.join(
    HERE, "..", "..", "..", "typography", "result", "font"))
FONT_SC = os.path.join(_FONT, "cormorant-sc", "CormorantSC-SemiBold.ttf")
FONT_SUMBER = os.path.join(_FONT, "alegreya", "Alegreya.ttf")
LATAR = "rel-background/20261226-umum-rel-timeline-rel-background-" \
        "parchment-polos.webp"
VARIAN = {"tokoh-a": "tokoh", "tokoh-b": "tokoh", "scroll": "scroll",
          "tree": "lembar", "rantai": "lembar", "a3": "lembar",
          "p3": "lembar", "quote": "quote"}
# Dua model kartu tokoh yang berbeda (Skipper 2026-12-29 11:55 WIB);
# desain keduanya menunggu Skipper. Gambarnya selalu dari `kartu_ref` di
# plan, jadi mengganti desain = mengganti ref, bukan kode.
MODEL_KARTU = {
    "kartu-layar-penuh": "tergambar",   # isi sementara: panel lengkung §9
    "kartu-di-peta": "menunggu desain Skipper"}
HENING_DETIK, QUOTE_DETIK = 3.0, 7.0     # lama terkunci, juga di 07
# Tata letak tokoh [TEST pending Skipper], piksel pada 1920x1080
KARTU_LEBAR = 640
KARTU_ATAS = 40
KARTU_BAWAH = 900        # tepi atas daerah subtitle dua baris
DIAM_AWAL = 0.8
TURUN_PORSI = 0.9        # turun sepanjang beat, berhenti di 90%
NAMA_KARTU = (0.905, 0.97)  # letak pelat nama, bagian tinggi kartu §9
SUBTITLE_ATAS = (911, 1029)  # daerah kartu subtitle dua baris (07)
TINTA = (74, 51, 32, 255)
TEKS_MIN_PX = 40


def jenis_data(beat):
    """Jenis gambar beat data menurut kartu.varian; None = belum ada
    rendernya."""
    return VARIAN.get((beat.get("kartu") or {}).get("varian"))


def kurang_data(beat):
    """[pesan] isi beat data yang belum cukup untuk digambar."""
    kartu = beat.get("kartu") or {}
    jenis = jenis_data(beat)
    if jenis is None:
        return ["kartu.varian %r belum punya render; pilih salah satu %s"
                % (kartu.get("varian"), ", ".join(sorted(VARIAN)))]
    model = kartu.get("model") or "kartu-layar-penuh"
    if jenis == "tokoh" and MODEL_KARTU.get(model) != "tergambar":
        return ["kartu.model %r %s" % (model, MODEL_KARTU.get(
            model, "bukan salah satu %s" % ", ".join(MODEL_KARTU)))]
    if jenis == "tokoh" and not beat.get("kartu_ref"):
        return ["kartu_ref tokoh %r kosong" % beat.get("tokoh_id")]
    if jenis == "scroll":
        return [p for ada, p in (
            (kartu.get("border"), "kartu.border scroll kosong"),
            (kartu.get("still_ref"), "kartu.still_ref scroll kosong "
             "(lapis still wajib, §6)"),
            (beat.get("teks_layar"), "teks_layar scroll kosong"))
            if not ada]
    if jenis == "quote":
        q = beat.get("kutipan") or {}
        out = ["kutipan.%s kosong" % k for k in ("teks", "sumber")
               if not str(q.get(k) or "").strip()]
        h = q.get("hening_detik", 0)
        if h not in (0, HENING_DETIK) or beat.get("durasi_detik") \
                != h + QUOTE_DETIK:
            out.append("durasi quote %r wajib hening (0 atau %g) + %g "
                       "detik" % (beat.get("durasi_detik"), HENING_DETIK,
                                  QUOTE_DETIK))
        return out
    if jenis == "lembar" and not beat.get("aset_ref"):
        return ["aset_ref lembar data kosong"]
    return []


def _y_kartu(tinggi, dur, t):
    """Tepi atas kartu tokoh di detik t (layar 1920x1080)."""
    y1 = min(KARTU_ATAS, KARTU_BAWAH - tinggi)
    akhir = max(DIAM_AWAL + 0.5, TURUN_PORSI * dur)
    return KARTU_ATAS + (y1 - KARTU_ATAS) * _halus(
        (t - DIAM_AWAL) / (akhir - DIAM_AWAL))


def cek_nama_subtitle(ukuran_kartu, dur, subtitle, nama=NAMA_KARTU):
    """[pesan] bila pelat nama kartu tokoh lewat di belakang subtitle
    yang sedang tampil (review klip blok 5, 2026-12-29)."""
    tinggi = ukuran_kartu[1] * KARTU_LEBAR / ukuran_kartu[0]
    kena = []
    for i in range(int(dur * 10)):
        t = i / 10
        y = _y_kartu(tinggi, dur, t)
        if y + nama[0] * tinggi < SUBTITLE_ATAS[1] \
                and y + nama[1] * tinggi > SUBTITLE_ATAS[0] and any(
                    k["mulai_detik"] <= t <= k["selesai_detik"]
                    for k in subtitle or []):
            kena.append(t)
    if not kena:
        return []
    return ["pelat nama tertutup subtitle di detik %.1f sampai %.1f; nama "
            "wajib selalu di atas subtitle" % (kena[0], kena[-1])]


def ref_scroll(border):
    """(ref base, ref border) terkunci §6 untuk satu kode border."""
    b = str(border or "").lower()
    if b not in sp.BORDERS:
        raise ValueError("border scroll %r bukan salah satu %s"
                         % (border, ", ".join(sp.BORDERS)))
    return ("scroll-fact/" + sp.BASE,
            "scroll-fact/%s-border-%s-alpha.png" % (sp.PREFIX, b))


def font_scroll(teks, border):
    """Lapis font: teks dibungkus di dalam border, sebesar yang muat,
    lalu dipusatkan mendatar ke border (§6)."""
    x0, y0, x1, y1 = border.getchannel("A").getbbox()
    lebar, tinggi = 0.72 * (x1 - x0), 0.6 * (y1 - y0)
    kata = teks.split()
    if not kata:
        raise ValueError("teks_layar scroll kosong")
    im = Image.new("RGBA", border.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for px in range(76, TEKS_MIN_PX - 1, -2):
        f = ImageFont.truetype(FONT_SC, px)
        baris, kini = [], ""
        for k in kata:
            coba = (kini + " " + k).strip()
            if kini and d.textlength(coba, font=f) > lebar:
                baris.append(kini)
                kini = k
            else:
                kini = coba
        baris.append(kini)
        jarak = round(px * 1.45)
        if max(d.textlength(b, font=f) for b in baris) <= lebar \
                and jarak * len(baris) <= tinggi:
            break
    else:
        raise ValueError("teks scroll %r tidak muat di border pada %d px;"
                         " persingkat teks_layar" % (teks, TEKS_MIN_PX))
    y = (y0 + y1) / 2 - jarak * (len(baris) - 1) / 2
    for b in baris:
        d.text(((x0 + x1) / 2, y), b, font=f, fill=TINTA, anchor="mm")
        y += jarak
    return sp.centre_font(im, border)[0]


def _bungkus(d, teks, font, lebar):
    baris, kini = [], ""
    for k in teks.split():
        coba = (kini + " " + k).strip()
        if kini and d.textlength(coba, font=font) > lebar:
            baris.append(kini)
            kini = k
        else:
            kini = coba
    return baris + [kini]


def kartu_quote(latar, teks, sumber):
    """Kutipan di tengah perkamen, sumbernya di bawah."""
    im = latar.copy()
    d = ImageDraw.Draw(im)
    w, h = im.size
    lebar = 0.62 * w
    for px in range(round(0.036 * w), round(0.02 * w), -2):
        f = ImageFont.truetype(FONT_SC, px)
        a = _bungkus(d, "\u201c%s\u201d" % teks.strip("\u201c\u201d\""),
                     f, lebar)
        g = ImageFont.truetype(FONT_SUMBER, round(px * 0.5))
        b = _bungkus(d, sumber, g, lebar)
        tinggi = px * 1.4 * len(a) + px * 0.9 + px * 0.72 * len(b)
        if tinggi <= 0.62 * h:
            break
    else:
        raise ValueError("kutipan terlalu panjang untuk satu kartu")
    y = (h - tinggi) / 2 + px * 0.7
    for t in a:
        d.text((w / 2, y), t, font=f, fill=TINTA[:3], anchor="mm")
        y += px * 1.4
    y += px * 0.35
    for t in b:
        d.text((w / 2, y), t, font=g, fill=TINTA[:3], anchor="mm")
        y += px * 0.72
    return im


def _tutup(im, ukuran):
    """Isi layar penuh tanpa mengubah rasio (potong tengah)."""
    w, h = ukuran
    s = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * s)),
                    max(h, round(im.height * s))), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def _halus(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


class Data:
    """frame_pada(t) -> PIL RGB. `diam` = semua frame sama."""

    def __init__(self, data, buka, ukuran=(1920, 1080)):
        self.ukuran, self.dur = ukuran, float(data["durasi_detik"])
        self.jenis, self.diam = data["jenis"], True
        w, h = ukuran
        if self.jenis == "lembar":
            im = buka(data["aset"]).convert("RGB")
            if abs(im.width / im.height - w / h) > 0.02 \
                    or im.width < 0.95 * w:
                raise ValueError("lembar data %dx%d: wajib 16:9 dan "
                                 "selebar layar" % im.size)
            self.asli = im
            self.im = im.resize(ukuran, Image.LANCZOS)
        elif self.jenis == "scroll":
            lapis = {k: buka(data["lapis"][k]).convert("RGBA")
                     for k in ("base", "still", "border")}
            lapis["font"] = font_scroll(data["teks"], lapis["border"])
            galat = sp.cek_lapis_scroll(lapis)
            if galat:
                raise ValueError("scroll: " + "; ".join(galat))
            self.asli = lapis["still"]
            self.im = sp.composite(*(lapis[k] for k in (
                "base", "still", "border", "font"))).resize(
                    ukuran, Image.LANCZOS)
        elif self.jenis == "quote":
            self.latar = _tutup(buka(data["latar"]).convert("RGB"),
                                ukuran)
            self.hening = float(data["hening_detik"])
            self.im = kartu_quote(self.latar, data["teks"],
                                  data["sumber"])
            self.diam = not self.hening
        elif self.jenis == "tokoh":
            k = w / 1920
            kartu = buka(data["aset"]).convert("RGBA")
            lebar = round(KARTU_LEBAR * k)
            if kartu.width < lebar:
                raise ValueError("kartu tokoh lebar %d px < %d px: akan "
                                 "buram" % (kartu.width, lebar))
            if kartu.height <= kartu.width:
                raise ValueError("kartu tokoh wajib potret (§9), bukan "
                                 "%dx%d" % kartu.size)
            self.asli = kartu
            self.kartu = kartu.resize(
                (lebar, round(kartu.height * lebar / kartu.width)),
                Image.LANCZOS)
            self.latar = _tutup(buka(data["latar"]).convert("RGB"),
                                ukuran)
            self.y0 = round(KARTU_ATAS * k)
            self.y1 = min(self.y0,
                          round(KARTU_BAWAH * k) - self.kartu.height)
            self.diam = self.y0 == self.y1
        else:
            raise ValueError("jenis data %r tidak dikenal" % self.jenis)

    def kotak_gambar_akhir(self):
        """(gambar asli, crop, rect layar) saat gambar berhenti:
        dipakai memeriksa tulisan AI utuh di layar."""
        w, h = self.ukuran
        crop, rect = (0, 0, *self.asli.size), (0, 0, w, h)
        if self.jenis == "tokoh":
            x = (w - self.kartu.width) // 2
            rect = (x, self.y1, x + self.kartu.width,
                    self.y1 + self.kartu.height)
        return self.asli.convert("RGB"), crop, rect

    def cap_label(self):
        """Pelat "AI generated" pada gambar AI yang belum memuatnya
        -> label_ai dalam piksel gambar asli."""
        import still_pakai
        if self.jenis == "tokoh":
            self.asli, kotak = still_pakai.cap_label(
                self.asli, k=self.asli.width / self.kartu.width)
            self.kartu = self.asli.resize(self.kartu.size, Image.LANCZOS)
        else:  # lembar dan scroll: satu layar penuh
            self.im, kotak = still_pakai.cap_label(self.im)
            self.asli = self.im
        return {"teks": still_pakai.TEKS_AI, "kotak": kotak}

    def frame_pada(self, t):
        if self.jenis == "quote":
            return self.latar if t < self.hening - 1e-6 else self.im
        if self.jenis != "tokoh":
            return self.im
        akhir = max(DIAM_AWAL + 0.5, TURUN_PORSI * self.dur)
        u = _halus((t - DIAM_AWAL) / (akhir - DIAM_AWAL))
        y = self.y0 + (self.y1 - self.y0) * u
        im = self.latar.copy()
        # geser sub-piksel supaya turun pelan tidak patah
        k = self.kartu
        yi = int(y // 1)
        f = y - yi
        if f > 1e-3:
            k = k.transform((k.width, k.height + 1), Image.AFFINE,
                            (1, 0, 0, 0, 1, -f), Image.BILINEAR)
        im.paste(k, ((self.ukuran[0] - k.width) // 2, yi), k)
        return im
