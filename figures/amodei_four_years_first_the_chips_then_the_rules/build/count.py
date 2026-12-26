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
README=['# First the chips, then the rules at home: Dario Amodei has said it four years in a row', '| Year | Day | Where | First the chips | What that buys | Then, at home |', '| 2023 | July 25 | U.S. Senate | Secure the supply chain, from chip machines to chips | Breathing room, and the U.S. lead stays | Rigorous standards for American AI companies |', '| 2024 | August 29 | Econ 102, a podcast | Hold back the autocracies on chips and chip machines | An advantage, and more time for the risks | One legal framework for the companies, if it gets', '| 2025 | February 5 | ChinaTalk, an interview | Export controls | A wider gap to China, a larger', '| Govern the technology ourselves |', '| 2026 | January 26 | The Adolescence of Technology, an essay | Keep chips and chip machines from the autocracies | A', ', for a few years | Build', ', and one legal framework for the companies |', "The words in the last three columns are ours. Amodei's own words stand below, year by year. Amodei is the CEO of Anthropic.", '## July 25, 2023 · U.S. Senate', 'Amodei named three things that the U.S. should do. The first one in [the Senate testimony', 'was about the supply chain.', 'Amodei also called for testing and auditing AI models and funding research to improve those tests. Amodei tied the three together.', 'The [written testimony', ', page 5, spells out what passing those tests might cost.', '## August 29, 2024 · Econ 102', 'On [Econ 102 with Noah Smith and Erik Torenberg', ', Torenberg asked about two races.', 'At 30:11 in the podcast file, Amodei comes to the chips. You can listen from there.', "Half a minute later in the same answer, it's the race between the companies.", '## February 5, 2025 · ChinaTalk', "In [ChinaTalk's interview", ', Jordan Schneider asked about export controls.', 'Amodei brought up U.S. legislation.', 'Amodei gave an example of how much time to use.', 'Later in the answer, Amodei came back to the trade-off.', "The host asked about the other companies next. Amodei said that a law can bind them all, and didn't think that this is possible between the U.S. and China.", '## January 26, 2026 · The Adolescence of Technology', "The essay is on [Amodei's own site", 'The next sentence says how. The chips and the machines that make them are the resources.', 'Then the same paragraph goes on.', 'And the next paragraph begins with Anthropic.', '## What speaks against it', '- **Amodei wants to stay ahead for its own sake, too.** In all four, the lead comes first and the room for rules second. On ChinaTalk the rival is China. In the Senate it was "', '", in the podcast and the essay it\'s the autocracies.', '- **The essay proposes only', '.** Amodei ruled out a much bigger slowdown.', '- **It was all said in the open.** A hearing, two interviews and an essay, and the essay names what Anthropic pushes for.', '- **Amodei hoped safety tests would spur innovation.** On page 5 Amodei describes a race to make AI safer.', "- **Room for rules isn't the only reason.** On ChinaTalk Amodei names another one in the same breath, what China would do with the technology.", '- **In the podcast the rules come with a condition.** The situation has to get "', '", and there has to be evidence.', '## What it does not show', 'See [LIMITS.md', 'for the scope of the selection and the limits of the transcripts.', '## How to check it', '[The four years', '· [Quotations and their locations', '· [Sources and file hashes', 'python3 -IB build/count.py --check', 'With the saved files in one folder and `pdftotext` installed, run `python3 -IB build/count.py --papers FOLDER`. The last line should read `count: PASS`.']
LIMITS=['# What the four examples leave open', "- The Senate testimony covers the whole supply chain, including the security of AI models. The passage about American companies doesn't name China or single out chip exports.", "- The statements don't establish how much time export controls bought, whether any law depended on them, or how quickly China could catch up. The two years and six months on ChinaTalk are an example.", "- The four examples don't establish a four-year push for a slowdown. The 2023 testimony describes a possibility. The 2026 essay rejects a substantial slowdown.", '- The comparison covers selected public remarks. There was no search of private communications or exhaustive search of interviews, speeches or essays. Amodei has talked about the chips on other days, too, with other reasons.', '- Both Econ 102 transcripts are machine transcripts. The Econ 102 quotations come from the timed transcript of the podcast. The [second transcript', "covers a version with different timing. The words from 30:11 to 30:55 were also checked against the sound. The times in the table are those of the transcript's blocks, and ads can shift them. The repeated words are in the transcript.", '- The short extract "', '" starts after the opening word of the sentence. The full sentence is on the page.', "- ChinaTalk published the interview text. We couldn't establish how ChinaTalk prepared the text. The Senate hearing record is the Government Publishing Office print."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Dario Amodei', '-', 'af968f1e732d'), ('S1', 'Dario Amodei', '-', 'b129d3ea1e17'), ('S2', 'Dario Amodei', '5', '7797e1c0bf4b'), ('S3', 'Erik Torenberg', '-', 'e02bcca8db04'), ('S3', 'Dario Amodei', '-', 'bd4143a49377'), ('S3', 'Dario Amodei', '-', 'dc9a79e77061'), ('S4', 'Jordan Schneider', '-', 'f1db9903f60e'), ('S4', 'Dario Amodei', '-', 'b05ce987bbe7'), ('S4', 'Dario Amodei', '-', '8bbe0be69fa1'), ('S4', 'Dario Amodei', '-', 'a9afe63892a4'), ('S4', 'Dario Amodei', '-', '703d3b3039bd'), ('S4', 'Dario Amodei', '-', 'a2a955acd2f2'), ('S5', 'Dario Amodei', '-', 'b75c4675be82'), ('S5', 'Dario Amodei', '-', 'd077a07b4639'), ('S5', 'Dario Amodei', '-', '69967f1f2148'), ('S5', 'Dario Amodei', '-', '4f987b412069'), ('S5', 'Dario Amodei', '-', 'dd96c46f0bb1'), ('S4', 'Dario Amodei', '-', '41b31dac59ec'), ('S5', 'Dario Amodei', '-', '04e282766338'), ('S2', 'Dario Amodei', '5', '0c28366f6efc'), ('S4', 'Dario Amodei', '-', '25719f090921'), ('S3', 'Dario Amodei', '-', '55a6e7978cbb'), ('S3', 'Dario Amodei', '-', '4221677db701'), ('S3', 'Dario Amodei', '-', '60f46cd59063'), ('S3', 'Dario Amodei', '-', 'd350c71c8c63'), ('S3', 'Dario Amodei', '-', 'ce07d8c0e9e0'), ('S1', 'Dario Amodei', '-', '0e712d34ac90'), ('S1', 'Dario Amodei', '-', 'fb5c3f35f2af'), ('S2', 'Dario Amodei', '5', '71ea12c13fc8'), ('S2', 'Dario Amodei', '5', '6bc2aa49e165'), ('S4', 'Dario Amodei', '-', '4c28f4152d81'), ('S4', 'Dario Amodei', '-', '373162073bd2'), ('S5', 'Dario Amodei', '-', '458869d6a750'), ('S5', 'Dario Amodei', '-', 'd0ca8c2ac0da'), ('S5', 'Dario Amodei', '-', 'f64a33ff88c3'), ('S5', 'Dario Amodei', '-', '679b988a637a'), ('S5', 'Dario Amodei', '-', 'a203f5183d90'), ('S5', 'Dario Amodei', '-', '97aff3a8167d'), ('S3', 'Dario Amodei', '-', '9a4af9deef59'), ('S4', 'Dario Amodei', '-', '966a8bc0f197'), ('S1', 'Dario Amodei', '-', 'd710bdf69269'), ('S4', 'Dario Amodei', '-', '31cc3971758b'), ('S5', 'Dario Amodei', '-', '8277054c6f96'), ('S5', 'Dario Amodei', '-', 'bdd78cfd3ef9'), ('S5', 'Dario Amodei', '-', '81850c15544f'), ('S1', 'Dario Amodei', '-', '8ee78e9f81ae'), ('S1', 'Dario Amodei', '-', 'f7fed95ee86d'), ('S3', 'Dario Amodei', '-', 'c1eb9ec0c90f'), ('S3', 'Dario Amodei', '-', 'f4df740733a6'), ('S1', 'Dario Amodei', '-', 'd38eee591258'), ('S4', 'Dario Amodei', '-', '8ab79c181733'), ('S3', 'Dario Amodei', '-', 'a927add7e1fc')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'four_years.tsv': [('2023', 'July 25', 'U.S. Senate', 'Secure the supply chain, from chip machines to chips', 'Breathing room, and the U.S. lead stays', 'Rigorous standards for American AI companies', 'S1, S2'), ('2024', 'August 29', 'Econ 102, a podcast', 'Hold back the autocracies on chips and chip machines', 'An advantage, and more time for the risks', 'One legal framework for the companies, if it gets dire enough', 'S3'), ('2025', 'February 5', 'ChinaTalk, an interview', 'Export controls', 'A wider gap to China, a larger buffer', 'Govern the technology ourselves', 'S4'), ('2026', 'January 26', 'The Adolescence of Technology, an essay', 'Keep chips and chip machines from the autocracies', 'A buffer to spend, for a few years', 'Build more carefully, and one legal framework for the companies', 'S5')]}
SHOWN={'four_years.tsv': ['year', 'day', 'where', 'first_the_chips', 'what_that_buys', 'then_at_home']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(6)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(52)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
    if [z['location'] for z in Q] != ['testimony starting on p. 6, first recommendation', 'testimony starting on p. 6, final paragraph', '5', 'seconds 1640-1649', 'seconds 1800-1841', 'seconds 1841-1877', 'export controls question', 'export controls answer', 'export controls answer', 'export controls answer', 'export controls answer', 'the answer on companies in the West', "Humanity's test", "Humanity's test", "Humanity's test", "Humanity's test", "Humanity's test", 'export controls answer', "Humanity's test", '5', 'export controls answer', 'seconds 1841-1877', 'seconds 1800-1841', 'seconds 1800-1841', 'seconds 1800-1841', 'seconds 1841-1877', 'testimony starting on p. 6, first recommendation', 'testimony starting on p. 6, final paragraph', '5', '5', 'export controls answer', 'export controls answer', "Humanity's test", "Humanity's test", "Humanity's test", "Humanity's test", "Humanity's test", "Humanity's test", 'seconds 1800-1841', 'export controls answer', 'testimony starting on p. 6, final paragraph', 'export controls answer', "Humanity's test", "Humanity's test", "Humanity's test", 'testimony starting on p. 6, final paragraph', 'testimony starting on p. 6, final paragraph', 'seconds 1841-1877', 'seconds 1841-1877', 'testimony starting on p. 6, final paragraph', 'export controls answer', 'seconds 1800-1841']: bad('quotation locations')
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
