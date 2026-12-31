"""Beat data -> frame layar penuh. Satu definisi untuk adapter dan
renderer 05; bentuk asetnya tetap milik data-sheets-rules §6-§11.

  tokoh   kartu potret (§9) di atas perkamen polos terkunci; kartu lebih
          tinggi dari layar, jadi layar turun pelan dari tokoh ke plakat
          nama dan berhenti di atas subtitle [TEST pending Skipper];
          dengan `kartu.transisi` geraknya dari kartu_tokoh.py [UJI]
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
import kartu_tokoh  # noqa: E402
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
# contoh desainnya kartu Doquz Khatun kiriman Skipper. Gambarnya selalu dari `kartu_ref` di
# plan, jadi mengganti desain = mengganti ref, bukan kode.
MODEL_KARTU = {
    "kartu-layar-penuh": "tergambar",   # mendatar; tegak = sementara
    "kartu-di-peta": "ditulis di beat peta sebagai kartu_peta, bukan "
                     "beat data (kartu_tokoh.py)"}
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
# Scroll: judul kecil, deskripsi di bawahnya [Skipper 2026-12-29 14:46
# WIB "fontnya terlalu besar. Minta juga deskripsi"], px pada 2048 [TEST]
JUDUL_SCROLL_PX, DESKRIPSI_PX, DESKRIPSI_MIN_PX = 50, 38, 32
KATA_PER_DETIK = 3.0         # semua kata di scroll harus sempat dibaca
QUOTE_KATA_PER_DETIK = 4.0   # kutipan tanpa narator yang menyaingi [UJI]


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
    if jenis == "tokoh" and kartu.get("transisi") is not None:
        try:
            kartu_tokoh.hitung_layar(kartu["transisi"],
                                     float(beat.get("durasi_detik") or 0))
        except (ValueError, TypeError, AttributeError) as e:
            return [str(e)]
    if jenis == "scroll":
        return [p for ada, p in (
            (kartu.get("border"), "kartu.border scroll kosong"),
            (kartu.get("still_ref"), "kartu.still_ref scroll kosong "
             "(lapis still wajib, §6)"),
            (beat.get("teks_layar"), "teks_layar scroll kosong"))
            if not ada] + kurang_deskripsi(beat)
    if jenis == "quote":
        q = beat.get("kutipan") or {}
        out = ["kutipan.%s kosong" % k for k in ("teks", "sumber")
               if not str(q.get(k) or "").strip()]
        h = q.get("hening_detik", 0)
        tahan = q.get("tahan_detik")
        if tahan is not None:
            # pengecualian satu beat, bukan aturan baru: wajib vonis
            n = len(("%s %s" % (q.get("teks"), q.get("sumber"))).split())
            if not str(q.get("vonis_tahan") or "").strip():
                out.append("kutipan.tahan_detik tanpa vonis_tahan")
            if not n / QUOTE_KATA_PER_DETIK <= tahan <= QUOTE_DETIK:
                out.append("kutipan.tahan_detik %r: %d kata butuh %.1f "
                           "sampai %g detik" % (tahan, n, n
                                                / QUOTE_KATA_PER_DETIK,
                                                QUOTE_DETIK))
        else:
            tahan = QUOTE_DETIK
        if h not in (0, HENING_DETIK) or beat.get("durasi_detik") \
                != h + tahan:
            out.append("durasi quote %r wajib hening (0 atau %g) + %g "
                       "detik" % (beat.get("durasi_detik"), HENING_DETIK,
                                  tahan))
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


def kurang_deskripsi(beat):
    """[pesan] kartu.deskripsi {teks, sumber[]} scroll: ada, bersumber,
    tidak mengulang narasi, dan sempat dibaca."""
    d = (beat.get("kartu") or {}).get("deskripsi")
    teks = str((d or {}).get("teks") or "").strip() \
        if isinstance(d, dict) else ""
    if not teks:
        return ["kartu.deskripsi scroll kosong: isi fakta tambahan "
                "bersumber, supaya bingkainya tidak kosong"]
    out = []
    if not [s for s in d.get("sumber") or [] if str(s).strip()]:
        out.append("kartu.deskripsi tanpa sumber: fakta tidak dikarang")

    def rapi(t):
        return " ".join("".join(c if c.isalnum() else " " for c in
                                str(t).lower()).split())
    if rapi(teks) in rapi(beat.get("vo")):
        out.append("kartu.deskripsi hanya mengulang narasi")
    n = len(" ".join([str(x) for x in beat.get("teks_layar") or []]
                     + [teks]).split())
    dur = beat.get("durasi_detik")
    if isinstance(dur, (int, float)) and n > KATA_PER_DETIK * dur:
        out.append("scroll %d kata dalam %.1f detik tidak sempat dibaca; "
                   "paling banyak %d kata" % (n, dur, KATA_PER_DETIK * dur))
    return out


def ref_scroll(border):
    """(ref base, ref border) terkunci §6 untuk satu kode border."""
    b = str(border or "").lower()
    if b not in sp.BORDERS:
        raise ValueError("border scroll %r bukan salah satu %s"
                         % (border, ", ".join(sp.BORDERS)))
    return ("scroll-fact/" + sp.BASE,
            "scroll-fact/%s-border-%s-alpha.png" % (sp.PREFIX, b))


def font_scroll(teks, border, deskripsi=""):
    """Lapis font: judul (Cormorant SC) dan deskripsi (Alegreya)
    dibungkus di dalam border, lalu dipusatkan mendatar ke border (§6)."""
    x0, y0, x1, y1 = border.getchannel("A").getbbox()
    lebar, tinggi = 0.72 * (x1 - x0), 0.7 * (y1 - y0)
    if not teks.split():
        raise ValueError("teks_layar scroll kosong")
    im = Image.new("RGBA", border.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    turun = max(JUDUL_SCROLL_PX - TEKS_MIN_PX,
                DESKRIPSI_PX - DESKRIPSI_MIN_PX)
    for i in range(0, turun + 1, 2):
        px = max(TEKS_MIN_PX, JUDUL_SCROLL_PX - i)
        qx = max(DESKRIPSI_MIN_PX, DESKRIPSI_PX - i)
        f = ImageFont.truetype(FONT_SC, px)
        g = ImageFont.truetype(FONT_SUMBER, qx)
        baris = [(b, f, round(px * 1.25)) for b in
                 _bungkus(d, teks, f, lebar)]
        jeda = 0
        if deskripsi.strip():
            baris += [(b, g, round(qx * 1.32)) for b in
                      _bungkus(d, deskripsi, g, lebar)]
            jeda = round(px * 0.6)
        total = sum(b[2] for b in baris) + jeda
        if max(d.textlength(b, font=h) for b, h, _ in baris) <= lebar \
                and total <= tinggi:
            break
    else:
        raise ValueError("teks scroll %r tidak muat di border; persingkat "
                         "teks_layar atau kartu.deskripsi" % teks)
    y = (y0 + y1 - total) / 2
    for b, h, jarak in baris:
        if jeda and h is g:
            y, jeda = y + jeda, 0
        d.text(((x0 + x1) / 2, y + jarak / 2), b, font=h, fill=TINTA,
               anchor="mm")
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


def kartu_quote(latar, teks, sumber, hanya_sumber=False):
    """Kutipan di tengah perkamen, sumbernya di bawah. hanya_sumber:
    frame masa hening, baris sumber sudah tampil di tempatnya."""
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
        if not hanya_sumber:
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
        self.gerak = None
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
            lapis["font"] = font_scroll(data["teks"], lapis["border"],
                                        data.get("deskripsi") or "")
            galat = sp.cek_lapis_scroll(lapis)
            if not galat:
                lapis["still"] = sp.atur_still(lapis["still"],
                                               lapis["border"])
                galat = sp.cek_letak_scroll(lapis)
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
            # hening tidak boleh perkamen kosong (user 2026-12-31)
            self.tunggu = kartu_quote(self.latar, data["teks"],
                                      data["sumber"], hanya_sumber=True)
            self.diam = not self.hening
        elif self.jenis == "tokoh":
            k = w / 1920
            kartu = buka(data["aset"]).convert("RGBA")
            lebar = round(KARTU_LEBAR * k)
            mendatar = (data.get("transisi") or {}).get("bentuk") \
                == "mendatar"
            if mendatar:
                self.asli = kartu
                self.gerak = kartu_tokoh.KartuMendatar(
                    kartu, data["transisi"], self.dur,
                    data.get("kotak_kartu"), data.get("label_ai"), ukuran)
                self.diam = False
                return
            if kartu.width < lebar:
                raise ValueError("kartu tokoh lebar %d px < %d px: akan "
                                 "buram" % (kartu.width, lebar))
            if kartu.height <= kartu.width:
                raise ValueError("kartu tokoh %dx%d mendatar: isi "
                                 "kartu.transisi.bentuk mendatar"
                                 % kartu.size)
            self.asli = kartu
            if data.get("transisi"):
                self.gerak = kartu_tokoh.KartuLayar(
                    kartu, buka(data["latar"]), data["transisi"],
                    self.dur, ukuran)
                self.diam = False
                return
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
        if self.gerak is not None:      # tulisan AI digambar kode, tetap
            return self.gerak.frame_pada(self.dur), rect, rect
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
        if self.gerak is not None:
            return self.gerak.frame_pada(t)
        if self.jenis == "quote":
            return self.tunggu if t < self.hening - 1e-6 else self.im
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
