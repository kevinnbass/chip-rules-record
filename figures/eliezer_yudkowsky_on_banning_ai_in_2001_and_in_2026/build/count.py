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
README=['# In 2001 Eliezer Yudkowsky wrote that banning AI would "hand the advantage to noncompliant nations or factions". Today he wants superhuman AI banned everywhere, and for a country that ignores it "a conventional missile will do quite well", if diplomacy fails', '| Day | Who | Where | Words |', '| June 15, 2001 | Eliezer Yudkowsky | [his paper Creating Friendly AI, on banning AI', '| June 15, 2001 | Eliezer Yudkowsky | [the same paper, on a test', '| April 13, 2026 | Eliezer Yudkowsky | [his essay Only Law Can Prevent Extinction', '| April 13, 2026 | Eliezer Yudkowsky | [the same essay, on North Korea', '## In 2001', "Eliezer Yudkowsky wanted to build an AI that's friendly to people back then. In [his paper of June 2001", 'there\'s a part on what the state should do. Some people wanted to give up AI and other new technology altogether, he calls that "relinquishment". He writes that not all nations would go along:', 'He sets a test for the ones who want to stop better computers, too:', 'And a bit further on he says what a ban on AI would do:', '[A later reprint', 'has the day of the paper:', '## In 2008', 'He changed his mind about building it. In [a post of September 24, 2008', 'he wrote that he should have stopped back then and rethought everything from scratch:', "About the government he hadn't changed his mind at that time:", '## In 2026', 'On September 23, 2026 [his group', 'came out for a bill in Congress:', 'On April 13, 2026 he had written [a long essay on how a ban would have to work', 'Other people had claimed that he wants to nuke data centers. He answers them:', 'He means states, and he means it for the time after a ban is in place:', 'His own example is North Korea:', '**None of that is in the bill.** [S. 5493', "doesn't have the words missile, strike, military, bomb or destroy.", '## What speaks for him', '- **He says openly that he changed his mind.**', "- **One thing he saw the same way in 2001 and in 2026:** a ban that doesn't reach everybody doesn't work. In 2001 that was a reason against a ban, and today it's his reason for force behind it.", "- **The world is another one.** In 2001 he was afraid of a hacker in a basement. Today's AI needs huge data centers, and those are hard to hide.", '- **He has an example that it can work,** nuclear weapons:', '- **He thinks better of politicians than he used to:**', "- **He's against private violence.** The essay is about why only the law can do it.", '## What is in this folder', '- **The tables:** [the four passages', 'and [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Eliezer Yudkowsky wants to stop what companies like Anthropic do. Please read him yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, looks up the four passages with the words right before and behind them, and looks for the five words in the bill. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', '- **That he wants to bomb data centers as a first step.** He writes "in the last extremity of failed diplomacy".', '- **That he wants war with a country.** He speaks of the data center.', "- **That he's for private violence.** He's against it.", "- **That the bill has a strike in it.** It doesn't.", "- **That he hid his change of mind.** He's written about it himself, more than once.", '- **That the test of 2001 was about a ban on AI alone.** It was for people who wanted to stop better computers all over the world.', "- **That his group agrees with every sentence of his essay.** Its statement on the bill doesn't speak of missiles.", '- **How likely a ban or a strike is.**']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Eliezer Yudkowsky', '-', '65c1b9af4b60'), ('S1', 'Eliezer Yudkowsky', '-', '1fa311b200fd'), ('S1', 'Eliezer Yudkowsky', '-', '669a6b8d7311'), ('S1', 'Eliezer Yudkowsky', '-', '161dfaa5ae9f'), ('S1', 'Eliezer Yudkowsky', '-', 'db28ddae88a2'), ('S1', 'Eliezer Yudkowsky', '-', '9e69f626678e'), ('S4', 'Eliezer Yudkowsky', '-', 'f1b9d2700fc2'), ('S4', 'Eliezer Yudkowsky', '-', '8cedd985e372'), ('S5', 'MIRI', '-', 'd119f27a8d0b'), ('S5', 'MIRI', '-', '9f55d4255419'), ('S3', 'Eliezer Yudkowsky', '-', '4d9a15cc39c4'), ('S3', 'Eliezer Yudkowsky', '-', '8d668d4794a3'), ('S3', 'Eliezer Yudkowsky', '-', '362e43efb1bc'), ('S3', 'Eliezer Yudkowsky', '-', '459471266cfc'), ('S3', 'Eliezer Yudkowsky', '-', '3f5c4b5934df'), ('S3', 'Eliezer Yudkowsky', '-', 'cbf335c82bbf'), ('S3', 'Eliezer Yudkowsky', '-', 'd9ddc6a9786e'), ('S3', 'Eliezer Yudkowsky', '-', '8eef682d1b86'), ('S3', 'Eliezer Yudkowsky', '-', 'aae8b2cf5c77'), ('S3', 'Eliezer Yudkowsky', '-', 'e8f755daaf6d'), ('S3', 'Eliezer Yudkowsky', '-', 'b8065167a9ec'), ('S3', 'Eliezer Yudkowsky', '-', 'dd8b00a387ea'), ('S3', 'Eliezer Yudkowsky', '-', '669f4e87fa88'), ('S2', 'Eliezer Yudkowsky', '5', '774d35e789cc')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'what_he_wrote.tsv': [('June 15, 2001', 'Eliezer Yudkowsky', 'his paper Creating Friendly AI, on banning AI', 'The effect of an antitechnology group that gained enough political power to start banning AI would be to completely cripple the academic dissemination of Friendly AI, prevent the formation of those social structures that might reinforce Friendly AI (see below), take all AI projects out of the public view, and hand the advantage to noncompliant nations or factions which are less likely to be Friendliness-aware (though the possibility still exists).', 'S1'), ('June 15, 2001', 'Eliezer Yudkowsky', 'the same paper, on a test', "As for the idea of halting Moore's Law, before someone claims to be able to implement a planetwide shift away from computing technology, I would first like to see them implement - just as a test case - planetwide relinquishment of nuclear weapons, which have few or no civilian uses.", 'S1'), ('April 13, 2026', 'Eliezer Yudkowsky', 'his essay Only Law Can Prevent Extinction', 'Ladies, gentlemen, all others, there is absolutely no reason to nuke a noncompliant datacenter. In the last extremity of failed diplomacy, a conventional missile will do quite well.', 'S3'), ('April 13, 2026', 'Eliezer Yudkowsky', 'the same essay, on North Korea', 'If North Korea, believed to have around 50 nuclear bombs, were to steal chips and build an unmonitored datacenter, I would hold that diplomacy ought to sincerely communicate to North Korea, "You are terrifying the United States and China. Shut down your datacenter or it will be destroyed by conventional weapons, out of terror for our lives and the lives of our children."', 'S3')]}
SHOWN={'what_he_wrote.tsv': ['day', 'who', 'where', 'words']}
# files with their hashes
DATA={'data/recount.py': 'bcec96cb701faa134814ab0a8c97056f76cee4285330b39131750b1b92546f49'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(6)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(24)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
