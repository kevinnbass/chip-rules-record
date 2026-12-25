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
README=['# The man who designed Biden\'s AI chip controls has a paper of 2021 with a part called "', '". His paper of December 2026 has one called "', "It's Saif M. Khan. He wrote the first paper alone, at a think tank of Georgetown University. The new one is by him and Konstantin F. Pilz, at the think tank that he runs now.", '| Year | The heading | Page |', '| 2021 |', '| 27 |', '| 2026 |', '| 34 |', '## The paper of 2021', '[Page 27', ', in a box of its own. The box begins:', 'Then comes the warning ("SME" are the machines that make chips):', 'And the end of the box:', '**What it was about.** The box is about chips of every kind. The same paper has a box on AI chips three pages later, page 30. There it says that "', '" that you need to train the best AI. So he was for narrow controls on AI chips even then.', '## The podcast of April 2020', 'Khan was a guest of [the Brookings Institution', '. The host asked how you can sell chips to China without helping the military. He began with what speaks for broad controls:', "## His time in Biden's government", '[His think tank', 'says today:', "That's his own group's word for it. He wasn't the only one who worked on these rules.", '## The paper of December 2026', 'has 167 pages and counts who has how much computing power for AI. Part 6 lists options for more controls. "Pathway D", page 34, is "', '". Option 8, page 35:', 'One reason is right below it:', 'Option 9, page 36, is about chips for games, for workstations and for robots:', 'ByteDance is the company behind TikTok. Phones and laptops could stay free: "', '". And on what it would do:', "It lists options and doesn't demand them. On the costs it says:", '## Is the old warning in the new paper?', 'Claude searched both papers whole, with their notes:', '| Words | In the paper of 2021 | In the paper of 2026 |', '| irreparabl | 1 | 0 |', '| civilian | 3 | 0 |', '| securing semiconductor supply chains | 1 | 0 |', '| export control | 151 | 81 |', "The last line is there to show that the search works in both. The new paper has numbers on how much of Nvidia's money comes from China. The warning of 2021 and the title of the old paper aren't in it.", '## What speaks for Khan', "- **Broad isn't narrow.** In 2021 he warned of controls on all chips. The new options are for AI chips and strong graphics chips.", '- **He had narrow controls on AI chips in the old paper.**', "- **The market is another one.** In 2026 the chipmakers can't make enough, so by the new paper a chip that isn't sold to China goes to somebody else.", '- **He wanted hard limits for the state and the military in 2021, too.**', "- **The new paper says that it doesn't count the costs,** and that somebody should.", '- **People can change their minds.**', '- **The tables:** [the two headings', ', [the search', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read both papers at these places and wrote this. Anthropic wants strict chip controls. Please open page 27 of the old paper and page 34 of the new one yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder and searches both papers again (needs pdftotext). Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', '- **That he was for free chip sales in 2021.** He wanted them for ordinary business, and not for the state, the military and those who work with it.', '- **That he was against every control on AI chips.** He proposed narrow ones.', '- **That the new paper demands a ban.** It lists options.', "- **That the harm he warned of came true.** This page doesn't look at that.", "- **That he alone wrote Biden's rules.** The words on his part are his think tank's.", '- **Why he sees it another way now, if he does.** He may have written on it somewhere else. We searched only the new paper.', '- **That he contradicts himself.** The old warning is on all chips, the new options are on AI chips.', "- **That he and Nvidia's chief say the same.** He warned of the harm to chipmakers in 2021, and he works for strict controls today."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'the paper of 2021', '27', 'a06bfe579167'), ('S1', 'the paper of 2021', '27', '104182ab2677'), ('S1', 'the paper of 2021', '27', '8094621d2ccc'), ('S1', 'the paper of 2021', '27', '33ef46dbda24'), ('S1', 'the paper of 2021', '30', 'ce0de2746130'), ('S2', 'the paper of 2026', '34', 'b6e57ea25328'), ('S2', 'the paper of 2026', '35', '49faa0b261ed'), ('S2', 'the paper of 2026', '36', '829d41638c50'), ('S2', 'the paper of 2026', '36', '848539ecb5f9'), ('S2', 'the paper of 2026', '36', 'd6f0326084d1'), ('S2', 'the paper of 2026', '35', 'a9250ba6ba4c'), ('S2', 'the paper of 2026', '36', 'ee228efd8ea6'), ('S2', 'the paper of 2026', '5', '144fa00c994a'), ('S3', 'Saif Khan', '11', 'dbbd6f06f707'), ('S3', 'Saif Khan', '11', '0a8261a689b0'), ('S3', 'Saif Khan', '11', '9bd7f3b3f9d8'), ('S4', 'his think tank', '-', '7f5aa34e34ae'), ('S4', 'his think tank', '-', '6d146bd0414c'), ('S4', 'his think tank', '-', '51991319a439')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_search.tsv': [('irreparabl', '1', '0'), ('civilian', '3', '0'), ('securing semiconductor supply chains', '1', '0'), ('export control', '151', '81')], 'the_two_headings.tsv': [('2021', 'Permit Chip Exports for Civilian Uses', '27', 'S1'), ('2026', 'Stop legal sales of US AI chips to China', '34', 'S2')]}
SHOWN={'the_search.tsv': ['words', 'times_in_2021', 'times_in_2026'], 'the_two_headings.tsv': ['year', 'heading', 'page', 'source_id']}
# files with their hashes
DATA={'data/recount.py': '63cf1ca89c35e3be4ba9c491c1f90f3ae58dc1359009ddf02e5e48709bcbe327'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(4)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(19)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
