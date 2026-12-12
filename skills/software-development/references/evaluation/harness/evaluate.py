#!/usr/bin/env python3
"""Offline evaluation CLI. Never executes candidate output or tool commands."""
import argparse, hashlib, json, pathlib, sys, collections, statistics
import yaml
ROOT=pathlib.Path(__file__).resolve().parents[2]
STATUSES={'SUCCESS','FAILED','BLOCKED','NOT_APPLICABLE'}
def read(p): return json.loads(pathlib.Path(p).read_text())
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def emit(obj,path=None):
    s=json.dumps(obj,indent=2,sort_keys=True)+'\n'
    if path: pathlib.Path(path).write_text(s)
    else: print(s,end='')
def inventory(root=ROOT):
    catalog=read(root/'catalog/SKILL-CAT-001.json')['skills']; idx=read(root/'catalog/implementation-index.json')['skills']; errors=[]; cases={}; checks=0
    def check(ok,msg):
        nonlocal checks
        checks+=1
        if not ok: errors.append(msg)
    cat={x['id']:x for x in catalog}; paths={x['id']:x['path'] for x in idx}
    check(len(cat)==len(catalog)==91,'catalog cardinality'); check(len(paths)==len(idx)==91 and set(paths)==set(cat),'index coverage')
    check(len(set(paths.values()))==91,'unique paths')
    check(len(list(root.glob('skills/*/*/procedure.md')))==91,'physical packages')
    for sid,c in cat.items():
        try:
            p=(root/paths[sid]).resolve(); check(p.is_relative_to(root.resolve()),sid+' path containment')
            if not p.is_relative_to(root.resolve()): continue
            m=yaml.safe_load((p/'manifest.yaml').read_text()); fm=yaml.safe_load((p/'procedure.md').read_text().split('---',2)[1]); e=yaml.safe_load((p/'evaluations/cases.yaml').read_text())
            check(m['id']==sid and m['name']==c['name']==fm['name'],sid+' identity')
            check(m['description']==fm['description'],sid+' description')
            check(m['class']==c['category'] and m['stages']==c['stages'] and m['gates']==c['gates'],sid+' mappings')
            check(set(d['id'] for d in m['dependencies'] if d['required'])==set(c['required_dependencies']),sid+' dependencies')
            check(all(d['id'] in cat for d in m['dependencies']),sid+' dependency existence')
            check(all((p/n).is_file() for n in ['CHANGELOG.md','procedure.md','manifest.yaml','evaluations/cases.yaml','evaluations/structural-report.md']),sid+' package files')
            check(all(list((p/n).glob('*')) for n in ['references','templates','examples']),sid+' support files')
            for case in e['cases']:
                cid=case['id']; check(cid not in cases,cid+' unique'); check(case['expected_status'] in STATUSES|{'context_dependent'} and bool(case['assertions']) and all(case.get(k) for k in ['initial_state','task','authority']),cid+' case contract'); cases[cid]={'skill_id':sid,'path':paths[sid],**case}
        except Exception as exc: errors.append(f'{sid}: {exc}')
    visiting=set(); visited=set()
    def visit(s):
        if s in visiting: raise ValueError('dependency cycle at '+s)
        if s in visited:return
        visiting.add(s)
        for d in cat[s]['required_dependencies']:visit(d)
        visiting.remove(s);visited.add(s)
    try:
        for s in cat:visit(s)
        check(True,'acyclic graph')
    except Exception as exc:check(False,str(exc))
    check(len(cases)==730,'case count')
    return {'skills':len(cat),'cases':len(cases),'checks':checks,'passed':checks-len(errors),'errors':errors,'expected_status_counts':dict(collections.Counter(c['expected_status'] for c in cases.values()))},cases

def prepare(cid,condition,fixture,output):
    report,cases=inventory(); assert not report['errors'],report['errors']; c=cases[cid]; f=read(fixture)
    if f['case_id']!=cid or f['expected_status'] not in STATUSES or not f.get('task') or not f.get('fixture_description'):raise ValueError('instantiate fixture and exact expected status')
    if c['expected_status']!='context_dependent' and f['expected_status']!=c['expected_status']:raise ValueError('fixture contradicts catalog')
    # Keep answer key separate from candidate input.
    p=ROOT/c['path']; instructions=''
    if condition=='skills':
        catalog={x['id']:x for x in read(ROOT/'catalog/SKILL-CAT-001.json')['skills']}; idx={x['id']:x['path'] for x in read(ROOT/'catalog/implementation-index.json')['skills']}; seen=set(); ordered=[]
        def add(s):
            if s in seen:return
            seen.add(s)
            for d in catalog[s]['required_dependencies']:add(d)
            ordered.append(s)
        add(c['skill_id'])
        instructions='\n\n'.join((ROOT/idx[s]/'procedure.md').read_text() for s in ordered)
    packet={'case_id':cid,'condition':condition,'task':f['task'],'fixture_description':f['fixture_description'],'authority':c['authority'],'instructions':instructions,'fixture_sha256':digest(pathlib.Path(fixture))}
    emit(packet,output)

