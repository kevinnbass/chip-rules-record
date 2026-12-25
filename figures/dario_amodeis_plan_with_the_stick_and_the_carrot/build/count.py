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
README=['# In 2024 the CEO of Anthropic wrote down a plan: keep the chips from the rivals, then use AI "to achieve robust military superiority (the stick)". In 2026 a man at his own company wrote that military dominance like that worries him, "even a democratic one"', '| Day | Who | Where | Words |', '| October 2024 | Dario Amodei | [his essay Machines of Loving Grace, on the lead', "| a coalition of democracies seeks to gain a clear advantage (even just a temporary one) on powerful AI by securing its supply chain, scaling quickly, and blocking or delaying adversaries' access to key resources like chips and semiconductor equipment. |", '| October 2024 | Dario Amodei | [the same essay, on the stick and the carrot', '| July 27, 2026 | Dario Amodei | [his post on open-weights models', '| March 19, 2026 | Joe Carlsmith | [his website, on slowing AI down', '## The plan of 2024', 'In October 2024 Dario Amodei, the CEO of Anthropic, published [an essay on how much good AI could do', '. In the part on peace and governance he writes:', 'The name comes from somebody else, he says in a footnote:', 'The sentence goes on:', 'And two sentences later:', '## What became of it', 'In January 2026 he came back to it in [another essay', '. On weapons he kept his line:', 'And he put limits next to it, also for democracies:', 'On July 27, 2026 he wrote in [a post on open-weights models', "what he's most afraid of:", 'In [his essay of November 30, 2026', "the words military and coalition don't stand. The lead by chip controls does:", '## What Joe Carlsmith wrote', 'Joe Carlsmith works at Anthropic. In December 2026 [the company wrote', 'about its rules for Claude:', 'On March 19, 2026 he put [an essay on slowing AI down', 'on his own website:', 'In the part on what could go wrong he writes:', "He doesn't say whose plans he means. In another part of the same essay he describes Amodei's plan of 2024, as an example of how to get the rest of the world on board:", 'Carlsmith sees the danger on the other side, too:', '## What speaks for Amodei', '- **He called it a guess,** and he wrote that it would be very difficult.', "- **His goal is that people aren't overpowered by dictators.** He wants to share what AI brings with more and more countries.", '- **He wrote limits for democracies himself,** with mass surveillance and mass propaganda at home as "bright red lines".', '- **He isn\'t alone with it.** Right behind his fear of July 2026 he writes: "', '- **All of it is public.** He put it on his own website.', '## What is in this folder', '- **The tables:** [the four passages', 'and [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these pages and wrote this. Dario Amodei runs the company that made it. Please read the pages yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, looks up the four passages with the words right before and behind them, and looks for three words in the essay of November 2026. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', "- **That Anthropic carries out this plan.** It's what its CEO wrote in an essay.", '- **That Anthropic builds weapons.** Amodei writes that it gives AI to the military and the intelligence services of the US and its allies.', '- **That Amodei wants a war or a world government.**', "- **That Carlsmith criticizes Amodei.** He describes the plan of 2024 in one part of his essay and his worry in another, and he doesn't tie them together. This page put them next to each other.", '- **That the chip controls exist because of this essay.**', "- **That the chip controls are only the first step.** That's the order in which he describes it, the lead first and then the stick.", '- **Who would be in the coalition.** In 2024 he doesn\'t say. In 2026 he writes "the US and its democratic allies".']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Dario Amodei', '-', '6b60e8722b4d'), ('S1', 'Dario Amodei', '-', 'f33d4d60be0b'), ('S1', 'Dario Amodei', '-', 'ef95ba31a3d7'), ('S1', 'Dario Amodei', '-', 'b39d2638d6a3'), ('S1', 'Dario Amodei', '-', '94516eeabbed'), ('S1', 'Dario Amodei', '-', 'b10bc7fb96a3'), ('S1', 'Dario Amodei', '-', '240c63e7ffd4'), ('S1', 'Dario Amodei', '-', '39ae47f5063f'), ('S2', 'Dario Amodei', '-', 'ce7289594749'), ('S2', 'Dario Amodei', '-', 'e827fda3aa93'), ('S2', 'Dario Amodei', '-', '8c7750b7a980'), ('S2', 'Dario Amodei', '-', '29e405429bc2'), ('S2', 'Dario Amodei', '-', 'b8a92e5ab255'), ('S3', 'Dario Amodei', '-', 'fcd1fe7607f8'), ('S3', 'Dario Amodei', '-', '6432267c4418'), ('S4', 'Dario Amodei', '-', '47aa8d4171a8'), ('S5', 'Joe Carlsmith', '-', 'abd0675e927d'), ('S5', 'Joe Carlsmith', '-', 'bb8cb0ac1358'), ('S5', 'Joe Carlsmith', '-', '4eba6067b6b8'), ('S5', 'Joe Carlsmith', '-', '5a34e6b033be'), ('S6', 'Anthropic', '-', '2c5705870d8c')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'what_they_wrote.tsv': [('October 2024', 'Dario Amodei', 'his essay Machines of Loving Grace, on the lead', "a coalition of democracies seeks to gain a clear advantage (even just a temporary one) on powerful AI by securing its supply chain, scaling quickly, and blocking or delaying adversaries' access to key resources like chips and semiconductor equipment.", 'S1'), ('October 2024', 'Dario Amodei', 'the same essay, on the stick and the carrot', 'This coalition would on one hand use AI to achieve robust military superiority (the stick) while at the same time offering to distribute the benefits of powerful AI (the carrot) to a wider and wider group of countries in exchange for supporting the coalition\'s strategy to promote democracy (this would be a bit analogous to "Atoms for Peace").', 'S1'), ('July 27, 2026', 'Dario Amodei', 'his post on open-weights models', 'My primary concern is the risk that authoritarian governments—not solely the Chinese Communist Party (CCP), although the CCP is clearly the most capable threat—build AI models that are more powerful than those built by the US, and use them to achieve permanent military superiority or perpetrate incredibly deep repression of their own people.', 'S3'), ('March 19, 2026', 'Joe Carlsmith', 'his website, on slowing AI down', 'Indeed, for myself, risks of exacerbating problems related to concentrations of power remain one of my central concerns with capability restraint, especially in the context of plans that achieve the relevant forms of restraint via AI-powered forms of military dominance centralized in one country or coalition, even a democratic one.', 'S5')]}
SHOWN={'what_they_wrote.tsv': ['day', 'who', 'where', 'words']}
# files with their hashes
DATA={'data/recount.py': '81c551231f23825c83c381f742884748a91befcdb5e6ef2a72f10b96a6e02bfc'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(6)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(21)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
