"""Heuristic SVG complexity diagnostics, not a visual quality certificate."""
import argparse,json,re,math
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import Counter
def diagnose(path):
    root=ET.parse(path).getroot()
    counts=Counter()
    commands=Counter()
    tiny_rects=0
    vb=root.get('viewBox','').replace(',',' ').split()
    area=0
    if len(vb)==4:
        try: area=float(vb[2])*float(vb[3])
        except ValueError: pass
    for e in root.iter():
        tag=e.tag.split('}')[-1]
        counts[tag]+=1
        if tag=='path':
            commands.update(re.findall(r'[MmLlHhVvCcSsQqTtAaZz]',e.get('d','')))
        if tag=='rect' and area>0:
            try:
                w,h=float(e.get('width','0')),float(e.get('height','0'))
                if 0<w*h<=area/10000 and w>0 and h>0 and .5<=w/h<=2: tiny_rects+=1
            except ValueError: pass
    linear=sum(commands[c] for c in 'LlHhVv')
    curved=sum(commands[c] for c in 'CcSsQqTtAa')
    warnings=[]
    if tiny_rects>=200: warnings.append('Many small rectangular elements: inspect for pixel mosaic; heatmaps may be legitimate.')
    if counts['path']>=1000: warnings.append('High path count: inspect object grouping and fragmentation.')
    if linear>=1000 and curved==0: warnings.append('Many explicit linear commands without curves: inspect jagged contours.')
    return dict(counts=dict(counts),explicit_path_commands=dict(commands),tiny_rects=tiny_rects,warnings=warnings,limitations='Heuristics only; transforms and implicit path commands are not expanded. No automatic visual pass or fail.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('svg');p.add_argument('--report');a=p.parse_args()
    s=json.dumps(diagnose(a.svg),indent=2)
    if a.report: Path(a.report).write_text(s,encoding='utf-8')
    print(s)
