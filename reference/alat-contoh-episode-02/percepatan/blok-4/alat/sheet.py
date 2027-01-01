import sys,subprocess,os,json
from PIL import Image,ImageDraw
seg='/home/user/uji4/'+__import__('os').environ.get('SEG','kerja2')+'/seg/'; ks=sys.argv[2:]; n=int(__import__("os").environ.get("N","4")); W,H=480,270
S=Image.new('RGB',(W*n,(H+18)*len(ks)),'white'); d=ImageDraw.Draw(S)
for j,k in enumerate(ks):
    f=seg+k+'.mp4'; t=float(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
    for i in range(n):
        x=t*(i+.5)/n if n>1 else t/2
        if i==n-1:x=t-0.25
        if i==0:x=0.25
        p='/tmp/f%d.png'%os.getpid(); subprocess.run(['ffmpeg','-v','0','-y','-ss',str(x),'-i',f,'-frames:v','1','-vf','scale=%d:%d'%(W,H),p]); S.paste(Image.open(p),(i*W,j*(H+18)+18)); d.text((i*W+4,j*(H+18)+3),'%s %.1f/%.1f'%(k,x,t),fill='black')
S.save(sys.argv[1],quality=88)
