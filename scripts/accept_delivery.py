"""Fail closed on incomplete reconstruction records; not a visual certificate."""
import argparse,json
from pathlib import Path
from audit_strict_vector import audit
from plan_reconstruction import plan
from rework_plan import next_steps
def accept(directory):
    p=Path(directory).resolve()
    def load(n): return json.loads((p/n).read_text(encoding='utf-8-sig'))
    inventory=load('inventory.json')
    reviews=load('reviews.json')
    route=plan(inventory,'strict')
    steps=next_steps(route,reviews)
    errors=[]
    if not route['objects']: errors.append('Empty inventory')
    if not steps['complete']: errors.append('Unapproved or blocked objects remain')
    for row in steps['objects']:
        if row['action']!='lock': continue
        f=(p/row['artifact']).resolve()
        if not f.is_relative_to(p) or not f.is_file() or not f.stat().st_size:
            errors.append('Missing or invalid evidence: '+row['id'])
    for name in ('final.svg','final.biocraft','final.png','review.md'):
        f=p/name
        if not f.is_file() or not f.stat().st_size: errors.append('Missing '+name)
    gate=audit(p/'final.svg') if (p/'final.svg').is_file() else {'passed':False}
    if not gate['passed']: errors.append('Strict SVG audit failed')
    return dict(passed=not errors,errors=errors,steps=steps,vector_audit=gate,limitations='Checks declared inventory and evidence files, not completeness of visual recognition or truth of agent review. Desktop editing and visual fidelity remain separate.')
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('directory');args=a.parse_args()
    try: result=accept(args.directory)
    except (ValueError,OSError,KeyError,TypeError) as e: result=dict(passed=False,errors=[str(e)])
    (Path(args.directory)/'delivery-audit.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))
    raise SystemExit(0 if result['passed'] else 1)
