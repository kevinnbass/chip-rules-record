"""Counts the words in the Congressional Record's own text and holds the tables against it and against this page.  python3 -IB build/count.py --check      With copies of the sources: python3 -IB build/count.py --papers FOLDER"""
import hashlib,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
DATA={'S1':'19_PgS6844','S2':'19_PgS6839','S3':'19_PgS6840','S4':'19_PgS6840-2','S5':'19_PgS6842','S6':'19_PgS6842-2','S7':'19_PgS6843','S8':'19_PgS6843-2','S9':'19_PgS6853','S10':'19_PgS6832','S11':'19_PgS6832-2','S12':'19_PgS6779','S13':'19_PgS6822','S14':'19_PgS6854','S15':'16_PgS6602','S16':'18_PgS6710-3'}
one=lambda x:re.sub(r'\s+',' ',x).strip(); n=lambda x:len(x.split())
def record(s): return re.sub(r'\n*\[\[Page S\d+\]\]\n*','\n',(O/'data'/f'record_202612{DATA[s]}.txt').read_text(encoding='utf-8'))
WHO=r'  (?:(?:Mr|Ms|Mrs)\. [A-Z][A-Za-z]*[A-Z]{2}[A-Z ]*|The PRESIDING OFFICER|The (?:VICE )?PRESIDENT[a-z ]*)\. '
def senator(s):
    """the words of each request of the senator who asks (a request is one paragraph that begins with the name)"""
    return [n(one(p)[len('Mr. CURTIS. '):]) for p in re.split(r'\n(?=  \S)',record(s)) if p.startswith('  Mr. CURTIS. ')]
def speeches(s):
    """(name, words spoken) for every turn, from a name to the next name"""
    P=re.split(r'\n(?='+WHO+')','\n'+record(s)); return [(re.match(WHO,p)[0].strip(' .'),one(p[re.match(WHO,p).end():])) for p in P if re.match(WHO,p)]
def explained():
    before=lambda t,w:t[:t.index(w)]; f=[t for a,t in speeches('S11')]; r=[t for a,t in speeches('S10') if a!='The PRESIDING OFFICER']; k=speeches('S15')[0][1]; d='December 19, 2026'
    assert f[0].startswith('Mr. President, I rise today to ask') and f[2].startswith('Mr. President, every year')
    return [('The Fix Our Forests Act, against forest fires','S. 1462',d,'Curtis and Padilla',n(f[0])+n(f[2]),'stopped that night, Merkley objected','S11'),('A rule: no sexual relationships between senators and Senate employees','S. Res. 1011',d,'Britt and Schiff',n(r[0])+n(before(r[1],'So I ask unanimous consent')),'passed','S10'),('A smaller chip bill, no CHIPS money for equipment from Chinese companies','H.R. 6207','December 16, 2026','Kelly',n(before(k,'Mr. President, as if in legislative session')),'passed','S15'),('**The chip bill**','S. 6088',d,'nobody',n(before([t for a,t in speeches('S1') if a=='Mr. CURTIS'][0],'Mr. President, I ask unanimous consent')),'passed','S1')]
def text(): t=record('S1'); return re.sub(r'_{5,}','',t[t.index('Be it enacted'):])
def bill(): return n(text())
def sections():
    t=text(); H=[(m.start(),m[1],one(m[2])) for m in re.finditer(r'(?m)^ {5}SEC(?:TION|\.) (\d+)\. ([A-Z][^a-z]*?\.)$',t)]; E=[h[0] for h in H[1:]]+[len(t)]
    return [(a,b.rstrip('.').capitalize(),n(t[i:e])) for (i,a,b),e in zip(H,E)]
def warren():
    t=next(t for a,t in speeches('S12') if a=='Ms. WARREN'); c=lambda p:len(re.findall(p,t))
    return [('words in the speech',n(t)),('AI',c(r'\bAI\b')),('Nvidia',c('(?i)nvidia')),('chip',c('(?i)chip')),('export',c('(?i)export')),('China or Chinese',c('China|Chinese')),('S. 6088',c('6088'))]
