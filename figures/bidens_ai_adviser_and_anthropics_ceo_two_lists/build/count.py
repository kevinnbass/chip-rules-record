"""Checks this page.  python3 -IB build/count.py --check   or  --web, which also loads the interview and the paper"""
import html,re,sys,urllib.request
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    for i,r in enumerate(L):
        if len(r)!=len(L[0]): bad(f'{n} line {i+1}: {len(r)} cells')
    return [dict(zip(L[0],r)) for r in L[1:]]
def norm(t): return re.sub(r'\s+',' ',t.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"')).strip()
Q=rows('tables/quotations.tsv'); PR=rows('tables/the_two_lists.tsv'); S={r['source_id']:r for r in rows('sources.tsv')}; R=(O/'README.md').read_text(); LM=(O/'LIMITS.md').read_text(); ALL=R+LM; q={r['id']:r['words'] for r in Q}
def need(w,n=1,t=R,name='README'):
    if t.count(w)!=n: bad(f'{name}: {t.count(w)} times and not {n}: {w[:90]}')
if len(q)!=len(Q) or len(Q)!=22: bad(f'{len(Q)} quotations')
for r in Q:
    if r['source_id']!={'B':'S1','G':'S1','W':'S1','N':'S1','A':'S2','C':'S2'}[r['id'][0]]: bad(r['id']+' has the wrong source')
    need(r['words'],1,R,r['id'])
for i,w in enumerate(('The first is','The second is','The third is','The fourth is','A fifth one is'),1):
    if w not in q.get(f'B{i}',''): bad('the place of B%d'%i)
order=q.get('A0','')
for i,w in enumerate(('risk assessment requirements','testing and auditing','embedded evaluators','speed limits to prevent full recursive self-improvement','pacing the frontier'),1):
    if w not in order or (i>1 and order.index(w)<p0): bad('the order of the five principles')
    p0=order.index(w) if w in order else 0
for i,w in enumerate(('Risk Assessment Requirements.','Testing and Auditing.','Embedded Evaluators','A Speed Limit','Pacing the Frontier.'),1):
    if not q.get(f'A{i}','').startswith(w): bad('the beginning of A%d'%i)
both=[r for r in PR if r['buchanan_words'] and r['amodei_words']]
if [r['amodei_words'] for r in sorted((r for r in PR if r['amodei_number']),key=lambda r:r['amodei_number'])]!=['risk assessment requirements','testing and auditing','embedded evaluators','speed limits to prevent full recursive self-improvement','pacing the frontier of AI']: bad('the five principles in their order')
if len(PR)!=6 or len(both)!=4 or [r['pair'] for r in PR]!=['1','2','3','4','','']: bad(f'{len(both)} pairs')
if sorted(r['buchanan_number'] for r in PR if r['buchanan_number'])!=list('12345') or sorted(r['amodei_number'] for r in PR if r['amodei_number'])!=list('12345'): bad('the numbers on the two lists')
if [(r['buchanan_number'],r['amodei_number']) for r in PR]!=[('1','2'),('2','3'),('4','4'),('5','5'),('3',''),('','1')]: bad('who is beside whom')
for r in PR:
    for a,b,k in (('buchanan_number','buchanan_words','B'),('amodei_number','amodei_words','A')):
        if r[b] and r[b] not in q.get('A0' if k=='A' else k+r[a],''): bad(f'{k}{r[a]} does not say {r[b][:50]}')
    c=lambda n,w:f'{n}. {w}' if w else 'not on this list'
    need(f"| {r['about']} | {c(r['buchanan_number'],r['buchanan_words'])} | {c(r['amodei_number'],r['amodei_words'])} |")
need("# Biden's AI adviser wants five AI laws from the new Democratic Congress. Four of them are on the list of Anthropic's CEO, too\n"); need('Four of the five are about the same thing.'); need('| | Ben Buchanan, December 15 | Dario Amodei, November 30 |'); need('that came out on December 15, 2026 Buchanan counts off five'); need('On November 30, 2026 Dario Amodei, the CEO of Anthropic,')
need('> '+' '.join(str(q.get(f'B{i}')) for i in range(1,7))+'\n')
pool=norm(' '.join(q.values())).lower()
for name,t in (('README',R),('LIMITS',LM)):
    t='\n'.join(l for l in t.split('\n') if not l.startswith('!['))                  # the picture line is held word for word further down
    t=re.sub(r'\]\([^)]*\)',']',t)
    for k in sorted(q.values(),key=len,reverse=True): t=t.replace('"'+k+'"','').replace(k,'')
    for r in PR:
        for k in ('buchanan_words','amodei_words'):
            if r[k]: t=t.replace(r[k],'')
    for w in re.findall(r'(?<!\w)"([^"\n]{3,}?)[.,?]?"(?!\w)',t):
        if w.lower().strip(' .,?') not in pool and w not in ('condensed and lightly edited for clarity','November 2026'): bad(f'{name}: not among the passages: {w[:70]}')
pic=[l for l in R.split('\n') if l.startswith('![')]
if pic:
    g=lambda k,n:next((r[k+'_words'] for r in PR if r[k+'_number']==str(n)),'?').replace('some kind of mechanism to "pace the frontier,"','pace the frontier'); w=pic[0]
    if len(pic)!=1 or not w.endswith('](CARD.png)'): bad('the picture line')
    for t in ("who advises Anthropic now: "+', '.join(f'{i} "{g("buchanan",i)}"' for i in range(1,6))+'.','the head of Anthropic: '+', '.join(f'{i} "{g("amodei",i)}"' for i in range(1,6))+'.','Four lines join '+', '.join(f"{r['buchanan_number']} with {r['amodei_number']}" for r in both[:3])+f" and {both[3]['buchanan_number']} with {both[3]['amodei_number']}",'transcript of December 15, 2026','"'+str(q.get('B5')).replace('"',"'")+'"'): need(t,1,w,'the picture line')
if 'December 15, 2026' not in S.get('S1',{}).get('what','') or 'November 2026' not in S.get('S2',{}).get('what',''): bad('a day of a source')
for d in re.findall(r'(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d',ALL):
    if d not in ('December 15, 2026','November 30, 2026'): bad('date '+d)
A={s['address'] for s in S.values()}
for u in re.findall(r'\]\(([^)]+)\)',ALL):
    if u.startswith('http'):
        if u not in A: bad('address '+u)
    elif u not in ('CARD.png','../buchanan_deny_china_then_slow_down_the_united_states/','../amodeis_essay_and_the_visit_to_buchanan/') and not (O/u).exists(): bad('no file '+u)
for s in S.values():
    if s['address'] not in ALL: bad('source without a link '+s['source_id'])
    if not re.fullmatch(r'[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
if '--web' in sys.argv:
    for s in ('S1','S2'):
        t=urllib.request.urlopen(urllib.request.Request(S[s]['address'],headers={'User-Agent':'Mozilla/5.0'}),timeout=50).read().decode('utf-8','replace'); t=norm(html.unescape(re.sub(r'<[^>]+>','',re.sub(r'(?s)<(script|style|svg)\b.*?</\1>','',t)))); k=[r for r in Q if r['source_id']==s]
        for r in k:
            if norm(r['words']).replace(' ','') not in t.replace(' ',''): bad(r['id']+' is not on the page today')
        if s=='S1' and 'condensed and lightly edited for clarity' not in t: bad('the note on the transcript')
        print(s,len(k),'passages looked up on the page of today')
for m in F: print(m)
print(len(Q),'passages,',len(both),'pairs'); print('count:','FAIL' if F else 'PASS'); sys.exit(bool(F))
