"""Transisi dua model kartu tokoh [UJI, menunggu nilai Skipper].

Satu definisi waktu, letak, dan gerak untuk adapter dan renderer 05.
Skipper 2026-12-29 11:55 WIB: "Kamu tandai untuk full kartu tokoh, dan
kartu tokoh di map. Ini akan 2 model berbeda. Kamu fokus membuat
transisi dan shot plannya sehingga mulus". Gambar kartunya diganti
Skipper, jadi gambar selalu dari ref di shot plan; di sini tidak ada
nama tokoh, kota, atau detik milik satu blok.

  kartu-layar-penuh  beat data, `kartu.transisi`. Tata bahasa pembuka
      blok yang disetujui: kartu utuh -> satu gerakan menyambung (kartu
      ke sisi sambil zoom) -> nama muncul saat diucapkan -> tahan.
  kartu-di-peta      beat peta, `kartu_peta`. Potongan kartu muncul di
      sisi kosong saat nama diucapkan, garis tumbuh ke kota saat kotanya
      diucapkan, menutup setelah kalimat selesai. Peta harus sudah diam.

Shot plan hanya mencatat kapan sesuatu diucapkan (detik beat, diukur
dari jeda rekaman); masuk, tahan, dan keluar dihitung di sini. Tidak ada
crossfade antarbeat: sambungan tetap potong langsung (07/08).
"""
import math
import os

try:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
except ImportError:      # gate 04 cukup memakai hitung_*() dan kurang_data()
    Image = None

HERE = os.path.dirname(os.path.abspath(__file__))
_FONT = os.path.normpath(os.path.join(
    HERE, "..", "..", "..", "typography", "result", "font"))
FONT_NAMA = os.path.join(_FONT, "cormorant-sc", "CormorantSC-SemiBold.ttf")
FONT_GELAR = os.path.join(_FONT, "italianno", "Italianno-Regular.ttf")
TEKS_AI = "AI generated"
TINTA = (74, 51, 32)
KREM, TEPI_KREM = (250, 243, 224), (138, 106, 59)
EMAS = (176, 137, 78)
GARIS_TUA = (96, 58, 26)

# --- waktu [UJI], detik -----------------------------------------------
UTUH = 0.5            # kartu utuh terlihat sebelum kamera bergerak
GERAK_MIN, GERAK_MAKS = 2.4, 4.0   # kartu utuh -> dekat, satu gerakan
GESER_SELESAI = 0.62  # bagian gerakan: kartu sampai di sisi
ZOOM_MULAI = 0.22     # zoom masuk selagi kartu masih bergeser, jadi
                      # tidak pernah berhenti, dan kartu baru melewati
                      # daerah subtitle sesudah lepas dari sampingnya
SELA = 0.2            # peta diam sebentar sebelum kartunya masuk
GERAK_SESUDAH_NAMA = 0.2
NAMA_MUNCUL = 0.5
TAHAN_MIN = 2.0       # sama dengan still pembuka blok
SKALA_MUNCUL = 0.45   # kartu di peta membesar dari sisi arah kota
MASUK = 0.6           # sama dengan chip tahun merah
MASUK_SEBELUM_NAMA = 0.2
GARIS = 0.5
GARIS_SEBELUM_KOTA = 0.1
KELUAR = 0.45
SISA = 0.15           # peta kosong lagi sebelum potong ke beat berikut

# --- letak [UJI], piksel pada 1920x1080 -------------------------------
LEBAR_DEKAT = 600
UTUH_ATAS, UTUH_BAWAH = 20, 900    # di atas subtitle dua baris
MARGIN = 40
LEBAR_PETA = 308      # lebar lonjong; satu-satunya angka ukuran kartu peta
SUSUT_PETA = (1, 0.92, 0.84, 0.76, 0.68)   # dicoba berurutan bila sempit
BATAS_LAYAR = 20
HARGA_KECIL = 150   # piksel jarak yang setara dengan turun satu ukuran
HARGA_SILANG = 40   # per piksel garis penunjuk yang menyeberangi jalan


def _angka(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) \
        and math.isfinite(x)


def halus(u):
    """Easing kamera model 30 detik (cubic in-out)."""
    u = min(1.0, max(0.0, u))
    return 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2


