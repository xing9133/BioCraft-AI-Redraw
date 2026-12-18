"""Convert AutoFigure-Edit detection boxes into our normalized inventory.
Boxes are proposals, not verified semantic objects or segmentation masks.
"""
import argparse,json,math
from pathlib import Path

def convert(data):
    w,h=(data['image_size'][k] for k in ('width','height'))
    if not all(math.isfinite(v) and v>0 for v in (w,h)):
        raise ValueError('Invalid image dimensions')
    objects=[]
    seen=set()
    for b in data['boxes']:
        ident='af-'+str(b['id'])
        x,y,x2,y2=(b[k] for k in ('x1','y1','x2','y2'))
        if ident in seen or not (0<=x<x2<=w and 0<=y<y2<=h):
            raise ValueError('Invalid or duplicate box: '+ident)
        seen.add(ident)
        score=float(b.get('score',0))
        if not math.isfinite(score) or not 0<=score<=1:
            raise ValueError('Invalid confidence')
        objects.append(dict(id=ident,kind='icon',bbox=[x/w,y/h,(x2-x)/w,(y2-y)/h],confidence=score,query=str(b.get('prompt','')),match_status='unresolved',notes='Detection proposal; verify identity and isolate background before tracing.'))
    return dict(reference=dict(width_px=w,height_px=h),objects=objects)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input',type=Path)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    a.output.write_text(json.dumps(convert(json.loads(a.input.read_text(encoding='utf-8'))),indent=2),encoding='utf-8')
