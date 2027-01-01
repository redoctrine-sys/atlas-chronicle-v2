"""Kartu subtitle terakhir tiap baris diperpanjang sampai ujung rekaman (syarat assembly_qc)."""
import json, sys
plan_path, vo_path = sys.argv[1], sys.argv[2]
m = json.load(open(plan_path, encoding="utf-8"))
dur = {u["id_baris"]: u["durasi_dtk"] for u in json.load(open(vo_path, encoding="utf-8"))["unit"]}
terakhir = {}
for b in m["beats"]:
    if b.get("subtitle_kartu") and len(b.get("baris") or []) == 1:
        terakhir[b["baris"][0]] = b
n = 0
for baris, b in terakhir.items():
    mulai = b.get("vo_mulai_detik")
    ujung = round(min((0.3 if mulai is None else mulai) + dur[baris], b["durasi_detik"]), 3)
    k = b["subtitle_kartu"][-1]
    if ujung > k["selesai_detik"]:
        k["selesai_detik"] = ujung
        n += 1
json.dump(m, open(plan_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ujung kartu diperpanjang:", n)
