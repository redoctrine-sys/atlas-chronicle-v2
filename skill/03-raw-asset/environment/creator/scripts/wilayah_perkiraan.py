#!/usr/bin/env python3
"""Luas perkiraan pihak yang tidak punya poligon Cliopatria.

Keputusan pengguna 2026-12-31: wilayah yang batasnya tidak pasti tetap
di-wash, dengan perkiraan lokasi (mengganti "jangan karang mask").
Tiap pihak dinyatakan sebagai cincin jangkar bernama (kota, sungai,
laut) urut keliling, tahun berlakunya, dan rujukan untuk dicek. Ini
PERKIRAAN, bukan batas negara: mask-nya ditandai `perkiraan`, dipotong
ke darat, tepinya lembut, dan digambar tint saja tanpa border.

Status jangkar (dicek 2026-12-31 ke Wikipedia bahasa Inggris, bukan ke
atlas): sebagian titik terkonfirmasi, sebagian hanya sewilayah atau
belum terkonfirmasi; tiap titik tetap PERKIRAAN. Pihak yang punya poligon Cliopatria pada tahun itu
selalu memakai poligonnya, bukan tabel ini.
"""
_W = "https://en.wikipedia.org/wiki/"


def _e(tahun, artikel, *cincin):
    return {"tahun": tahun, "rujukan": _W + artikel,
            "cincin": [list(c) for c in cincin]}


