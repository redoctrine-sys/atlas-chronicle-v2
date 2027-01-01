# lembar.sh out n1 n2 n3 n4 : render contoh lalu satu lembar 2x2
cd /home/user/kerja; o=$1; shift
printf '%s\n' "$@" | xargs -P 2 -I{} bash -c "rm -f contoh-{}.jpg; bash contoh.sh {} 8.9 2>&1 | grep -E 'DITOLAK|FAIL|Error|menindih' | cut -c1-300 | sed 's/^/{}: /'"
python3 - $o "$@" <<'P'
import sys,os
from PIL import Image
o=Image.new("RGB",(1920,1080))
for i,n in enumerate(sys.argv[2:]):
    f="contoh-%s.jpg"%n
    if os.path.exists(f): o.paste(Image.open(f).resize((960,540),Image.LANCZOS),(960*(i%2),540*(i//2)))
o.save(sys.argv[1])
P
