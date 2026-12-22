"""Looks for every quotation of README and LIMITS in tables/words.tsv and compares the table of the page with tables/side_by_side.tsv. Last line: count: PASS"""
import csv,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent;L=lambda n:list(csv.DictReader(open(H/'tables'/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
W,S=L('words'),L('side_by_side');src={r['source_id'] for r in csv.DictReader(open(H/'sources.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)};e=[]
t=(H/'README.md').read_text(encoding='utf-8');l=(H/'LIMITS.md').read_text(encoding='utf-8');q=[w['words'] for w in W];K=lambda x:re.sub(r'\s+',' ',x).strip(' .,')
block=[x[2:] for x in t.split('\n') if x.startswith('> ')]
for b in block:
    if b not in q:e.append('not in words.tsv: '+b[:60])
for w in q:
    if w not in block and w not in l:e.append('not on the page: '+w[:60])
for x in (t+'\n'+l).split('\n'):
    if not x.startswith('> '):
        for k in x.split('"')[1::2]:
            if K(k) and K(k)!='Kill switch' and not any(K(k) in w for w in q):e.append('no source for '+k[:60])
rows=[[c.strip().strip('"') for c in x.strip('|').split('|')] for x in t.split('\n') if x.startswith(('| Inspections','| Location','| Ownership'))]
if len(rows)!=len(S):e.append('the table has another number of rows')
for r,s in zip(rows,S):
    if r[0].lower()!=s['what'] or r[1]!=s['huang_december_10_2026'] or r[2]!=(s['chip_bill_december_21_2026'] or 'not asked for') or (s['on_the_bill_s_list']=='yes')!=bool(s['chip_bill_december_21_2026']):e.append('row of '+s['what'])
if {x['source_id'] for x in W}-src:e.append('a source without an address')
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
