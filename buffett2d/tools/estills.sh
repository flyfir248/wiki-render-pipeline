#!/bin/bash
# stills of the retimed edit manifests: estills.sh sid... -> cut/stills_<sid>.png
for s in "$@"; do
  d=/home/user/b2d/cut/shots/$s
  (cd $d && rm -rf e.mp4.frames && B2D_STILLS=1 python3 /home/user/b2d/compose2d.py shot_edit.json --out e.mp4 >/dev/null && python3 -c "
import glob; from PIL import Image
fs=sorted(glob.glob('e.mp4.frames/*.png')); ims=[Image.open(f).resize((640,360)) for f in fs]
s=Image.new('RGB',(640*len(ims),360)); [s.paste(im,(640*k,0)) for k,im in enumerate(ims)]; s.save('/home/user/b2d/cut/stills_$s.png')")
done
