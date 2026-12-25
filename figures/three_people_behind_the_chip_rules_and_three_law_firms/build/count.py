"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib,html,json,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
# the sentences of the page and of its limits, in their order
README=['# Biden\'s chip control chief said that his 250-page rules were "making big houses" for the export lawyers. 114 days later a big law firm announced him as its senior advisor, and two more people who made the chip rules went to law firms that year', "The office is the Bureau of Industry and Security, BIS, a part of the Commerce Department. It decides which American technology may go to which country. Biden's limits on AI chips and on the machines that make chips came from there.", '| Who | At the office | Law firm | Announced |', '| Alan Estevez | head of the office, 2022 to 2025 | Covington & Burling | [May 8, 2025', '| Thea Kendler | led the policy and the rules, 2021 to 2025 | Mayer Brown | [April 22, 2025', '| Chris Chamberlain | central part in the rules on chipmaking machines | Morrison Foerster | [July 17, 2025', '## What he said, while he still had the job', 'Alan Estevez gave [a talk at a think tank in Washington', 'on January 14, 2025. He was asking for more staff. "', '", he said. And then:', '"The export bar" are the export lawyers. The host came back to it later: "', '". The transcript marks laughter in other places and not here.', 'A listener asked: "', '" From his answer:', '## 114 days later', '[Covington & Burling', ', May 8, 2025: "', '". The firm\'s head for export controls said there:', "[He's on its website today", ', to "', '## The two others', '**Thea Kendler** was the assistant secretary right under him. [Her firm', 'writes:', 'One of the jobs on that page:', 'And [when she came', '" With her came Aiysha Hussain, who at the office "', "**Chris Chamberlain** was a senior advisor there, and by [his new firm's", 'words "', '". The head of its group said:', '## What speaks for the three', "- **It's an ordinary move.** People go from offices to law firms all the time, and nobody says that one of them broke a rule.", '- **He said it while he asked for more people for his office.** It sounds like a joke.', '- **He still backs the controls.** [The Wire China', 'on June 21, 2026: "', '- **Somebody has to explain these rules,** and it helps if they know them.', '- **Small companies can pay for it, too.** On Kendler\'s list there\'s also this: "', '- **The tables:** [the three people', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these pages and wrote this. Anthropic wants strict chip controls. Please open the talk yourself and search it for "big houses".', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. The last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources.']
LIMITS=['# What this page does not show', '- **That anybody did something wrong,** or broke a rule. We found nothing that says so.', '- **That they made the rules long to get these jobs.** No paper says that.', "- **That he was talking to the firm while he was in office.** We don't know when that began.", '- **What they earn.**', '- **That they lobby.** The firms write of advice on the rules.', "- **That these are all.** Others from the same office went to law firms, too. We didn't count them.", '- **That Chris Chamberlain is still at the firm.** We only have the page of July 2025.', "- **How the sentence on the houses sounded.** We read the transcript of the think tank and didn't hear the film.", "- **Who pays for the $3.1 billion loan or who the lenders are.** The firm doesn't say."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Alan Estevez, in office', '-', '04f051d9d3a5'), ('S1', 'Alan Estevez, in office', '-', 'daf43430bcbc'), ('S1', 'the host', '-', '66f4731af843'), ('S1', 'a question from a listener, read by the host', '-', '27562f28b3fd'), ('S1', 'Alan Estevez, in office', '-', '1d9974ad4c47'), ('S1', 'Alan Estevez, in office', '-', '808ca3dcfb76'), ('S2', 'Covington & Burling', '-', '8db16dfa5cb2'), ('S2', 'Covington & Burling', '-', '6beed5562800'), ('S3', 'Covington & Burling', '-', 'f725ab6b83aa'), ('S4', 'Mayer Brown', '-', 'f8f1832bb87e'), ('S4', 'Mayer Brown', '-', '8e39fc117935'), ('S5', 'Mayer Brown', '-', 'd0b4e3aa9d1f'), ('S5', 'Mayer Brown', '-', '4bfaadba9a8b'), ('S5', 'Mayer Brown', '-', 'e37687b35c32'), ('S5', 'Mayer Brown', '-', 'cc0ece0aec22'), ('S6', 'Morrison Foerster', '-', 'e6d6633c5ad7'), ('S6', 'Morrison Foerster', '-', '46a4fe0cf486'), ('S7', 'The Wire China', '-', 'def59026f3ef')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'three_people.tsv': [('Alan Estevez', 'head of the office, 2022 to 2025', 'Covington & Burling', 'May 8, 2025', 'S2'), ('Thea Kendler', 'led the policy and the rules, 2021 to 2025', 'Mayer Brown', 'April 22, 2025', 'S4'), ('Chris Chamberlain', 'central part in the rules on chipmaking machines', 'Morrison Foerster', 'July 17, 2025', 'S6')]}
SHOWN={'three_people.tsv': ['who', 'at_the_office', 'law_firm', 'announced']}
# files with their hashes
DATA={}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(7)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(18)] or any(z['source_id'] not in AD for z in Q): bad('ids')
    if [(z['source_id'],z['who'],z['page'],hashlib.sha256(z['words'].encode()).hexdigest()[:12]) for z in Q]!=PLACES: bad('who, the page, or the words of a quotation')
    for n,W in TABLES.items():
        G=rows('tables/'+n)
        if [tuple(r.values()) for r in G]!=W: bad('tables/'+n)
        for r in G:
            for c in SHOWN[n]:
                if norm(r[c]) not in norm(Y): bad('tables/'+n+': not on the page: '+r[c][:60])
    if sorted(p.name for p in (O/'tables').iterdir())!=sorted(list(TABLES)+['quotations.tsv']): bad('the list of tables')
    for n,x in DATA.items():
        if hashlib.sha256((O/n).read_bytes()).hexdigest()!=x: bad('changed: '+n)
    pass
