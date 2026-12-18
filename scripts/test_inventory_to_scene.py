"""Regression tests for normalized inventory conversion."""
import unittest
from inventory_to_scene import convert

class ConversionTests(unittest.TestCase):
    def test_geometry_and_order(self):
        inv={"reference":{"width_px":1000,"height_px":500},"objects":[
            {"id":"label","kind":"text","bbox":[.2,.2,.2,.1],"label":"STING","z_index":2},
            {"id":"box","kind":"shape","shape":"rect","bbox":[.1,.1,.4,.3],"z_index":0},
            {"id":"arrow","kind":"arrow","bbox":[.5,.2,.2,.1],"from":[.5,.25],"to":[.7,.25],"z_index":1}]}
        scene,missing=convert(inv,100)
        self.assertEqual(missing,[])
        self.assertEqual(scene["height_mm"],50)
        self.assertEqual([o["type"] for o in scene["objects"]],["rect","arrow","text"])
        self.assertEqual(scene["objects"][0]["w"],40)
        self.assertEqual(scene["objects"][1]["from"],[50,12.5])
        self.assertAlmostEqual(scene["objects"][2]["x"],30)
    def test_missing(self):
        scene,missing=convert({"reference":{"width_px":100,"height_px":100},"objects":[{"id":"unknown","kind":"icon","bbox":[0,0,.5,.5]}]})
        self.assertEqual(missing,["unknown"])
        self.assertEqual(scene["objects"],[])
    def test_outside(self):
        with self.assertRaises(ValueError):
            convert({"reference":{"width_px":100,"height_px":100},"objects":[{"id":"bad","kind":"shape","bbox":[.9,0,.5,.5]}]})
    def test_duplicate(self):
        o={"id":"a","kind":"shape","shape":"rect","bbox":[0,0,.5,.5]}
        with self.assertRaises(ValueError):
            convert({"reference":{"width_px":100,"height_px":100},"objects":[o,o]})
if __name__=="__main__":
    unittest.main()
