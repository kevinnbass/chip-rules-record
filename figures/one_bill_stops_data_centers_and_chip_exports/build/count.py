"""Counts the tables of this page again and looks whether README and LIMITS give the same numbers and words. Last line: count: PASS"""
import csv,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent;L=lambda n:list(csv.DictReader(open(H/'tables'/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE));e=[]
N,A,C,O,W=map(L,('names','halves','conditions','others_with_both','words'));t=(H/'README.md').read_text(encoding='utf-8');l=(H/'LIMITS.md').read_text(encoding='utf-8');q=[w['words'] for w in W]
S={r['source_id']:r['address'] for r in csv.DictReader(open(H/'sources.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
n=len({r['member'] for r in N});hd=[r for r in N if r['chamber']=='House'];se=[r for r in N if r['chamber']=='Senate']
if n!=len(N) or any(r['party']!='D' or r['bill']!='H.R. 9442' for r in hd) or [(r['party'],r['bill'],r['as']) for r in se]!=[('I','S. 4214','sponsor')] or sum(r['as']=='sponsor' for r in N)!=2:e.append('the names')
y=sum(r['vote_on_chip_controls_december_21_2026']=='yes' for r in hd);o=sum(r['vote_on_chip_controls_december_21_2026']=='did not vote' for r in hd);c=[r for r in N if r['china_chip_bills_too']!='none']
if y+o!=len(hd):e.append('the votes')
if min(r['date'] for r in hd)!='2026-06-24' or se[0]['date']!='2026-03-25':e.append('the dates')
M='January February March April May June July August September October November December'.split()
d=lambda x:f"{M[int(x[5:7])-1]} {int(x[8:])}, {x[:4]}"
for w in(f'{n} members of Congress have their names on it',f'## The {n} names',f'{len(hd)} House Democrats and Senator Sanders',f'{y} of the {len(hd)} voted for it and {o} did not vote',f'{len(c)} of them are also on a bill',*(f"{r['member']} ({r['china_chip_bills_too']})" for r in c),*(f"| {r['member']} | {r['state']} | {d(r['date'])} | {r['vote_on_chip_controls_december_21_2026']} |" for r in N),*(f"| {r['member']} ({r['party']}, {r['state']}) |" for r in O if r['member']!='Bernie Sanders')):
    if w not in t:e.append('README lacks '+w)
if t.count('| [')<len(O)-1 or f'{n} of 535 members' not in l:e.append('a count')
for a in A:
    for p in a['words'].split(' [...] '):
        if p not in q or f'"{p}"' not in t:e.append('the words of half '+a['half'])
if [a['section'] for a in A]!=['3(b)','4(b)']:e.append('the sections')
for x in C:
    if x['words'] not in q or f'"{x["words"]}"' not in t:e.append('the condition '+x['place'])
for r in O:
    for k,s in(('on_chips','chips'),('at_home','home')):
        if S.get(r[s+'_source'])!=r[s+'_address'] or not(r[k].startswith('cosponsor of') or any(r[k] in w['words'] and w['source_id']==r[s+'_source'] for w in W)):e.append('no source for '+r[k])
for w in W:
    if S.get(w['source_id'])!=w['address']:e.append('the address of '+w['source_id'])
K=lambda x:re.sub(r'\s+',' ',x).strip(' .,')
for x in (t+'\n'+l).split('\n'):
    P=[K(x[2:])] if x.startswith('> ') else [K(k) for i,k in enumerate(x.split('"')) if i%2]
    for k in P:
        if k and k!='comparable' and not any(re.search(r'(?<!not )(?<![A-Za-z])'+re.escape(k)+r'(?![A-Za-z])',w) for w in q):e.append('no source for the words '+k[:60])
        if k=='comparable' and not any('comparable' in w for w in q):e.append('comparable')
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
