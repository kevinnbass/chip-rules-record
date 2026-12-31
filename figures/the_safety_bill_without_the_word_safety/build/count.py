"""Holds this page against its tables and counts the words in the bills again.  python3 -IB build/count.py --check      With copies of the sources: python3 -IB build/count.py --papers FOLDER"""
import hashlib,html,re,subprocess,sys
from datetime import date
from pathlib import Path
O=Path(__file__).resolve().parents[1]; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q,B,T,C,S=(rows(n) for n in ('tables/quotations.tsv','tables/words_in_the_bills.tsv','tables/the_days.tsv','tables/computing_deals_in_the_prospectus.tsv','sources.tsv')); R,X=((O/n).read_text(encoding='utf-8') for n in ('README.md','LIMITS.md')); A=R+X; adr={s['source_id']:s['address'] for s in S}; H={s['source_id']:s['sha256_of_the_saved_file'] for s in S}
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,21)] or [q['id'] for q in Q]!=[f'Q{i}' for i in range(1,22)]: bad('ids of the sources or quotations')
if [q['source_id'] for q in Q]!='S1 S1 S1 S1 S3 S4 S4 S4 S6 S7 S8 S11 S12 S12 S13 S13 S14 S15 S16 S17 S18'.split(): bad('a quotation with another source')
def need(w,t=R,k=1):
    if t.count(w)!=k: bad(f'{t.count(w)} times and not {k}: {w[:90]}')
for q in Q: need(q['words'])
K={k:k for k in ('safety','risk','model','priority')}
one=lambda t:re.sub(r'\s+',' ',re.sub(r'-\n\s+','-',t)); names={'S. 3150, the Senate':'S4','H.R. 5885, the House':'S5','S. 2296, the part that the Senate passed':'S6','H.R. 2385, CREATE AI Act':'S7'}
if {b['bill']:b['source_id'] for b in B}!=names: bad('the bills')
text={}
for b in B:
    t=text[b['source_id']]=one((O/b['file']).read_text(encoding='utf-8')); got={k:str(len(re.findall(r,t.lower()))) for k,r in K.items()}
    for k in K:
        if got[k]!=b[k]: bad(f"{b['bill']}: {k} stands {got[k]} times and not {b[k]}")
    need(f"| [{b['bill']}]({b['file']}) | "+' | '.join(b[k] for k in K)+' |')
    if len(re.findall('safety',(t+' safety').lower()))!=int(got['safety'])+1: bad('the count does not see a planted word')
by={b['source_id']:b for b in B}
if [by[s]['safety'] for s in ('S4','S5','S6','S7')]!=['0','0','0','4'] or [by[s]['priority'] for s in ('S4','S5')]!=['3','3']: bad('safety or priority')
for s in ('S4','S5','S6'):
    raw=(O/by[s]['file']).read_text(encoding='utf-8').lower()
    if 'safety' in raw or raw.count('priority')!=int(by[s]['priority']): bad('a reader who searches the file finds another number: '+s)
for s,w in (('S4','GAIN AI Act of 2025'),('S5','GAIN AI Act of 2025'),('S6','GAIN AI Act of 2025'),('S7','CREATE AI Act of 2025')):
    if w not in text[s].replace("''",'').replace('``',''): bad('another bill: '+s)
for q in Q:
    if q['source_id'] in text and q['words'] not in text[q['source_id']]: bad(q['id']+' is not in the bill')
