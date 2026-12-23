"""Holds this page against its tables.  python3 -IB build/count.py --check"""
import re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q=rows('tables/quotations.tsv'); G=rows('tables/the_funds_lists.tsv'); S=rows('sources.tsv'); R=(O/'README.md').read_text(); X=(O/'LIMITS.md').read_text(); A=R+X; ids={s['source_id']:s for s in S}
def need(w,t=R,n=1):
    if t.count(w)!=n: bad(f'{t.count(w)} times and not {n}: {w[:90]}')
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,16)] or [q['id'] for q in Q]!=[f'Q{i}' for i in range(1,25)]: bad('ids of the sources or passages')
if [q['source_id'] for q in Q]!='S1 S1 S1 S1 S2 S4 S4 S4 S4 S3 S9 S11 S2 S2 S2 S1 S12 S3 S13 S13 S14 S12 S13 S13'.split(): bad('a passage with another source')
for q in Q:
    if q['words'] not in R and q['id']!='Q22': bad('passage is not on the page: '+q['id'])
for s in S:
    if '('+s['address']+')' not in R: bad('source without a link: '+s['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
D='{:,}'.format; n=lambda g:int(g['dollars_recommended']); m=lambda g:0 if g['of_it_a_match']=='-' else int(g['of_it_a_match']); tot=sum(map(n,G)); mat=sum(map(m,G))
if [(g['year'],g['source_id']) for g in G]!=[('2024','S5'),('2025','S6'),('2026','S7')]: bad('the three years')
want=[f"| [{g['year']}]({ids[g['source_id']]['address']}) | ${D(n(g))} | {'$'+D(m(g)) if m(g) else '-'} |" for g in G if g['source_id'] in ids]
if [l for l in R.split('\n') if re.match(r'\| \[20\d\d\]',l)]!=want: bad('the table of the lists')
need(f'| **Together** | **${D(tot)}** | |'); need(f'Without the match it is ${D(tot-mat)}.'); need(f'Of the ${D(mat)} match it is not known',X)
if (tot,mat)!=(3845000,500000): bad('the sums')
for w in ("America's new AI chips stop working without a regular message from China, and China's without one from America.","from one big donor and a fund that hands out money of Anthropic's first lead investor\n",'It goes both ways, and all of it comes only after a deal.','as a story, on what happens','Outside the story, as a recommendation:','and the limit to it:','together $538,000','rewrote various sections of the plan','That center lobbied Congress (','for the second quarter of 2025)','hands out the money of several givers','The donor has no name there.',"is Jaan Tallinn's each time",'has $315,000 paid for the AI Futures Project on December 19, 2024','The plan is not a warning, as AI 2027 was.','were read by Claude, an AI model made by Anthropic.','from the show\'s own transcript','The second way is the one with Mongolia and Canada.'): need(w)
for w in ('**It goes both ways.**','**They do not ask for new export controls.**','were made for this plan.','**It is a plan and no law.** No bill in Congress asks for it.','**The plan is told as a story.**','**Kokotajlo does not hide the risk.**','**Nobody says that Tallinn or Anthropic asked for it.**','**Recommended is not paid.**','**The big donor is not known.**'): need(w,X)
body='\n'.join(l for l in A.split('\n') if not l.startswith(('![','> '))); pool=[q['words'] for q in Q]
for l in A.split('\n'):
    if l.startswith('> ') and l[2:] not in pool: bad('a passage that is in no table: '+l[:80])
for x in re.findall(r'(?<!\w)"([^"\n]+)"',body):
    if not any(x.strip('.,') in w for w in pool): bad('a passage that is in no table: '+x[:80])
days={'August 27, 2026','July 10, 2026','December 19, 2024','May 28, 2021','May 7, 2025','May 15, 2025','November 17, 2023','June 5, 2024','November 15, 2024'}
for x in re.findall(r'(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d',A):
    if x not in days: bad('date '+x)
ok={s['address'] for s in S}
for u in re.findall(r'\]\(([^)]+)\)',A):
    if u.startswith('http'):
        if u not in ok: bad('address '+u)
    elif u!='CARD.png' and not u.startswith('../') and not (O/u).exists(): bad('no file '+u)
pic=[l for l in R.split('\n') if l.startswith('![')]
if len(pic)!=1 or not pic[0].endswith('](CARD.png)'): bad('the picture line')
print(f'{len(Q)} passages, {len(S)} sources, {len(G)} years, ${D(tot)}'); [print(x) for x in F]; print('count:','FAIL' if F else 'PASS'); sys.exit(1 if F else 0)
