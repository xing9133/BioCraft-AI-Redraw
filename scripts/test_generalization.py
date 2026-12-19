"""Synthetic cross-domain routing and gate regression, not image recognition."""
import unittest,tempfile
from pathlib import Path
from plan_reconstruction import plan
from rework_plan import next_steps
from audit_strict_vector import audit
CASES={
 'signaling':['text','arrow','shape'],
 'cell_mechanism':['cell','organelle','text','inhibit'],
 'graphical_abstract':['organ','complex_illustration','connector','text'],
 'bioinformatics_schematic':['heatmap','scatter','network'],
 'chinese_workflow':['text','rect','arrow'],
 'unknown_structure':['unknown','icon'],
 'experimental_evidence':['micrograph','western_blot','text']
}
class Generalization(unittest.TestCase):
    def test_cross_domain(self):
        for name,kinds in CASES.items():
            with self.subTest(name=name):
                p=plan({'objects':[{'id':str(i),'kind':k} for i,k in enumerate(kinds)]})
                r=next_steps(p,{})
                self.assertFalse(r['complete'])
                self.assertEqual(len(r['objects']),len(kinds))
                self.assertEqual(len(p['blocked']),2 if name=='experimental_evidence' else 0)
                for o in p['objects']:
                    self.assertNotIn('preserve_original_raster',o['candidates'])
    def test_no_raster_fallback(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'candidate.svg'
            f.write_text('<svg xmlns="http://www.w3.org/2000/svg"><rect width="10" height="10"/><image href="data:image/png;base64,AAAA"/></svg>')
            self.assertFalse(audit(f)['passed'])
    def test_failed_candidate_not_locked(self):
        p=plan({'objects':[{'id':'a','kind':'organelle'}]})
        r=next_steps(p,{'a':[dict(engine='biocraft_search',artifact='a.svg',structure_ok=True,visual_ok=False,science_ok=True,editable_ok=True)]})
        self.assertEqual(r['objects'][0]['action'],'retry')
        self.assertEqual(r['objects'][0]['engine'],'semantic_svg')
if __name__=='__main__': unittest.main()
