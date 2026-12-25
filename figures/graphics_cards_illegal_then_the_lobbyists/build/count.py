"""Counts every number of this page again from its tables.  python3 -IB build/count.py --check   (--web also asks the sources)"""
import html,re,sys,urllib.request
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
C=rows('tables/seven_payments.tsv'); N=rows('tables/not_in_the_sum.tsv'); Q=rows('tables/quotations.tsv'); S=rows('sources.tsv'); G=rows('tables/lobbying_reports.tsv')
RAW=(O/'README.md').read_text(); PIC='\n'.join(re.findall(r'^!\[.*$',RAW,re.M)); R=re.sub(r'^!\[.*$','',RAW,flags=re.M); X=(O/'LIMITS.md').read_text(); A=R+X
def need(w,t=R,n=1):
    if t.count(w)!=n: bad(f'{t.count(w)} times and not {n}: {w[:90]}')
num=lambda x:int(x) if re.fullmatch(r'\d+',x) else bad('not a number: '+x[:20]) or 0
MON=['January','February','March','April','May','June','July','August','September','October','November','December']; day=lambda d:f"{MON[int(d[5:7])-1]} {int(d[8:])}, {d[:4]}" if re.fullmatch(r'\d{4}-\d\d-\d\d',d) else bad('day '+d) or d
tot=sum(num(p['usd']) for p in C); by=lambda w:sum(num(p['usd']) for p in C if p['recipient']==w); po,af=by('Center for AI Policy'),by('Center for AI Safety Action Fund')
if len(C)!=7 or len(N)!=5 or (tot,po,af)!=(3159000,538000,2621000) or [p['day'] for p in C]!=sorted(p['day'] for p in C): bad('seven payments and five others')
if any(p['recipient'] not in ('Center for AI Policy','Center for AI Safety Action Fund') or not '2023-11-13'<p['day']<='2025-03-31' for p in C): bad('a payment that does not belong into the sum')
if [(p['day'],p['usd'],p['recipient']) for p in N if p['why']=='before the talk']!=[('2023-08-22','600000','Center for AI Safety Action Fund')] or [(p['day'],p['usd']) for p in N if p['recipient']=='Center for AI Safety' and p['why'].startswith('the sister group')]!=[('2024-06-17','1000000'),('2024-07-15','40000'),('2024-07-24','10000'),('2024-12-13','300000')]: bad('what is left out')
P=C+N
want=[f"| {day(p['day'])} | {p['recipient']} | {num(p['usd']):,} | {p['purpose']} |" for p in C]; have=[l for l in R.split('\n') if re.match(r'\| [A-Z][a-z]+ \d+, 20\d\d \|',l)]
if want!=have: bad('the list on the page is not the table')
need(f"then gave ${tot:,} to two groups that lobbied Congress\n"); need(f'Seven payments after November 13, 2023, ${tot:,} together: ${po:,} to the Center for AI Policy and ${af:,} to the Center for AI Safety Action Fund.'); need('has seven payments to two groups that lobbied Congress'); need('$600,000 to the Action Fund on August 22, 2023, before the talk, and four payments to the Center for AI Safety'); need('$300,000 on December 13, 2024: "'+next((p['purpose'] for p in N if 'Bureau' in p['purpose'] and p['day']=='2024-12-13'),'?')+'"')
want=[f"| {g['quarter']} | {day(g['filed'])} | [report]({g['address']}) |" for g in G]; have=[l for l in R.split('\n') if re.match(r'\| 20\d\d, ',l)]
if want!=have or len(G)!=5 or [g['quarter'] for g in G]!=['2025, second quarter','2025, third quarter','2025, fourth quarter','2026, first quarter','2026, second quarter'] or any(g['names_the_chip_security_act']!='yes' for g in G): bad('the five reports')
need('in the reports of five quarters in a row')
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,25)] or [q['id'] for q in Q]!=[f'Q{i}' for i in range(1,58)]: bad('ids of the sources or passages')
if {g['source_id']:g['address'] for g in G}!={s['source_id']:s['address'] for s in S if s['source_id'] in ('S9','S10','S11','S12','S13')}: bad('address of a report')
for s in S:
    if '('+s['address']+')' not in A: bad('source without a link: '+s['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
WHERE=dict(zip([f'Q{i}' for i in range(1,58)],'S2 S3 S3 S3 S3 S3 S3 S3 S4 S4 S5 S6 S6 S6 S6 S6 S7 S8 S8 S14 S15 S16 S16 S16 S6 S17'.split()+['S20']*11+['S21']*11+['S23']*5+['S24']+['S23']*3))
if {q['id']:q['source_id'] for q in Q}!=WHERE: bad('a passage with another source')
for q in Q:
    if q['id']!='Q1': need('"'+q['words'],A)
PL={q['id']:q['place'] for q in Q}
if [PL.get(f'Q{i}') for i in range(27,38)]!=['page 1']+['page 9']*3+['page 11']*2+['page 12']*5: bad('the page of a passage of the 13 pages')
if [PL.get(f'Q{i}') for i in range(38,48)]!=['page 1','page 27','page 27','page 3','page 33','page 33','page 35','page 36','page 36','page 36']: bad('the page of a passage of the law')
if [PL.get(f'Q{i}') for i in range(48,58)]!=['page 10','page 11','page 5','page 13','page 14','page 35','page 11','page 14','page 38','page 5']: bad('the page of a passage of 2025')
W={q['id']:q['words'] for q in Q}; low=[num(m[1].replace(',','')) if (m:=re.search(r'no less than \$([\d,]+)',W.get(k,''))) else 0 for k in ('Q43','Q53')]
if low[0]!=5000 or low[1]!=10*low[0]: bad('ten times the lowest fine')
if [l.split(' | ')[0] for l in R.split('\n') if l.startswith('| ') and l.count(' | ')==2 and '(page' in l]!=['| Who has to report','| How often','| The lowest fine','| What the explanation says about the fine','| Grants for research into chips','| How people hear of a moratorium']: bad('the rows of 2024 beside 2025')
if round(660.6*8)!=5285: bad('the sum for the gaming card')
if [PL.get(k) for k in ('Q3','Q5','Q9','Q10','Q22','Q23','Q24')]!=['page 7','page 8','page 1, the host','page 6','page 15','page 16','page 21']: bad('the page of a passage')
later=sum(num(p['usd']) for p in C if p['recipient']=='Center for AI Policy' and p['day']>'2024-04-09'); ld=[day(p['day']) for p in C if p['recipient']=='Center for AI Policy' and p['day']>'2024-04-09']
if len(ld)!=2: bad('two payments after the model law')
else:
    need(f"on {ld[0].split(',')[0]} and {ld[1]}, Tallinn's list has ${later:,} more for the group, as general support."); need(f'and ${later:,} came later in that year.',X)
for w in ('It never became law.','[The law itself](','has 40 pages, and at the foot of page 1 it says','In [13 more pages](','- **Who has to report.** The law, page 27:','- **Which chips.** The law names no product, it has a number, page 3:','has 660.6 tera operations per second at 8 bits by','and that times 8 is 5,285.','- **The penalty.** The law, page 33:','The explanation, page 11, is much milder:','- **The emergency.** The explanation, pages 11 and 12:','In the law, pages 35 and 36,','- **How people hear of it.** The law, page 36:','In April 2025 the group put out a second version, [the law](','with 43 pages and [the explanation](','with 13. Fewer people would have to report, and the lowest fine is ten times as high.',f'| The lowest fine | ${low[0]:,} or twice the price of the chips (page 33) | "The fine for this infraction shall be no less than ${low[1]:,} or twice','whichever is greater." (page 35) |','| whoever buys, sells, gives, gets, trades or moves one such chip (page 27) | whoever has, "during the','100 high-performance AI chips" (page 5) |','| How often | each time (page 27) | "Within 30 days','to the Administrator" (page 13), with "all of the addresses','currently located" (page 14) |','| "several hundred dollars" (page 11) | "Technically they','several hundred dollars." (page 11) |','| "easier to remotely monitor or remotely disable" (page 10) | "on-chip features','remotely disable" (page 11) |','website" (page 36) | "if the Administrator issues','website" (page 38) |','Whoever has at least 3,000 of these chips for a common purpose would need a license first (page 5). Page 14: "A person must','- **A switch in the chip.** The law, page 10, has grants for research into the safety of hardware, especially "on-chip','That is money for research and not a duty to build such a thing in.','One of them wrote a model law, with grants for research into chips that are "easier to remotely monitor or remotely disable". Its head wrote that this law','The director calls the duty to report "a very modest'): need(w)
for w in ('**It is a draft and never became law.**','No member of Congress is known to us who put it forward','**The gaming card is not named in it.**','prints the numbers of paragraph .a','Somebody who only keeps a chip at home would have nothing to report.','**The guards were for an emergency.**','for 60 days, those that the President starts or confirms for a year','**The order of the days says nothing about why.** The law came out on April 9, 2024','nothing here says that Tallinn read or wanted the law.','The version of April 2025 never became law either.','**The switch in the chip was a grant for research.** Both versions have such grants. Neither of them says that a chip must have a switch. Neither became law, so no such grant was ever given.','**The version of 2025 would reach fewer people.** Whoever buys one gaming card, or 50 bigger chips, would have nothing to report.','The version of 2025 has the same numbers and says "any integrated circuit covered by ECCN 3A090.a".'): need(w,X)
words=[q['words'] for q in Q]+[p['purpose'] for p in P]+['pause button']
for x in re.findall(r'"([^"\n]+)"',A+'\n'+PIC):
    if not any(x.rstrip('.') in w for w in words): bad('a passage that is in no table: '+x[:80])
for w in ('led [Anthropic\'s first funding round]','In November 2023 Tallinn said','[part 1](https://humancusp.files.wordpress.com/2023/11/transcript-178-3803.pdf), November 13, 2023','[part 2](https://humancusp.files.wordpress.com/2023/11/transcript-179-7296.pdf), November 20, 2023','On April 9, 2024 the Center for AI Policy','On May 7, 2025 its executive director','On May 15, 2025, eight days later','On March 2, 2026 the group','From December 2, 2024','the host looks back on page 1','On page 6 Tallinn','- **Page 7.**','- **Page 8.**','- **Page 15.** It may not ask','- **Page 16.** Within one year','- **Page 21.** The government may','that both houses of Congress have passed.','The host says that it isn\'t about surveillance'): need(w)
for w in ('not about the Chip Security Act','**The pause button is not in the chip bill.**','**The group did not ask for a pause.**','The last of the seven payments is of November 15, 2024.','The Chip Security Act came in May 2025.','**Anthropic did not pay for this.**','on September 17, 2025','not a wish.',"doesn't let the government require a kill switch.",'The list ends in March 2025.','**The Center for AI Policy has shut down.**'): need(w,X)
if max((p['day'] for p in C),default='')!='2024-11-15': bad('the last payment')
if PIC:
    if not set(re.findall(r'\$[\d,]*\d',PIC))<={f'${v:,}' for v in (tot,po,af)}: bad('a sum under the picture')
    if not {day(d) for d in ('2023-11-13','2023-11-17','2024-11-15','2025-05-07','2025-05-15','2026-12-21')}==set(re.findall(r'(?:'+'|'.join(MON)+r') \d+, 20\d\d',PIC)): bad('a day under the picture')
    if 'was not asking for a pause' not in PIC and "wasn't asking for a pause" not in PIC: bad('the line under the picture leaves out that the group was not asking for a pause')
if '--web' in sys.argv:
    def get(u): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=50).read().decode('utf8','replace'),flags=re.S))).replace('’',"'").replace('“','"').replace('”','"'))
    from concurrent.futures import ThreadPoolExecutor
    ad={s['source_id']:s['address'] for s in S}; K=['S1','S5','S7','S8','S9','S10','S11','S12','S13']
    with ThreadPoolExecutor(4) as ex: T=dict(zip(K,ex.map(lambda k:get(ad[k]),K)))
    for p in P:
        if not re.search(re.escape(p['day'])+r' \S+ USD '+re.escape(f"{num(p['usd']):,}")+r' \S+ '+re.escape(p['recipient'])+' '+re.escape(p['purpose']),T['S1']): bad('not on the list today: '+p['day']+' '+p['recipient'])
    for q in Q:
        if q['source_id'] in T and q['words'] not in T[q['source_id']]: bad('not on the page today: '+q['id'])
    for g in G:
        if 'H.R. 3447: Chip Security Act' not in T[g['source_id']]: bad('the act is not in the report: '+g['quarter'])
    print('asked the list, the release, the newsletter, the endorsement and the five reports')
print('\n'.join('WRONG '+f for f in F) if F else f'{len(C)} payments, ${tot:,}, {len(G)} reports, {len(Q)} passages'); print('count: FAIL' if F else 'count: PASS'); sys.exit(bool(F))
