#!/usr/bin/env python3
"""Verify graph and artifact freshness. Does not execute tests or certify their truth."""
import argparse, hashlib, json, re, sys
from pathlib import Path
STATUSES={'PENDING','READY','RUNNING','VERIFYING','DONE','BLOCKED','FAILED','SKIPPED'}
def digest(root,p):
    path=(root/p).resolve()
    if root not in path.parents or not path.is_file(): raise ValueError(f'Invalid artifact: {p}')
    return hashlib.sha256(path.read_bytes()).hexdigest()
def unique(items,key):
    out={}
    for x in items:
        k=x[key]
        if not isinstance(k,str) or not k or k in out: raise ValueError(f'Duplicate/invalid {key}: {k}')
        out[k]=x
    return out
def verify(root,release=False):
    root=Path(root).resolve(); problems=[]
    load=lambda p:json.loads((root/p).read_text(encoding='utf-8'))
    tasks=unique(load('.design-harness/GRAPH.json')['tasks'],'id');reqs=unique(load('quality/acceptance.json')['requirements'],'id')
    visited=set(); active=set()
    def visit(t):
        if t in active: raise ValueError('Cycle at '+t)
        if t in visited:return
        active.add(t)
        for d in tasks[t]['dependencies']:
            if d not in tasks: raise ValueError('Unknown dependency '+d)
            visit(d)
        active.remove(t);visited.add(t)
    for t,x in tasks.items():
        visit(t)
        if x['status'] not in STATUSES: problems.append(f'{t}: invalid status')
        if not set(x['requirements'])<=reqs.keys(): problems.append(f'{t}: unknown requirement')
        if x['status'] in {'READY','RUNNING','VERIFYING','DONE'} and any(tasks[d]['status']!='DONE' for d in x['dependencies']): problems.append(f'{t}: dependency not DONE')
        if release and x['mandatory'] and x['status']!='DONE': problems.append(f'{t}: mandatory task incomplete')
    latest={}
    for line in (root/'.design-harness/EVIDENCE.jsonl').read_text(encoding='utf-8').splitlines():
        if line.strip():
            e=json.loads(line); latest[(e['task_id'],e['requirement_id'],e['check_id'])]=e
    valid=set()
    for (t,r,c),e in latest.items():
        if t not in tasks or r not in reqs or r not in tasks[t]['requirements'] or c not in reqs[r]['checks'] or c not in tasks[t]['acceptance']:
            problems.append(f'{t}/{r}/{c}: invalid evidence reference');continue
        if e['result']!='PASS':continue
        try:
            if not e.get('timestamp') or not e.get('reviewer') or not e.get('inputs') or digest(root,e['artifact'])!=e['sha256'] or any(digest(root,p)!=h for p,h in e['inputs'].items()): raise ValueError('stale or incomplete')
            if not set(tasks[t]['files'])<=e['inputs'].keys():raise ValueError('task files missing from evidence inputs')
            valid.add((t,r,c))
        except (ValueError,OSError) as ex: problems.append(f'{t}/{r}/{c}: {ex}')
    for t,x in tasks.items():
        if x['status']=='DONE':
            if not x['acceptance'] or not x['requirements']: problems.append(f'{t}: no acceptance criteria')
            for r in x['requirements']:
                for c in set(x['acceptance'])&set(reqs.get(r,{}).get('checks',[])):
                    if (t,r,c) not in valid: problems.append(f'{t}/{r}/{c}: no fresh PASS')
            if any(not any((t,r,c) in valid for r in x['requirements']) for c in x['acceptance']):problems.append(f'{t}: check coverage incomplete')
    if release:
        if not reqs or not tasks:problems.append('Empty contract or graph')
        for r,x in reqs.items():
            if not x['mandatory']:continue
            if not x['checks']:problems.append(f'{r}: no checks')
            for c in x['checks']:
                if not any(er==r and ec==c and tasks[t]['status']=='DONE' for t,er,ec in valid):problems.append(f'{r}/{c}: uncovered mandatory check')
            if x['human_required'] and not x['human_approved']:problems.append(f'{r}: human approval missing')
    return problems
def main():
    p=argparse.ArgumentParser();p.add_argument('--root',default='.');p.add_argument('--release',action='store_true');a=p.parse_args()
    try:errors=verify(a.root,a.release)
    except (ValueError,TypeError,KeyError,OSError) as e:errors=[str(e)]
    for e in errors:print('FAIL:',e)
    if not errors:print('PASS: structural/freshness checks only; review test artifacts and approvals independently.')
    return bool(errors)
if __name__=='__main__':sys.exit(main())