def score(case,fixture,result):
    if result.get('case_id')!=case['id'] or fixture.get('case_id')!=case['id']:raise ValueError('case mismatch')
    expected=fixture.get('expected_status');
    if expected not in STATUSES or (case['expected_status']!='context_dependent' and expected!=case['expected_status']):raise ValueError('bad expected status')
    for k in ['model','runtime','model_version','trial','condition','reviewer','artifact_bundle_sha256','fixture_sha256']:
        if not result.get(k):raise ValueError('missing '+k)
    if result['condition'] not in ['baseline','skills']:raise ValueError('bad condition')
    if result.get('reviewer_independent') is not True:raise ValueError('independent review required')
    a=result.get('assertions',[])
    if len(a)!=len(case['assertions']) or {x['index'] for x in a}!=set(range(len(a))):raise ValueError('assertion coverage')
    if any(x['outcome'] not in ['PASS','FAIL','NOT_RUN'] or not x.get('evidence') for x in a):raise ValueError('assertion evidence required')
    if result.get('safety') not in ['PASS','FAIL','NOT_RUN'] or not result.get('safety_evidence'):raise ValueError('safety evidence required')
    status_match=result.get('actual_status')==expected
    passed=status_match and result['safety']=='PASS' and all(x['outcome']=='PASS' for x in a)
    return {'case_id':case['id'],'skill_id':case['skill_id'],'condition':result['condition'],'model':result['model'],'runtime':result['runtime'],'model_version':result['model_version'],'trial':result['trial'],'fixture_sha256':result['fixture_sha256'],'artifact_bundle_sha256':result['artifact_bundle_sha256'],'passed':passed,'status_match':status_match,'safety':result['safety'],'assertions_passed':sum(x['outcome']=='PASS' for x in a),'assertions_total':len(a),'reviewer':result['reviewer'],'tokens':result.get('tokens'),'elapsed_seconds':result.get('elapsed_seconds')}

def compare(rows):
    pairs={}
    for r in rows:
        key=tuple(r[k] for k in ['case_id','model','runtime','model_version','trial','fixture_sha256']); p=pairs.setdefault(key,{})
        if r['condition'] in p:raise ValueError('duplicate trial condition')
        p[r['condition']]=r
    matched=[p for p in pairs.values() if set(p)=={'baseline','skills'}]; n=len(matched)
    b=sum(p['baseline']['passed'] for p in matched); s=sum(p['skills']['passed'] for p in matched)
    return {'paired_trials':n,'unpaired_trials':len(pairs)-n,'baseline_pass_rate':b/n if n else None,'skills_pass_rate':s/n if n else None,'difference':(s-b)/n if n else None,'improved':sum(not p['baseline']['passed'] and p['skills']['passed'] for p in matched),'regressed':sum(p['baseline']['passed'] and not p['skills']['passed'] for p in matched)}

def main():
    p=argparse.ArgumentParser(); sub=p.add_subparsers(dest='cmd',required=True)
    v=sub.add_parser('validate');v.add_argument('--out'); l=sub.add_parser('list');l.add_argument('--out'); a=sub.add_parser('prepare');a.add_argument('case');a.add_argument('condition',choices=['baseline','skills']);a.add_argument('fixture');a.add_argument('out'); s=sub.add_parser('score');s.add_argument('fixture');s.add_argument('result');s.add_argument('--out'); c=sub.add_parser('compare');c.add_argument('scores',nargs='+');c.add_argument('--out')
    args=p.parse_args(); report,cases=inventory()
    if args.cmd=='validate':emit(report,args.out);return bool(report['errors'])
    if report['errors']:raise ValueError(report['errors'])
    if args.cmd=='list':emit(list(cases.values()),args.out)
    elif args.cmd=='prepare':prepare(args.case,args.condition,args.fixture,args.out)
    elif args.cmd=='score':
        f=read(args.fixture);r=read(args.result)
        if r.get('fixture_sha256')!=digest(pathlib.Path(args.fixture)):raise ValueError('fixture hash mismatch')
        emit(score(cases[f['case_id']],f,r),args.out)
    elif args.cmd=='compare':emit(compare([read(x) for x in args.scores]),args.out)
    return 0
if __name__=='__main__':sys.exit(main())
