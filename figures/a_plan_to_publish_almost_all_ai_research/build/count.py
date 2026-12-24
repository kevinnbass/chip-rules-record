"""Holds this page against its tables.  python3 -IB build/count.py --check      With copies of the sources: python3 -IB build/count.py --papers FOLDER"""
import hashlib,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q=rows('tables/quotations.tsv'); G=rows('tables/the_funds_lists.tsv'); S=rows('sources.tsv'); V=rows('tables/who_sees_what.tsv'); R=(O/'README.md').read_text(); X=(O/'LIMITS.md').read_text(); A=R+X; ids={s['source_id']:s for s in S}
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,12)] or [q['id'] for q in Q]!=[f'Q{i}' for i in range(1,24)]: bad('ids of the sources or passages')
if [q['source_id'] for q in Q]!='S2 S3 S3 S3 S3 S4 S4 S5 S5 S5 S7 S7 S7 S7 S7 S7 S2 S1 S1 S6 S11 S3 S1'.split(): bad('a passage with another source')
for q in Q:
    if q['words'] not in R and q['id']!='Q23': bad('passage is not on the page: '+q['id'])
for s in S:
    if '('+s['address']+')' not in R: bad('source without a link: '+s['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
D='{:,}'.format; n=lambda g:int(g['dollars_recommended']); m=lambda g:0 if g['of_it_a_match']=='-' else int(g['of_it_a_match']); tot=sum(map(n,G)); mat=sum(map(m,G))
if [(g['year'],g['source_id']) for g in G]!=[('2024','S8'),('2025','S9'),('2026','S10')]: bad('the three years')
want=[f"| [{g['year']}]({ids[g['source_id']]['address']}) | ${D(n(g))} | {'$'+D(m(g)) if m(g) else '-'} |" for g in G if g['source_id'] in ids]
if [l for l in R.split('\n') if re.match(r'\| \[20\d\d\]',l)]!=want: bad('the table of the lists')
def need(w,t=R,k=1):
    if t.count(w)!=k: bad(f'{t.count(w)} times and not {k}: {w[:90]}')
need(f'| **Together** | **${D(tot)}** | |'); need(f'Of the ${D(mat)} match it is not known',X)
if (tot,mat)!=(3845000,500000): bad('the sums')
low=lambda x:x[:1].upper()+x[1:]
if [l for l in R.split('\n') if l.startswith('| The ')]!=[f"| {low(v['what'])} | {v['who_may_have_it_under_the_plan']} |" for v in V] or len(V)!=4: bad('the table of who sees what')
if any(v['quotation'] not in {q['id'] for q in Q} for v in V): bad('a row without its passage')
for w in ('"a gift to China, to some extent"','The finished AI models would stay locked up\n','## It is one side of a trade','China would have to open its data centers, too, and America would keep its lead in chips.','But this is the one that the group recommends:','On August 26, 2026 [the Palisade Research Podcast]','[Anthropic, May 28, 2021]('): need(w)
for w in ('**"To some extent" belongs to the gift.**','**It is one side of a trade.**','**It is a plan and no law.** No bill in Congress asks for it.','**The public may test the models.**','**They do not ask for new export controls.**','**Nobody says that Tallinn or Anthropic asked for it.**','**China may have much of it already.**','**The big donor is not known.**'): need(w,X)
body='\n'.join(l for l in A.split('\n') if not l.startswith(('![','> '))); pool=[q['words'] for q in Q]+['To the whole internet? Publicly?','as soon as possible','To some extent','because we\'re giving the whole internet','Total Research Transparency','The weights','OS']; flat=lambda x:x.replace('’',"'").replace('“','"').replace('”','"')
for l in A.split('\n'):
    if l.startswith('> ') and l[2:] not in pool: bad('a passage that is in no table: '+l[:80])
for x in re.findall(r'(?<!\w)"([^"\n]+)"',re.sub('“|”','',body)):
    if not any(flat(x).strip('.,') in flat(re.sub('“|”','',w)) for w in pool): bad('a passage that is in no table: '+x[:80])
days={'August 26, 2026','May 28, 2021'}
for x in re.findall(r'(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d',A):
    if x not in days: bad('date '+x)
ok={s['address'] for s in S}
for u in re.findall(r'\]\(([^)]+)\)',A):
    if u.startswith('http'):
        if u not in ok: bad('address '+u)
    elif u!='CARD.png' and not u.startswith('../') and not (O/u).exists(): bad('no file '+u)
if '--papers' in sys.argv:
    P=Path(sys.argv[sys.argv.index('--papers')+1]); by={hashlib.sha256(p.read_bytes()).hexdigest():p for p in P.rglob('*') if p.is_file()}
    def words(p):
        b=p.read_bytes(); t=subprocess.run(['pdftotext',str(p),'-'],capture_output=True,text=True).stdout if b[:4]==b'%PDF' else re.sub(r'<[^>]+>','',re.sub(r'(?s)<(script|style)\b.*?</\1>','',b.decode('utf-8','replace')))
        import html; return norm(html.unescape(t))
    norm=lambda t:re.sub(r'\s+','',flat(t.replace('‐\n','').replace('\u200b','').replace('\u2060','')))
    seen={}
    for q in Q:
        p=by.get(ids[q['source_id']]['sha256_of_the_saved_file'])
        if not p: print(q['id'],'no copy of',q['source_id']); continue
        if p not in seen: seen[p]=words(p)
        if norm(q['words']) not in seen[p]: bad(q['id']+' is not in the paper')
        else: print(q['id'],'found in',p.name)
print(f'{len(Q)} passages, {len(S)} sources, {len(V)} rows of who sees what, ${D(tot)}'); [print(x) for x in F]; print('count:','FAIL' if F else 'PASS'); sys.exit(1 if F else 0)
