"""Compare aligned reference and render, globally and by normalized inventory bbox."""
import argparse,json,math
from pathlib import Path
from PIL import Image,ImageChops,ImageStat

def compare(reference,render,inventory):
    a=reference.convert('RGB')
    b=render.convert('RGB').resize(a.size,Image.Resampling.LANCZOS)
    w,h=a.size
    diff=ImageChops.difference(a,b)
    def mae(im): return sum(ImageStat.Stat(im).mean)/3
    rows=[]
    for o in inventory['objects']:
        x,y,bw,bh=o['bbox']
        if not all(math.isfinite(v) for v in (x,y,bw,bh)) or min(x,y)<0 or min(bw,bh)<=0 or x+bw>1.000001 or y+bh>1.000001:
            raise ValueError('Invalid normalized bbox: '+str(o['id']))
        box=(max(0,math.floor(x*w)),max(0,math.floor(y*h)),min(w,math.ceil((x+bw)*w)),min(h,math.ceil((y+bh)*h)))
        rows.append(dict(id=o['id'],kind=o.get('kind'),mae=round(mae(diff.crop(box)),4),pixel_bbox=box))
    return dict(global_mae=round(mae(diff),4),reference_size=a.size,render_size=render.size,aspect_ratio_error=abs(render.width/render.height-w/h)/(w/h),objects=sorted(rows,key=lambda r:-r['mae']),limitations='RGB error only; background, overlap and alignment affect scores. Not semantic or editability validation.')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ['reference','render','inventory','output']: p.add_argument(n,type=Path)
    a=p.parse_args()
    report=compare(Image.open(a.reference),Image.open(a.render),json.loads(a.inventory.read_text()))
    a.output.write_text(json.dumps(report,indent=2))
