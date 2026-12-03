#!/bin/bash
# usage: stills.sh shotdir...  -> shotdir/stills.png (first|mid|last)
for d in "$@"; do
  (cd $d && rm -rf p.mp4.frames && B2D_STILLS=1 python3 /home/user/b2d/compose2d.py shot.json --out p.mp4 | sed "s|^|$(basename $d) |" && python3 -c "
import glob; from PIL import Image
fs=sorted(glob.glob('p.mp4.frames/*.png')); ims=[Image.open(f).resize((640,360)) for f in fs]
s=Image.new('RGB',(640*len(ims),360)); [s.paste(im,(640*k,0)) for k,im in enumerate(ims)]; s.save('stills.png')")
done