def geser(u):
    """Easing match-zoom prolog (smoothstep): puncaknya lebih pelan,
    dipakai saat kartu berpindah jauh."""
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def hitung_layar(tr, durasi):
    """Detik tiap fase kartu layar penuh -> dict. ValueError bila waktu
    tahannya tidak cukup."""
    for k in ("nama_detik", "vo_selesai_detik"):
        if not _angka(tr.get(k)):
            raise ValueError("kartu.transisi.%s wajib angka (detik beat)"
                             % k)
    nama, selesai = float(tr["nama_detik"]), float(tr["vo_selesai_detik"])
    if not 0 <= nama < selesai <= durasi + 1e-6:
        raise ValueError("kartu.transisi: nama %.2f, VO selesai %.2f, beat "
                         "%.2f detik tidak berurutan"
                         % (nama, selesai, durasi))
    akhir = nama + GERAK_SESUDAH_NAMA
    out = {"utuh": None, "geser": None, "zoom": None}
    if akhir - UTUH >= GERAK_MIN:
        a = max(UTUH, akhir - GERAK_MAKS)
        n = akhir - a
        out.update(utuh=[0.0, a], geser=[a, a + GESER_SELESAI * n],
                   zoom=[a + ZOOM_MULAI * n, akhir])
    # nama terlalu awal: kartu langsung dekat di sisi, tanpa gerakan
    diam = max(akhir if out["zoom"] else 0.0, nama + NAMA_MUNCUL)
    out.update(nama=[nama, nama + NAMA_MUNCUL], tahan=[diam, float(durasi)])
    if durasi - out["tahan"][0] < TAHAN_MIN - 1e-6:
        raise ValueError("kartu layar penuh: nama baru terbaca detik %.2f, "
                         "tahan %.2f < %.1f detik; panjangkan beat atau "
                         "pakai kartu-di-peta"
                         % (out["tahan"][0], durasi - out["tahan"][0],
                            TAHAN_MIN))
    return {k: v if v is None else [round(x, 3) for x in v]
            for k, v in out.items()}


def hitung_peta(kp, durasi, kamera_diam):
    """Detik tiap fase kartu di peta -> dict. `kamera_diam` = detik
    zoom peta selesai."""
    for k in ("nama_detik", "vo_selesai_detik"):
        if not _angka(kp.get(k)):
            raise ValueError("kartu_peta.%s wajib angka (detik beat)" % k)
    nama, selesai = float(kp["nama_detik"]), float(kp["vo_selesai_detik"])
    masuk = max(kamera_diam + SELA, nama - MASUK_SEBELUM_NAMA)
    siap = masuk + MASUK
    garis = None
    if kp.get("kota"):
        if not _angka(kp.get("kota_detik")):
            raise ValueError("kartu_peta.kota_detik wajib angka bila "
                             "kartu_peta.kota diisi")
        g = max(siap, float(kp["kota_detik"]) - GARIS_SEBELUM_KOTA)
        garis = [round(g, 3), round(g + GARIS, 3)]
    diam = garis[1] if garis else siap
    if selesai - diam < TAHAN_MIN - 1e-6:
        raise ValueError("kartu di peta: tahan %.2f < %.1f detik setelah "
                         "detik %.2f; kamera peta selesai terlalu akhir "
                         "atau kalimatnya terlalu pendek"
                         % (selesai - diam, TAHAN_MIN, diam))
    if selesai + KELUAR + SISA > durasi + 1e-6:
        raise ValueError("kartu di peta: beat %.3f detik, perlu %.3f supaya "
                         "kartu sempat menutup sesudah kalimat"
                         % (durasi, selesai + KELUAR + SISA))
    return {"masuk": [round(masuk, 3), round(siap, 3)], "garis": garis,
            "tahan": [round(diam, 3), round(selesai, 3)],
            "keluar": [round(selesai, 3), round(selesai + KELUAR, 3)]}


def _font(p, px):
    return ImageFont.truetype(p, round(px))


def sprite_ai(px=20):
    """Tulisan wajib "AI generated", bentuknya sama dengan di still."""
    f = _font(FONT_NAMA, px)
    w = round(f.getlength(TEKS_AI)) + round(px * 1.1)
    h = max(24, round(px * 1.45))
    im = Image.new("RGBA", (w, h))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 5, fill=(240, 228, 198, 225))
    d.text((w / 2, h / 2), TEKS_AI, font=f, fill=TINTA + (255,),
           anchor="mm")
    return im


def _alfa(im, a):
    if a >= 1:
        return im
    im = im.copy()
    im.putalpha(im.getchannel("A").point(lambda v: round(v * max(0, a))))
    return im


