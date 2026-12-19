import unittest
from rework_plan import next_steps
class Tests(unittest.TestCase):
    def setUp(self):
        self.p={'objects':[{'id':'a','candidates':['native']},{'id':'b','candidates':['library','svg']}]}
    def test_lock_and_retry(self):
        r=next_steps(self.p,{'a':[dict(engine='native',artifact='a.svg',structure_ok=True,visual_ok=True,science_ok=True,editable_ok=True)],'b':[dict(engine='library',visual_ok=False)]})
        self.assertEqual(r['objects'][0]['action'],'lock')
        self.assertEqual(r['objects'][1]['engine'],'svg')
        self.assertFalse(r['complete'])
    def test_budget(self):
        self.assertEqual(next_steps(self.p,{'b':[{'engine':'library'}]*3})['objects'][1]['action'],'blocked')
    def test_no_evidence(self):
        self.assertEqual(next_steps(self.p,{'a':[{'engine':'native','structure_ok':True}]})['objects'][0]['action'],'retry')
    def test_unknown(self):
        with self.assertRaises(ValueError): next_steps(self.p,{'x':[]})
