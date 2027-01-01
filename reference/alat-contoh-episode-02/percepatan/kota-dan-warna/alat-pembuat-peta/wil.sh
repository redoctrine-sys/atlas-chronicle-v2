for w in "$@"; do bash /home/user/kerja/panel.sh $w $(awk -v w=$w '$1==w{print $2}' /home/user/kerja/pusat.txt); done
