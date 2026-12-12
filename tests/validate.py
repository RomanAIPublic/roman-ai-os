import json, hashlib, zipfile, importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; P=ROOT/'plugins/roman'
M=json.loads((P/'manifest.json').read_text(encoding='utf-8'))['entries']
assert len(M)==84 and len({e['source'] for e in M})==84
assert sum(e['kind']=='alias' for e in M)==15
assert sum(e['kind']=='new' for e in M)==15
assert len({e['path'] for e in M})==69
assert {p.parent.name for p in (P/'skills').glob('*/SKILL.md')}=={'build','plan','review','overnight','help'}
assert len(list((P/'skills').rglob('SKILL.md')))==5
assert len(list((P/'modules').iterdir()))==10
assert all((P/e['path']).is_file() for e in M)
assert all(e['public'] in {'build','plan','review','overnight','help'} for e in M)
with zipfile.ZipFile(ROOT/'legacy/AI_Builders_Club_All_Workflows_Community_v1.zip') as z:
    assert z.testzip() is None
    for e in M:
        if e['source_file']:
            data=z.read('AI_Builders_Club_All_Workflows/'+e['source_file'])
            assert hashlib.sha256(data).hexdigest()==e['source_sha256']
for e in M:
    if e['kind']=='alias': assert any(c['kind']=='migrated' and c['id']==e['id'] and c['path']==e['path'] for c in M)
spec=importlib.util.spec_from_file_location('router',P/'scripts/route.py'); router=importlib.util.module_from_spec(spec); spec.loader.exec_module(router)
for e in M:
    assert router.lookup(e['source'])==e
    assert router.lookup(e['id'])['path']==e['path']
try: router.lookup('not-a-real-workflow'); raise AssertionError('unknown accepted')
except ValueError: pass
for f in [ROOT/'.claude-plugin/marketplace.json',P/'.claude-plugin/plugin.json',P/'resources/context-packet.schema.json']:
    json.loads(f.read_text(encoding='utf-8'))
assert json.loads((P/'.claude-plugin/plugin.json').read_text())['name']=='roman'
assert json.loads((ROOT/'.claude-plugin/marketplace.json').read_text())['plugins'][0]['source']=='./plugins/roman'
print('PASS: 84 mapped entries; 69 unique paths; 15 aliases; 69 source hashes; 5 public skills; 10 modules; 168 lookup checks; invalid lookup rejected; manifests parsed.')
