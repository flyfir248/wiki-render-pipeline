#!/bin/bash
# usage: stills.sh page.js outdir "S1 S2 ..." [frames]
PAGE=$1; OUT=$2; SHOTS=$3; FR=${4:-0,105,209}; port=8200
mkdir -p $OUT
for s in $SHOTS; do port=$((port+1)); rm -rf $OUT/$s; (timeout 600 node render_test.mjs $PAGE $s $OUT/$s "$FR" 720 1280 $port 2>&1 | grep -vE "GL Driver|^page: \[" > $OUT/$s.log) & 
  while [ $(jobs -r | wc -l) -ge 3 ]; do sleep 1; done; done; wait
cat $OUT/*.log
python3 - "$OUT" "$SHOTS" <<'PY'
import sys,os
from PIL import Image
out,S=sys.argv[1],sys.argv[2].split(); w,h=240,427
fs=sorted(os.listdir(os.path.join(out,S[0]))) if os.path.isdir(os.path.join(out,S[0])) else []
o=Image.new('RGB',(w*len(S),h*3),'white')
for i,s in enumerate(S):
  d=os.path.join(out,s)
  if not os.path.isdir(d): continue
  for j,f in enumerate(sorted(os.listdir(d))[:3]): o.paste(Image.open(os.path.join(d,f)).resize((w,h)),(i*w,j*h))
o.save(os.path.join(out,'sheet.jpg'),quality=88)
PY
