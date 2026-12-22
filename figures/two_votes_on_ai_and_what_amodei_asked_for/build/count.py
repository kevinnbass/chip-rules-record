"""Counts the tables of this page again and looks whether README and LIMITS give the same numbers and words. Last line: count: PASS"""
import csv,re,sys
from pathlib import Path
H=Path(__file__).resolve().parent.parent;L=lambda n:list(csv.DictReader(open(H/'tables'/(n+'.tsv'),encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE));e=[]
V,B,C,W=map(L,('votes','essay_beside_the_bill','three_acts','words'));t=(H/'README.md').read_text(encoding='utf-8');l=(H/'LIMITS.md').read_text(encoding='utf-8');q=[w['words'] for w in W]
S={r['source_id']:r['address'] for r in csv.DictReader(open(H/'sources.tsv',encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE)}
n=lambda ch,k:sum(int(r[k]) for r in V if r['chamber']==ch);a,b,c,d,o=n('Senate','yes'),n('Senate','no'),n('House','yes'),n('House','no'),n('House','not_voting')
if a+b+n('Senate','not_voting')!=100 or c+d+o>435:e.append('the size of a chamber')
P={'R':'Republicans','D':'Democrats','I':'independents'}
R=[f'{a} to {b} in the Senate and {c} to {d} in the House',f'{a+b+c+d} votes were cast in the two, and one of them was a no',f'[{a} to {b}](',f'[{c} to {d}](',*(f"| {r['chamber']} | {P[r['party']]} | {r['yes']} | {r['no']} | {r['not_voting']} |" for r in V),*(f"| {r['act']} | {r['section_of_s_6088']} | {r['share_of_its_wording_in_that_section_percent']}% of {r['house_bill']} | {r['share_of_the_senate_bills_wording_percent']}% of {r['senate_bill']} | {r['highest_share_in_any_other_section_percent']}% |" for r in C),*(f'| "{r["the_essay"]}" | {r["section_of_s_6088"]} | {r["what_the_bill_does"]} |' for r in B)]
if b+d!=1:e.append('one no')
for w in R:
    if w not in t:e.append('README lacks '+w)
rs=next(int(r['yes']) for r in V if r['chamber']=='Senate' and r['party']=='R')
for w in(f'{rs} of the 53 Republican senators',f'{c} to {d} is not the whole House',f'{o} members did not vote'):
    if w not in l:e.append('LIMITS lacks '+w)
for r in C:
    if not int(r['share_of_its_wording_in_that_section_percent'])>3*int(r['highest_share_in_any_other_section_percent']) or r['said_on_the_floor'] not in q or f"Section {r['section_of_s_6088']} is" not in r['said_on_the_floor']:e.append('the act '+r['act'])
if [r['section_of_s_6088'] for r in B]!=['2','3','2','6','2, 3, 4','none']:e.append('the sections')
for r in B:
    if not any(r['the_essay'] in w['words'] and w['source_id']=='A1' for w in W) or (r['the_bill_or_the_floor'] and r['the_bill_or_the_floor'] not in q):e.append('no source for '+r['subject'])
for w in W:
    if S.get(w['source_id'])!=w['address']:e.append('the address of '+w['source_id'])
for w,k in(('409 to 2','409 - 2'),('369 to 22','369 - 22'),(f'{c} to {d}',f'{c} - {d}')):
    if w not in l or not any(k in x for x in q):e.append('the vote '+w)
K=lambda x:re.sub(r'\s+',' ',x).strip(' .,')
for x in (t+'\n'+l).split('\n'):
    Q=[K(x[2:])] if x.startswith('> ') else [K(k) for i,k in enumerate(x.split('"')) if i%2]
    for k in Q:
        if k and k not in('Temporary Pause','We Must Pace the Frontier, Part 2') and not any(re.search(r'(?<!not )(?<![A-Za-z])'+re.escape(k)+r'(?![A-Za-z])',w) for w in q):e.append('no source for the words '+k[:60])
print('count: PASS' if not e else 'count: FAIL '+'; '.join(e));sys.exit(bool(e))
