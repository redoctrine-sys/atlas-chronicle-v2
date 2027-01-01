import re,sys
N=sys.argv[1]  # naskah v2.11.0.md
LAJU=2.32   # kata/detik terukur blok 4 dan 5
def baca():
    blok,cur={}, None
    for l in open(N,encoding='utf-8'):
        if l.startswith('## Lampiran'): break
        if l.startswith('## PROLOG'): cur='P'; blok[cur]={'judul':'Prolog','isi':[]}
        m=re.match(r'### Blok (\d+) — (.*)',l)
        if m: cur='B'+m[1]; blok[cur]={'judul':m[2].strip(),'isi':[]}
        if cur is None: continue
        m=re.match(r'- \*\*(\w+(?:-\w+)?)\*\* \[TAHUN: [^\]]*\] — (.*)',l)
        if m: blok[cur]['isi'].append((m[1],re.sub(r'\s*\[UNVERIFIED\]','',m[2]).strip()))
        elif 'NAPAS' in l: blok[cur]['isi'].append(('NAPAS',3.0 if '3 s' in l else 1.0))
    # JN dibacakan di pembuka blok berikutnya
    ks=list(blok)
    jn={k:[x for x in blok[k]['isi'] if x[0].startswith('JN')] for k in ks}
    for k in ks: blok[k]['isi']=[x for x in blok[k]['isi'] if not x[0].startswith('JN')]
    for a,b in zip(ks,ks[1:]): blok[b]['isi']=jn[a]+blok[b]['isi']
    return blok
def waktu(isi):
    t=0.8; unit=[];on={}
    for k,v in isi:
        if k=='NAPAS': t+=v; continue
        ts=[];s=0.08
        for w in v.split():
            d=max(0.14,len(re.sub(r'\W','',w))/ (4.6*LAJU)); 
            ts.append({'kata':w,'mulai_s':round(s,3),'selesai_s':round(s+d,3)}); s+=d
            if w[-1] in '.?!:': s+=0.45
            elif w[-1]==',': s+=0.25
        unit.append({'id_baris':k,'kata_ts':ts,'teks':v}); on[k]=round(t,2); t+=s+0.35
    return unit,on,t+0.6
if __name__=='__main__':
    B=baca();tot=0
    for k,b in B.items():
        u,o,T=waktu(b['isi']); tot+=T; print(k,round(T),len(u),b['judul'][:50], [(x['id_baris'],round(o[x['id_baris']])) for x in u][::4])
    print(tot/60)
