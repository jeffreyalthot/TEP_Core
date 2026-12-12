import unittest,tempfile,json,runpy
from pathlib import Path
from tep_unbounded import run
from tep_extension import generate
class ExtensionTests(unittest.TestCase):
    def test_generated(self):
        with tempfile.TemporaryDirectory() as p:
            run(p,35); out=Path(p)/'extensions'; names=generate(Path(p)/'progress.json',out)
            self.assertEqual(len(names),6)
            for n in names: self.assertTrue(runpy.run_path(str(out/n))['verified_consequence']())
    def test_invalid(self):
        with tempfile.TemporaryDirectory() as p:
            run(p,35); f=Path(p)/'progress.json'; d=json.loads(f.read_text()); next(iter(d['certificates'].values()))['target']=[]; f.write_text(json.dumps(d)); self.assertRaises(ValueError,generate,f,Path(p)/'extensions')