def _tutup(im, ukuran):
    w, h = ukuran
    s = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * s)),
                    max(h, round(im.height * s))), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def _tingkat(im, kecil):
    """Salinan mengecil bertahap: kamera sub-piksel tanpa kerlip."""
    out = [im]
    while out[-1].width / 1.35 > kecil:
        w = round(out[-1].width / 1.35)
        out.append(im.resize((w, round(im.height * w / im.width)),
                             Image.LANCZOS))
    return out


def _letak(tingkat, lebar, x, y, ukuran):
    """Gambar selebar `lebar` dengan pojok (x, y) pecahan -> RGBA layar."""
    im = min((t for t in tingkat if t.width >= lebar - 1e-6),
             key=lambda t: t.width, default=tingkat[0])
    k = im.width / lebar
    return im.transform(ukuran, Image.AFFINE,
                        (k, 0, -x * k, 0, k, -y * k), Image.BICUBIC)


class KartuLayar:
    """frame_pada(t) -> PIL RGB, kartu layar penuh bertransisi."""

    def __init__(self, kartu, latar, tr, durasi, ukuran=(1920, 1080)):
        self.ukuran, self.k = ukuran, ukuran[0] / 1920
        self.fase = hitung_layar(tr, durasi)
        self.dur, self.selesai = durasi, float(tr["vo_selesai_detik"])
        k, kartu = self.k, kartu.convert("RGBA")
        if kartu.height < 1.2 * kartu.width:
            raise ValueError("kartu layar penuh %dx%d: transisi ini untuk "
                             "kartu tegak" % kartu.size)
        self.w1 = LEBAR_DEKAT * k
        if kartu.width < self.w1:
            raise ValueError("kartu tokoh lebar %d px < %d px: akan buram"
                             % (kartu.width, self.w1))
        rasio = kartu.height / kartu.width
        self.w0 = min(self.w1, (UTUH_BAWAH - UTUH_ATAS) * k / rasio)
        self.rasio = rasio
        # bagian kartu di tepi atas layar saat dekat, lalu di akhir
        self.atas = [float(v) for v in tr.get("bidik") or (0.04, 0.09)]
        maks = 1 - ukuran[1] / (self.w1 * rasio)
        if len(self.atas) != 2 or not all(0 <= v <= max(0, maks)
                                          for v in self.atas):
            raise ValueError("kartu.transisi.bidik %r wajib dua angka "
                             "0..%.2f" % (tr.get("bidik"), max(0, maks)))
        self.kartu = _tingkat(kartu, self.w0)
        self.latar = latar.convert("RGB")
        # pelat yang sama dengan semua gambar AI layar penuh
        import still_pakai
        pelat, kotak = still_pakai.pelat_layar(ukuran)
        self.ai = pelat.crop(tuple(kotak))
        self.pos_ai = tuple(kotak[:2])
        self.cx1 = ukuran[0] - MARGIN * k - self.w1 / 2
        self.tulisan = self._tulisan(tr.get("nama"), tr.get("gelar"))
        # bayangan lembut di bawah kartu, ikut membesar
        w, h = 200, round(200 * rasio)
        b = Image.new("L", (w + 60, h + 60))
        ImageDraw.Draw(b).rectangle((30, 34, w + 30, h + 34), fill=120)
        self.bayang = b.filter(ImageFilter.GaussianBlur(9))

    def _tulisan(self, nama, gelar):
        """Nama dan gelar di bidang kosong sebelah kartu."""
        im = Image.new("RGBA", self.ukuran)
        if not nama:           # kartu yang sudah memuat namanya sendiri
            return None
        d, k = ImageDraw.Draw(im), self.k
        kiri, kanan = 90 * k, self.cx1 - self.w1 / 2 - 60 * k
        px = 124 * k
        while d.textlength(nama, font=_font(FONT_NAMA, px)) > kanan - kiri:
            px -= 4
            if px < 48 * k:
                raise ValueError("nama tokoh %r tidak muat" % nama)
        cx, y = (kiri + kanan) / 2, 470 * k
        d.text((cx, y), nama, font=_font(FONT_NAMA, px), fill=TINTA,
               anchor="mm")
        if gelar:
            d.text((cx, y + 0.86 * px), gelar, font=_font(FONT_GELAR, 72 * k),
                   fill=TINTA, anchor="mm")
        self.kotak_nama = im.getbbox()
        return im

    def kamera(self, t):
        """(lebar kartu, x pusat, y atas, 0..1 dekat) pada detik t."""
        f, k = self.fase, self.k
        e = 1.0 if f["zoom"] is None else halus(
            (t - f["zoom"][0]) / (f["zoom"][1] - f["zoom"][0]))
        w = self.w0 * (self.w1 / self.w0) ** e        # log-linear, prolog
        p = 1.0 if self.w1 == self.w0 else \
            (w - self.w0) / (self.w1 - self.w0)       # titik tetap kamera
        h1 = self.w1 * self.rasio
        a, b = self.atas
        t0 = 0.0 if f["zoom"] is None else sum(f["zoom"]) / 2
        t1 = max(self.selesai, t0 + 1)
        atas = a + (b - a) * halus((t - t0) / (t1 - t0))
        y = UTUH_ATAS * k * (1 - p) - atas * h1 * p
        u = 1.0 if f["geser"] is None else geser(
            (t - f["geser"][0]) / (f["geser"][1] - f["geser"][0]))
        x = self.ukuran[0] / 2 + (self.cx1 - self.ukuran[0] / 2) * u
        return w, x, y, p

    def frame_pada(self, t):
        w, x, y, p = self.kamera(t)
        W, H = self.ukuran
        s = 1 + 0.12 * p           # latar lebih jauh: membesar lebih sedikit
        kx, ky = self.latar.width / (W * s), self.latar.height / (H * s)
        im = self.latar.transform(
            self.ukuran, Image.AFFINE,
            (kx, 0, (self.latar.width - W * kx) / 2,
             0, ky, (self.latar.height - H * ky) / 2), Image.BICUBIC)
        r = 200 / w
        bay = self.bayang.transform(
            self.ukuran, Image.AFFINE,
            (r, 0, 30 - (x - w / 2) * r, 0, r, 30 - y * r), Image.BILINEAR)
        im.paste(Image.new("RGB", self.ukuran, (58, 36, 18)), (0, 0), bay)
        im = im.convert("RGBA")
        im.alpha_composite(_letak(self.kartu, w, x - w / 2, y, self.ukuran))
        if self.tulisan is not None:
            n = self.fase["nama"]
            a = min(1.0, max(0.0, (t - n[0]) / (n[1] - n[0])))
            if a > 0:
                im.alpha_composite(_alfa(self.tulisan, a))
        im.alpha_composite(self.ai, self.pos_ai)
        return im.convert("RGB")

    def kotak_ai(self):
        x, y = self.pos_ai
        return [x, y, x + self.ai.width, y + self.ai.height]


