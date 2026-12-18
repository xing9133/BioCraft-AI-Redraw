"""Embed trusted, self-contained vector artwork into an existing BioCraft document."""
import argparse, json, math, re, xml.etree.ElementTree as ET
from pathlib import Path

ALLOWED = {'svg','g','path','ellipse','circle','rect','line','polyline','polygon','defs','linearGradient','radialGradient','stop','clipPath','title','desc'}
def embed(doc, object_id, svg, asset_id):
    if re.search(r'<!|<\?|url\s*\(\s*(?!#)',svg,re.I):
        raise ValueError('Unsupported declaration or external reference')
    root=ET.fromstring(svg)
    if root.tag.split('}')[-1]!='svg':
        raise ValueError('Expected SVG root')
    for e in root.iter():
        if e.tag.split('}')[-1] not in ALLOWED:
            raise ValueError('Unsupported SVG element: '+e.tag)
        for k,v in e.attrib.items():
            k=k.split('}')[-1].lower()
            if k.startswith('on') or k in {'href','src','style'}:
                raise ValueError('Unsupported attribute: '+k)
    vb=[float(x) for x in re.split(r'[ ,]+',root.attrib['viewBox'].strip())]
    if len(vb)!=4 or not all(map(math.isfinite,vb)) or min(vb[2:])<=0:
        raise ValueError('Invalid viewBox')
    matches=[o for o in doc['objects'] if o.get('id')==object_id and o.get('type')=='icon']
    if len(matches)!=1:
        raise ValueError('Expected one top-level icon with matching ID')
    assets=doc.setdefault('assets',{})
    if asset_id in assets:
        raise ValueError('Asset ID already exists')
    assets[asset_id]=dict(svg=svg,w=vb[2],h=vb[3],meta=dict(name=asset_id,pack='local',license='unknown'))
    matches[0]['asset']=asset_id
    return doc

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('document',type=Path)
    p.add_argument('svg',type=Path)
    p.add_argument('object_id')
    p.add_argument('asset_id')
    p.add_argument('output',type=Path)
    a=p.parse_args()
    d=embed(json.loads(a.document.read_text()),a.object_id,a.svg.read_text(),a.asset_id)
    a.output.write_text(json.dumps(d,indent=2))
