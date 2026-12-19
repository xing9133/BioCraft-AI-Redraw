"""Plan reconstruction routes from a vision-reviewed object inventory, not raw pixels."""
import argparse,json
from pathlib import Path
ROUTES={
'text':['native_text'],
'arrow':['native_connector'],'line':['native_connector'],'inhibit':['native_connector'],
'connector':['native_connector'],
'shape':['native_geometry'],'rect':['native_geometry'],'ellipse':['native_geometry'],
'heatmap':['semantic_svg'],'scatter':['semantic_svg'],'network':['semantic_svg'],
'icon':['biocraft_search','semantic_svg','local_trace'],
'organelle':['biocraft_search','semantic_svg','local_trace'],
'organ':['biocraft_search','semantic_svg','local_trace'],
'cell':['biocraft_search','semantic_svg','local_trace'],
'complex_illustration':['semantic_svg','biocraft_search','local_trace'],
'unknown':['vision_review','semantic_svg'],
}
RASTER={'experimental_image','micrograph','western_blot','photograph'}
def plan(inventory,mode='strict'):
    if mode not in ('strict','mixed'): raise ValueError('Invalid mode')
    rows=[];seen=set()
    for obj in inventory['objects']:
        oid=obj['id']
        if oid in seen: raise ValueError('Duplicate object ID')
        seen.add(oid)
        kind=obj.get('kind','unknown')
        if kind in RASTER:
            engines=['preserve_original_raster'] if mode=='mixed' else []
            status='planned' if engines else 'blocked'
        else:
            engines=ROUTES.get(kind,ROUTES['unknown'])[:]
            status='planned'
        rows.append(dict(id=oid,kind=kind,candidates=engines,status=status,requires_visual_review=True,reason='Experimental evidence cannot be redrawn' if kind in RASTER else 'Candidate order; visual and scientific review required'))
    return dict(mode=mode,objects=rows,blocked=[r['id'] for r in rows if r['status']=='blocked'],limitations='Planning only. Input classifications require vision review; no engine is executed.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('inventory');p.add_argument('output');p.add_argument('--mode',choices=['strict','mixed'],default='strict');a=p.parse_args()
    Path(a.output).write_text(json.dumps(plan(json.loads(Path(a.inventory).read_text()),a.mode),indent=2))
