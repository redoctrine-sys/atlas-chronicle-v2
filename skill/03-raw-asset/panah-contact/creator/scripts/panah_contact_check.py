"""Check locked panah-contact asset (pedang silang, LOCKED Skipper 2026-12-26).
Fails if the locked file is missing, not RGBA alpha-clean, or its sha256
differs from result/MANIFEST.json; fails if superseded circled-X forms return."""
import json, os, sys
sys.path.insert(0, os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')))
from asset_manifest import verify_asset_file
HERE=os.path.dirname(os.path.abspath(__file__))
RESULT=os.path.normpath(os.path.join(HERE,'..','..','result'))
LOCKED='20261226-umum-panah-contact-pedang-silang-alpha.png'
SUPERSEDED=['20261226-umum-panah-contact-panah-contact-alpha.png',
            '20261226-umum-panah-contact-x-lingkaran-alpha.png']
def main():
    errs=[]
    man=json.load(open(os.path.join(RESULT,'MANIFEST.json'), encoding="utf-8"))
    ent=[e for e in man if e['name']==LOCKED]
    if len(ent)!=1: errs.append('manifest locked entry != 1')
    elif 'LOCKED' not in ent[0]['status']: errs.append('manifest status not LOCKED')
    f=os.path.join(RESULT,LOCKED)
    if not os.path.exists(f): errs.append('locked file missing')
    else:
        if ent:
            verr=verify_asset_file(f,ent[0])  # LFS pointer via oid/size
            if verr: errs.append(verr)
        if open(f,'rb').read(64).startswith(b'version https://git-lfs'):
            errs.append('NOT MEASURED alpha: file masih pointer LFS (git lfs pull)')
        else:
            from PIL import Image
            im=Image.open(f)
            if im.mode!='RGBA': errs.append('not RGBA')
            else:
                corners=[im.getpixel(c)[3] for c in [(0,0),(im.width-1,0),(0,im.height-1),(im.width-1,im.height-1)]]
                if any(corners): errs.append('corner alpha not 0: %s'%corners)
    for s in SUPERSEDED:
        if os.path.exists(os.path.join(RESULT,s)): errs.append('superseded form present: '+s)
    if errs:
        print('FAIL'); [print('-',e) for e in errs]; return 1
    print('PASS panah-contact locked pedang silang'); return 0
if __name__=='__main__': sys.exit(main())
