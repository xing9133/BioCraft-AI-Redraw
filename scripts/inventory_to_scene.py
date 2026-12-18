"""Convert a reviewed normalized inventory to a BioCraft scene; no vision inference."""
import argparse
import json
import math
from pathlib import Path

def convert(inv, width=178):
    ref=inv["reference"]
    height=width*ref["height_px"]/ref["width_px"]
    objects=[]
    unresolved=[]
    seen=set()
    for o in sorted(inv["objects"],key=lambda o:o.get("z_index",0)):
        ident=o["id"]
        if ident in seen: raise ValueError("Duplicate ID: "+ident)
        seen.add(ident)
        x,y,w,h=o["bbox"]
        if not all(math.isfinite(v) for v in (x,y,w,h)) or min(x,y,w,h)<0 or x+w>1.000001 or y+h>1.000001:
            raise ValueError("Invalid normalized bbox: "+ident)
        x,w=x*width,w*width
        y,h=y*height,h*height
        kind=o["kind"]
        if kind=="icon" and o.get("asset_id") and o.get("match_status")=="matched":
            item=dict(type="icon",id=o["asset_id"],cx=x+w/2,cy=y+h/2,w=w)
        elif kind=="text" and o.get("label"):
            item=dict(type="text",text=o["label"],x=x+w/2,y=y,size_pt=o.get("size_pt",8),align="center",font="Liberation Sans",color=o.get("color","#263b50"))
        elif kind in ("shape","compartment") and o.get("shape") in ("rect","ellipse"):
            item=dict(type=o["shape"],x=x,y=y,w=w,h=h,fill=o.get("color","#ffffff"),stroke=o.get("stroke","#526477"))
        elif kind in ("arrow","inhibit","line") and "from" in o and "to" in o:
            def point(p):
                if len(p)!=2 or not all(0<=v<=1 for v in p): raise ValueError("Invalid connector: "+ident)
                return [p[0]*width,p[1]*height]
            item={"type":kind,"from":point(o["from"]),"to":point(o["to"]),"color":o.get("color","#526477")}
        else:
            unresolved.append(ident)
            continue
        objects.append(item)
    return dict(width_mm=width,height_mm=height,background="#ffffff",objects=objects),unresolved

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("inventory",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--width",type=float,default=178)
    p.add_argument("--allow-partial",action="store_true")
    a=p.parse_args()
    if not math.isfinite(a.width) or a.width<=0: p.error("width must be positive")
    scene,missing=convert(json.loads(a.inventory.read_text()),a.width)
    if missing and not a.allow_partial: p.error("Unresolved objects: "+", ".join(missing))
    a.output.write_text(json.dumps(scene,indent=2))
    print(json.dumps({"objects":len(scene["objects"]),"unresolved":missing}))
