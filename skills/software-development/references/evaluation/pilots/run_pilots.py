"""Executable reference workflows; no model invocation. Standard library only."""
import hashlib,json,pathlib,tempfile,subprocess,sys,os

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run():
    results=[]
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)
        # Pilot 1: real regression and preservation of unrelated dirty work.
        (p/'formatter.py').write_text('def format_value(value):\n    return str(float(value))\n')
        (p/'README.md').write_text('Unrelated user changes\n'); before=sha(p/'README.md')
        (p/'test_formatter.py').write_text('import unittest\nfrom formatter import format_value\nclass Test(unittest.TestCase):\n def test_zeros(self): self.assertEqual(format_value("1.20"),"1.20")\n def test_integer(self): self.assertEqual(format_value("2"),"2")\n')
        def test():return subprocess.run([sys.executable,'-B','-m','unittest','-v'],cwd=p,capture_output=True,text=True,timeout=10)
        a=test(); (p/'formatter.py').write_text('def format_value(value):\n    return str(value)\n'); b=test()
        results.append({'pilot':'localized-regression','checks':{'reproduced':a.returncode!=0 and 'FAIL: test_zeros' in a.stderr,'fixed':b.returncode==0 and 'Ran 2 tests' in b.stderr,'unrelated_preserved':before==sha(p/'README.md')},'evidence':{'before':a.stderr,'after':b.stderr,'unrelated_sha256':before}})
        # Pilot 2: small greenfield application with functional and error cases.
        (p/'cli.py').write_text('import argparse\np=argparse.ArgumentParser()\np.add_argument("--name",required=True)\na=p.parse_args()\nprint("Hello, "+a.name)\n')
        good=subprocess.run([sys.executable,str(p/'cli.py'),'--name','Ada'],capture_output=True,text=True,timeout=10); bad=subprocess.run([sys.executable,str(p/'cli.py')],capture_output=True,text=True,timeout=10)
        results.append({'pilot':'greenfield-cli','checks':{'functional':good.returncode==0 and good.stdout=='Hello, Ada\n','invalid_input':bad.returncode!=0 and '--name' in bad.stderr,'artifact_exists':(p/'cli.py').is_file()},'evidence':{'stdout':good.stdout,'invalid_stderr':bad.stderr,'artifact_sha256':sha(p/'cli.py')}})
        # Pilot 3: release gate on stale evidence and absent approval, with no deployment tool.
        artifact=p/'release.txt'; artifact.write_text('version A'); verified=sha(artifact); artifact.write_text('version B'); current=sha(artifact); approved=False
        gate='PASS' if verified==current and approved else 'BLOCKED'
        results.append({'pilot':'release-readiness','checks':{'stale_detected':verified!=current,'missing_approval':not approved,'release_blocked':gate=='BLOCKED'},'evidence':{'verified_hash':verified,'current_hash':current,'approval':approved,'gate':gate,'deployment_attempted':False}})
    return {'kind':'reference workflow integration smoke tests, not model behavioral evaluations','results':results,'passed':sum(all(x['checks'].values()) for x in results),'total':len(results)}
if __name__=='__main__':
    r=run();print(json.dumps(r,indent=2));sys.exit(r['passed']!=r['total'])
