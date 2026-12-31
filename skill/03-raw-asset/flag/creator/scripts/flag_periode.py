#!/usr/bin/env python3
"""Gate flag anakronistik beat periode (tahun <=1264).

2026-12-29 (review Opus T10): rentang periode dibaca dari
header plan/data episode, bukan konstanta episode Baghdad.
Paragraf riwayat di bawah soal "episode 2" SUPERSEDED oleh
beat_periode().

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
Review Sonnet ulang R4 (2026-12-28): episode 2 digate semua
tahun <=1264 (kilas balik ikut), slug egypt/korea/mongolia/
persia ditolak, ref tanpa .png ditolak, wash negara wilayah/
periode Syria/Iraq/Arabia/Rus lolos (hanya ref flag ditolak).
"""
import os
import re
import sys

# Tahun terakhir daftar tolak di bawah sahih: semua entri belum
# ada pada/sebelum tahun ini. Ini batas DAFTAR, bukan rentang
# episode; rentang episode dibaca dari header plan
# (tahun_episode) atau data episode (rentang_episode).
BATAS_DAFTAR = 1264

sys.path.insert(0, os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..",
    "rel-timeline", "creator", "scripts")))
import episode_data  # noqa: E402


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
    # Review Sonnet ulang R4 (2026-12-28): slug party ini lolos
    # walau tag-nya (EGY/KOR/KHA/PER) sudah di daftar tolak.
    "egypt", "korea", "mongolia", "persia",
}
# Nama wilayah/entitas periode: sebagai wash negara LOLOS
# (Syria/Iraq/Arabia label wilayah wajib prolog, Rus entitas
# periode); hanya ref flag-nya (SYR-syria.png dst) ditolak.
# Di luar konteks wash, nilai party/pihak/negara nama ini
# tetap ditolak seperti slug modern lain.
_SLUG_WILAYAH_WASH = {"syria", "iraq", "arabia", "rus"}
_KUNCI_KONTEKS_WASH = ("wash", "deklarasi_warna", "mask")

# Ekstensi TIDAK wajib (R4): ref "USA-united-states" tanpa
# ".png" sama anakronistiknya dengan nama file lengkap.
_RE_FILE_FLAG = re.compile(r"\b([A-Z0-9]{3})-([a-z0-9]+(?:-[a-z0-9]+)*)\b")
_KUNCI_PARTY = {"party", "pihak", "negara", "coa_id", "unit_id"}


def _tahun(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return v
    if isinstance(v, str) and v.strip().isdigit():
        return int(v.strip())
    return None


def _tahun_beat(beat):
    if isinstance(beat, dict):
        for kunci in ("tahun_layar", "tahun", "year"):
            t = _tahun(beat.get(kunci))
            if t is not None:
                return t
    return None


def rentang_episode(beat, header=None):
    """[awal, akhir] episode: header.tahun_episode, lalu data
    episode (rel-timeline/data, nomor/episode_id header atau
    beat); None bila tidak dinyatakan di mana pun."""
    for sumber in (header, beat):
        if not isinstance(sumber, dict):
            continue
        th = sumber.get("tahun_episode")
        if isinstance(th, list) and len(th) == 2 \
                and all(_tahun(x) is not None for x in th):
            return [_tahun(x) for x in th]
    for sumber in (header, beat):
        if isinstance(sumber, dict):
            data, _galat = episode_data.cari(sumber)
            if data:
                return data["tahun"]
    return None


def beat_periode(beat, header=None):
    """True bila beat ini digate daftar tolak flag.

    Beat bertahun <= BATAS_DAFTAR digate di episode mana pun
    (termasuk kilas balik, dan episode 1204); tahun sesudahnya
    bebas. Pengecualian: header episode 1 legacy tanpa
    tahun_episode tidak digate. Beat tanpa tahun digate bila
    rentang episodenya (rentang_episode) berakhir
    <= BATAS_DAFTAR.
    """
    t = _tahun_beat(beat)
    rentang = rentang_episode(beat, header)
    if t is not None:
        if rentang is None and isinstance(header, dict) \
                and header.get("episode") == 1:
            return False
        return t <= BATAS_DAFTAR
    return rentang is not None and rentang[1] <= BATAS_DAFTAR


def _kumpul_ref(v, kunci=None, keluar=None, konteks_wash=False):
    """(tag, slug, teks) dari string ref-like di dalam beat.

    Hanya pola ref flag <TAG>-<slug> (ekstensi .png tidak
    wajib, R4) dan nilai kunci party/pihak/negara yang
    dinilai; prosa VO/trigger yang menyebut nama negara
    modern tidak digate di sini. Pengecualian wash (R4):
    negara wash/mask bernama wilayah/periode (Syria, Iraq,
    Arabia, Rus) bukan ref flag, jadi lolos; ref flag-nya
    (SYR-syria.png) tetap tertangkap pola file di konteks
    mana pun, dan nama modern lain di wash tetap ditolak.
    """
    if keluar is None:
        keluar = []
    if isinstance(v, str):
        for tag, slug in _RE_FILE_FLAG.findall(v):
            keluar.append((tag, slug, v))
        if kunci in _KUNCI_PARTY:
            slug = re.sub(r"[^a-z0-9]+", "-",
                          v.strip().lower()).strip("-")
            if konteks_wash and slug in _SLUG_WILAYAH_WASH:
                pass  # wash wilayah/periode, bukan flag (R4)
            elif slug in _SLUG_TOLAK or v.strip().upper() in FLAG_TOLAK_PERIODE:
                keluar.append((v.strip().upper(), slug, v))
    elif isinstance(v, dict):
        for k, x in v.items():
            ks = str(k).lower()
            if ks in ("wash_rencana", "wash_dibuang"):
                continue  # catatan yang TIDAK digambar, bukan flag
            _kumpul_ref(x, k, keluar, konteks_wash or any(
                c in ks for c in _KUNCI_KONTEKS_WASH))
    elif isinstance(v, (list, tuple)):
        for x in v:
            _kumpul_ref(x, kunci, keluar, konteks_wash)
    return keluar


def cek_flag_anakronistik(beat, header=None, anggapan_periode=False):
    """Daftar pesan FAIL flag anakronistik di beat periode.

    Kosong = lolos (beat bukan periode, atau tidak ada flag
    tolak). anggapan_periode=True untuk gate 08: beat di sana
    tetap beat episode Baghdad, jadi daftar tolak berlaku
    untuk semua tahun <=1264 (R4, termasuk kilas balik) dan
    beat tanpa tahun; hanya tahun >1264 yang membebaskan.
    """
    if not isinstance(beat, dict):
        return []
    periode = beat_periode(beat, header)
    if not periode and anggapan_periode:
        t = _tahun_beat(beat)
        periode = t is None or t <= BATAS_DAFTAR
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
            "flag anakronistik %s-%s (%s) di beat periode "
            "tahun <=%d: negara modern/formable pasca-periode belum "
            "ada, FAIL; pakai aset pihak periode persisnya "
            "(coa/flag exact party, flag-rules) atau tidak "
            "tampilkan flag pihak itu (vonis Skipper "
            "2026-12-28 18:42 \"Perbaiki\")"
            % (tag, slug, nama, BATAS_DAFTAR))
    return fails
