"""Hamster vs Croissant: tiny hamster dragging a giant croissant, wordless.
PIL shapes, 1024x1024, saved as preview.png. No lettering."""

import math
from pathlib import Path
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from scene_helpers import add_morning_air
CANVAS = 1024
MAX_BYTES = 1024 * 1024
def finish(image):
    from PIL import Image, ImageDraw
    image = add_morning_air(image)
    import os as _o
    _d = Path(_o.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"); _d.mkdir(parents=True, exist_ok=True)
    target = _d / "entry.png"
    image.save(target, format="PNG", optimize=True)
    target.chmod(0o644)
    size = target.stat().st_size
    if image.size != (CANVAS, CANVAS) or size > MAX_BYTES:
        raise ValueError(f"bad preview {image.size} {size} bytes")
    print(f"wrote {target} {image.size[0]}x{image.size[1]} PNG, {size} bytes")

WALL=(238,226,205); COUNTER=(196,150,104); HAM=(232,176,110); HAM2=(250,232,205)
CRO=(216,146,64); CRO2=(188,112,44); CRO3=(238,182,96)
def render():
    from PIL import Image, ImageDraw
    img=Image.new("RGB",(CANVAS,CANVAS),WALL); d=ImageDraw.Draw(img)
    # kitchen window + jars, cozy morning
    d.rounded_rectangle([640,70,950,380],14,fill=(250,250,246)); d.rectangle([665,95,925,355],fill=(190,222,238))
    d.ellipse([820,120,900,200],fill=(252,226,140)); d.line([795,95,795,355],fill=(250,250,246),width=12)
    d.line([665,225,925,225],fill=(250,250,246),width=12)
    for x,c in [(90,(210,120,90)),(185,(120,170,130)),(280,(230,190,100))]:
        d.rounded_rectangle([x,240,x+78,400],12,fill=c); d.rectangle([x+10,222,x+68,244],fill=(110,76,48))
        d.ellipse([x+18,290,x+60,350],fill=(255,248,230))
    d.rectangle([50,400,430,424],fill=(150,104,66))
    # counter
    d.rectangle([0,700,CANVAS,CANVAS],fill=COUNTER)
    for y in range(760,CANVAS,64): d.line([0,y,CANVAS,y],fill=(170,124,80),width=3)
    d.ellipse([90,880,940,990],fill=(176,128,84))
    # giant croissant (right), layered crescent
    d.pieslice([430,430,980,920],-55,235,fill=CRO)
    d.pieslice([520,500,900,860],-55,235,fill=CRO3)
    for box in [(600,520,790,760),(520,560,680,800),(720,540,880,790)]:
        d.arc(box,200,340,fill=CRO2,width=16)
    for cx,cy in [(640,600),(730,650),(600,700),(800,620)]:
        d.ellipse([cx-55,cy-30,cx+55,cy+30],fill=CRO3)
        d.arc([cx-55,cy-30,cx+55,cy+30],180,360,fill=CRO2,width=8)
    # crumbs trail
    for cx,cy,r in [(470,905,12),(540,930,9),(620,915,11),(700,940,8),(400,930,8)]:
        d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=CRO2)
    # rope from croissant to hamster paws
    d.line([(560,640),(430,700),(345,735)],fill=(150,110,70),width=10)
    # tiny hamster straining left, leaning back, feet braced
    d.ellipse([150,700,360,905],fill=HAM)               # body
    d.ellipse([205,770,330,900],fill=HAM2)              # belly
    d.ellipse([235,625,385,775],fill=HAM)               # head
    d.ellipse([250,600,305,660],fill=HAM); d.ellipse([262,612,292,648],fill=(246,190,190))  # ear
    d.ellipse([330,605,380,660],fill=HAM); d.ellipse([342,617,368,648],fill=(246,190,190))
    d.ellipse([320,680,348,712],fill=(35,30,40)); d.ellipse([328,686,338,698],fill=(255,255,255))  # eye
    d.polygon([(378,715),(402,728),(378,742)],fill=(240,150,160))  # nose
    d.arc([330,720,385,765],300,80,fill=(140,90,60),width=6)       # gritted mouth
    d.rectangle([352,742,372,762],fill=(255,255,255))              # buck tooth
    d.ellipse([275,725,330,760],fill=(248,185,165))                # cheek pouch
    # arms pulling rope
    d.line([(330,790),(345,735)],fill=HAM,width=34); d.ellipse([325,712,365,752],fill=HAM2)
    d.line([(300,820),(340,760)],fill=HAM,width=30)
    # braced feet + motion strain lines
    d.ellipse([140,880,235,925],fill=HAM2); d.ellipse([255,895,355,938],fill=HAM2)
    for y in (660,705,750): d.line([70,y,150,y-12],fill=(190,170,140),width=8)
    # sweat drops
    for cx,cy in [(230,600),(405,640)]:
        d.polygon([(cx,cy-26),(cx-15,cy+12),(cx+15,cy+12)],fill=(140,200,235))
        d.ellipse([cx-15,cy,cx+15,cy+30],fill=(140,200,235))
    return img
if __name__=="__main__":
    import os, shutil
    _src = Path(__file__).resolve().parent / "preview.png"
    _dst_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    _dst_dir.mkdir(parents=True, exist_ok=True)
    _dst = _dst_dir / "entry.png"
    _dst.write_bytes(_src.read_bytes())
    _dst.chmod(0o644)
    print(f"wrote {_dst} {_dst.stat().st_size} bytes")
