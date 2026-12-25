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
README=["# Elizabeth Warren said that the chip controls on China work like a brake, and that they slow down America's AI, too. Twelve days later the House passed them 331 to 0", '| Day | What | In the words of the paper |', '| September 16, 2026 | Release of Elizabeth Warren | ["We should immediately press pause on the development of advanced AI"', '| December 9, 2026 | Her talk at the Council on Foreign Relations | ["It slows down not just what China is doing, but what we\'re doing."', '| December 16, 2026 | Her talk on CNBC, as printed by Stocktwits | ["They\'re not about developing the United States"', '| December 21, 2026 | The House passes the chip bill | ["331 - 0"', "Warren is a senator from Massachusetts. She's the first Democrat on [the Banking Committee", ", and in January 2027 she takes it over. Export controls are on [that committee's list", '## What she said', "On December 9, 2026 she spoke at the Council on Foreign Relations. [The council's transcript", "says of itself that it's uncorrected. In the speech:", 'After the speech the host asked: "', '" Warren\'s answer, from its beginning:', 'Then the second reason:', "She'd use that time for common standards with other countries and for rules at home, she says. And then:", 'Also from this talk: "', '" And: "', 'The council has a film of it, too, in [its podcast', ', episode of December 11, 2026. By a machine\'s transcript of the sound she says "what China\'s doing" there, and the council prints "what China is doing".', '## Three months before', 'On September 16, 2026, in [a release of her own', "That's another pause than the one of the chip controls. One is about developing AI, the other one is time that you get because China gets no chips.", '## A week later', "On December 16 she was on CNBC. Two reports on that, we couldn't hear the talk itself. [Stocktwits", 'prints:', '[The South Shore Press', ', a newspaper on Long Island, writes that she said "', '". It doesn\'t quote her words for that. For other words from the same talk it names accounts of the broadcast on X. Under the same headline it holds that against her sentences of September 16 and December 9.', '## The bill', "It's the Export Controls Modernization Act, S. 6088. [Its sponsor", 'is Tom Cotton, a Republican, and Warren is one of the seven senators who were on it from the first day. The Senate passed it on December 20, 2026 without a vote by name. The House passed it on December 21:', '| House, December 21, 2026 | Yes | No | Did not vote |', '| Republicans | 166 | 0 | 52 |', '| Democrats | 165 | 0 | 48 |', '| Together | 331 | 0 | 101 |', "That's from [the clerk's file", 'One of the 101 is in neither party.', '[The final text', 'orders the Commerce Department to write a strategy within 180 days:', 'The same strategy was in [a bill of April 30, 2026', ', the AI OVERWATCH Act, S. 4456. [Its sponsor', 'is Jim Banks, a Republican, and Warren stands first behind him. In [her release of December 21', 'it\'s "', '". And on her new job: "', "Some words counted, in the whole transcript, the host's words included, and in the whole bill:", '| Word | In the talk | In the bill |', '| brake | 1 | 0 |', '| slow | 5 | 0 |', '| pause | 2 | 0 |', '| race | 3 | 3 |', '| victory | 0 | 2 |', "The bill doesn't order any American company to slow down. It's about what gets sold abroad, about machines for making chips, about tracking chips and about copying AI models.", "On December 25, 2026 [the government's file on the bill", '" as its last entry. No signature was on the lists of the White House at 7:23 AM Central that day.', '## What speaks for her', '- **Her first reason is China,** its cyberattacks and its military.', '- **She said it in public,** on a stage that was broadcast, and the council itself put out the film and the transcript.', "- **She wants America to keep leading.** She says that it's possible to lead and to keep people safe.", '- **It fits together:** if China gets no chips from us, nobody here has to run so fast to stay ahead.', '- **She says herself how little it buys:** "a little time", and that China may build such chips itself one day.', "- **We don't know who wrote the part on the strategy.** Banks is the sponsor of that bill, she stands first behind him.", '## What is in this folder', '- **The tables:** [the days', ', [the vote', ', [the words counted', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Anthropic is for chip controls on China. Please read the talk and the bill yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', "The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, adds up the vote name by name out of the House clerk's file, reads who is on the two bills and counts the words again. Its last line is `recount: PASS`."]
LIMITS=['# What this page does not show', '- **That the bill slows AI in America by law.** It has no such order.', '- **That Warren hid this.** She said it on a stage.', "- **That the members of the House knew of her words, or didn't.** We found no word on it in the vote.", '- **That Warren wrote the strategy "to win the artificial intelligence race".**', '- **What she said word for word on CNBC.** We only have two reports on it.', '- **That she changed her mind.**', "- **That the controls will slow anybody down.** That's what she expects from them.", "- **Every word as she spoke it.** We quote the printed transcript, and it's marked as uncorrected.", '- **What happened to the bill after December 25, 2026.**', '- **That nobody has written about this before.** The South Shore Press did, and others.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Elizabeth Warren', '-', '8b42d3565074'), ('S1', 'Elizabeth Warren', '-', '7aca45d4d003'), ('S1', 'Rush Doshi, the host', '-', '0776b584a99d'), ('S1', 'Elizabeth Warren', '-', '4a34efbf2048'), ('S1', 'Elizabeth Warren', '-', '6b1bad0bb5e5'), ('S1', 'Elizabeth Warren', '-', '92f55b4a59f5'), ('S1', 'Elizabeth Warren', '-', '2ef397a18253'), ('S1', 'Elizabeth Warren', '-', 'eb76a15911b1'), ('S1', 'Elizabeth Warren', '-', '37ae06260e62'), ('S1', 'Elizabeth Warren', '-', '52a68795f88c'), ('S1', 'Elizabeth Warren', '-', '62e3c3baf5dc'), ('S1', 'Elizabeth Warren', '-', '49c94b769b85'), ('S1', 'Elizabeth Warren', '-', 'c5a6ab14f913'), ('S1', 'Elizabeth Warren', '-', '89405e37f4e6'), ('S7', 'Elizabeth Warren', '-', '6adf1fc5e750'), ('S8', 'Elizabeth Warren', '-', '554b9cbcd2d0'), ('S8', 'Elizabeth Warren', '-', 'd16031ceda4a'), ('S9', 'The South Shore Press', '-', 'c3ff26cc8cd8'), ('S2', 'S. 6088', '-', '107b5fe22e90'), ('S2', 'S. 6088', '-', 'f176648ed463'), ('S2', 'S. 6088', '-', 'e005b82cc2fc'), ('S10', 'release of the Banking Committee', '-', 'aa0fa6f8b66b'), ('S10', 'Elizabeth Warren', '-', 'd1dc1011c892'), ('S3', 'bill status', '-', 'e0535ef261be')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_days.tsv': [('September 16, 2026', 'Release of Elizabeth Warren', 'We should immediately press pause on the development of advanced AI', 'S7'), ('December 9, 2026', 'Her talk at the Council on Foreign Relations', "It slows down not just what China is doing, but what we're doing.", 'S1'), ('December 16, 2026', 'Her talk on CNBC, as printed by Stocktwits', "They're not about developing the United States", 'S8'), ('December 21, 2026', 'The House passes the chip bill', '331 - 0', 'S3')], 'the_vote.tsv': [('Republicans', '166', '0', '52'), ('Democrats', '165', '0', '48'), ('Together', '331', '0', '101')], 'the_words.tsv': [('brake', '1', '0'), ('slow', '5', '0'), ('pause', '2', '0'), ('race', '3', '3'), ('victory', '0', '2')]}
SHOWN={'the_days.tsv': ['day', 'what', 'words'], 'the_vote.tsv': ['who', 'yes', 'no', 'did_not_vote'], 'the_words.tsv': ['word', 'in_the_talk', 'in_the_bill']}
# files with their hashes
DATA={'data/recount.py': '885be232ae83dde47c728fab9ef79cf312e93f1ee964dacc92b16eaa7c1e7650'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(13)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(24)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
