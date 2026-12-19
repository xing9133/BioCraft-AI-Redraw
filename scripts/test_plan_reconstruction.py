import unittest
from plan_reconstruction import plan
class Tests(unittest.TestCase):
    def test_routes(self):
        r=plan({'objects':[{'id':'a','kind':'text'},{'id':'b','kind':'organelle'},{'id':'c','kind':'heatmap'}]})
        self.assertEqual([x['candidates'][0] for x in r['objects']],['native_text','biocraft_search','semantic_svg'])
    def test_strict(self):
        r=plan({'objects':[{'id':'a','kind':'micrograph'}]})
        self.assertEqual(r['blocked'],['a'])
    def test_mixed(self):
        r=plan({'objects':[{'id':'a','kind':'micrograph'}]},'mixed')
        self.assertEqual(r['objects'][0]['candidates'],['preserve_original_raster'])
    def test_unknown(self):
        self.assertEqual(plan({'objects':[{'id':'a','kind':'other'}]})['objects'][0]['candidates'][0],'vision_review')
    def test_duplicate(self):
        with self.assertRaises(ValueError): plan({'objects':[{'id':'a'},{'id':'a'}]})
