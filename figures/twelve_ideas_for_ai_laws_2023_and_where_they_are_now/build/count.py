"""Checks this page against its own papers and tables.  python3 -IB build/count.py --check"""
import re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]
def bad(m): F.append(m)
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    for i,r in enumerate(L):
        if len(r)!=len(L[0]): bad(f'{n} line {i+1}: {len(r)} cells')
    return [dict(zip(L[0],r)) for r in L[1:]]
def norm(t): return re.sub(r'\s+([,.;])',r'\1',re.sub(r'\s+',' ',re.sub(r'(\w)-\s*\n\s*(\w)',r'\1\2',t)).replace('\u2019',"'").replace('\u2018',"'").replace("''",'"').replace('\u201c','"').replace('\u201d','"')).strip()
PAP={'S3':'S6088_enrolled.txt','S4':'SB53_2025_chaptered.txt','S5':'SB1047_2024_as_passed.txt','S6':'SB1047_2024_veto_message.txt'}
RAW={s:(O/'papers'/f).read_text(errors='replace') for s,f in PAP.items()}; P={s:norm(t) for s,t in RAW.items()}
Q=rows('tables/quotations.tsv'); q={r['id']:r for r in Q}; S={r['source_id']:r for r in rows('sources.tsv')}
if len(q)!=len(Q): bad('an id stands twice')
for r in Q:
    if r['source_id'] not in S: bad(r['id']+' has no source')
    if r['source_id'] in P and norm(r['words']) not in P[r['source_id']]: bad(r['id']+' is not in its paper')
pages=RAW['S3'].split('\f')
for r in Q:
    m=re.match(r'page (\d+)',r['place'])
    if r['source_id']=='S3':
        n=int(m.group(1)); 
        if norm(r['words'])[:60] not in norm(pages[n-1]+' '+pages[n]) : bad(r['id']+' is not on page '+str(n))
if 'antitrust' in P['S3'].lower(): bad('the word antitrust is in the chip bill')
T=rows('tables/the_twelve.tsv'); five=[r['number'] for r in T if r['one_of_the_five']=='yes']
if [r['number'] for r in T]!=[str(i) for i in range(1,13)]: bad('not twelve in order')
if five!=['2','3','5','6','10']: bad('the five are '+','.join(five))
pic=[l for l in (O/'README.md').read_text().split('\n') if l.startswith('![')]
if pic:                                                   # the words under the picture say what the table says
    w=pic[0]; g=lambda s:[r['number'] for r in T if r['one_of_the_five']=='yes' and r['source_id']==s]
    if len(pic)!=1 or not w.endswith('](CARD__v2.png)') or not w.startswith('![Twelve numbered squares for the 12 ideas'): bad('the picture line')
    if g('S3')!=['2','3'] or 'Numbers 2 and 3 are filled in black: in the chip bill that Congress passed.' not in w: bad('the black squares')
    if g('S4')!=['5','6','10'] or "Numbers 5, 6 and 10 are filled in green: in California's AI safety law." not in w: bad('the green squares')
    if 'The other seven are empty: in neither.' not in w or len(T)-len(five)!=7: bad('the empty squares')
    for k in ('with no license for clusters in it','law in California, SB 53, 2025','passed in California, vetoed, SB 1047, 2024','April 17, 2023'):
        if k not in w: bad('the picture line: '+k)
for r in T:
    if (r['source_id'] in('S3','S4'))!=(r['one_of_the_five']=='yes'): bad('row '+r['number']+': the five are those of the chip bill and SB 53')
    for i in r['quotation_ids'].split():
        if i not in q: bad('row '+r['number']+' names '+i)
R=(O/'README.md').read_text(); LM=(O/'LIMITS.md').read_text(); own={norm(r['words']) for r in Q}
for r in T:
    line=[l for l in R.split('\n') if l.startswith(f"| {r['number']} |")]
    if len(line)!=1 or f"| {r['where_it_stands']} | {r['what_is_different']} |" not in line[0]: bad('README row '+r['number'])
    if not any(x['words']==r['the_idea_in_his_words'] and x['place']=='idea '+r['number'] for x in Q): bad('words of idea '+r['number'])
for a in rows('tables/left_off_the_list.tsv'):
    if a['words']!=q[a['quotation_id']]['words'] or a['words'] not in R: bad('left off: '+a['what'])
allw=' '.join(own)+' '+norm(' '.join(' '.join(r.values()) for r in T))
for name,t in (('README',R),('LIMITS',LM)):
    for l in t.split('\n'):
        k=norm(re.sub(r'\]\([^)]*\)',']',l))
        for m in re.finditer(r'"([^"]{3,})"',re.sub(r'"US boosting"','US boosting',k)):
            w=m.group(1).strip()
            if w=='12 tentative ideas for US AI policy' and w in S['S1']['what']: continue
            if w.rstrip('.') not in re.sub(r'"US boosting"','US boosting',allw) and w not in ('tentative','Most of the policies','Export control','export control','China','Weakly','weakly','No law found','no federal program found','purposely not mentioned','more analysis could flip me back'): bad(f'{name}: not among the quotations: {w[:70]}')
WC={r['word']:int(r['times']) for r in rows('tables/words_in_the_post.tsv')}
if WC['China'] or f'stands there {WC["export control"]} times' not in R: bad('word count')
NUM={'April 17, 2023','September 29, 2024','October 2023','February 2023','January 2025','May 2025','June 2026','May 2024','August 2026','December 23, 2026','January 2, 2027','December 2025','December 2026'}
for d in re.findall(r'(?:January|February|March|April|May|June|July|August|September|October|November|December)(?: \d{1,2},)? 20\d\d',R):
    if d not in NUM and d not in ('April 2023','August 2024'): bad('README date '+d)
if '$10.9 million' not in q['Q91']['words'] or '$10.9 million' not in R: bad('10.9')
if 'Five of them' not in R.split('\n')[0] or 'Numbers 2, 3, 5, 6 and 10 are the five.' not in R: bad('the five in the README')
for u in re.findall(r'\]\(([^)]+)\)',R+LM):
    if u.startswith('http'):
        if u not in {s['address'] for s in S.values()}: bad('address '+u)
    elif not (O/u).exists() and u!='CARD.png': bad('no file '+u)
print('\n'.join(F)) if F else None
print('count:','FAIL' if F else 'PASS',f'({len(Q)} quotations, {len(T)} ideas, {len(five)} of them in the chip bill or in SB 53)'); sys.exit(bool(F))
