"""counts the sums again from the tables and holds README.md and LIMITS.md against them.  python3 -IB build/count.py --check"""
import csv,re,sys
from pathlib import Path
O=Path(__file__).resolve().parents[1]; F=[]; bad=F.append
rows=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
C=rows('tables/chips.tsv'); Q=rows('tables/quotations.tsv'); T=rows('tables/tallinns_payments.tsv'); S=rows('sources.tsv'); R=(O/'README.md').read_text(); X=(O/'LIMITS.md').read_text(); A=R+X; q={x['id']:x['words'] for x in Q}
def need(w,t=R,n=1):
    if t.count(w)<n: bad('not on the page: '+w[:110])
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,20)]: bad('the sources')
if any(not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']) or not s['address'].startswith('https://') for s in S): bad('a source without its hash or address')
if [x['id'] for x in Q]!=[f'Q{i}' for i in range(1,29)]: bad('the passages')
if [x['source_id'] for x in Q]!='S1 S1 S1 S1 S1 S1 S1 S1 S1 S1 S1 S1 S1 S2 S2 S2 S4 S4 S9 S12 S14 S15 S16 S18 S18 S18 S18 S19'.split(): bad('a passage with another source')
if [x['place'] for x in Q]!=['page '+x for x in '1 3 9 26 27 27 27 27 27 27 33 33 39 1 9 11'.split()]+['-']*7+['page '+x for x in '5 5 13 35 11'.split()]: bad('a passage with another page')
for i in q:
    need(q[i] if i in ('Q14','Q19','Q22','Q23') else q[i].rstrip('.') if i in ('Q11',) else q[i],A)
# the line of the law is read out of the law's own words, and the example of the rule out of the rule's
line=int(re.search(r'total processing performance of (\d+) or more, or',q['Q2'])[1]); ex=re.search(r'of (\d+) can be met with (\d+) tera integer operations .*? at (\d+) bits',q['Q17'])
if (line,int(ex[1]),int(ex[2])*int(ex[3]))!=(4800,4800,4800): bad('the line of the law and the example of the rule')
if [c['chip'] for c in C]!=['Nvidia H100','GeForce RTX 5090','GeForce RTX 4090','Nvidia A100','GeForce RTX 5080','GeForce RTX 4080']: bad('the six chips')
if [float(c['tera_operations_per_second_at_8_bits_without_sparsity']) for c in C]!=[1979,838,660.6,624,450.2,389.9]: bad("a number of Nvidia's")
for c in C:
    t=float(c['tera_operations_per_second_at_8_bits_without_sparsity']); e=round(t*int(ex[3]))
    if int(c['times_8'])!=e or c['4800_or_more']!=('yes' if e>=line else 'no'): bad('the sum of '+c['chip'])
    need(f"| {c['chip']} | {c['made_for']} | {t:,.1f} | {e:,} | {c['4800_or_more']} |")
# the version of 2025 beside the one of 2024, out of the two laws' own words
f24=int(re.search(r'no less than \$([\d,]+)',q['Q12'])[1].replace(',','')); f25=int(re.search(r'no less than \$([\d,]+)',q['Q27'])[1].replace(',','')); a25=int(re.search(r'at least (\d+) high-performance',q['Q24'])[1])
if f25!=10*f24 or a25!=100 or int(re.search(r'total processing performance of (\d+) or more, or',q['Q25'])[1])!=line: bad('the two versions of the law')
if '3A090.b' not in q['Q2'] or '3A090.a' not in q['Q25'] or any('several hundred dollars' not in q[i] for i in ('Q16','Q28')): bad('the paragraphs or the guides')
for w in (f'it begins at {a25} chips a quarter','One gaming card would not have to be reported under it','The lowest fine is ten times as high','of 43 pages, again with','of 13. Its director wrote of','(page 5) |','(page 13) |','(page 35) |',f'"${f24:,} or twice the total price", whichever is greater (page 33)','with paragraph 3A090.b of the export rule (page 3)','| "a fine of several hundred dollars" (page 11) |','A year later, in April 2025','Of the version of 2025 it read the parts on chips and on the fines.'): need(w)
for w in ('**Under the version of 2025 a gaming card at Christmas is out.**',f'It begins at {a25} chips a quarter.','prints the same numbers and points to paragraph 3A090.a.','in 2024 and again in 2025, is not known'): need(w,X)
v={c['chip']:int(c['times_8']) for c in C}
if not v['Nvidia H100']>v['GeForce RTX 5090']>v['GeForce RTX 4090']>v['Nvidia A100']>=line>v['GeForce RTX 5080']>v['GeForce RTX 4080']: bad('the order of the chips')
tot=sum(int(t['dollars']) for t in T); late=[t for t in T if t['day']>'2024-04-09']
if any((t['before_or_after_april_9_2024']=='after')!=(t['day']>'2024-04-09') for t in T) or len(T)!=3: bad('before or after the law')
M='January February March April May June July August September October November December'.split(); d=lambda x:f"{M[int(x[5:7])-1]} {int(x[8:])}, {x[:4]}"; s=lambda x:d(x)[:-6]
need(f"three payments to it, ${tot:,} together: ${int(T[0]['dollars']):,} on {d(T[0]['day'])}, before the law came out, and ${int(T[1]['dollars']):,} on {s(T[1]['day'])} and ${int(T[2]['dollars']):,} on {d(T[2]['day'])}, after it.")
for w in ('a model law','of 40 pages in April 2024','of 13 pages. It was a draft and never became law.','Neither card is named in the law.','- **Which chips, page 3.**','- **Who reports, page 27.**','- **When, page 27.**','- **What counts as moving it, page 26.**','- **What goes into the form, page 27.**',"- **If you don't, page 33.**",'- **Where the fines go, page 39.**','- **What it is for, pages 9 and 27.**','Claude read all 40 pages and found no exception for private people, for games or for gifts.','a fine of "no less than $5,000 or twice the total price" (page 33)','(page 9)','(page 11)','the gaming card stands above the A100, which the guide gives as an example','For the H100 Nvidia prints 3,958 with sparsity, and half of it is counted here.','would have had to report it to the government','It came out at [$1,999](','the RTX 4090 at [$1,599](','were read by Claude, an AI model made by Anthropic.','On May 15, 2025 the group came out for the Chip Security Act','It is about chips that go abroad.'): need(w)
for w in ('**It never became law.** At the foot of page 1 it says','**No gaming card is named in it.**','came out in January 2025, after the draft','The RTX 4080 and the RTX 5080 stay below 4,800.','**There is a slip in the law.**','It points to paragraph 3A090.b of the export rule and prints the numbers of paragraph 3A090.a.','By the letter .b the RTX 4090 would not be in it.','**It would not have made a gaming card illegal.**','**Nobody says that the group was after gaming cards.**','**The chip bill has none of this.**',"it is Tallinn's money and not Anthropic's"): need(w,X)
# nothing in quotation marks that is in no table, nothing linked that is not there
B=A
for x in sorted(Q,key=lambda x:-len(x['words'])): B=B.replace(x['words'],'@').replace(x['words'].rstrip('.'),'@')
for x in re.findall(r'"([^"\n]*)"',re.sub(r'\]\([^)]*\)',']',B)):
    if x.strip('@. ') and not any(x.strip('.,') in y['words'] for y in Q): bad('a passage that is in no table: '+x[:80])
ad={x['address'] for x in S}
for u in re.findall(r'\]\((\S+?)\)(?=[\s,.:;"|)]|$)',A,re.M):
    if u.startswith('http') and u not in ad: bad('a link that is no source: '+u)
    elif not u.startswith('http') and u!='CARD.png' and not u.startswith('../') and not (O/u).exists(): bad('no file '+u)
pic=[l for l in R.split('\n') if l.startswith('![')]
if len(pic)!=1 or not pic[0].endswith('](CARD.png)'): bad('the picture line')
for x in re.findall(r'\d{1,3}(?:,\d{3})+',' '.join(pic)):
    if x not in {f'{line:,}','5,000',f'{tot:,}',*(f"{int(c['times_8']):,}" for c in C)}: bad('a number under the picture: '+x)
for w in ('It never passed.','10 days to report it on a government website, at least $5,000 if you forgot, up to 5 days in jail',f"Two bars over the law's number of {line:,}, the Nvidia A100 with {v['Nvidia A100']:,} and the GeForce RTX 5090 with {v['GeForce RTX 5090']:,}","prints of the law's pages 27 and 33",f'${tot:,} to the group from Jaan Tallinn'): need(w,' '.join(pic))
print(f"{len(C)} chips, the line {line:,}, {len(Q)} passages, {len(S)} sources, ${tot:,}"); [print(x) for x in F]; print('count:','FAIL' if F else 'PASS'); sys.exit(1 if F else 0)
