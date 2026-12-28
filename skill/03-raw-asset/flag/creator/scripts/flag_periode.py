#!/usr/bin/env python3
"""Gate flag anakronistik beat periode 1251-1264 (episode 2).

Vonis Skipper 2026-12-28 18:42 WIB persis: "Perbaiki" (lane C
kategori 6 flag). Perpustakaan flag EU4 memuat 974 flag semua
era, termasuk negara modern/formable yang belum ada pada
1251-1264; tanpa gate, flag USA/Australia/Kanada/Meksiko bisa
masuk beat Baghdad dan lolos diam-diam. Aturan tertulis rumahnya
../flag-rules.md ("Flag anakronistik"); modul ini satu definisi
daftar tolak + ceknya, dipakai gate 04 shotplan_check dan gate
08 gate_aturan — jangan salin daftarnya ke checker lain.

Daftar tolak eksplisit di bawah = tag EU4 negara modern /
formable pasca-periode (berdiri/terbentuk sesudah 1264, atau
negara modern yang wilayahnya pada 1251-1264 milik pihak lain).
Polity yang sungguh ada pada 1251-1264 (England, France,
Portugal, Norway, Sweden, Scotland, Bulgaria, Serbia, Croatia,
Byzantium, Holy Roman Empire, Mamluks, Teutonic Order, dst)
TIDAK ditolak di sini; pihak periode tetap wajib aset pihak
persisnya (flag-rules: jangan substitusi), dan charge game
tetap bukan bukti lambang periode (verified-charge shield).
Menambah tag tolak = edit daftar ini + flag-rules.md paket sama.
"""
import re

PERIODE_AWAL, PERIODE_AKHIR = 1251, 1264

# tag EU4 -> nama negara modern/formable pasca-periode.
FLAG_TOLAK_PERIODE = {
    # Amerika / Oseania modern
    "USA": "United States", "AUS": "Australia",
    "CAN": "Canada", "MEX": "Mexico", "BRZ": "Brazil",
    "CHL": "Chile", "COL": "Colombia", "PEU": "Peru",
    "VNZ": "Venezuela", "PRG": "Paraguay", "CUB": "Cuba",
    "HAT": "Haiti", "CAM": "United Central America",
    "ALA": "Alaska", "CAL": "California", "TEX": "Texas",
    "LOU": "Louisiana", "FLO": "Florida", "QUE": "Quebec",
    "AOT": "Aotearoa", "NZL": "Zealandia",
    # Eropa modern/formable pasca-periode
    "GER": "Germany", "ITA": "Italy", "SPA": "Spain",
    "RUS": "Russia", "GBR": "Great Britain",
    "NED": "Netherlands", "AUH": "Austria-Hungary",
    "PRU": "Prussia", "GRE": "Greece", "SWI": "Switzerland",
    "RMN": "Romania", "ROM": "Roman Empire (formable)",
    # Timur Tengah / Asia pasca-periode
    "TUR": "Ottomans", "ISR": "Israel", "IRQ": "Iraq",
    "SYR": "Syria", "LEB": "Lebanon", "ARB": "Arabia",
    "PER": "Persia (formable)", "EGY": "Egypt (modern)",
    "AFG": "Afghanistan", "KOR": "Korea (formable)",
    "KHA": "Mongolia (modern)", "MUG": "Mughals",
    "MNG": "Ming", "QNG": "Qing", "YUA": "Yuan",
    "EIC": "East India Company",
}

# slug nama file / nilai party yang sama ditolak walau tanpa tag.
_SLUG_TOLAK = {
    "united-states", "usa", "australia", "canada", "mexico",
    "brazil", "chile", "colombia", "peru", "venezuela",
    "paraguay", "cuba", "haiti", "alaska", "california",
    "texas", "louisiana", "florida", "quebec", "aotearoa",
    "germany", "italy", "spain", "russia", "great-britain",
    "netherlands", "austria-hungary", "prussia", "greece",
    "switzerland", "romania", "ottomans", "ottoman", "israel",
    "iraq", "syria", "lebanon", "arabia", "afghanistan",
    "mughals", "ming", "qing", "yuan",
    "east-india-company", "united-central-america",
}

