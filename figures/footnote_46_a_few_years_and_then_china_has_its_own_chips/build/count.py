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
README=["# Footnote 46: Anthropic's CEO wrote that not selling AI chips to China buys a few years and no more, because on longer timescales they will build their own chips", '| Day | What | In the words of the paper |', '| December 3, 2025 | Jensen Huang on China | ["they\'re going to go build their own complete stack."', '| January 2026 | Dario Amodei\'s essay, footnote 46 | ["', '| March 9, 2026 | Toby Ord on the controls | ["By 2035, export controls may well have backfired"', '| December 21, 2026 | The House passes a bill with more chip controls | ["331"', '| 360 days after it becomes law | The report that the same bill orders | ["whether the control has been and remains effective"', '## What Dario Amodei wrote', 'Dario Amodei runs Anthropic. In January 2026 he published [a long essay', 'on the dangers of AI. On selling chips, the tools to make them and data centers to the Chinese Communist Party he writes there:', 'Later in the same essay he describes a way to slow AI down a little:', 'At the words "', '" hangs footnote 46, the last one of the essay. This is all of it:', 'And what the years are for:', 'Footnote 35 has China by name, and "many years":', "So he would refuse to sell even if powerful AI took a lot longer. And he expects that it won't:", 'With "the country of geniuses in a datacenter" he means powerful AI. A little before the sentence on North Korea he calls blocking the chips and the machines', 'In footnote 4 he calls the controls on chips a great example of a simple rule:', '## What Jensen Huang said', 'Jensen Huang is the CEO of Nvidia. On December 3, 2025 he spoke at [a think tank in Washington', ', the Center for Strategic and International Studies. By its transcript:', "Both say that China will build its own chips. Huang says it's because America isn't there anymore, and he wants to be there and sell. Amodei says that they'd do it one way or another, and he doesn't want to sell.", '## What Toby Ord wrote', 'By [his own page', ', read on December 25, 2026:', 'He wrote the book "The Precipice", on the risks that could destroy our future. So he\'s one of those who worry about the risks. In [an essay', 'of March 9, 2026 he asks what happens if nobody can say when powerful AI comes:', 'And for the case that it takes until 2035:', 'He writes "may well have". He doesn\'t ask for an end to the controls.', '## The vote', "On December 21, 2026 the House passed S. 6088, a bill with more chip controls. [The clerk's count", '| Vote | Members |', '| Yes | 331 |', '| No | 0 |', '| Not voting | 101 |', "China's own chips came up in [the debate", ', too. Bill Huizenga, a Republican from Michigan, spoke for the ban on selling China the machines, page 65 of the file:', '## The report in the bill', '[The same bill', 'asks the question of the footnote. Section 5(e) orders the Commerce Department to write a report for Congress:', 'For every single control it has to say, among other things:', "And it has to name the controls that worked best and the ones that didn't:", 'The report "', '" A secret part can come with it.', "It's ordinary that Congress asks for a report on what a law does, and nobody knows what this one will say. It's about the controls that are there, the new ones included. The 360 days begin when the bill becomes law. On December 25, 2026 [the government's status file", 'didn\'t show a signature yet, its last line was "', '## What speaks for him', '- **The few years are the point.** He wants to use them to build AI more carefully.', '- **He calls the controls "', '- **He expects powerful AI within those years.** Then the controls work when it counts.', '- **He would keep the controls even if it took longer,** because selling would give China a big boost on the way.', '- **He says it openly.** Both footnotes stand in his own essay.', '- **Footnote 46 speaks of autocracies,** and footnote 35 gives China "many years".', '## What is in this folder', '- **The tables:** [the days', ', [the vote', ', [every quotation', '- **The sources:** [sources.tsv', ", with addresses and SHA-256. Of Huang's talk we have the text of the transcript, not the file itself, so the hash is the one of our text.", '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. It's about Anthropic's CEO. Please read both footnotes yourself.", '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, reads the footnotes out of the essay by their numbers, finds the report in section 5(e) of the bill and adds up the vote name by name. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', '- **That the controls have backfired.** Ord writes that they "may well have" by 2035.', "- **That Dario Amodei thinks they don't work,** or that he has changed his mind.", "- **That Amodei and Huang want the same.** One wants to sell chips to China, the other one doesn't.", '- **That footnote 46 names China.** It speaks of autocracies. Footnote 35 names China.', '- **When powerful AI comes.** Nobody here knows.', "- **How far China's own chips are.**", "- **What the members of the House had read,** or that nobody in Congress talked about China's own chips. The bill itself asks for a report on them.", "- **What the report in the bill will say,** or that the controls don't work because Congress asks about them.", '- **That Toby Ord is against the controls,** or that he works for Anthropic.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Dario Amodei', '-', 'c4d8df517d11'), ('S1', 'Dario Amodei', '-', 'd077a07b4639'), ('S1', 'Dario Amodei', '-', 'ef3f2c446f04'), ('S1', 'Dario Amodei', '-', '1e064920a139'), ('S1', 'Dario Amodei', '-', '31d79e40aa5d'), ('S1', 'Dario Amodei', '-', 'c214a38a2c9b'), ('S1', 'Dario Amodei', '-', '4c2ac4c4f018'), ('S1', 'Dario Amodei', '-', '0d3f4fa6f291'), ('S1', 'Dario Amodei', '-', '1f0632056276'), ('S1', 'Dario Amodei', '-', '1c1c94f9c97d'), ('S1', 'Dario Amodei', '-', '09b134982868'), ('S2', 'Jensen Huang', '-', '5a0d45abedcf'), ('S2', 'Jensen Huang', '-', 'ea0e5333ed81'), ('S3', 'Toby Ord', '-', '4642b6e2b9af'), ('S3', 'Toby Ord', '-', 'dc6f253c8315'), ('S5', 'Bill Huizenga', '65', 'a9f0f094f845'), ('S7', 'Toby Ord', '-', '67a658511fe2'), ('S7', 'Toby Ord', '-', 'acb0113404c6'), ('S6', 'S. 6088', '-', '76ef16dd80a9'), ('S6', 'S. 6088', '-', 'ac7032386816'), ('S6', 'S. 6088', '-', '25a6e20aadda'), ('S6', 'S. 6088', '-', '3a97b6473813'), ('S6', 'S. 6088', '-', '49796fe91bf7'), ('S6', 'S. 6088', '-', 'ebb18312cf0a'), ('S8', 'Government Publishing Office', '-', 'e0535ef261be'), ('S6', 'S. 6088', '-', '3420da12c364')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_days.tsv': [('December 3, 2025', 'Jensen Huang on China', "they're going to go build their own complete stack.", 'S2'), ('January 2026', "Dario Amodei's essay, footnote 46", "I don't think anything more than a few years is possible: on longer timescales, they will build their own chips.", 'S1'), ('March 9, 2026', 'Toby Ord on the controls', 'By 2035, export controls may well have backfired', 'S3'), ('December 21, 2026', 'The House passes a bill with more chip controls', '331', 'S4'), ('360 days after it becomes law', 'The report that the same bill orders', 'whether the control has been and remains effective', 'S6')], 'the_vote.tsv': [('Yes', '331'), ('No', '0'), ('Not voting', '101')]}
SHOWN={'the_days.tsv': ['day', 'what', 'words'], 'the_vote.tsv': ['how', 'members']}
# files with their hashes
DATA={'data/recount.py': '7a3c48fa7aa0d017836f5a2802a55a5f936311932dcfd88edc89ee0a7d612ddc'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(8)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(26)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
