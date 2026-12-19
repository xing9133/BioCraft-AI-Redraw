"""Render normalized ROI directly from vector source at independent zoom levels."""
import argparse,json,math,copy
from pathlib import Path
import xml.etree.ElementTree as ET
import cairosvg
from audit_strict_vector import audit
ET.register_namespace('', 'http://www.w3.org/2000/svg')
def render_roi(source,output,roi,zooms=(1,4,8,16),base=128,max_pixels=16000000):
    gate=audit(source)
    if not gate['passed']: raise ValueError(gate['errors'])
    root=ET.parse(source).getroot()
    vb=[float(x) for x in root.get('viewBox','').replace(',',' ').split()]
    if len(vb)!=4 or not all(math.isfinite(x) for x in vb) or min(vb[2:])<=0: raise ValueError('Valid viewBox required')
    x,y,w,h=roi
    if not all(math.isfinite(v) for v in roi) or min(x,y)<0 or min(w,h)<=0 or x+w>1 or y+h>1: raise ValueError('Invalid normalized ROI')
    vx,vy,vw,vh=vb
    region=(vx+x*vw,vy+y*vh,w*vw,h*vh)
    out=Path(output);out.mkdir(parents=True,exist_ok=True)
    rows=[]
    for z in zooms:
        width=max(1,round(base*z*region[2]/max(region[2:])))
        height=max(1,round(base*z*region[3]/max(region[2:])))
        if width*height>max_pixels: raise ValueError('Pixel budget exceeded')
        node=copy.deepcopy(root)
        node.set('viewBox',' '.join(map(str,region)))
        node.set('width',str(width));node.set('height',str(height))
        f=out/f'roi-{z}x.png'
        cairosvg.svg2png(bytestring=ET.tostring(node),write_to=str(f),output_width=width,output_height=height)
        rows.append(dict(zoom=z,width=width,height=height,file=f.name))
    report=dict(roi=roi,base_long_edge_px=base,renders=rows,limitations='Independent vector renders for visual review; not an automatic smoothness certificate. Zoom relative to ROI base resolution.')
    (out/'zoom-report.json').write_text(json.dumps(report,indent=2))
    return report
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('svg');p.add_argument('output');p.add_argument('--roi',nargs=4,type=float,required=True);a=p.parse_args()
    print(json.dumps(render_roi(a.svg,a.output,a.roi),indent=2))
