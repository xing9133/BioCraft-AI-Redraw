"""Trace an already isolated component using upstream VTracer 1.0."""
import argparse
from pathlib import Path
import xml.etree.ElementTree as ET
import vtracer

def trace(source,output,mode='polygon'):
    vtracer.Config(mode=mode).convert_file(str(source),str(output))
    root=ET.parse(output).getroot()
    if root.tag.split('}')[-1]!='svg':
        raise ValueError('Not SVG')
    if any(e.tag.split('}')[-1]=='image' for e in root.iter()):
        raise ValueError('Unexpected raster content')
    return output

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('source',type=Path)
    p.add_argument('output',type=Path)
    p.add_argument('--mode',choices=['polygon','spline'],default='polygon')
    a=p.parse_args()
    trace(a.source,a.output,a.mode)
