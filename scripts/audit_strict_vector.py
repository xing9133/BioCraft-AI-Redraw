"""Fail closed on raster content or unsupported SVG constructs in strict vector output."""
import argparse, json, re
import xml.etree.ElementTree as ET
from pathlib import Path

ALLOWED=set("svg g defs path rect circle ellipse line polyline polygon text tspan linearGradient radialGradient stop clipPath mask marker pattern symbol use title desc metadata".split())
def audit(path):
    raw=Path(path).read_text(encoding="utf-8")
    errors=[]
    if re.search(r'<!DOCTYPE|<!ENTITY',raw,re.I): return {"passed":False,"errors":["DTD/entity forbidden"]}
    root=ET.fromstring(raw)
    counts={}
    ids=set()
    refs=[]
    for e in root.iter():
        tag=e.tag.split('}')[-1]
        counts[tag]=counts.get(tag,0)+1
        if tag not in ALLOWED: errors.append("Unsupported element: "+tag)
        if 'id' in e.attrib:
            if e.attrib['id'] in ids: errors.append("Duplicate ID: "+e.attrib['id'])
            ids.add(e.attrib['id'])
        for k,v in e.attrib.items():
            key=k.split('}')[-1].lower()
            if key.startswith('on') or key=='style': errors.append("Forbidden attribute: "+key)
            if key in ('href','src'):
                if not v.startswith('#'): errors.append("Nonlocal reference: "+v[:80])
                else: refs.append(v[1:])
            for u in re.findall(r'url\s*\(\s*([^)]*)\)',v,re.I):
                u=u.strip().strip("'\"")
                if not u.startswith('#'): errors.append("Nonlocal URL")
                else: refs.append(u[1:])
            if re.search(r'data:|javascript:',v,re.I): errors.append("Embedded data or script")
    if root.tag.split('}')[-1]!='svg': errors.append("Root is not SVG")
    for ref in refs:
        if ref not in ids: errors.append("Missing local reference: "+ref)
    if not sum(counts.get(t,0) for t in ('path','rect','circle','ellipse','line','polyline','polygon','text')): errors.append("No drawable vector primitives")
    return dict(passed=not errors,counts=counts,errors=errors,limitations="Structural gate only; visual fidelity, smoothness, visibility and editability require separate review.")
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('svg')
    p.add_argument('--report')
    a=p.parse_args()
    try: result=audit(a.svg)
    except (ET.ParseError,OSError,UnicodeError) as e: result=dict(passed=False,errors=[str(e)])
    s=json.dumps(result,indent=2)
    if a.report: Path(a.report).write_text(s,encoding='utf-8')
    print(s)
    raise SystemExit(0 if result['passed'] else 1)
