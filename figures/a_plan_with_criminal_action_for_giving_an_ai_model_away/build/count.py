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
README=["# There's a plan from the AI safety world under which people could be prosecuted for giving a big AI model away for free", "It's called [A Narrow Path", ", and this version is from April 2025. The authors are", '(page 1). It\'s a plan and no law. Miotti is the head of ControlAI: "', '" ([its page', '). The page numbers here are those of the PDF. The printed ones are two lower.', 'An open model is an AI that anybody can download, run on their own machine and change.', '## The two pages', '**Page 37,** on what a developer has to do to get a license for a big model:', '**Page 38,** right behind it, the reason:', '**Page 38,** what others would get:', '**Page 38,** what happens if somebody does it anyway:', "The end of that sentence can be read in two ways: that it's about everybody who releases the model and about everybody who uses it, or only about people who do both. That's why we say that people could be prosecuted. The plan names no prison sentence.", '**Page 34** has the punishment once more, for the licenses as a whole: "', '" And in a list of what a regulator could do: "', '## How big is big?', '|  | Computing steps | Times the first line |', '| The line for a license, in the first stage | 10^25 | 1 |', "| Meta's biggest Llama 3.1, July 2024 | 3.8 × 10^25 | 3.8 |", '| The line for a license, in the treaty stage | 10^23 | 0.01 |', '- **The line for a license,** page 32: "', '" FLOP are computing steps. 10^25 is a 1 with 25 zeros behind it.', '- **Smaller ones can need a license, too,** if they are expected to do as well as people in many tests (page 36). One that really does so in enough of them would be banned (the same page). All others don\'t need one: "', '" (page 42)', '- **Meta\'s biggest Llama 3.1** came out in July 2024 for everybody to download. It "', '" ([Meta\'s paper', ', page 1). That\'s 3.8 times the line. Meta wrote back then: "', '" ([July 23, 2024', '- **The rule is for new ones.** "', '" (page 38) So nobody would take Llama 3.1 away.', '## The next stage', 'After the first stage the plan has a world treaty. Page 53: "', '" The first lines stand on page 54, in a table that is a picture. Claude read it by eye, because a program can\'t find words in a picture:', "| The plan's words, page 54 | Limit |", '| "No more than 10^23 FLOP can be used for training (unless a license is received)" | 10^23 |', '| "National developers with a license can train up to this limit" | 10^25 |', '| "Only GUARD can train models up to this limit" | 10^27 |', "GUARD is the one lab for the whole world. So in this stage nobody but GUARD may train an AI above 10^25, and a license is needed from 10^23 on, that's 100 times lower.", '## The other way', 'President Trump\'s AI plan of July 2025 has a part with the title "', '". It says: "', '" ([the plan', ', page 7 of the PDF)', '## What speaks for the authors', "- **They give a reason,** and it stands in the text above: people that nobody oversees could change a model after it's out.", '- **Small models could still be given away, unless they do as well as people in many tests.**', "- **The rules bind the big companies most of all.** In the treaty stage they couldn't build the biggest models any more.", "- **ControlAI's own draft law is newer, and it has nothing on open models.** We searched all 24 pages for it ([draft", ', last updated on October 30, 2026). It would forbid to "', '" (page 4), and it doesn\'t matter there if the model is open or not.', '- **The tables:** [how big is big', ', [the lines of the treaty stage', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read the plan and wrote this page. Anthropic doesn't give its big models away, so a rule like this would hit others more than Anthropic. Please read the two pages yourself, the address is here.", '## Check it', 'python3 -IB build/count.py --check', "It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`. The table on page 54 of the plan it can't look up, please read that one yourself."]
LIMITS=['# What this page does not show', "- **That this is a law or a bill in Congress.** It's a plan that four people wrote.", "- **That it's ControlAI's plan.** One of its four authors heads ControlAI. The group's own draft law has nothing on open models.", '- **That people who use an open model at home would be prosecuted.** The sentence on page 38 can be read like that, and it can be read in a narrower way.', '- **That somebody would go to prison.** The plan says criminal action and names no sentence.', '- **That the open models of today would be taken away.** The rule is for any new model above the line.', "- **That all of the AI safety world wants this.** It's the plan of these four authors.", "- **That Anthropic pays for this plan or is for it.** We haven't looked into that here.", "- **How dangerous open models are.** That's what the argument is about, and this page doesn't settle it."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'A Narrow Path', '1', '8e2be0acc0a1'), ('S2', 'ControlAI', '-', '4530ddb9d5bb'), ('S1', 'A Narrow Path', '37', 'e40b3611ad0c'), ('S1', 'A Narrow Path', '38', 'ecb88b2b611c'), ('S1', 'A Narrow Path', '38', '9cda3c52df40'), ('S1', 'A Narrow Path', '38', 'f634eecf2a55'), ('S1', 'A Narrow Path', '38', '63b2489adf84'), ('S1', 'A Narrow Path', '34', '9f532d208b3f'), ('S1', 'A Narrow Path', '34', '919b78e6597c'), ('S1', 'A Narrow Path', '32', '98c76ad89b2a'), ('S1', 'A Narrow Path', '42', 'adc6fab401e4'), ('S1', 'A Narrow Path', '53', 'a70842e9c04d'), ('S3', 'ControlAI, 3(a)(2)(C)', '4', '8d409745c2d0'), ('S4', 'Meta', '1', '642e73520875'), ('S5', 'Meta', '-', 'ad7403fb5001'), ('S6', 'the White House', '7', 'f2141ade8121'), ('S6', 'the White House', '7', '059e220679b5')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'how_big_is_big.tsv': [('The line for a license, in the first stage', '10^25', '1', 'S1, page 32'), ("Meta's biggest Llama 3.1, July 2024", '3.8 × 10^25', '3.8', 'S4, page 1'), ('The line for a license, in the treaty stage', '10^23', '0.01', 'S1, page 54')], 'the_treaty_stage.tsv': [('No more than 10^23 FLOP can be used for training (unless a license is received)', '10^23'), ('National developers with a license can train up to this limit', '10^25'), ('Only GUARD can train models up to this limit', '10^27')]}
SHOWN={'how_big_is_big.tsv': ['what', 'computing_steps', 'times_the_line'], 'the_treaty_stage.tsv': ['words_on_page_54', 'limit']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(6)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(17)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
