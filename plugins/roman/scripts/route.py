"""Read-only exact procedure/legacy lookup; semantic routing is performed by Claude."""
import argparse, json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def lookup(query):
    q=query.strip().lstrip('/')
    rows=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))['entries']
    exact=[r for r in rows if r['source']==q]
    if exact: return exact[0]
    matches=[r for r in rows if r['id']==q and r['kind']!='alias']
    if len(matches)==1: return matches[0]
    raise ValueError('ID necunoscut; folosește modul/id sau comanda istorică exactă')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('id'); a=p.parse_args()
    try: print(json.dumps(lookup(a.id),ensure_ascii=False,indent=2))
    except ValueError as e: p.error(str(e))
