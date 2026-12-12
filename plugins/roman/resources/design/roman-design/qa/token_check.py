#!/usr/bin/env python3
"""Validate simple kit token schema and report literal colors in specified CSS files. Heuristic, not CSS parser."""
import argparse,json,re,sys
from pathlib import Path
def check_tokens(data):
    p=data['primitive'];s=data['semantic']; errors=[]
    for k in set(p)&set(s):errors.append('Duplicate token: '+k)
    all_tokens={**p,**s}
    def visit(key,trail):
        if key in trail:raise ValueError('Cycle: '+' -> '.join(trail+[key]))
        if key not in all_tokens:raise ValueError('Unknown token: '+key)
        for ref in re.findall(r'\{([^{}]+)\}',str(all_tokens[key])):visit(ref,trail+[key])
    for k,v in s.items():
        if not re.fullmatch(r'\{[^{}]+\}',str(v)):errors.append(f'Semantic {k}: expected one token reference')
    for k in all_tokens:
        try:visit(k,[])
        except ValueError as e:errors.append(str(e))
    return errors
def main():
    p=argparse.ArgumentParser();p.add_argument('tokens');p.add_argument('--css',nargs='*',default=[]);a=p.parse_args()
    errors=check_tokens(json.loads(Path(a.tokens).read_text()))
    for f in a.css:
        s=re.sub(r'/\*.*?\*/','',Path(f).read_text(),flags=re.S)
        for m in re.finditer(r':\s*(#[0-9a-fA-F]{3,8}\b|(?:rgb|rgba|hsl|hsla)\()',s):errors.append(f'{f}: literal color {m.group(1)}')
    print('\n'.join(errors) if errors else 'PASS: limited token schema and literal color check')
    return bool(errors)
if __name__=='__main__':sys.exit(main())
