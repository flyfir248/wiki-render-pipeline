#!/bin/bash
# pack.sh NAME PAGE SCRIPT OUTDIR : whats from the dressing-plan header lines, then package.py
WH=$(python3 - "$2" <<'PY'
import re,sys,json
w={}
for l in open(sys.argv[1]):
    m=re.match(r"// ([A-Z]\d\d) ([^,]+), [A-Z]+ \(.*?\)\. Location: (.*)$", l.strip())
    if m: w[m.group(1)]=f"{m.group(2)}: {m.group(3).rstrip('.')}"
print(json.dumps(w))
PY
)
python3 /home/user/tools/package.py "$1" "$2" "$3" "$4" "$WH"