PERKIRAAN = {
    "golden-horde": _e((1251, 1266), "Golden_Horde", [
        ("muara Dniester", 30.3, 46.2), ("stepa selatan Kyiv", 31.0, 49.3),
        ("Don atas", 39.2, 51.7), ("Bolghar", 49.1, 55.0),
        ("Ural selatan", 58.0, 54.0), ("Sungai Ishim", 68.0, 53.0),
        ("utara Aral", 61.0, 47.0), ("Urgench", 59.6, 42.3),
        ("Mangyshlak", 51.5, 44.0), ("muara Volga", 48.0, 46.0),
        ("Derbent", 48.3, 42.1), ("kaki Kaukasus", 44.7, 43.3),
        ("Taman", 37.0, 45.2), ("Krimea", 34.0, 44.7),
        ("Perekop", 33.6, 46.2)]),
    "ilkhanate": _e((1260, 1265), "Ilkhanate", [
        ("Kura", 45.0, 41.3), ("Baku", 49.8, 40.6), ("Gorgan", 54.4, 37.4),
        ("Merv", 62.2, 37.7), ("Balkh", 66.9, 36.9),
        ("Kandahar", 65.7, 31.6), ("Makran", 62.0, 25.3),
        ("Hormuz", 56.4, 27.2), ("Basra", 47.8, 30.5),
        ("Baghdad barat", 42.5, 32.5), ("Jazira", 40.5, 36.8),
        ("Erzurum", 41.3, 39.9)]),
    "chagatai": _e((1260, 1266), "Chagatai_Khanate", [
        ("Danau Balkhash", 74.0, 46.5), ("Almaliq", 80.6, 44.1),
        ("Turfan barat", 86.0, 43.0), ("Kashgar", 76.0, 39.47),
        ("Badakhshan", 70.5, 37.2), ("Amu Darya", 66.9, 37.3),
        ("Bukhara", 63.8, 39.8), ("Syr Darya", 68.0, 43.3)]),
    "nizari": _e((1251, 1257), "Nizari_Ismaili_state", [
        ("Rudbar barat", 49.3, 36.95), ("Alamut utara", 50.6, 36.75),
        ("Alburz timur", 51.4, 36.3), ("Qazvin utara", 49.9, 36.25)], [
        ("Girdkuh barat", 53.7, 36.35), ("Girdkuh timur", 54.4, 36.35),
        ("Damghan", 54.3, 36.0), ("Semnan timur", 53.6, 35.95)], [
        ("Turshiz", 58.3, 35.2), ("Qa'in", 59.18, 33.73),
        ("Birjand", 59.22, 32.87), ("Tabas", 57.0, 33.4)]),
    "novgorod": _e((1251, 1264), "Novgorod_Republic", [
        ("Pskov", 28.0, 57.6), ("Narva", 28.2, 59.4), ("Neva", 30.3, 60.2),
        ("Danau Onega", 35.0, 62.5), ("Laut Putih", 36.0, 64.6),
        ("Dvina Utara", 42.0, 64.6), ("Pechora", 56.0, 66.0),
        ("Ural", 58.0, 62.0), ("Vyatka", 49.66, 58.6),
        ("Vologda", 39.9, 59.4), ("Torzhok", 35.0, 57.0),
        ("Velikiye Luki", 30.5, 56.3)]),
    "samogitia": _e((1251, 1264), "Samogitia", [
        ("Palanga", 21.0, 56.0), ("Mazeikiai", 22.3, 56.3),
        ("Siauliai", 23.3, 56.0), ("Kedainiai", 23.8, 55.3),
        ("Nemunas", 22.6, 55.1), ("delta Nemunas", 21.3, 55.4)]),
    "georgia": _e((1251, 1264), "Kingdom_of_Georgia", [
        ("Sukhumi", 40.9, 43.1), ("Elbrus", 42.5, 43.2),
        ("Darial", 44.6, 42.7), ("Kakheti timur", 46.7, 41.5),
        ("Ganja", 46.3, 40.7), ("Danau Sevan", 45.0, 40.6),
        ("Kars utara", 43.0, 41.0), ("Batumi", 41.5, 41.5)]),
    "armenia": _e((1251, 1264), "Greater_Armenia", [
        ("Erzurum", 41.3, 40.0), ("Ani", 43.6, 40.7),
        ("Danau Sevan", 45.5, 40.4), ("Syunik", 46.5, 39.2),
        ("Julfa", 45.6, 38.9), ("timur Danau Van", 44.2, 38.4),
        ("selatan Van", 42.8, 38.0), ("Mush", 41.3, 38.8)]),
    "bengal": _e((1251, 1264), "Lakhnauti", [
        ("Rajmahal", 87.84, 25.05), ("utara Gaur", 88.2, 26.5),
        ("Rangpur", 89.6, 25.9), ("Meghna", 90.5, 24.2),
        ("delta", 89.4, 22.2), ("muara Hooghly", 88.0, 21.9),
        ("Birbhum", 87.2, 23.6)]),
    "kamarupa": _e((1251, 1264), "Kamarupa", [
        ("Dhubri", 89.9, 26.2), ("kaki Bhutan", 91.0, 26.8),
        ("Tezpur utara", 93.0, 27.1), ("Sadiya", 95.6, 27.9),
        ("Patkai", 95.0, 27.0), ("Dimapur", 93.5, 25.9),
        ("Meghalaya", 91.0, 25.7)]),
    "galicia": _e((1251, 1264), "Kingdom_of_Galicia%E2%80%93Volhynia", [
        ("Przemysl", 22.6, 49.8), ("Chelm", 23.3, 51.2),
        ("Brest", 23.7, 52.2), ("Pripyat", 26.0, 51.8),
        ("Kremenets", 25.73, 50.1), ("Dniester", 26.3, 48.6),
        ("Karpatia", 24.0, 48.4)]),
    "poland": _e((1251, 1264), "History_of_Poland_during_the_Piast_dynasty", [
        ("Oder", 14.8, 52.3), ("Poznan", 16.8, 52.9), ("Kujawy", 18.7, 53.1),
        ("Mazovia", 21.0, 52.9), ("Lublin", 22.7, 51.3),
        ("Sandomierz", 21.9, 50.4), ("Karpatia", 20.0, 49.3),
        ("Silesia", 16.8, 50.3), ("Legnica", 15.5, 51.2)]),
    "yuan": _e((1260, 1264), "Yuan_dynasty", [
        ("Altai", 89.0, 48.0), ("selatan Baikal", 106.0, 51.0),
        ("Manchuria utara", 124.0, 49.5), ("Liaodong", 124.5, 40.5),
        ("Shandong", 122.5, 37.2), ("Sungai Huai", 117.5, 32.8),
        ("Qinling", 107.0, 33.6), ("Gansu", 98.0, 39.5),
        ("Dzungaria", 91.0, 44.5)]),
    "ayyubid": _e((1251, 1260), "An-Nasir_Yusuf", [
        ("timur Antiokhia", 36.6, 36.4), ("utara Aleppo", 37.6, 36.9),
        ("Harran", 39.3, 37.0), ("Khabur", 40.6, 36.0),
        ("Efrat", 40.4, 34.7), ("gurun Suriah", 38.0, 33.0),
        ("Hauran", 36.4, 32.3), ("Yordan", 35.6, 32.7),
        ("Homs", 36.4, 34.7)]),
    "goryeo": _e((1260, 1264), "Goryeo", [
        ("muara Yalu", 124.4, 40.0), ("batas Ssangseong (Tokwon)", 127.4, 39.1),
        ("pantai timur", 129.4, 37.8), ("Busan", 129.3, 35.1),
        ("barat daya", 126.3, 34.4), ("Ganghwa", 126.3, 37.6),
        ("Teluk Korea", 124.7, 38.2)]),
}


def fitur(cid, tahun):
    """Fitur GeoJSON perkiraan untuk pihak+tahun; None bila tidak ada."""
    e = PERKIRAAN.get(cid)
    if not e or not e["tahun"][0] <= tahun <= e["tahun"][1]:
        return None
    ring = [[[[lon, lat] for _n, lon, lat in c]
             + [[c[0][1], c[0][2]]]] for c in e["cincin"]]
    return {"type": "Feature",
            "properties": {
                "Name": "perkiraan " + cid, "Type": "POLITY",
                "FromYear": e["tahun"][0], "ToYear": e["tahun"][1],
                "perkiraan": True, "rujukan": e["rujukan"],
                "jangkar": [n for c in e["cincin"] for n, _lo, _la in c]},
            "geometry": {"type": "MultiPolygon", "coordinates": ring}}
