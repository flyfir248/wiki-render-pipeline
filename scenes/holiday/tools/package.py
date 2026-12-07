#!/usr/bin/env python3
"""package.py NAME PAGE SCRIPT OUTDIR WHATS_JSON -> /mnt/project-files/holiday/NAME/ (clips, manifest, thumb, script, page, helpers)"""
import json, os, shutil, subprocess, sys
name, page, script, out, whats = sys.argv[1:6]
whats = json.loads(whats)
dst = f"/mnt/project-files/holiday/{name}"; os.makedirs(dst, exist_ok=True)
sys.path.insert(0, "/home/user/wiki-render-pipeline")
from fyt import studio  # the laptop loads the script with this model, so check it here first
studio.load(__import__("pathlib").Path(script))
ids = sorted(whats)
for s in ids:
    assert os.path.exists(f"{out}/{s}.mp4"), s
    q = open(f"{out}/{s}.qc.log").read()
    assert "all samples pass" in q, f"{s} QC not clean"
    shutil.copy(f"{out}/{s}.mp4", dst)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/{ids[0]}.mp4", "-frames:v", "1", "-q:v", "2", f"{dst}/thumb.jpg"], check=True)
m = {"fps": 30, "source": f"Three.js 0.186.1 (wbt_kit.js, page {os.path.basename(page)}), rendered in a cloud container on SwiftShader at 720x1280; all models procedural; every clip passed wbt_frame_qc (short profile), the density gate and the walker path check",
     "thumbnail": "thumb.jpg", "shots": [{"id": s, "file": f"{s}.mp4", "duration": 7.0, "what": whats[s]} for s in ids]}
json.dump(m, open(f"{dst}/manifest.json", "w"), indent=1)
for f in [page, script, "/home/user/wbt/wbt_common.js", "/home/user/wbt/wbt_hol.js", "/home/user/wbt/wbt_room.js"]: shutil.copy(f, dst)
print(dst, sorted(os.listdir(dst)))
