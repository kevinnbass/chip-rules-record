"""python3 -IB build/count.py --check   finds every quotation from the bill on its page and holds README.md and LIMITS.md against the tables."""
import csv,hashlib,re
from pathlib import Path
P=Path(__file__).resolve().parents[1]
rd=lambda n:list(csv.DictReader(open(P/n,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
Q,SEC,WD,S=rd('tables/quotations.tsv'),rd('tables/part_by_part.tsv'),rd('tables/words_in_the_bill.tsv'),{r['source_id']:r for r in rd('sources.tsv')}
R,L=[(P/n).read_text(encoding='utf-8') for n in ('README.md','LIMITS.md')]
def ok(c,w):
    if not c: raise SystemExit('count: FAIL '+w)
ok(hashlib.sha256((P/'bill/S6088_enrolled.pdf').read_bytes()).hexdigest()==S['S1']['sha256'],'the PDF of the bill')
raw=(P/'bill/S6088_enrolled.txt').read_text(encoding='utf-8').split('\f')
join=lambda s:re.sub(r'\s+',' ',re.sub(r'(\w)-\n\s*(\w)',r'\1\2',s))
B=[join(p) for p in raw if p.strip()]; ok(len(B)==36,'36 pages')
for i,p in enumerate(B[1:],2): ok(f'S. 6088—{i} ' in p[:40],f'page {i} in its place')
bare=lambda s:re.sub('["\'‘’“”]','',s); plain=lambda s:s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
n=0
for q in Q:
    w=q['words']; ok(q['source_id'] in S,'source of '+q['id'])
    if q['source_id']=='S1': ok(bare(w) in bare(B[int(q['page'])-1]),q['id']+' is not on page '+q['page']); n+=1
    if 'page' in q['where_used']: ok(plain(w) in plain(R),q['id']+' is not in README.md')
    if 'limits' in q['where_used']: ok(plain(w) in plain(L),q['id']+' is not in LIMITS.md')
    if q['source_id']=='S1': ok((P/f"pages/S6088_page_{int(q['page']):02d}.png").is_file(),'picture of page '+q['page'])
for w in WD:
    pages=[i for i,p in enumerate(B,1) if re.search(w['searched_as'],p,re.I)]; t=sum(len(re.findall(w['searched_as'],p,re.I)) for p in B)
    ok(str(t)==w['times'] and (', '.join(map(str,pages)) or 'none')==w['pages'],'the count of '+w['word']); ok(f"| {w['word']} | {t} | {w['pages']} |" in R,w['word']+' in README.md')
last=1
for s in SEC:
    a,b=int(s['first_page']),int(s['last_page']); ok(re.search(r'SEC(TION|\.) +'+s['section']+r'\.',B[a-1]),'section '+s['section']+' begins on page '+str(a)); ok(a<=b and a>=last,'pages in order'); last=b if s is not SEC[0] else 1
    ok(f"| {a} to {b} | {s['about']} | " in R or f"| {a} | {s['about']} | " in R,'section '+s['section']+' in README.md'); ok(s['why'] in R,'why, section '+s['section'])
ok([s['section'] for s in SEC]==list('1234567') and [s['section'] for s in SEC if s['reaches_a_jetson_sent_to_iran']=='yes']==['5'],'the seven sections')
for i,p in enumerate(B,1):
    for m in re.findall(r'(?<![\w‘])SEC\. +(\d)\. [A-Z]',p): ok(int([s for s in SEC if s['section']==m][0]['first_page'])==i,f'section {m} on page {i}')
ok(plain(R).count(plain(Q[1]['words']))==2,'the words of Nvidia, on the card and on the page')
for a in ('S2','S3','S4','S5','S6','S8','S9','S10','S11','S12','S13','S14'): ok(S[a]['address'] in R,'address of '+a)
ok(S['S7']['address'] in L,'address of S7')
for t in (R,L):
    for x in re.findall(r'\]\((?!http)([^)#]+)\)',t): ok(x=='CARD.png' or (P/x).exists(),'link '+x)
print(n,'quotations from the bill found on their pages,',len(Q)-n,'from other pages,',len(SEC),'sections,',len(WD),'words counted'); print('count: PASS')
