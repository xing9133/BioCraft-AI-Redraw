import unittest
from PIL import Image,ImageDraw
from compare_render import compare

class CompareTests(unittest.TestCase):
    def setUp(self):
        self.a=Image.new('RGB',(100,100),'white')
        self.inv={'objects':[{'id':'left','bbox':[0,0,.5,1]},{'id':'right','bbox':[.5,0,.5,1]}]}
    def test_identical(self):
        self.assertEqual(compare(self.a,self.a,self.inv)['global_mae'],0)
    def test_local_error(self):
        b=self.a.copy()
        ImageDraw.Draw(b).rectangle((0,0,49,99),fill='black')
        r=compare(self.a,b,self.inv)
        self.assertEqual(r['global_mae'],127.5)
        self.assertEqual(r['objects'][0]['id'],'left')
        self.assertEqual(r['objects'][0]['mae'],255)
        self.assertEqual(r['objects'][1]['mae'],0)
    def test_aspect(self):
        self.assertEqual(compare(self.a,Image.new('RGB',(200,100),'white'),self.inv)['aspect_ratio_error'],1)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            compare(self.a,self.a,{'objects':[{'id':'bad','bbox':[.9,0,.5,1]}]})
if __name__=='__main__': unittest.main()
