set -e
cd /home/user/uji4; A=/home/user/repo/skill/07-assembly/assembly-and-delivery; N=/mnt/project-files/atlas-chronicle-v2-perbaikan/poles-naskah-script-forge/20261229-baghdad-script-forge-script-v2.11.0.md
echo '{}' > audio.json
python3 $A/creator/scripts/susun_manifest.py --naskah $N --vo-manifest kerja2/vo-manifest.json --vo-dir vo2 --plan blok04-siap-gambar.json --segmen-dir kerja2/seg --audio audio.json --nama blok04-UJI.mp4 --out asm.json
python3 $A/creator/scripts/build_subtitles.py --manifest asm.json --ass subs.ass --srt subs.srt --names "al-Tusi,Hulagu,Great Khan"
python3 - <<'P'
import json,subprocess
m=json.load(open('asm.json')); T=m['output']['durasi_s']
open('daftar.txt','w').write(''.join("file '/home/user/uji4/%s'\n"%s['file'] for s in m['segments']))
L=[l for a in m['acts'] for b in a['blocks'] for l in b['lines']]
cmd=['ffmpeg','-v','error','-y']; f=''
for i,l in enumerate(L):
    cmd+=['-i',l['vo_file']]; f+=f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={round(l['onset_s']*1000)}:all=1[a{i}];"
f+=''.join(f'[a{i}]' for i in range(len(L)))+f'amix=inputs={len(L)}:normalize=0,apad,atrim=0:{T},alimiter=limit=0.8[o]'
subprocess.run(cmd+['-filter_complex',f,'-map','[o]','vo.wav'],check=True)
o=subprocess.run(['ffmpeg','-hide_banner','-i','vo.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rindex('{'):]); print(j)
subprocess.run(['ffmpeg','-v','error','-y','-i','vo.wav','-af','loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,aresample=48000'%tuple(j[k] for k in('input_i','input_tp','input_lra','input_thresh','target_offset')),'master.wav'],check=True)
print(T)
P
F=/home/user/repo/skill/03-raw-asset/typography/result/font/alegreya
ffmpeg -v error -y -f concat -safe 0 -i daftar.txt -i master.wav -vf "ass=subs.ass:fontsdir=$F" -c:v libx264 -crf 19 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest blok04-UJI.mp4
ffprobe -v 0 -show_entries format=duration,size -of csv=p=0 blok04-UJI.mp4