if Q and Q[5]['words'] not in text['S5']: bad('the House bill has another title')
if len(re.findall('safety[^.;]{0,60}trustworthiness',text['S7'].lower()))!=4 or len(re.findall('privacy, ethics[^.;]{0,50}safety',text['S7'].lower()))!=4: bad('the four places in the CREATE AI Act')
if not all(w in text['S4'] for w in ('takes material steps to complete the purchase','the Under Secretary shall deny the license','not designed or marketed for data centers','select one United States person over any other United States person')): bad('what the bill does')
M='January February March April May June July August September October November December'.split(); d=lambda x:f'{M[int(x[5:7])-1]} {int(x[8:])}, {x[:4]}'
for r in T: need(f"| {d(r['day'])} | {r['what']} | "+', '.join(f'[{s}]({adr.get(s)})' for s in r['source_id'].split())+(f", {r['place']}" if r['place'] else '')+' |')
if [r['day'] for r in T]!=sorted(r['day'] for r in T) or len(T)!=9: bad('the days')
D={r['day']:r for r in T}
if (date(2025,11,18)-date(2025,11,13)).days!=5 or not {'2025-11-13','2025-11-18','2026-03-09','2026-03-10','2025-10-31','2025-11-06','2025-10-09','2025-10-20','2026-01-20'}==set(D): bad('a day')
f=lambda c,k:sum(round(float(e[k])*10) for e in C if e['chips_as_the_prospectus_names_them_there']==c and e[k])
nv,tp=f('NVIDIA GPUs','up_to_billion_dollars'),f('Google TPUs','at_least_billion_dollars')
need(f"By the deals that name a chip, at least ${tp/10:.1f} billion goes into computing on Google's chips and up to ${nv/10:.1f} billion into computing on Nvidia's",X)
if len(C)!=9 or tp<=nv: bad('the deals')
for w in ('**Nothing here says that the statement is false.**','But the statement has a paragraph of its own on national security, and the bill isn\'t in that one.','The bills were counted and the papers read by Claude, which is made by Anthropic','told the court under penalty of perjury','National security comes after that, in paragraph 7','There "safety" stands four times, each time in a list with privacy and ethics.','The bill isn\'t law.','In these two statements the sponsors','which was with the President when this page was made','stands in three papers'): need(w)
for w in ('Nothing here says that the statement is false','Anthropic\'s rivals, too','Anthropic mostly rents its computing.','Nvidia\'s chips are one of four kinds','No paper that we found says that one has to do with the other.','How much of it was for this bill is not known.','Reuters could not verify it at the time.','Claude read its page as a picture','not only those of Nvidia','a judgment of the one who signed','15 days and not 15 business days','$840,000 for October to December 2025'): need(w,X)
for s in S:
    if '('+s['address']+')' not in A: bad('source without a link: '+s['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
pdf=O/'pages/dkt_6_2_declaration_of_sarah_heck_march_9_2026.pdf'
if hashlib.sha256(pdf.read_bytes()).hexdigest()!=H['S1']: bad('the copy of the declaration')
for u in re.findall(r'\]\(([^)]+)\)',A):
    if u.startswith('http'):
        if u not in adr.values(): bad('address '+u)
    elif u!='CARD.png' and not (O/u).exists(): bad('no file '+u)
pool=[q['words'] for q in Q]+['Safety','safety','GAIN Act of 2025','AI strengthens democracy and global stability','powered by NVIDIA','with NVIDIA Grace Blackwell and Vera Rubin systems','right of first refusal','United States persons',', and we updated our regional restrictions to prohibit sales to companies subject to control from the Chinese Communist Party']+[k.replace('_',' ') for k in K]; body='\n'.join(l for l in A.split('\n') if not l.startswith('!['))
for x in re.findall(r'"([^"\n]+)"',body)+[l[2:].split(', and we updated')[0] for l in body.split('\n') if l.startswith('> ') and not l.startswith('> **')]:
    if not any(x.strip('., ') in w for w in pool): bad('words that are in no table: '+x[:80])
if '--papers' in sys.argv:
    P=Path(sys.argv[sys.argv.index('--papers')+1]); file={hashlib.sha256(p.read_bytes()).hexdigest():p for p in P.rglob('*') if p.is_file()}; flat=lambda t:t.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('\u200b','').replace('\u200c','').replace('\u200d','').replace('\u2060','').replace('\u00ad',''); norm=lambda t:re.sub(r'\s+','',re.sub(r'\n\s*\d{1,2}(?=\s)','\n',flat(t))).lower(); seen={}
    def words(p):
        b=p.read_bytes()
        if b[:4]==b'%PDF': return norm(subprocess.run(['pdftotext','-layout',str(p),'-'],capture_output=True,text=True).stdout)
        return norm(html.unescape(re.sub(r'<[^>]+>','',re.sub(r'(?s)<(script|style)\b.*?</\1>','',b.decode('utf-8','replace')))))
    def look(name,s,w,no=False):
        p=file.get(H[s])
        if not p: bad(name+' no copy of its paper'); return
        if p not in seen: seen[p]=words(p)
        if (norm(w) in seen[p])==no: bad(f"{name} is {'in' if no else 'not in'} {p.name}")
        else: print(name,'not in' if no else 'found in',p.name)
    for q in Q: look(q['id'],q['source_id'],q['words'])
    for b in B: look(b['bill'],b['source_id'],(O/b['file']).read_text(encoding='utf-8'))
    for w in ('GAIN AI Act','first refusal'): look(w,'S19',w,True)
    look('the title in the printed bill','S20','certify that United States persons have priority in acquiring those chips'); look('safety','S20','safety',True); look('control','S19','National Defense Authorization Act for Fiscal Year 2026'); look('Fierce','S9','S.3150 - Guaranteeing Access and Innovation for National Artificial Intelligence (GAIN) Act of 2025'); look('amendment 3505','S10','S.Amdt. 3505 to S.2296 - Guaranteeing Access and Innovation for National Artificial Intelligence (GAIN AI) Act; all provisions'); look('up to $10 billion','S12','up to $10 billion'); look('Reuters could not verify','S11','Reuters could not immediately verify'); look('four kinds','S13','NVIDIA GPUs, and AMD GPUs'); look('the second declaration','S2','including advocacy in support of the CREATE AI Act of 2025 and the GAIN Act'); look('the report goes on','S14','and we updated our regional restrictions to prohibit sales to companies subject to control from the Chinese Communist Party'); look('the heading','S14','AI strengthens democracy and global stability'); look('one gigawatt','S12','one gigawatt of compute capacity with NVIDIA Grace Blackwell and Vera Rubin systems'); look('$840,000','S8','840,000')
    for e in C:
        for k in ('at_least_billion_dollars','up_to_billion_dollars'):
            if e[k]: look(e['partner']+' '+e[k],'S13',f'${e[k]} billion')
if 'not less than a 15-day period' not in text['S5'] or 'Mr. Moolenaar (for himself and Mr. Krishnamoorthi)' not in text['S5']: bad('the House bill')
print(f'{len(B)} bills, {len(Q)} quotations, {len(T)} days, {len(C)} deals, {len(S)} sources'); [print(x) for x in F]; print('count:','FAIL' if F else 'PASS'); sys.exit(1 if F else 0)
