"""Controlled bitmap baseline: detect colored rectangular nodes from pixels.
Not a general scientific image parser. Text and connectors remain unresolved.
"""
import json
from pathlib import Path
from PIL import Image, ImageDraw
from collections import Counter, deque

def detect(im):
    im=im.convert("RGB")
    w,h=im.size
    pixels=im.load()
    palette=[c for c,n in Counter(im.getdata()).most_common(20) if n>500 and max(c)-min(c)>35]
    objects=[]
    for c in palette:
        pts={(x,y) for y in range(h) for x in range(w) if pixels[x,y]==c}
        while pts:
            seed=pts.pop()
            q=deque([seed])
            component=[seed]
            while q:
                x,y=q.popleft()
                for p in [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]:
                    if p in pts:
                        pts.remove(p);q.append(p);component.append(p)
            if len(component)<500: continue
            xs,ys=zip(*component)
            x,y=min(xs),min(ys)
            bw,bh=max(xs)-x+1,max(ys)-y+1
            if len(component)/(bw*bh)<.85: continue
            objects.append(dict(id=f"node-{len(objects)}",kind="shape",shape="rect",bbox=[x/w,y/h,bw/w,bh/h],color="#%02x%02x%02x"%c,stroke="none",confidence=1.0))
    return dict(reference=dict(width_px=w,height_px=h),objects=objects)

if __name__=="__main__":
    out=Path("outputs");out.mkdir(exist_ok=True)
    im=Image.new("RGB",(900,450),"white")
    d=ImageDraw.Draw(im)
    for box,color in [((50,150,249,249),"#78b9e8"),((350,150,549,249),"#8acba0"),((650,150,849,249),"#e8b478")]:
        d.rectangle(box,fill=color)
    for x in (250,550):
        d.line((x,200,x+90,200),fill="black",width=3)
        d.polygon([(x+90,200),(x+80,194),(x+80,206)],fill="black")
    im.save(out/"reference.png")
    inv=detect(Image.open(out/"reference.png"))
    assert len(inv["objects"])==3,inv
    (out/"inventory.json").write_text(json.dumps(inv,indent=2))
    print("Detected 3 rectangular nodes from raster pixels; arrows not reconstructed.")
