SP=<SCRATCH>; B=$SP/blok6; export PYTHONIOENCODING=utf-8
N=skill/01-script/script-forge/result/20261229-baghdad-script-forge-script-v2.11.0.md; A=skill/07-assembly/assembly-and-delivery
bash $B/cek.sh | tail -n +3 | head -8; cd $SP/full; PL=$(ls skill/04-shot-plan/story-and-shots/result/shot-manifest/20261230-*blok06*)
python -X utf8 skill/05-video-creator/motion/creator/scripts/render_blok.py --naskah $N --vo-dir $B/rekaman --kerja $B/kerja --blok 6 --oleh "Claude Sonnet 5.6 (uji)" > $B/render3.log 2>&1
grep -E 'GAGAL|HASIL' $B/render3.log | cut -c1-300
python -X utf8 $A/creator/scripts/susun_manifest.py --naskah $N --vo-manifest $B/vo/vo-manifest-blok06.json --vo-dir $B/kerja --plan $PL --segmen-dir $B/kerja/seg --audio $B/audio.json --nama 20261230-blok06-UJI.mp4 --out $B/kerja/asm.json | tail -1
python -X utf8 $A/review-qc/scripts/manifest_check.py --manifest $B/kerja/asm.json --script $N --vo-manifest $B/vo/vo-manifest-blok06.json | grep -E 'FAIL|RESULT' | cut -c1-300
python -X utf8 $A/creator/scripts/assemble_ep2.py --manifest $B/kerja/asm.json --script $N --vo-manifest $B/vo/vo-manifest-blok06.json --out $B/kerja/rakit > $B/rakit.log 2>&1; echo rakit exit $?
grep -E 'VIOLATION|FAIL' $B/rakit.log | cut -c1-500; ls -l $B/kerja/rakit
