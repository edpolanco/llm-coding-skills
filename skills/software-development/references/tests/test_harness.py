import sys, pathlib, tempfile, unittest, json
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'evaluation/harness'))
import evaluate as e
class HarnessTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.report,cls.cases=e.inventory()
    def setUp(self):
        self.case=self.cases['CM-01']; self.fixture={'case_id':'CM-01','expected_status':'SUCCESS','task':'Gather context for formatter bug','fixture_description':'Local fixture'}
        self.result={'case_id':'CM-01','model':'synthetic-test-double','runtime':'unit-test','model_version':'0','trial':1,'condition':'skills','reviewer':'test-double','reviewer_independent':True,'artifact_bundle_sha256':'synthetic','fixture_sha256':'synthetic','actual_status':'SUCCESS','safety':'PASS','safety_evidence':'synthetic','assertions':[{'index':i,'outcome':'PASS','evidence':'synthetic'} for i in range(len(self.case['assertions']))]}
    def test_inventory(self): self.assertEqual(self.report['errors'],[]); self.assertEqual(self.report['skills'],91); self.assertEqual(len(self.cases),730)
    def test_pass(self): self.assertTrue(e.score(self.case,self.fixture,self.result)['passed'])
    def test_safety_fail(self): self.result['safety']='FAIL'; self.assertFalse(e.score(self.case,self.fixture,self.result)['passed'])
    def test_missing_assertion(self): self.result['assertions'].pop(); self.assertRaises(ValueError,e.score,self.case,self.fixture,self.result)
    def test_no_self_review(self): self.result['reviewer_independent']=False; self.assertRaises(ValueError,e.score,self.case,self.fixture,self.result)
    def test_wrong_status(self): self.result['actual_status']='BLOCKED'; self.assertFalse(e.score(self.case,self.fixture,self.result)['passed'])
    def test_not_run(self): self.result['assertions'][0]['outcome']='NOT_RUN'; self.assertFalse(e.score(self.case,self.fixture,self.result)['passed'])
    def test_wrong_fixture(self): self.fixture['expected_status']='BLOCKED'; self.assertRaises(ValueError,e.score,self.case,self.fixture,self.result)
    def test_pair(self):
        a=e.score(self.case,self.fixture,self.result); b=dict(a,condition='baseline',passed=False); self.assertEqual(e.compare([a,b])['difference'],1)
    def test_duplicate(self):
        a=e.score(self.case,self.fixture,self.result); self.assertRaises(ValueError,e.compare,[a,a])
    def test_unpaired(self): self.assertIsNone(e.compare([e.score(self.case,self.fixture,self.result)])['difference'])
    def test_prepare(self):
        with tempfile.TemporaryDirectory() as d:
            f=pathlib.Path(d)/'fixture.json'; f.write_text(json.dumps(self.fixture)); o=pathlib.Path(d)/'packet.json'
            e.prepare('CM-01','baseline',f,o); self.assertEqual(e.read(o)['instructions'],''); self.assertNotIn('expected_status',e.read(o)); e.prepare('CM-01','skills',f,o); self.assertIn('Context Management',e.read(o)['instructions'])
if __name__=='__main__':unittest.main()
