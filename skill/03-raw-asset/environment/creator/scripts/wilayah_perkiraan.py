#!/usr/bin/env python3
"""Luas perkiraan pihak yang tidak punya poligon Cliopatria.

Keputusan pengguna 2026-12-31: wilayah yang batasnya tidak pasti tetap
di-wash, dengan perkiraan lokasi (mengganti "jangan karang mask").
Tiap pihak dinyatakan sebagai cincin jangkar bernama (kota, sungai,
laut) urut keliling, tahun berlakunya, dan rujukan untuk dicek. Ini
PERKIRAAN, bukan batas negara: mask-nya ditandai `perkiraan`, dipotong
ke darat, tepinya lembut, dan digambar tint saja tanpa border.

Jangkar boleh punya tahun (dari, sampai). Riset 2026-12-31:
dari-muse/riset-wilayah/jangkar-riset.tsv (repo titipan); putusannya atas
"armenia" menilai Armenia Kilikia, padahal di sini Armenia Raya (Kilikia
bernama "cilicia" dan memakai poligon Cliopatria), jadi titiknya tetap.
Riset kedua (jangkar-riset-2.tsv) menilainya sebagai Armenia Raya: tak
ada yang TIDAK; 7 titik Kilikia-nya YA.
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
        ("utara Aral", 61.0, 47.0), ("Urgench", 59.6, 42.3, (1251, 1262)),
        ("Mangyshlak", 51.5, 44.0), ("muara Volga", 48.0, 46.0),
        ("Derbent", 48.3, 42.1), ("kaki Kaukasus", 44.7, 43.3),
        ("Taman", 37.0, 45.2), ("Krimea", 34.0, 44.7),
        ("Perekop", 33.6, 46.2)]),
    "ilkhanate": _e((1260, 1265), "Ilkhanate", [
        ("Kura", 45.0, 41.3), ("Baku", 49.8, 40.6), ("Gorgan", 54.4, 37.4),
        ("Merv", 62.2, 37.7), ("Balkh", 66.9, 36.9),
        ("Kerman", 57.08, 30.29),
        ("Hormuz", 56.4, 27.2), ("Basra", 47.8, 30.5),
        ("Anbar (Efrat)", 43.72, 33.37), ("Jazira", 40.5, 36.8),
        ("Erzurum", 41.3, 39.9)]),
    "chagatai": _e((1260, 1266), "Chagatai_Khanate", [
        ("Danau Balkhash", 74.0, 46.5), ("Almaliq", 80.6, 44.1),
        ("Kashgar", 76.0, 39.47),
        ("Badakhshan", 70.5, 37.2), ("Amu Darya", 66.9, 37.3),
        ("Bukhara", 63.8, 39.8), ("Syr Darya", 68.0, 43.3)]),
    "nizari": _e((1251, 1257), "Nizari_Ismaili_state", [
        ("Rudbar barat", 49.3, 36.95), ("Alamut utara", 50.6, 36.75),
        ("Alamut", 50.59, 36.45), ("Lamasar", 50.23, 36.55)], [
        ("Girdkuh barat", 53.7, 36.35), ("Girdkuh utara", 54.16, 36.35),
        ("Girdkuh timur", 54.4, 36.35, (1251, 1256)),
        ("Girdkuh", 54.16, 36.16), ("Semnan timur", 53.6, 35.95, (1251, 1256))], [
        ("Turshiz", 58.3, 35.2, (1251, 1256)), ("Qa'in", 59.18, 33.73, (1251, 1256)),
        ("Birjand", 59.22, 32.87, (1251, 1256)),
        ("Tabas", 57.0, 33.4, (1251, 1256))]),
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
        ("Nemunas", 22.6, 55.15)]),
    "georgia": _e((1251, 1264), "Kingdom_of_Georgia", [
        ("Sukhumi", 40.9, 43.1), ("Mestia", 42.73, 43.04),
        ("Darial", 44.6, 42.7), ("Kakheti timur", 46.7, 41.5),
        ("Sighnaghi", 45.92, 41.62), ("Akhalkalaki", 43.49, 41.41),
        ("Akhaltsikhe", 42.98, 41.64), ("Batumi", 41.5, 41.5)]),
    "armenia": _e((1251, 1264), "Greater_Armenia", [
        ("Erzurum", 41.3, 40.0), ("Ani", 43.6, 40.7),
        ("Danau Sevan", 45.5, 40.4), ("Syunik", 46.5, 39.2),
        ("Julfa", 45.6, 38.9), ("timur Danau Van", 44.2, 38.4),
        ("selatan Van", 42.8, 38.0), ("Mush", 41.3, 38.8)]),
    "bengal": _e((1251, 1264), "Lakhnauti", [
        ("Rajmahal", 87.84, 25.05), ("utara Gaur", 88.2, 26.5),
        ("Dinajpur", 88.63, 25.63), ("Rajshahi", 88.6, 24.37),
        ("Mandaran", 87.78, 22.88, (1255, 1264)), ("Birbhum", 87.2, 23.6)]),
    "kamarupa": _e((1251, 1264), "Kamarupa", [
        ("Kamatapur", 89.45, 26.32), ("Bongaigaon", 90.56, 26.48),
        ("kaki Bhutan", 91.0, 26.8), ("Kamarupanagara", 91.73, 26.19),
        ("Goalpara", 90.62, 26.17), ("Dhubri", 89.9, 26.02)]),
    "galicia": _e((1251, 1264), "Kingdom_of_Galicia%E2%80%93Volhynia", [
        ("Przemysl", 22.6, 49.8), ("Chelm", 23.3, 51.2),
        ("Brest", 23.7, 52.2), ("Pripyat", 26.0, 51.8),
        ("Kremenets", 25.73, 50.1), ("Dniester", 26.3, 48.6),
        ("Karpatia", 24.0, 48.4)]),
    "poland": _e((1251, 1264), "History_of_Poland_during_the_Piast_dynasty", [
        ("Glogow (Oder)", 16.08, 51.66), ("Poznan", 16.8, 52.9), ("Kujawy", 18.7, 53.1),
        ("Mazovia", 21.0, 52.9), ("Lublin", 22.7, 51.3),
        ("Sandomierz", 21.9, 50.4), ("Karpatia", 20.0, 49.3),
        ("Silesia", 16.8, 50.3), ("Legnica", 15.5, 51.2)]),
    "yuan": _e((1260, 1264), "Yuan_dynasty", [
        ("Altai", 89.0, 48.0), ("selatan Baikal", 106.0, 51.0),
        ("Manchuria utara", 124.0, 49.5), ("Liaodong", 124.5, 40.5),
        ("Shandong", 122.5, 37.2), ("Xuzhou", 117.19, 34.27),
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
        ("barat daya", 126.3, 34.4), ("Ganghwa", 126.3, 37.6)]),
}


def fitur(cid, tahun):
    """Fitur GeoJSON perkiraan untuk pihak+tahun; None bila tidak ada."""
    e = PERKIRAAN.get(cid)
    if not e or not e["tahun"][0] <= tahun <= e["tahun"][1]:
        return None
    cincin = [[j for j in c if len(j) < 4 or j[3][0] <= tahun <= j[3][1]]
              for c in e["cincin"]]
    cincin = [c for c in cincin if len(c) >= 3]
    ring = [[[[j[1], j[2]] for j in c] + [[c[0][1], c[0][2]]]]
            for c in cincin]
    return {"type": "Feature",
            "properties": {
                "Name": "perkiraan " + cid, "Type": "POLITY",
                "FromYear": e["tahun"][0], "ToYear": e["tahun"][1],
                "perkiraan": True, "rujukan": e["rujukan"],
                "jangkar": [j[0] for c in cincin for j in c]},
            "geometry": {"type": "MultiPolygon", "coordinates": ring}}
