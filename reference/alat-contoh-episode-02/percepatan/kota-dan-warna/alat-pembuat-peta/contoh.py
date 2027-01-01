"""contoh.py : shot plan satu beat gaya B5-03 untuk wilayah lain (hanya contoh)."""
import json,copy,glob,sys,importlib,os
S="/home/user/atlas-chronicle-v2/skill/"; R=S+"03-raw-asset/environment/result/"
P=S+"04-shot-plan/story-and-shots/result/shot-manifest/20261229-baghdad-story-and-shots-shot-manifest-blok05-v1.4.0.json"
K=json.load(open(glob.glob(R+"kota/*fakta-peta.json")[0]))
SP=(120,64,40,24,12)
def pan(w,s):
    n=[x for x in glob.glob(R+"base-map/*-%s-environment-base-map-panel-dem-span%d-uji.meta.json"%(w,s))][0]
    j=json.load(open(n)); b="base-map/"+os.path.basename(n)[:-10]
    return j,b
def buat(c,out):
    d=json.load(open(P)); b=copy.deepcopy([x for x in d["beats"] if x["kode"]=="B5-03"][0])
    w=c["wilayah"]; pus=K["kota"][c["subjek"]]["lonlat"] if "pusat" not in c else c["pusat"]
    world=b["panel"][0]; world["anchor_lonlat"]=pus; p=[] if pus[1]>41.5 else [world]; akhir=c.get("span",24)
    km={120:5801,64:3827,40:2804,24:2000,12:1116}
    for s in SP:
        if s<akhir: break
        j,n=pan(w,s)
        p.append({"base_ref":n+".png","bbox":j["bbox"],"span_deg":s,"frame_km":km[s],"frame_km_panel":j["frame_km_panel"],"anchor_lonlat":pus,"proyeksi":"mercator","lebar_px":j["panel_px"][0],"resep":"palet-v4","sungai_ref":n+"-sungai-alpha.png"})
    b["panel"]=p; b["frame_km"]=km[akhir]; b["kanvas"]={"id":w,"frame_km":km[akhir]}; b["zoom"]["ke_km"]=km[akhir]
    b["vo"]=c["vo"]; b["tahun_layar"]=c["tahun"]; b["pusat"]=c["subjek"]
    q=b["zoom"]; q["kata_pemicu"]=c["kata"]; 
    lab=[]; pin=[]; T={"penting":("besar",58),"cerita":("sedang",30),"tambahan":("kecil",22)}
    for x in c["pihak"]:
        l=copy.deepcopy(b["labels"][0]); l["teks"]=x["teks"]; l["lonlat"]=x["lonlat"]; bn=l["banner_nama"]
        sh=x.get("shield",x["id"]); bn.update(party=x["id"],coa_id="shield-%s-flag-coa"%sh,coa_ref="20261226-baghdad-shield-%s-flag-coa-alpha.png"%sh,line=x["rgb"],lebar_px=x.get("lebar",270)); bn.pop("celah_layer",None); bn["sumber_coa"]="flag" if x["id"] in ("mamluk","teutonic") else "coa"
        lab.append(l)
    for n,lo in c["sungai"].items(): lab.append({"kelas":"sungai","teks":n+" R.","lonlat":lo,"set":"bersama"})
    for n,si in c["kota"].items():
        e=K["kota"][n]; pr=e["peran"]; u,t=T["penting" if n==c["subjek"] else "cerita" if pr=="penting" else pr]
        v=dict(lonlat=e["lonlat"],set="bersama",gelombang="regional",bertahan=True)
        lab.append(dict(kelas="kota-"+pr,teks=n,sisi_label=si,**v)); pin.append(dict(aset_ref="20261226-umum-city-pin-pin-kota-bulat-generatif-alpha-%s.png"%u,teks=n,tinggi=t,kelas="kota-"+pr,**v))
    b["labels"]=lab; b["pin"]=pin; b.pop("jalan",None)
    D=b["data_blok"]; D.update(subjek_kota=c["subjek"],kota_regional=[n for n in c["kota"] if n!=c["subjek"]],kota_lokal=[],label_wilayah_wajib=[x["teks"] for x in c["pihak"]],label_wilayah_koordinat={x["teks"]:x["lonlat"] for x in c["pihak"]},sungai_wajib=[],wilayah=w,jalan_tidak_ada="belum ada sumber jalan wilayah ini"); D.pop("sumber_jalan",None); D["hindari_batas"]=True
    mr=[];ws=[]
    for x in c["pihak"]:
        if not x.get("mask"): continue
        f=lambda pp: "mask/20261229-baghdad-environment-mask-%s-mercator-%s.png"%(x["mask"],pp)
        ada=lambda f_: f_ if os.path.exists(R+f_) else None
        pr=([] if pus[1]>41.5 else [f("baghdad-world-mercator-uji")])+[f("%s-span%d-uji"%(w,s)) for s in SP if s>=akhir]
        assert all(map(ada,pr)),[a for a in pr if not ada(a)]
        mr.append({"negara":x["id"],"ref":pr[-1],"tahun":x.get("th",1258),"kata_pemicu_wash":x["kata"],"mask_panel_ref":pr})
        v=copy.deepcopy(b["deklarasi_warna"]["wash"][0]); v.update(negara=x["id"],rgb=x["rgb"]); v.update({k:c["tahan"] for k in ["hilang_setelah_detik"] if "tahan" in c}); ws.append(v)
    b["mask_ref"]=mr; b["deklarasi_warna"]["wash"]=ws; b["mask"]=b["negara_vo"]=[m["negara"] for m in mr]
    b["identitas_pihak"]=[{"pihak":m["negara"],"cara":"banner-nama","alasan":"contoh"} for m in mr]
    b["furniture"]=[x for x in b["furniture"] if x!="road"]; b["landmark_terrain"]=[]
    b["durasi_detik"]=c.get("dur",8.4); b["aset_ref"]=[]; b["efek"]=[]; b["subtitle_kartu"]=[{"teks":c["sub"],"mulai_detik":.3,"selesai_detik":c.get("dur",8.4)-.4}]
    d["beats"]=[b]; d["baris_wajib"]=[]; d.pop("vo_manifest",None)
    json.dump(d,open(out,"w"),indent=1,ensure_ascii=False)
if __name__=="__main__":
    import contoh_data; buat(getattr(contoh_data,sys.argv[1]),sys.argv[2])