# ----------------------------------------------------------------- peta
def _iris(a, b, pad=0):
    return a[0] - pad < b[2] and b[0] - pad < a[2] \
        and a[1] - pad < b[3] and b[1] - pad < a[3]


def _garis_kena(p, q, kotak):
    """Ruas p-q memotong kotak?"""
    n = max(2, int(math.dist(p, q) // 6))
    return any(kotak[0] <= p[0] + (q[0] - p[0]) * i / n <= kotak[2]
               and kotak[1] <= p[1] + (q[1] - p[1]) * i / n <= kotak[3]
               for i in range(n + 1))


def jalur_garis(kartu, pin, label=None):
    """Calon garis dari tepi kartu ke titik kota: lurus, atau berbelok
    di bawah/atas nama kotanya sendiri bila nama itu di antara keduanya.
    -> [[titik kartu, (belokan), titik kota]]"""
    x0, y0, x1, y1 = kartu
    cx, cy = (pin[0] + pin[2]) / 2, (pin[1] + pin[3]) / 2
    r = (pin[2] - pin[0]) / 2 + 3
    atas, bawah = y0 + 0.16 * (y1 - y0), y0 + 0.52 * (y1 - y0)
    if x0 > pin[2] or x1 < pin[0]:
        s, x = (1, x0) if x0 > pin[2] else (-1, x1)
        out = [[(x, min(max(cy, atas), bawah))]]
        for y in () if label is None else (label[3] + 15, label[1] - 15):
            # belok sebelum sampai ke kotak namanya
            dekat = (label[0] if s > 0 else label[2]) - s * 8
            bx = cx + s * min(abs(y - cy), max(0, s * (dekat - cx)))
            if atas <= y <= bawah and abs(x - bx) > 20:
                out.append([(x, y), (bx, y)])
    else:
        x = min(max(cx, x0 + 40), x1 - 40)
        out = [[(x, y0 if cy < y0 else y1)]]
    for t in out:
        d = math.dist(t[-1], (cx, cy)) or 1.0
        t.append((cx + (t[-1][0] - cx) * r / d,
                  cy + (t[-1][1] - cy) * r / d))
    return out


def _panjang(t):
    return sum(math.dist(a, b) for a, b in zip(t, t[1:]))


def cari_tempat(ukuran_kartu, pin, label, halangan, garis_peta,
                ukuran=(1920, 1080), langkah=16):
    """(nilai, kotak, garis) kartu terdekat ke `pin` yang tidak menutupi apa pun di
    `halangan` (kota, plakat, pasukan, panah, chip tahun, subtitle) dan
    tidak menutupi garis peta (array H x W alpha: jalan, panah). None
    bila tidak ada tempat."""
    import numpy as np
    w, h = ukuran_kartu
    ada = (np.asarray(garis_peta) > 40) if garis_peta is not None \
        else np.zeros(ukuran[::-1], bool)
    jumlah = np.pad(ada.astype(np.int64).cumsum(0).cumsum(1),
                    ((1, 0), (1, 0)))
    best = None
    for y in range(BATAS_LAYAR, ukuran[1] - BATAS_LAYAR - h + 1, langkah):
        for x in range(BATAS_LAYAR, ukuran[0] - BATAS_LAYAR - w + 1,
                       langkah):
            k = (x, y, x + w, y + h)
            if any(_iris(k, o, 10) for o in halangan) \
                    or _iris(k, pin, 40):
                continue
            if jumlah[y + h, x + w] - jumlah[y, x + w] \
                    - jumlah[y + h, x] + jumlah[y, x] > 0:
                continue
            for t in jalur_garis(k, pin, label):
                nilai = _panjang(t) + 30 * (len(t) - 2)
                if best is not None and nilai >= best[0]:
                    continue
                ruas = list(zip(t, t[1:]))
                if any(_garis_kena(p, q, o) for p, q in ruas
                       for o in halangan if not _iris(o, pin)):
                    continue
                if label is not None and any(
                        _garis_kena(p, q, label) for p, q in ruas):
                    continue
                for p, q in ruas:
                    n = max(2, int(math.dist(p, q)))
                    nilai += HARGA_SILANG * sum(bool(ada[
                        min(ukuran[1] - 1, int(p[1] + (q[1] - p[1]) * i / n)),
                        min(ukuran[0] - 1, int(p[0] + (q[0] - p[0]) * i / n))])
                        for i in range(n) if math.dist(q, (
                            p[0] + (q[0] - p[0]) * i / n,
                            p[1] + (q[1] - p[1]) * i / n)) > 14
                        or q is not t[-1])
                if best is None or nilai < best[0]:
                    best = (nilai, k, t)
    return best


class KartuPeta:
    """Potongan kartu tokoh di atas peta yang sudah diam."""

    def __init__(self, kp, gambar, durasi, kamera_diam,
                 ukuran=(1920, 1080)):
        self.kp, self.ukuran, self.s = kp, ukuran, ukuran[0] / 1920
        self.fase = hitung_peta(kp, durasi, kamera_diam)
        self.gambar = gambar.convert("RGBA")
        potong = kp.get("potong")
        if potong is not None:
            if not (isinstance(potong, (list, tuple)) and len(potong) == 4
                    and all(_angka(v) and 0 <= v <= 1 for v in potong)
                    and potong[0] < potong[2] and potong[1] < potong[3]):
                raise ValueError("kartu_peta.potong %r wajib [x0,y0,x1,y1] "
                                 "bagian gambar 0..1" % (potong,))
            w, h = self.gambar.size
            self.gambar = self.gambar.crop((
                round(potong[0] * w), round(potong[1] * h),
                round(potong[2] * w), round(potong[3] * h)))
        self.kotak = self.garis = self.pin = None

    def _bentuk(self, i):
        """Sprite kartu ukuran ke-i. Tanpa `potong` gambar dianggap
        kartu peta jadi (bingkai dan nama ada di gambarnya)."""
        lw = round(LEBAR_PETA * SUSUT_PETA[i] * self.s)
        lh, k = round(lw * 1.31), self.s
        ai = sprite_ai(20 * k)
        if self.kp.get("potong") is None:
            h = round(1.22 * lh)
            w = round(self.gambar.width * h / self.gambar.height)
            im = Image.new("RGBA", (w, h + ai.height + 4))
            im.alpha_composite(self.gambar.resize((w, h), Image.LANCZOS))
            pos = ((w - ai.width) // 2, h + 4)
            im.alpha_composite(ai, (max(0, pos[0]), pos[1]))
            return im, [*pos, pos[0] + ai.width, pos[1] + ai.height]
        fn, fg = _font(FONT_NAMA, 42 * k), _font(FONT_GELAR, 36 * k)
        nama, gelar = self.kp.get("nama") or "", self.kp.get("gelar") or ""
        pw = round(max(fn.getlength(nama), fg.getlength(gelar)) + 40 * k)
        ph = round((80 if gelar else 56) * k)
        W, pad = max(lw, pw), round(8 * k)
        naik = round(26 * k)
        im = Image.new("RGBA", (W + 2 * pad, lh + ph - naik + 2 * pad
                                + ai.height + round(3 * k)))
        x0, y0, S = pad + (W - lw) // 2, pad, 4
        m = Image.new("L", (lw * S, lh * S))
        ImageDraw.Draw(m).ellipse((0, 0, lw * S - 1, lh * S - 1), fill=255)
        m = m.resize((lw, lh), Image.LANCZOS)
        foto = Image.new("RGBA", (lw, lh), KREM + (255,))
        foto.alpha_composite(_tutup(self.gambar, (lw, lh)))
        foto.putalpha(m)
        cincin = Image.new("RGBA", (lw * S, lh * S))
        d = ImageDraw.Draw(cincin)
        d.ellipse((0, 0, lw * S - 1, lh * S - 1), outline=TEPI_KREM + (255,),
                  width=2 * S)
        d.ellipse((2 * S, 2 * S, (lw - 2) * S, (lh - 2) * S),
                  outline=KREM + (255,), width=round(4 * S * k))
        d.ellipse((6 * S, 6 * S, (lw - 6) * S, (lh - 6) * S),
                  outline=EMAS + (255,), width=2 * S)
        foto.alpha_composite(cincin.resize((lw, lh), Image.LANCZOS))
        im.alpha_composite(foto, (x0, y0))
        px, py = pad + (W - pw) // 2, y0 + lh - naik
        d = ImageDraw.Draw(im)
        r = round(8 * k)
        d.rounded_rectangle((px, py, px + pw, py + ph), r,
                            fill=KREM + (255,), outline=TEPI_KREM + (255,),
                            width=2)
        cx = px + pw / 2
        if gelar:
            d.text((cx, py + 27 * k), nama, font=fn, fill=TINTA, anchor="mm")
            d.text((cx, py + 59 * k), gelar, font=fg, fill=TINTA,
                   anchor="mm")
        else:
            d.text((cx, py + ph / 2), nama, font=fn, fill=TINTA,
                   anchor="mm")
        # di bawah plakat, bukan di atas badan tokoh
        pos = (round(cx - ai.width / 2), py + ph + round(3 * k))
        im.alpha_composite(ai, pos)
        # bayangan searah chip tahun dan subtitle
        a = im.getchannel("A").point(lambda v: round(v * 0.42))
        b = Image.new("RGBA", im.size, (62, 44, 28, 255))
        b.putalpha(ImageChops.offset(a, round(4 * k), round(5 * k)).filter(
            ImageFilter.GaussianBlur(2.5 * k)))
        b.alpha_composite(im)
        return b, [*pos, pos[0] + ai.width, pos[1] + ai.height]

    def tempatkan(self, halangan, garis_peta, kota):
        """Pilih tempat dan ukuran: garis pendek dan tidak menyeberangi
        jalan didahulukan, lalu ukuran besar. `kota` = {nama:
        (kotak label, kotak pin)} yang tampil saat peta diam."""
        nama, label = self.kp.get("kota"), None
        if nama:
            if nama not in kota:
                raise ValueError("kartu_peta.kota %r tidak tampil di peta "
                                 "saat kamera diam" % nama)
            label, self.pin = kota[nama]
        else:
            c = self.ukuran
            self.pin = (c[0] / 2, c[1] / 2, c[0] / 2 + 1, c[1] / 2 + 1)
        best = None
        for i in range(len(SUSUT_PETA)):
            sprite, ai = self._bentuk(i)
            c = cari_tempat(sprite.size, self.pin, label, halangan,
                            garis_peta, self.ukuran)
            if c and (best is None or c[0] + HARGA_KECIL * i < best[0]):
                best = (c[0] + HARGA_KECIL * i, c[1], c[2], sprite, ai)
        if best:
            _n, self.kotak, self.garis, self.sprite, self.ai = best
            return self.kotak
        raise ValueError("kartu di peta: tidak ada sisi kosong tanpa "
                         "menutupi kota, jalan, pasukan, atau subtitle; "
                         "kurangi label di beat ini atau pakai "
                         "kartu-layar-penuh")

    def kotak_ai(self):
        x, y = self.kotak[:2]
        a = self.ai
        return [a[0] + x, a[1] + y, a[2] + x, a[3] + y]

    def bukaan(self, t):
        f = self.fase
        a, b = f["masuk"]
        c, d = f["keluar"]
        return halus((t - a) / (b - a)) * (1 - halus((t - c) / (d - c)))

    def tempel(self, frame, t):
        """PIL RGB peta -> PIL RGB dengan kartu pada detik t."""
        u = self.bukaan(t)
        if u <= 0.004:
            return frame
        im, S = frame.convert("RGBA"), 3
        f, k = self.fase, self.s
        if f["garis"]:
            a, b = f["garis"]
            v = halus((t - a) / (b - a)) * (
                1 - halus((t - f["keluar"][0]) / (KELUAR * 0.6)))
            if v > 0.004:
                self._garis(im, v, S)
        w, h = self.sprite.size
        z = 1 / (SKALA_MUNCUL + (1 - SKALA_MUNCUL) * u)
        spr = self.sprite
        if z > 1.0005:      # titik tetapnya pangkal garis, arah kota
            ox = self.garis[0][0] - self.kotak[0]
            oy = self.garis[0][1] - self.kotak[1]
            spr = spr.transform((w, h), Image.AFFINE,
                                (z, 0, ox * (1 - z), 0, z, oy * (1 - z)),
                                Image.BICUBIC)
        im.alpha_composite(_alfa(spr, min(1.0, u * 3)),
                           tuple(self.kotak[:2]))
        return im.convert("RGB")

    def _garis(self, im, v, S):
        """Garis tumbuh dari balik kartu ke titik kota, bercincin."""
        k, t = self.s, list(self.garis)
        n = math.dist(t[0], t[1])
        masuk = 0.3 * (self.kotak[2] - self.kotak[0])
        t[0] = (t[0][0] - (t[1][0] - t[0][0]) * masuk / n,
                t[0][1] - (t[1][1] - t[0][1]) * masuk / n)
        sisa, titik = v * _panjang(t), [t[0]]
        for p, q in zip(t, t[1:]):
            n = math.dist(p, q)
            r = min(1.0, sisa / n)
            titik.append((p[0] + (q[0] - p[0]) * r,
                          p[1] + (q[1] - p[1]) * r))
            sisa -= n
            if sisa <= 0:
                break
        p = self.pin
        R = (p[2] - p[0]) / 2 + 4 * k
        semua = titik + [(p[0] - 14, p[1] - 14), (p[2] + 14, p[3] + 14)]
        x0 = max(0, int(min(x for x, _y in semua)) - 14)
        y0 = max(0, int(min(y for _x, y in semua)) - 14)
        x1 = min(im.width, int(max(x for x, _y in semua)) + 15)
        y1 = min(im.height, int(max(y for _x, y in semua)) + 15)
        g = Image.new("RGBA", ((x1 - x0) * S, (y1 - y0) * S))
        d = ImageDraw.Draw(g)
        P = [((x - x0) * S, (y - y0) * S) for x, y in titik]
        for warna, lebar in ((KREM, 12), (GARIS_TUA, 6)):
            d.line(P, fill=warna + (255,), width=round(lebar * S * k),
                   joint="curve")
        if v > 0.97:
            cx = ((p[0] + p[2]) / 2 - x0) * S
            cy = ((p[1] + p[3]) / 2 - y0) * S
            for warna, tebal, r in ((KREM, 9, R + 2 * k),
                                    (GARIS_TUA, 5, R)):
                r *= S
                d.ellipse((cx - r, cy - r, cx + r, cy + r),
                          outline=warna + (255,), width=round(tebal * S * k))
        im.alpha_composite(g.resize((x1 - x0, y1 - y0), Image.LANCZOS),
                           (x0, y0))
