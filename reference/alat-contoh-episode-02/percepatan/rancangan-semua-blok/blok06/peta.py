import json,pathlib
B=pathlib.Path(__file__).parent
a=lambda i,b,e,k,al:{"id":i,"baris":b,"emosi":e,"kekuatan":k,"alasan":al}
p={"skema":"peta-suara/1","episode":2,"blok":6,"versi":"uji-1","status":"UJI",
"adegan":[a("E6-1",[1,2,3],"muram, dingin",2,"lapar di London"),
 a("E6-2",[4,5,6,7,8,9,10],"tenang, licik",2,"mahkota dan uang"),
 a("E6-3",[11,12,13],"tenang, waspada",2,"Sisilia dan Manfred"),
 a("E6-4",[14],"hening",0,"pindah ke Acre"),
 a("E6-5",[15,16],"tegang, berat",4,"Venesia lawan Genoa"),
 a("E6-6",[17,18,19,20],"jauh, menunggu",2,"Alfonso dan Salé")],
"musik":[{"id":"M1","aset":"bgm07","adegan":["E6-1","E6-2","E6-3"],"mulai":"BLOK","selesai":"B6-09a@akhir+0.6","masuk_s":1.5,"keluar_s":3.0,"frasa":"dari awal lagu","lengkung":[{"titik":"BLOK","lu":0},{"titik":"B6-09a@akhir","lu":0}]},
 {"id":"M2","aset":"bgm03","adegan":["E6-5","E6-6"],"mulai":"B6-10@akhir","selesai":"BLOK@akhir","masuk_s":2.0,"keluar_s":3.0,"frasa":"dari awal lagu","lengkung":[{"titik":"B6-10@akhir","lu":0},{"titik":"B6-15@akhir","lu":0}]}],
"ambience":[],"ruang":None,"sfx":[],
"hening":[{"id":"H1","mulai":"B6-10@In+0.0","selesai":"B6-10@akhir-0.2","alasan":"rencana musik blok 6: hening di kalimat B6-10"}],
"vonis":"belum ada","catatan_kerja":{"siapa":"Claude Sonnet (uji)","diminta":"render uji blok 6","cara":"RENCANA-MUSIK blok 6"}}
json.dump(p,open(B/"peta-suara-blok06-uji.json","w",encoding="utf-8"),ensure_ascii=False,indent=1)
