SP=<SCRATCH>; B=$SP/blok6; export PYTHONIOENCODING=utf-8
bash $B/cek.sh 2>&1 | grep -E 'HASIL|BELUM|adapter|gate 0' | cut -c1-300 | tee $B/cek-akhir.log
grep -q '1 siap' $B/cek-akhir.log || exit 1
cd $SP/full
python -X utf8 skill/05-video-creator/motion/creator/scripts/render_blok.py --naskah skill/01-script/script-forge/result/20261229-baghdad-script-forge-script-v2.11.0.md --vo-dir $B/rekaman --kerja $B/kerja --blok 6 --serentak 3 --oleh "Claude Sonnet 5.6 (uji)" > $B/render5.log 2>&1
grep -E 'GAGAL|HASIL' $B/render5.log | cut -c1-300; grep -q ' 0 gagal' $B/render5.log && bash $B/rakit.sh