except (KeyError,ValueError,IndexError,TypeError,StopIteration,OSError) as x: bad('a cell: '+repr(x)[:90])
for z in Q:
    if z['words'] not in Y: bad(z['id']+' does not stand on the page')
for z in S:
    if z['address']!='-' and '('+z['address']+')' not in Y: bad('source without a link: '+z['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',z['sha256_of_the_saved_file']): bad('hash of '+z['source_id'])
for a in re.findall(r'\]\(([^)\s]+)\)',Y):
    if a.startswith('http'):
        if a not in AD.values() and a not in []: bad('address '+a)
    elif a!='CARD.png' and not (O/a).exists(): bad('no file '+a)
if '--papers' in sys.argv:
    have={hashlib.sha256(p.read_bytes()).hexdigest():p for p in Path(sys.argv[sys.argv.index('--papers')+1]).rglob('*') if p.is_file()}; G={z['source_id']:have.get(z['sha256_of_the_saved_file']) for z in S}
    for i,p in G.items():
        if not p: bad('no copy of '+i)
    if all(G.values()):
     try:
        def read(i):  # {page: text}; '-' is the whole paper
            b=G[i].read_bytes()
            if b[:4]==b'%PDF':
                r=subprocess.run(['pdftotext','-raw',str(G[i]),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f')
                d={str(k+1):norm(x) for k,x in enumerate(r)}; d['-']=norm(''.join(r)); return d
            t=b.decode('utf-8','replace')
            if b[:1]==b'{':
                out=[]
                def walk(o):
                    if isinstance(o,dict): [out.append(v) if k=='text' and isinstance(v,str) else walk(v) for k,v in o.items()]
                    elif isinstance(o,list): [walk(v) for v in o]
                walk(json.loads(t)); return {'-':norm(' '.join(out))}
            s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t)))); d={'-':norm(s)}
            m=[(x.start(),x[1]) for x in re.finditer(r'(\d{1,3}) Table of Contents',s)]
            if len(m)>200:  # the prospectus: a page's number stands before the page
                for k,(a,q) in enumerate(m): d[q]=d.get(q,'')+norm(s[a:m[k+1][0] if k+1<len(m) else None])
            return d
        R={i:read(i) for i in G}
        for z in Q:
            d=R[z['source_id']]; a=z['page'].split('-') if z['page']!='-' else ['-']; where=''.join(d.get(str(k),'') for k in range(int(a[0]),int(a[-1])+1)) if a[0].isdigit() else d['-']
            if norm(z['words']) not in where: bad(z['id']+' is not in the copy of '+z['source_id']+' as the table says')
        print(len(Q),'quotations looked up in',len(S),'papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(Q),'quotations,',len(TABLES),'other tables,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
