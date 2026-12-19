import tempfile, unittest
from pathlib import Path
from audit_strict_vector import audit
class GateTests(unittest.TestCase):
    def check(self,body):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'test.svg'
            p.write_text('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">'+body+'</svg>')
            return audit(p)['passed']
    def test_vector(self):
        self.assertTrue(self.check('<defs><linearGradient id="a"><stop offset="0" stop-color="red"/></linearGradient></defs><circle r="10" fill="url(#a)"/>'))
    def test_raster(self):
        self.assertFalse(self.check('<rect width="10" height="10"/><image href="data:image/png;base64,AAAA"/>'))
    def test_external(self):
        self.assertFalse(self.check('<path d="M0 0L1 1"/><use href="other.svg#a"/>'))
    def test_missing(self):
        self.assertFalse(self.check('<circle r="5" fill="url(#missing)"/>'))
    def test_duplicate(self):
        self.assertFalse(self.check('<circle id="a" r="5"/><circle id="a" r="6"/>'))
    def test_filter(self):
        self.assertFalse(self.check('<filter id="a"><feImage href="foo.png"/></filter><circle r="5"/>'))
    def test_empty(self):
        self.assertFalse(self.check('<g/>'))
if __name__=='__main__': unittest.main()
