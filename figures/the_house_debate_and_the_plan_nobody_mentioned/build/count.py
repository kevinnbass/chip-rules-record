"""Holds this page against its tables.  python3 -IB build/count.py --check   (--web counts the debate and Huang's statement again on their public pages, member by member)"""
import html,re,sys,urllib.request
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q=rows('tables/quotations.tsv'); S=rows('sources.tsv'); K=rows('tables/smuggling_in_the_debate.tsv'); M=rows('tables/by_member.tsv'); W=rows('tables/words_of_the_plan.tsv'); Z={r['what']:r['count'] for r in rows('tables/two_numbers.tsv')}
RAW=(O/'README.md').read_text(); PIC='\n'.join(re.findall(r'^!\[.*$',RAW,re.M)); R=re.sub(r'^!\[.*$','',RAW,flags=re.M); X=(O/'LIMITS.md').read_text(); A=R+X
def need(w,t=R,n=1):
    if t.count(w)!=n: bad(f'{t.count(w)} times and not {n}: {w[:90]}')
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,8)] or [q['id'] for q in Q]!=[f'Q{i}' for i in range(1,17)]: bad('ids of the sources or passages')
if [q['source_id'] for q in Q]!=['S2']*8+['S1']*5+['S5']*2+['S2']: bad('a passage with another source')
P={q['id']:q['place'] for q in Q}
if [P.get(f'Q{i}') for i in range(9,16)]!=['Raja Krishnamoorthi','Keith Self','Gregory Meeks','Bill Huizenga','Brian Mast','page 13','page 14']: bad('who said it, or the page')
for q in Q: need('"'+q['words'],A)
for s in S:
    if '('+s['address']+')' not in A: bad('source without a link: '+s['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
by={}
for k in K: by[k['member']]=by.get(k['member'],0)+1
if [k['number'] for k in K]!=[str(i) for i in range(1,18)] or any('smuggl' not in k['words_around_it'].lower() for k in K) or [k['page'] for k in K]!=sorted(k['page'] for k in K) or not {k['page'] for k in K}<={'H8129','H8130','H8131','H8132','H8133'}: bad('the 17 places')
if len(M)!=16 or any(str(by.get(m['member'],0))!=m['smuggling'] or m['huangs_plan']!='0' for m in M) or [m['member'] for m in M if m['spoken_or_handed_in']!='spoken']!=['Zoe Lofgren','Sydney Kamlager-Dove']: bad('the count by member')
for m in M: need(f"| {m['member']} | {m['party']}, {m['state']} | {m['smuggling']} | 0 |")
if Z!={'smuggling in the debate':'17',"Huang's plan in the debate":'0','members who spoke':'14','members who said smuggling':'9','minutes of debate':'40','days between the statement and the debate':'11','votes for the bill':'331','votes against the bill':'0'} or sum(int(m['smuggling']) for m in M)!=17 or len(by)!=9: bad('the two numbers')
if len(W)!=10 or any(w['in_the_debate']!='0' or int(w['in_huangs_statement'])<1 for w in W): bad('the words of the plan')
for w in W: need(f"| {w['words']} | {w['in_huangs_statement']} | 0 |")
words=[q['words'] for q in Q]+['smuggl','smuggling','useful life','regional cloud','resell','vera rubin']
for x in re.findall(r'"([^"\n]+)"',A+'\n'+PIC):
    if not any(x.rstrip('.').lower() in w.lower() for w in words): bad('a passage that is in no table: '+x[:80])
for w in ("# In the House debate on the chip bill smuggling comes up 17 times. Jensen Huang's plan against it, given to a House committee eleven days earlier, doesn't come up once",'On December 10, 2026 Jensen Huang','On December 21 [the House debated the chip bill]','for 40 minutes. 14 members spoke, and nine of them used the word smuggling.',"Nobody mentioned Huang's plan.",'331 to 0','| **Together** |  | **17** | **0** |',"Huang's word for it is diversion.",'handed in statements, all others spoke','sits on [the committee that got the statement]','The plan is not mentioned there.','The bill has rules of its own against smuggling.','You get 20 places. The first three are in the text of the bill','None of them is on the page at all.','page H8132 is its page 66.','(../the_chip_bill_and_what_huang_offered_before_the_vote/)','(../what_anthropic_asked_congress_for_and_the_chip_bill/)','read whole by Claude, an AI model made by Anthropic, and Anthropic has asked Congress for chip controls'): need(w)
for w in ('**Congress did act on smuggling.**',"**The plan is Nvidia's word.**",'it is for regional cloud companies only','**It came after the scandal.**','**It is this one debate.**','**It does not show why nobody mentioned it,**','**Smuggling was not the only reason for the bill.**','The word China comes up 72 times.','Diversion is 9 times in the debate and location 3 times','**What Megaspeed did is not decided here.**','**The statement is quoted from a news site.**'): need(w,X)
if len(PIC.split('\n'))!=1 or not PIC.endswith('](CARD.png)') or RAW.split('\n')[2]!=PIC or any(w not in PIC for w in ('![The House debate on the chip bill, December 21, 2026.',"17 times smuggling, 0 times Jensen Huang's plan against it",'A cloud provider cannot resell systems it does not own','hid behind the supply chain it called too complicated to police')): bad('the picture line')
if '--web' in sys.argv:
    get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=50).read().decode('utf8','replace'); ad={s['source_id']:s['address'] for s in S}
    n=lambda t:re.sub(r'\s+',' ',t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('\xa0',' '))
    t=html.unescape(re.sub(r'<[^>]+>','',get(ad['S1']))); i=t.find('The SPEAKER pro tempore. Pursuant to the rule'); D='\n  '+t[i:]; full=n(t)
    if i<0 or len(re.findall('smuggl',t[:i],re.I))!=3: bad('the text of the bill in front of the debate')
    ms=list(re.finditer(r'\n  ((?:Mr|Ms|Mrs)\. (?:Mc)?[A-Z][A-Z\-]+|The SPEAKER pro tempore)\. ',D)); c={}
    for m,b in zip(ms,ms[1:]+[None]): k=m.group(1).split()[-1].lower(); c[k]=c.get(k,0)+len(re.findall('smuggl',D[m.end():b.start() if b else len(D)],re.I))
    for m in M:
        if c.get(m['member'].split()[-1].lower())!=int(m['smuggling']): bad('the Record has another count for '+m['member'])
    if sum(c.values())!=17: bad('the Record has not 17 but '+str(sum(c.values())))
    h=n(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',get(ad['S2']),flags=re.S)))); h=h[h.find('[FULL TEXT OF THE STATEMENT]'):h.find('[END OF STATEMENT]')]; d=n(D)
    for w in W:
        p=r'\b'+w['words'] if w['words']=='plan' else w['words'].rstrip('s') if w['words']=='inspections' else w['words']
        if len(re.findall(p,h,re.I))!=int(w['in_huangs_statement']) or re.search(p,d,re.I): bad('another count for the word '+w['words'])
    for x in ('useful life','regional cloud','resell','Vera Rubin'):
        if re.search(x,full,re.I): bad('on the page of the Record after all: '+x)
    print('counted again: the Congressional Record, member by member, and the statement of December 10')
print('\n'.join('WRONG '+f for f in F) if F else f'{len(K)} places, {len(M)} members, {len(W)} words of the plan, {len(Q)} passages, {len(S)} sources'); print('count: FAIL' if F else 'count: PASS'); sys.exit(bool(F))
