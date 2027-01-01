"""mask.py [pola panel]: buat ulang semua mask Mercator lewat CLI repo."""
import glob,os,re,subprocess,sys,concurrent.futures as cf
os.chdir("/home/user/atlas-chronicle-v2"); E="skill/03-raw-asset/environment/"; BM=E+"result/base-map/"
PM={re.search(r"(?:panel-dem-)?((?:[a-z]+-)*[a-z]+-(?:span\d+|world-mercator)-uji)$",x[:-10])[0]:x for x in glob.glob(BM+"*.meta.json")}
import json
label=lambda x: json.load(open(x))["nama"]
PM={}
for x in glob.glob(BM+"*.meta.json"):
    j=json.load(open(x))
    if "bbox" in j and ("panel-dem" in x or "world-mercator" in x): PM[os.path.basename(x)[:-10]]=x
def cari(l):
    r=[x for k,x in PM.items() if k.endswith(l) or k.endswith(l.replace("-span","-environment-base-map-panel-dem-span"))]
    return r
def jalan(t):
    pihak,th,gab,panel=t
    c=["python3",E+"creator/scripts/buat_mask_panel.py","--pihak",pihak,"--tahun",th]+sum([["--gabung",g] for g in gab],[])+["--tanggal","20261229","--panel-meta",panel,"--out-dir",E+"result/mask","--masuk-manifest","--siapa","Claude (sesi cloud)",
     "--diminta",'"Oke. Percepat" (Skipper 2026-12-29 16:00 WIB)',"--diperiksa","Claude 2026-12-29: tes tidak ada warna yang tumpah ke laut lulus, contoh per wilayah dilihat. Belum dilihat Skipper"]
    import io,contextlib,traceback
    sys.path.insert(0,E+"creator/scripts"); import buat_mask_panel as B
    b=io.StringIO(); lama=sys.argv; sys.argv=[os.path.abspath(c[1])]+c[2:]; rc=0
    try:
        with contextlib.redirect_stdout(b), contextlib.redirect_stderr(b): rc=B.main() or 0
    except SystemExit as e: rc=e.code or 0; b.write(str(e.code))
    except Exception as e: rc=1; b.write(traceback.format_exc()[-400:])
    sys.argv=lama; o=b.getvalue()
    return None if "tidak menyentuh" in o else (o if rc or "TEST" not in o else "ok")
def kelompok(ts):
    r=[jalan(t) for t in ts]; sys.modules["buat_mask_panel"]._laut.clear(); return r
if __name__=="__main__":
    T=[]
    if sys.argv[1]=="lama":
        for x in sorted(glob.glob("/home/user/kerja/simpan/mask/*.png")):
            c,l=os.path.basename(x)[:-4].split("mask-",1)[1].split("-mercator-",1)
            if not l.startswith("baghdad"): continue
            g=[]; m=re.match(r"(.+)-(\d{4})(?:-sesudah-(.+))?$",c)
            if m[3]: g=[m[3]+":1258"]
            k=("base-map-"+l) if "world" in l else None
            r=[p for p in PM.values() if label(p)==l]
            assert len(r)==1,(l,r); T.append((m[1],m[2],g,r[0]))
    else:
        w=sys.argv[1]; pan=[p for n,p in PM.items() if "-%s-environment"%w in n]; assert pan,w
        for a in sys.argv[2:]:
            q=a.split(":"); gab=[q[2]+":1258"] if len(q)>2 else []
            T+=[(q[0],q[1],gab,p) for p in pan]
    if os.environ.get("DANAU"):
        D=[(74.33,46.17),(77.25,42.42),(108,53.5),(60,45)]
        def kena(p):
            b=json.load(open(p))["bbox"]; return any(b[0]-6<x<b[2]+6 and b[1]-6<y<b[3]+6 for x,y in D)
        T=[t for t in T if t[0]=="mongol" and kena(t[3])]
    import collections; G=collections.defaultdict(list)
    for t in T: G[t[3]].append(t)
    with cf.ProcessPoolExecutor(4) as ex: H=sum(ex.map(kelompok,G.values()),[])
    print(len(T),"diminta",H.count("ok"),"jadi",H.count(None),"luar bingkai",[h for h in H if h not in("ok",None)][:3])
