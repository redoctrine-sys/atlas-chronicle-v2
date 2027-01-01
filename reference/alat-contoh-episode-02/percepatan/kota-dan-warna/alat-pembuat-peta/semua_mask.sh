cd /home/user/kerja; python3 mask.py lama
for w in akka dali alamut karakorum oxford palermo thang-long gangdo delhi kamarupa novgorod konstantinopel kairo kholm diaoyu ezhou sale almaliq siena terek tiflis durbe islandia kaiping; do
 while ! ls /home/user/atlas-chronicle-v2/skill/03-raw-asset/environment/result/base-map/*-$w-environment*span12-uji.meta.json >/dev/null 2>&1 || pgrep -f "panel.sh $w " >/dev/null; do sleep 3; done
 echo $w $(python3 mask.py $w $(awk -v w=$w '$1==w{$1="";print}' pihak.txt)); done
echo SELESAI
