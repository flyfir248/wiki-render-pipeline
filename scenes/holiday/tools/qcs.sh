#!/bin/bash
# qcs.sh dir "S1 S2": frame QC on the stills of each shot
for s in $2; do for f in $1/$s/*.jpg; do echo -n "$s $(basename $f): "; python3 -I /home/user/wbt/wbt_frame_qc.py frames $f --profile short 2>&1 | grep -E "ok|FAIL" | head -1; done; done
