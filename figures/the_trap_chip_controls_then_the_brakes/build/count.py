"""Counts the tables of this page again and looks whether README and LIMITS give the same numbers and words. Last line: count: PASS"""
import csv,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent;L=lambda n:list(csv.DictReader(open(H/'tables'/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE));e=[]
R,M,S,V,W=L('republicans'),L('measures'),L('steps'),L('vote_of_december_21_2026'),L('words');t=(H/'README.md').read_text(encoding='utf-8');l=(H/'LIMITS.md').read_text(encoding='utf-8');n=len({r['member'] for r in R})
if n!=len(R) or any(r['party']!='R' for r in R):e.append('a name twice or another party')
for m in M:
    if sum(r['measure']==m['measure'] for r in R)!=int(m['republicans']):e.append('the Republicans of '+m['measure'])
v=lambda p,k:sum(int(x['members']) for x in V if (p is None or x['party']==p) and x['vote']==k);yes=v(None,'Yea');no=v(None,'Nay');out=v(None,'Not Voting')
if [s['number'] for s in S]!=['',str(n),'',f'{yes} to {no}','']:e.append('the numbers of the steps')
if [s['taken'] for s in S]!=['yes']*4+['no'] or [s['date'] for s in S]!=sorted(s['date'] for s in S):e.append('the order of the steps')
if min(r['date'] for r in R)!=S[1]['date']:e.append('the first day')
q=[w['words'] for w in W];first=t.split('\n')[0]
if S[-1]['words'] not in first or not any(w['source_id']=='S17' and w['words'].startswith(first.split('"')[1]) for w in W):e.append('the sentence of the title')
if t.count('\n> 1. ')!=1 or t.count('\n> 3. ')!=1:e.append('the three things')
for s in S:
    if s['quoted']=='yes' and not any(s['words'] in w for w in q):e.append('no source for '+s['words'])
for w in(f'{yes} to {no}',f'{n} House Republicans have put their names',*(f"| {r['member']} | {r['state']} | {r['measure']} |" for r in R)):
    if w not in t:e.append('README lacks '+w)
for w in(f'What the {n} Republicans backed',f'{out} members did not vote',f"{v('R','Yea')} Republicans and {v('D','Yea')} Democrats voted yes"):
    if w not in l:e.append('LIMITS lacks '+w)
K=lambda x:re.sub(r'\s+',' ',x).strip(' .,')
for x in (t+'\n'+l).split('\n'):
    if x.startswith('> '):P=[K(k) for k in re.split(r', and strengthening our hand in negotiations on reducing risks\. |, and strengthening',re.sub(r'^\d\. ','',x[2:]))]
    else:P=[K(k) for i,k in enumerate(x.split('"')) if i%2]
    for k in P:
        if k and k not in('AI Bill of Rights','We Must Pace the Frontier, Part 2') and not any(re.search(r'(?<!not )(?<![A-Za-z])'+re.escape(k),w) for w in q):e.append('no source for the words '+k[:60])
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
