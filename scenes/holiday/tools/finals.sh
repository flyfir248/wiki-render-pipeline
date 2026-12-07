#!/bin/bash
# usage: finals.sh page.js outdir "S1 S2 ..."  -> outdir/<S>.mp4 (720x1280, 30 fps, 210 frames) + QC log; 3 shots at a time
PAGE=$1; OUT=$2; SHOTS=$3; mkdir -p $OUT; i=0
one() { s=$1; port=$2; cd /home/user/wbt
  if [ ! -f $OUT/$s.mp4 ]; then timeout 1500 node render_test.mjs $PAGE $s $OUT/${s}_frames "0-210" 720 1280 $port 2>&1 | grep -vE "GL Driver|^page: \[" > $OUT/$s.render.log
    n=$(ls $OUT/${s}_frames | wc -l); if [ $n -ge 210 ]; then ffmpeg -v error -y -framerate 30 -i $OUT/${s}_frames/f_%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 17 -movflags +faststart $OUT/$s.mp4; else echo "$s INCOMPLETE $n" >> $OUT/$s.render.log; fi; fi
  python3 -I wbt_frame_qc.py frames $OUT/$s.mp4 --profile short --every 1.0 > $OUT/$s.qc.log 2>&1; }
export -f one; export PAGE OUT
for s in $SHOTS; do i=$((i+1)); echo "$s $((8300+i))"; done | xargs -P 3 -n 2 bash -c 'one "$0" "$1"'
for s in $SHOTS; do echo "== $s: $(grep -c FAIL $OUT/$s.qc.log) QC fails; $(grep -E 'DENSITY FAIL|PATH FAIL|INCOMPLETE|ERR' $OUT/$s.render.log | head -2)"; done