_RE_FILE_FLAG = re.compile(r"\b([A-Z0-9]{3})-([a-z0-9]+(?:-[a-z0-9]+)*)\.png\b")
_KUNCI_PARTY = {"party", "pihak", "negara", "coa_id", "unit_id"}


def _tahun(v):
    return v if isinstance(v, int) and not isinstance(v, bool) else None


def beat_periode(beat, header=None):
    """True bila beat ini beat periode 1251-1264.

    Tahun beat (tahun_layar/tahun) di dalam rentang = periode;
    tahun di luar rentang = bukan (episode lain tidak digate
    daftar ini). Tanpa tahun beat, header episode 2 / proyek
    1251-1264 = periode, supaya beat prolog tanpa tahun_layar
    tidak jadi celah. Tanpa bukti periode sama sekali = False
    (gate 08 memanggil dengan anggapan_periode=True karena
    gate itu gate episode Baghdad; lihat cek_flag_anakronistik).
    """
    if isinstance(beat, dict):
        for kunci in ("tahun_layar", "tahun", "year"):
            t = _tahun(beat.get(kunci))
            if t is not None:
                return PERIODE_AWAL <= t <= PERIODE_AKHIR
    if isinstance(header, dict):
        if header.get("episode") == 2:
            return True
        proyek = str(header.get("proyek") or header.get("blok") or "")
        if "1251" in proyek and "1264" in proyek:
            return True
    return False


def _kumpul_ref(v, kunci=None, keluar=None):
    """(tag, slug, teks) dari string ref-like di dalam beat.

    Hanya pola nama file flag <TAG>-<slug>.png dan nilai kunci
    party/pihak/negara yang dinilai; prosa VO/trigger yang
    menyebut nama negara modern tidak digate di sini.
    """
    if keluar is None:
        keluar = []
    if isinstance(v, str):
        for tag, slug in _RE_FILE_FLAG.findall(v):
            keluar.append((tag, slug, v))
        if kunci in _KUNCI_PARTY:
            slug = re.sub(r"[^a-z0-9]+", "-",
                          v.strip().lower()).strip("-")
            if slug in _SLUG_TOLAK or v.strip().upper() in FLAG_TOLAK_PERIODE:
                keluar.append((v.strip().upper(), slug, v))
    elif isinstance(v, dict):
        for k, x in v.items():
            _kumpul_ref(x, k, keluar)
    elif isinstance(v, (list, tuple)):
        for x in v:
            _kumpul_ref(x, kunci, keluar)
    return keluar


def cek_flag_anakronistik(beat, header=None, anggapan_periode=False):
    """Daftar pesan FAIL flag anakronistik di beat periode.

    Kosong = lolos (beat bukan periode, atau tidak ada flag
    tolak). anggapan_periode=True untuk gate 08: beat tanpa
    tahun/header di sana tetap beat episode Baghdad, jadi
    daftar tolak tetap berlaku; tahun beat di luar rentang
    tetap membebaskan.
    """
    if not isinstance(beat, dict):
        return []
    periode = beat_periode(beat, header)
    if not periode and anggapan_periode:
        t = None
        for kunci in ("tahun_layar", "tahun", "year"):
            t = _tahun(beat.get(kunci))
            if t is not None:
                break
        periode = t is None
    if not periode:
        return []
    fails, sudah = [], set()
    for tag, slug, teks in _kumpul_ref(beat):
        nama = FLAG_TOLAK_PERIODE.get(tag)
        if nama is None and slug in _SLUG_TOLAK:
            nama = slug
        if nama is None or (tag, slug) in sudah:
            continue
        sudah.add((tag, slug))
        fails.append(
            "flag anakronistik %s-%s.png (%s) di beat periode "
            "%d-%d: negara modern/formable pasca-periode belum "
            "ada, FAIL; pakai aset pihak periode persisnya "
            "(coa/flag exact party, flag-rules) atau tidak "
            "tampilkan flag pihak itu (vonis Skipper "
            "2026-12-28 18:42 \"Perbaiki\")"
            % (tag, slug, nama, PERIODE_AWAL, PERIODE_AKHIR))
    return fails
