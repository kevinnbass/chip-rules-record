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
README=["# Under an AI safety group's draft treaty, a Chinese inspector could stop an American company from training a mid-sized AI in an American data center", "The group is MIRI, the Machine Intelligence Research Institute in Berkeley. The treaty would be between America and China, and other countries could join later. MIRI's [summary", 'says: "', '" It\'s a [draft', 'and no law. The first version came in November 2025, and the page numbers here are those of the version of May 8, 2026. The authors write themselves: "', '" (page 1)', '## The two signatures', '**Page 23,** Article IV, 2(b), on training a mid-sized AI:', 'The PRC is China. "Either" means each of the two inspectors alone. It works both ways: in a data center in China, an American inspector would have to sign, too.', 'MIRI\'s summary says it in one sentence: "', '## Three sizes of AI', '| The AI | Computing steps | What the draft says | Where |', '| small | up to 10^22 | no approval | page 24, Article IV, 3 |', '| mid-sized | 10^22 to 10^24 | written approval of an American and a Chinese inspector | page 23, Article IV, 2(b) |', '| bigger | above 10^24 | banned, unless both countries let an exception through | page 23, Article IV, 1, and page 24, Article IV, 4 |', 'The numbers are computing steps, and the draft calls them FLOP. 10^22 is a 1 with 22 zeros behind it, and 10^24 is 100 times that.', '- **Small,** page 24: "', '" The CTB is the world body that the treaty would set up.', '- **The two lines,** page 5: "', '- **How small the middle starts,** page 25: "', '" The H100 is a chip by Nvidia. On 16 of them the summary says in a note: "', '" So the professor in Ohio in our post is an example. We took it from these two sentences, it isn\'t in the draft.', '- **Exceptions,** page 24: the world body "', '" But America and China each have a veto. Page 21: "', '" And: "', '- **The AI of today could stay.** The draft wants to stop the next ones "', '" (page 1). But on the line for the ban it says: "', '" (page 24)', '## What America would give up', "Page 2 has it in the authors' own words:", 'And right behind it: "', '## The memo', 'MIRI also has a [memo of one page', 'on the plan. The line on the middle size is: "', '" We searched the memo for the word "inspector", and it isn\'t there. It does say that America and China would sit in the council, and where to find the rest: "', '## What else is in the draft', "- **Chips have to move together.** From 16 H100s on, they'd have to stand in centers that the world body knows and watches (page 25).", '- **Moving them takes a yes.** Page 26: "', '" Sales between member countries have it easier, there the draft has "', '" (page 29).', '- **Force, as the last resort.** If a country is about to build a superintelligence against the rules, others could answer with "', '" (page 43). Outside of emergencies, sanctions and the UN come first.', '- **A country can leave,** with notice "', '" (page 46).', '## Inspectors in the country before', 'America and the Soviet Union did that once, for missiles. Page 30: "', '" [That treaty of 1987', 'says in Article XI where the inspectors stood: "', '" So Soviet inspectors could stand at a plant in Utah, and American ones at a plant in Russia. They checked what came out. In the draft on AI they\'d decide if anybody may start.', 'The draft has an example for that, too, but with a country\'s own inspectors. Page 32: "', '" of the government "', '## Who MIRI is', 'MIRI writes about itself: "', '" ([September 23, 2026', ') Two of its best-known people, Eliezer Yudkowsky and Nate Soares, wrote the book "If Anyone Builds It, Everyone Dies". The draft begins with that book. Its four authors are others: Aaron Scher, David Abecassis, Peter Barnett and Brian Abeyta.', '## What speaks for the authors', '- **They think that it\'s about survival.** The draft names "', '" (page 1). Whoever believes that will pay a high price to stop it.', '- **They say the price themselves,** on page 2 of 55.', "- **It works both ways,** and it isn't only about signatures: each side could check the other one.", '- **They thought of secrets.** Inspectors "', '" (page 23). And places that matter for national security could get "', '" (page 32).', "- **MIRI doesn't hide the inspectors.** They're in its summary, in plain words.", '- **The tables:** [the three sizes', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the draft and wrote this page. Anthropic builds some of the biggest AI models, so a treaty like this would hit Anthropic, too. Please read page 23 yourself, the address is here.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', "- **That there is a treaty like this.** It's a draft by four authors of one group. It's no bill in Congress, and no country has signed it.", "- **That China had a part in it,** or that it would want it. The draft doesn't say so.", '- **That an inspector would say no.** It says that each of the two could.', '- **That the biggest AI would need a Chinese signature.** Above the upper line the draft bans the training. The two signatures are for the middle.', '- **That small AI needs a signature.** Below the lower line nobody has to ask.', "- **That a professor in Ohio is in the draft.** That's an example of ours. It rests on what MIRI says about the 16 chips.", '- **How big AI will be when such a treaty comes.** The world body could move the lines, and the draft calls them a starting point.', "- **That all of the AI safety world wants this.** It's the plan of these authors, and MIRI is behind it.", "- **That Anthropic pays for this plan or is for it.** We haven't looked into that here.", '- **Why the memo leaves the inspectors out.** It has one page and leaves out a lot. No day is printed on it.', "- **If the authors are right about superintelligence.** That's what the argument is about, and this page doesn't settle it."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'the draft treaty', '1', 'aec5ac8c27b0'), ('S1', 'the draft treaty', '1', '2d65b937a06b'), ('S1', 'the draft treaty', '1', 'bbfb84925f47'), ('S1', 'the draft treaty', '2', 'f4490bc46249'), ('S1', 'the draft treaty', '2', 'e6aad4f4f9f9'), ('S1', 'the draft treaty', '5', 'c27552a57659'), ('S1', 'the draft treaty', '21', '7177b7462079'), ('S1', 'the draft treaty', '21', 'b30338f6682f'), ('S1', 'the draft treaty', '23', '04e24805a33a'), ('S1', 'the draft treaty', '23', '9375ea023e8b'), ('S1', 'the draft treaty', '24', '1854b1865901'), ('S1', 'the draft treaty', '24', 'c77260374ca2'), ('S1', 'the draft treaty', '24', '492346ac9ee0'), ('S1', 'the draft treaty', '25', '4d569f2289be'), ('S1', 'the draft treaty', '26', 'b2bef15d7325'), ('S1', 'the draft treaty', '30', 'b2b39580f842'), ('S1', 'the draft treaty', '29', 'adad01df567a'), ('S1', 'the draft treaty', '32', '11d056a02bf6'), ('S1', 'the draft treaty', '32', '7c79a0a9c3f5'), ('S1', 'the draft treaty', '32', '42570343cbf2'), ('S1', 'the draft treaty', '43', 'c16040e82252'), ('S1', 'the draft treaty', '46', '0428b5ce98ba'), ('S2', "MIRI's summary", '-', '77fa137a74aa'), ('S2', "MIRI's summary", '-', '3fbbfa1f1cae'), ('S2', "MIRI's summary", '-', 'dc293ee58367'), ('S3', "MIRI's memo", '1', '61dfdc0b1952'), ('S3', "MIRI's memo", '1', 'b53afeca4d46'), ('S4', 'MIRI', '-', '8f7d90bfae6a'), ('S5', 'the treaty of 1987', '-', '6c42f982d731')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_three_sizes.tsv': [('small', '', '10^22', 'no approval', 'page 24, Article IV, 3'), ('mid-sized', '10^22', '10^24', 'written approval of an American and a Chinese inspector', 'page 23, Article IV, 2(b)'), ('bigger', '10^24', '', 'banned, unless both countries let an exception through', 'page 23, Article IV, 1, and page 24, Article IV, 4')]}
SHOWN={'the_three_sizes.tsv': ['size', 'rule', 'where']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(5)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(29)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