def rows(f):
    L=[l.split('\t') for l in (O/f).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(f+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
flat=lambda x:x.replace('\u2019',"'").replace('\u2018',"'").replace('\u201c','"').replace('\u201d','"')
def main():
    T,E,B,V,Q,S=(rows(f) for f in ('tables/the_words.tsv','tables/said_before_the_request.tsv','tables/the_bill.tsv','tables/warrens_speech.tsv','tables/quotations.tsv','sources.tsv')); R,L=((O/f).read_text(encoding='utf-8') for f in ('README.md','LIMITS.md')); K={s['source_id']:s for s in S}
    def need(w,t=R,k=1):
        if t.count(w)!=k: bad(f'{t.count(w)} times and not {k}: {w[:90]}')
    if [(r['what'],r['number'],r['page'],r['source_id']) for r in T]!=[('Arctic','S. Res. 763','S6843','S8'),('Thomas Paine memorial','H.R. 9600','S6853','S9'),('payment scams','S. 2019','S6842','S5'),('Eastern Mediterranean','H.R. 3307','S6840','S4'),('veterans clinic','H.R. 255','S6840','S3'),('Archbishop Damaskinos','S. Res. 1012','S6842','S6'),('Civil Air Patrol','S. Res. 977','S6843','S7'),('gloves','S. 8','S6839','S2'),('the chip bill','S. 6088','S6844','S1')]: bad('names, numbers and pages of the nine')
    for r in T:
        v=senator(r['source_id'])
        if (v[0],sum(v[1:]),sum(v))!=tuple(int(r[k]) for k in ('first','second','words')): bad(f"the words on {r['what']}: {v}")
        if r['number'] not in one(record(r['source_id'])): bad('number of '+r['what'])
        if not re.search(r'\| \[%s\]\(%s\) \| %s \| %s \| %s \| \**%s\** \|'%tuple(map(re.escape,(r['number'],K[r['source_id']]['address'],r['page'],r['first'],r['second'],r['words']))),R): bad('the page on '+r['what'])
    W=[int(r['words']) for r in T]
    if W!=sorted(W,reverse=True) or W[-1]!=53 or W.count(53)!=2: bad('53 is not the smallest number')
    if [tuple(map(str,x)) for x in explained()]!=[tuple(r.values()) for r in E]: bad('the words said before the request')
    for r in E: need(f"| {r['what']} | [{r['number']}]({K[r['source_id']]['address']}) | {r['day']} | {r['who_explained']} | {int(r['words']):,} | {r['how_it_ended']} |")
    if [tuple(map(str,x)) for x in sections()]!=[tuple(r.values()) for r in B] or len(B)!=7: bad('the sections of the bill')
    for r in B: need(f"| {r['section']} | {r['heading']} | {int(r['words']):,} |")
    if not 13800<bill()<14000: bad('the length of the bill')
    need(f'By this count it has {bill():,} words'); need('almost 14,000'); need('which is at the desk." | 22 |'); need('laid upon the table." | 31 |')
    if [tuple(map(str,x)) for x in warren()]!=[tuple(r.values()) for r in V]: bad("the count of Warren's speech")
    v={r['what']:int(r['times']) for r in V}; need(f"has {v['words in the speech']:,} words with what she reads out from others. AI comes up in it {v['AI']} times, Nvidia once"); 
    if (v['Nvidia'],v['chip'],v['export'],v['China or Chinese'],v['S. 6088'])!=(1,0,0,0,0): bad("the words in Warren's speech")
    if 'By Mr. COTTON (for himself, Mr. Ricketts, Mr. Banks, Mr. Kennedy, Mr. McCormick, Mr. Schumer, Ms. Warren, and Mr. Kim): S. 6088.' not in one(record('S13')): bad('the eight senators')
    if 'at 4:24 a.m., adjourned' not in one(record('S14')): bad('the end of the sitting')
    f=[a for a,t in speeches('S11') if t.endswith('Therefore, I object.')]
    if f[-1:]!=['Mr. MERKLEY'] or 'Objection is heard. The Senator from California.' not in one(record('S11')): bad('who objected')
    if len(Q)!=14 or [q['source_id'] for q in Q]!='S1 S1 S1 S16 S20 S21 S26 S27 S11 S12 S25 S22 S1 S28'.split() or [q['id'] for q in Q]!=[f'Q{i}' for i in range(1,15)]: bad('ids of the quotations')
    for q in Q:
        if '"'+q['words']+'"' not in R+L: bad(q['id']+' is not on the page')
        if q['source_id'] in DATA and q['words'] not in one(record(q['source_id'])): bad(q['id']+' is not in the Record')
    if [n(Q[i]['words']) for i in (0,1)]!=[22,31]: bad('22 and 31')
    for w in ("# The chip bill passed the Senate with 53 words from one senator. None of them says what's in it. The bill has almost 14,000\n",'The chair says 14 more','made by Anthropic','Anthropic wants this bill','**Nobody did anything wrong.**',"All of these words are procedure.",'the bill on gloves took 53, too','56 to 42',"It's 43 seconds long",'at 4:24 in the morning','from 9 a.m.','331 to 0','Two groups of House bills and resolutions went through together','before the vote on the defense bill','The bill of December 16 has 714 words'): need(w)
    for w in ('**The Senate does this all the time.**','**The floor is not everything.**',"**The chip rules had been talked about before.**",'**Warren spoke early.**','**Words, and how they are counted.**','**The Record is not a tape.**','**No clock.**','**Nobody was asked.**','Nothing here is against the senator who asked'): need(w,L)
    if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,29)]: bad('ids of the sources')
    for x in S:
        if '('+x['address']+')' not in R+L: bad('source without a link: '+x['source_id'])
        if not re.fullmatch('[0-9a-f]{64}',x['sha256_of_the_saved_file']): bad('hash of '+x['source_id'])
    for u in re.findall(r'\]\(([^)]+)\)',R+L):
        if u.startswith('http'):
            if u not in {x['address'] for x in S}: bad('address '+u)
        elif u!='CARD.png' and not u.startswith('../') and not (O/u).exists(): bad('no file '+u)
    if '--papers' in sys.argv:
        P=Path(sys.argv[sys.argv.index('--papers')+1]); by={hashlib.sha256(p.read_bytes()).hexdigest():p for p in P.rglob('*') if p.is_file()}; norm=lambda t:re.sub(r'\s+','',flat(t)); m=0
        def raw(i):
            p=by.get(K[i]['sha256_of_the_saved_file'])
            if not p: bad('no copy of '+i); return ''
            return p.read_bytes().decode('utf-8','replace')
        page=lambda i:norm(html.unescape(re.sub(r'<[^>]+>','',re.sub(r'(?s)<(script|style)\b.*?</\1>','',raw(i)))))
        for i in DATA:
            if html.unescape(re.sub(r'<[^>]+>','',raw(i))).strip()+'\n'!=(O/'data'/f'record_202612{DATA[i]}.txt').read_text(encoding='utf-8'): bad('the text in data is not that of '+i)
        for q in Q:
            if q['source_id']=='S20': continue   # a PDF, read by eye
            if norm(q['words']) in page(q['source_id']): m+=1
            else: bad(q['id']+' is not in the copy of '+q['source_id'])
        y=raw('S23')
        for w in ('"title":"Banks Overwatch Bill Passes Senate by Unanimous Consent as part of S.6088 12.20.26"','"lengthSeconds":"43"','"author":"Senator Jim Banks"'):
            if w not in y: bad('the page of the video does not have '+w)
        if 'youtube.com/watch?v=rRYFe9_CdWQ' not in raw('S22'): bad('the link in the release')
        if 'mybillwouldensureourmostadvancedchips' not in page('S24'): bad("Cotton's statement")
        if '331-0(Rollno.382)' not in page('S25'): bad('the vote in the House')
        b=html.unescape(re.sub(r'<[^>]+>','',raw('S19'))); b=b[b.index('Be it enacted'):] if 'Be it enacted' in b else ''
        if n(b)!=714: bad(f'the length of H.R. 6207: {n(b)}')
        if not raw('S17') or not raw('S18'): bad('the Record as PDF')
        print(m,'of',len(Q)-1,'quotations found in the papers, one stands in a PDF; 16 texts of the Record equal to their copies')
    print(f'{len(T)} measures, {W[-1]} words on the chip bill, {bill():,} words in it, {len(Q)} quotations, {len(S)} sources'); [print(x) for x in F]; print('count:','FAIL' if F else 'PASS'); sys.exit(1 if F else 0)
if __name__=='__main__': main()
