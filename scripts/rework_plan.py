"""Object-level retry planning. Review evidence is supplied by the vision agent."""
import argparse,json
from pathlib import Path
def next_steps(plan,reviews,max_attempts=3):
    if not isinstance(max_attempts,int) or max_attempts<1: raise ValueError('Invalid attempt limit')
    objects=plan['objects']; ids=[o['id'] for o in objects]
    if len(set(ids))!=len(ids): raise ValueError('Duplicate object IDs')
    if set(reviews)-set(ids): raise ValueError('Unknown reviewed object')
    rows=[]
    for o in objects:
        oid=o['id']; history=reviews.get(oid,[])
        candidates=o['candidates']
        for r in history:
            if r['engine'] not in candidates: raise ValueError('Unknown engine')
        approved=[r for r in history if all(r.get(k) is True for k in ('structure_ok','visual_ok','science_ok','editable_ok')) and r.get('artifact')]
        if approved:
            rows.append(dict(id=oid,action='lock',artifact=approved[-1]['artifact']))
        elif not candidates or len(history)>=max_attempts:
            rows.append(dict(id=oid,action='blocked',reason='No eligible route or retry budget exhausted'))
        else:
            unused=[e for e in candidates if e not in [r['engine'] for r in history]]
            rows.append(dict(id=oid,action='retry' if history else 'build',engine=(unused or candidates)[0],attempt=len(history)+1))
    return dict(objects=rows,complete=all(r['action']=='lock' for r in rows),limitations='Planning only; review evidence must be verified by the executing agent.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('plan');p.add_argument('reviews');p.add_argument('output');a=p.parse_args()
    Path(a.output).write_text(json.dumps(next_steps(json.loads(Path(a.plan).read_text()),json.loads(Path(a.reviews).read_text())),indent=2))
