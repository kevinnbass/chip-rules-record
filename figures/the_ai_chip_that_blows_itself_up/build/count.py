"""Counts every number of this page again from its tables.  python3 -IB build/count.py --check   (--web also asks the sources)"""
import html,re,sys,urllib.request
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
P=rows('tables/nine_payments.tsv'); Q=rows('tables/quotations.tsv'); S=rows('sources.tsv'); M=rows('tables/also_down_for_money.tsv'); RAW=(O/'README.md').read_text(); PIC='\n'.join(re.findall(r'^!\[.*$',RAW,re.M)); R=re.sub(r'^!\[.*$','',RAW,flags=re.M); X=(O/'LIMITS.md').read_text(); A=R+X
def need(w,t=R,n=1):
    if t.count(w)!=n: bad(f'{t.count(w)} times and not {n}: {w[:90]}')
num=lambda x:int(x) if re.fullmatch(r'\d+',x) else bad('not a number: '+x[:20]) or 0
MON=['January','February','March','April','May','June','July','August','September','October','November','December']; day=lambda d:f"{MON[int(d[5:7])-1]} {int(d[8:])}, {d[:4]}" if re.fullmatch(r'\d{4}-\d\d-\d\d',d) else bad('day '+d) or d
tot=sum(num(p['usd']) for p in P); ear=[p for p in P if p['recipient']=='Earendil, LLC']; e=sum(num(p['usd']) for p in ear)
if len(P)!=9 or tot!=3569000 or len(ear)!=2 or e!=1229000 or {p['day'] for p in ear}!={'2025-01-09'} or sorted(p['day'] for p in P)!=[p['day'] for p in P] or not ('2024-08-01'<=P[0]['day'] and P[-1]['day']<='2025-01-31'): bad('nine payments, two to Earendil')
want=[f"| {day(p['day'])} | {p['recipient']} | {num(p['usd']):,} | {p['purpose']} |" for p in P]; have=[l for l in R.split('\n') if re.match(r'\| [A-Z][a-z]+ \d+, 202\d \|',l)]
if want!=have: bad('the list on the page is not the table')
need(f"# The man who led Anthropic's first funding round gave ${e:,} to a company whose product blows up AI chips from the inside\n"); need(f'Nine payments on Tallinn\'s list are for this field, ${tot:,} together.'); need(' and '.join(f"${num(p['usd']):,}" for p in ear)+'.')
for m in M: need(f"for {m['recipient']} ${num(m['tallinn_usd']):,} and ${num(m['moskovitz_usd']):,}")
if [(m['recipient'],m['tallinn_usd'],m['moskovitz_usd']) for m in M]!=[('TamperSec','274000','324000'),('Atlas Computing','2049000','727000')]: bad('2026')
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,15)] or [q['id'] for q in Q]!=[f'Q{i}' for i in range(1,22) if i not in (5,6)]: bad('ids of the sources or passages')
for s in S:
    if '('+s['address']+')' not in A: bad('source without a link: '+s['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
for q in Q:
    if q['source_id'] not in {s['source_id'] for s in S}: bad('passage without a source '+q['id'])
    if q['id']!='Q21': need('"'+q['words'],A)
WHERE=dict(Q1='S4',Q2='S4',Q3='S4',Q4='S5',Q7='S5',Q8='S5',Q9='S5',Q10='S6',Q11='S6',Q12='S7',Q13='S7',Q14='S8',Q15='S8',Q16='S9',Q17='S9',Q18='S10',Q19='S11',Q20='S12',Q21='S3')
if {q['id']:q['source_id'] for q in Q}!=WHERE: bad('a passage with another source')
body=re.sub(r'^!\[.*$','',A,flags=re.M); words=[q['words'] for q in Q]+['Detonating GPUs','bill of rights','that he was the one to build them','General support','flexHEG']
for x in re.findall(r'"([^"\n]+)"',re.sub(r'"[^"\n]*"bill of rights"[^"\n]*"','',body.replace('a "bill of rights"\n','\n'))):
    if not any(x in w for w in words): bad('a passage that is in no table: '+x[:80])
for w in ('at Security BSides Las Vegas on August 5, 2025.','On the same day Nvidia [wrote on its blog]','The card in the tests was an Nvidia P100.','In the table of eight tests the last result is','Some of the others did not work.','on October 8, 2026:','on May 2, 2024 that','of April 2025, commissioned by a British government agency, says on page 33','On page 35','in May 2021.','For Earendil it also lists $113,000 from Blake Borgeson.',"The chip bill, S. 6088, doesn't ask for it.",'](../foster_next_bill_a_license_to_operate_a_gpu/)',"Tallinn's list ends in March 2025.",'It has [a video of 4 seconds]('): need(w)
for w in ('**It answers somebody who opens the chip.**','Nothing here says that it goes off because of a broken rule','**Anthropic did not pay for it.**','An older $41,000 to Amodo Design in 2023 is left out.','not what is paid.',"**The chip bill, S. 6088, doesn't ask for it.**",'No customer and no chip on sale with it is named here.'): need(w,X)
if PIC:   # the line under the picture: its sums out of the table, its words out of the passages
    two=[num(p['usd']) for p in P if p['recipient']=='Earendil, LLC']; want=sorted([f'${x:,}' for x in two]+[f'${sum(two):,}'])
    if sorted(re.findall(r'\$[\d,]*\d',PIC))!=want or 'January 9, 2025' not in PIC: bad('the sums or the day under the picture')
    if '"GPU pulverized"' not in PIC or "The charge is there for somebody who opens the chip." not in PIC or "from the company's own video" not in PIC: bad('the words under the picture')
if '--web' in sys.argv:
    def get(u): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=50).read().decode('utf8','replace'),flags=re.S))).replace('’',"'").replace('“','"').replace('”','"'))
    ad={s['source_id']:s['address'] for s in S}; T={k:get(ad[k]) for k in ('S1','S4','S5')}
    for p in P:
        if not re.search(re.escape(p['day'])+r' \S+ USD '+re.escape(f"{num(p['usd']):,}")+r' \S+ '+re.escape(p['recipient'])+' '+re.escape(p['purpose']),T['S1']): bad('not on the list today: '+p['day']+' '+p['recipient'])
    for q in Q:
        if q['source_id'] in T and q['words'] not in T[q['source_id']]: bad('not on the page today: '+q['id'])
    print('asked the list, the company and the talk')
print('\n'.join('WRONG '+f for f in F) if F else f'{len(P)} payments, ${tot:,}, of it ${e:,} to Earendil, {len(Q)} passages'); print('count: FAIL' if F else 'count: PASS'); sys.exit(bool(F))
