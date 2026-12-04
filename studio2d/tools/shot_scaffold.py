"""studio2d shot scaffold: builds an empty, correctly configured animation .kra for one shot.

Runs INSIDE Krita via run_batch.py --script (autostart-plugin route; kritarunner crashes on 5.3.5).
Job JSON:
  {"out": "<path>.kra", "log": "<path>.log", "W": 1920, "H": 1080, "fps": 24, "frames": 264,
   "bg_color": "#B9B2A6",
   "groups": [{"name": "HERO_head", "layers": [{"name": "mouth", "animated": true}, ...]}, ...],   # bottom -> top
   "keys": [0, 20, 60],             # frames that get a blank keyframe on every animated layer (key poses)
   "file_layers": [{"name": "REF_layout", "path": "...png", "group": "REF", "opacity": 35, "visible": true}]}
Nothing is drawn: the art comes from option-A generated keys, repainted in Krita.
"""
import json, os, time, traceback
from krita import Krita


def _log(path, msg):
    with open(path, "a", encoding="utf-8") as f:
        f.write("%s %s\n" % (time.strftime("%H:%M:%S"), msg))


def main(job_path):
    J = json.load(open(job_path, encoding="utf-8"))
    log = J.get("log", os.path.splitext(job_path)[0] + ".log")
    try:
        _build(J, lambda m: _log(log, m))
    except Exception:
        _log(log, traceback.format_exc())


def _build(J, log):
    k = Krita.instance()
    W, H = J["W"], J["H"]
    doc = k.createDocument(W, H, os.path.splitext(os.path.basename(J["out"]))[0], "RGBA", "U8", "", 120.0)
    win = k.activeWindow()
    win.addView(doc)
    doc.setFramesPerSecond(J["fps"])
    doc.setFullClipRangeStartTime(0)
    doc.setFullClipRangeEndTime(J["frames"] - 1)
    doc.setPlayBackRange(0, J["frames"] - 1)
    log("doc %dx%d fps=%d frames=%d" % (W, H, doc.framesPerSecond(), J["frames"]))
    root = doc.rootNode()
    # opaque bottom layer (Render Animation renders transparency as black; also keeps onion skin off it)
    bg = doc.createNode("PAPER_bottom", "paintlayer")
    root.addChildNode(bg, None)
    from PyQt5.QtGui import QColor
    c = QColor(J.get("bg_color", "#B9B2A6"))
    px = bytes([c.blue(), c.green(), c.red(), 255]) * (W * H)
    bg.setPixelData(px, 0, 0, W, H)
    groups = {}
    above = bg
    animated = []
    for g in J["groups"]:
        gn = doc.createGroupLayer(g["name"])
        root.addChildNode(gn, above); above = gn; groups[g["name"]] = gn
        prev = None
        for L in g["layers"]:
            n = doc.createNode(L["name"], "paintlayer")
            gn.addChildNode(n, prev); prev = n
            if L.get("opacity") is not None: n.setOpacity(int(255 * L["opacity"] / 100))
            if L.get("animated"): animated.append(n)
            if L.get("inherit_alpha"): n.setInheritAlpha(True)
    for F in J.get("file_layers", []):
        parent = groups.get(F.get("group")) or root
        fl = doc.createFileLayer(F["name"], F["path"], F.get("scaling", "ImageToSize"))
        parent.addChildNode(fl, None)
        fl.setOpacity(int(255 * F.get("opacity", 100) / 100)); fl.setVisible(F.get("visible", True))
    doc.refreshProjection(); doc.waitForDone()
    log("layers built; animated=%d" % len(animated))
    # blank keyframes at key poses: make each animated layer an animation layer
    act = k.action("add_blank_frame")
    made = 0
    for n in animated:
        doc.setActiveNode(n)
        for t in J.get("keys", [0]):
            doc.setCurrentTime(t); doc.waitForDone()
            act.trigger(); doc.waitForDone()
        n.setPinnedToTimeline(True)
        made += int(n.animated())
    log("animated layers with keyframes: %d/%d; e.g. %s keys at %s -> %s" % (
        made, len(animated), animated[0].name() if animated else "-", J.get("keys"),
        [t for t in range(J["frames"]) if animated and animated[0].hasKeyframeAtTime(t)][:20]))
    doc.setCurrentTime(0)
    os.makedirs(os.path.dirname(J["out"]), exist_ok=True)
    doc.setFileName(J["out"])
    ok = doc.saveAs(J["out"]); doc.waitForDone()
    log("saved %s ok=%s size=%s" % (J["out"], ok, os.path.getsize(J["out"]) if os.path.exists(J["out"]) else None))
    doc.close()
